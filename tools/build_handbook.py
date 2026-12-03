"""Build the single-file handbook and its publication manifest using Python 3.9+."""

import argparse
import hashlib
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote


BOOK = (Path(__file__).resolve().parents[1] / "handbook").resolve()
GUIDE = BOOK / "00-出版说明与阅读路线.md"
REFERENCES = BOOK / "参考文献.md"
PILOT_CASES = BOOK / "实践案例-素材交接与生物制作.md"
COMPILED = BOOK / "人机协同的可验证工程体系_完整手册.md"
MANIFEST = BOOK / "PUBLICATION_MANIFEST.json"
BATCHES = (
    ("第一批", "软件工程中的问题与证据"),
    ("第二批", "需求、工程契约与程序员的判断"),
    ("第三批", "项目经验与工程规范"),
    ("第四批", "从运行结果追查设计与实现"),
    ("第五批", "Agent 的执行环境与权限"),
    ("第六批", "测试、Eval 与工程评测"),
    ("第七批", "生产反馈与组织学习"),
    ("第八批", "团队实施与项目试点"),
)
BACK_MATTER = (
    (REFERENCES, "references"),
    (BOOK / "附录A-证据边界与引用审查.md", "appendix-a"),
    (BOOK / "附录B-最终出版编辑与对抗式审校报告.md", "appendix-b"),
    (BOOK / "附录C-出版前最终关闭清单.md", "appendix-c"),
)
EDITION = "v1.1.0"
EDITION_DATE = "2026-12-03"
RELATIVE_LINK = re.compile(r"\]\((?![a-zA-Z][a-zA-Z0-9+.-]*:|[/#])([^()\s#]+\.md)(#[^()\s]+)?\)")
# Ignore numbers inside inline code when indexing and linking citations.
NUMERIC_CITATION = r"(?<!\\)\[(?P<numbers>\d+(?:,\s*\d+)*)\](?!\()"
CITATION = re.compile(NUMERIC_CITATION)
PROSE_SPAN = re.compile(r"(?<!`)(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)|" + NUMERIC_CITATION)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def text(path):
    return path.read_text(encoding="utf-8")


def sections():
    core = BOOK / "核心综述与理论框架"
    groups = [("核心综述与理论框架", [
        (core / "03-理论定稿-核心框架.md", "framework"),
        (core / "AI编码的工程信任与游戏项目的全生命周期可读性.md", "overview"),
    ])]
    for number, (batch, topic) in enumerate(BATCHES, 1):
        files = sorted((BOOK / "正文" / batch).glob("[0-9][0-9]-*.md"))
        if not files:
            raise ValueError(f"{batch} 缺少正文")
        group = [(path, f"ch-{number}-{int(path.name.split('-', 1)[0])}") for path in files]
        groups.append((f"{batch}｜{topic}", group))
    return groups


def markdown_lines(source):
    """Yield each line with its code-block status without changing its text."""
    active = None
    for line in source.splitlines():
        marker = FENCE.match(line)
        inside = active is not None or marker is not None
        if marker:
            fence, tail = marker.groups()
            if active is None:
                active = fence
            elif fence[0] == active[0] and len(fence) >= len(active):
                if CITATION.fullmatch(tail.strip()):
                    raise ValueError("结束围栏后带有文献号，请将引文移到正文")
                if not tail.strip():
                    active = None
        yield line, inside
    if active:
        raise ValueError("Markdown 代码围栏未关闭")


def render_section(path, anchors, link_citations=False):
    parent = path.relative_to(BOOK).parent.as_posix()

    def local_link(match):
        relative = posixpath.normpath(posixpath.join(parent, unquote(match[1])))
        if relative not in anchors:
            raise ValueError(f"{path.name} 的链接没有对应合订章节: {match[1]}")
        target = match[2] or "#" + anchors[relative]
        return f"]({target})"

    def citation_link(match):
        if match["ticks"] or (match.start() and match.string[match.start() - 1] == "["):
            return match[0]  # Preserve inline code and explicit reference links.
        numbers = [number.strip() for number in match["numbers"].split(",")]
        return r"\[" + ", ".join(f"[{n}](#ref-{n})" for n in numbers) + r"\]"

    lines = []
    for line, inside in markdown_lines(text(path)):
        if not inside:
            line = RELATIVE_LINK.sub(local_link, line)
            if link_citations:
                line = PROSE_SPAN.sub(citation_link, line)
        lines.append(line)
    anchor = anchors[path.relative_to(BOOK).as_posix()]
    return f'<a id="{anchor}"></a>\n\n' + "\n".join(lines).strip("\n")


def generate():
    groups = sections()
    articles = [path for _, group in groups for path, _ in group]
    groups.append(("工程实践", [(PILOT_CASES, "pilot-cases")]))
    groups.append(("参考文献与附录", BACK_MATTER))
    anchors = {path.relative_to(BOOK).as_posix(): anchor for _, group in groups for path, anchor in group}
    anchors[GUIDE.name] = "reading-guide"
    if len(set(anchors.values())) != len(anchors):
        raise ValueError("合订章节锚点重复")

    contents = ['<a id="book-contents"></a>', "", "## 全书分章目录"]
    for heading, group in groups:
        contents.extend(["", "### " + heading, ""])
        for path, anchor in group:
            title = text(path).splitlines()[0].removeprefix("# ").strip()
            if anchor == "framework":
                title = "核心理论框架"
            contents.append(f"- [{title}](#{anchor})")

    sections_text = [render_section(GUIDE, anchors), "\n".join(contents)]
    for heading, group in groups:
        sections_text.append("---\n\n# " + heading)
        sections_text.extend(render_section(path, anchors, path in articles) for path, _ in group)
    compiled = ("\n\n".join(sections_text) + "\n").encode("utf-8")

    bibliography = text(REFERENCES)
    slots = {int(n) for n in re.findall(r'^(\d+)\. <a id="ref-\d+"></a>', bibliography, re.M)}
    aliases = {int(old): int(new) for old, new in re.findall(
        r'^(\d+)\. <a id="ref-\d+"></a> 历史编号。现归入 \[(\d+)\]', bibliography, re.M)}
    ids = []
    for article in articles:
        for line, inside in markdown_lines(text(article)):
            if not inside:
                for match in PROSE_SPAN.finditer(line):
                    if match["numbers"]:
                        ids.extend(int(number) for number in match["numbers"].split(","))
    if set(ids) != slots - aliases.keys() or not set(aliases.values()) <= set(ids):
        raise ValueError(f"正文与现行书目编号不一致: {sorted(set(ids) ^ (slots - aliases.keys()))}")

    paths = {path for path in BOOK.rglob("*") if path.is_file() and path != MANIFEST}
    paths.add(COMPILED)
    entries = []
    for path in sorted(paths, key=lambda p: p.relative_to(BOOK).as_posix()):
        content = compiled if path == COMPILED else path.read_bytes()
        entries.append({
            "path": path.relative_to(BOOK).as_posix(),
            "bytes": len(content),
            "sha256": hashlib.sha256(content).hexdigest(),
        })
    manifest = {"generated_at": EDITION_DATE, "version": EDITION, "release_candidate": None, "status": "ready_for_release",
                "baseline_tag": "v1.0.0", "reader_documents": len(articles),
                "reference_entries": len(slots) - len(aliases), "reference_number_slots": len(slots),
                "legacy_reference_aliases": aliases, "numeric_citation_occurrences": len(ids),
                "unique_references_cited": len(set(ids)), "files": entries}
    serialized = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return {COMPILED: compiled, MANIFEST: serialized}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只校验合订本和清单")
    args = parser.parse_args()
    outputs = generate()
    dirty = [p for p, data in outputs.items() if not p.is_file() or p.read_bytes() != data]
    if args.check and dirty:
        parser.exit(1, "需重新生成 " + "、".join(p.name for p in dirty) + "\n")
    for path in dirty:
        if path.resolve().parent != BOOK:
            raise ValueError(f"出版目标不在手册目录内: {path}")
        path.write_bytes(outputs[path])
    print("合订本与出版清单一致")


if __name__ == "__main__":
    main()
