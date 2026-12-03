"""Check the handbook's published examples with markdown-it-py, PyYAML and gherkin-official."""

import re
from collections import Counter
from urllib.parse import unquote, urlsplit

import yaml
from gherkin.parser import Parser
from markdown_it import MarkdownIt

from build_handbook import BACK_MATTER, COMPILED, GUIDE, PILOT_CASES, sections, text


MARKDOWN = MarkdownIt("commonmark").enable("table")
LANGUAGES = {"mermaid", "yaml", "gherkin", "csharp"}
YAML_CASES = {"ch-6-9": "eval_run", "ch-7-2": "incident", "ch-8-10": "pilot"}


def examples(path):
    return [(t.info, t.content) for t in MARKDOWN.parse(text(path))
            if t.type == "fence" and t.info in LANGUAGES]


def check_compiled_navigation(source, pages):
    ids = re.findall(r'<a id="([^"]+)"></a>', source)
    anchors = set(ids)
    if len(ids) != len(anchors):
        raise ValueError("合订本有重复的显式锚点")

    if "book-contents" not in anchors:
        raise ValueError("合订本缺少全书目录")
    contents = source.split('<a id="book-contents"></a>', 1)[1].split("\n---\n", 1)[0]
    expected = [anchor for _, anchor in pages if anchor != "reading-guide"]
    if re.findall(r"^- \[.*?\]\(#([^()]+)\)$", contents, re.M) != expected:
        raise ValueError("目录与正式章节的顺序或数量不一致")

    count = 0
    for block in MARKDOWN.parse(source):
        for token in block.children or []:
            if token.type != "link_open":
                continue
            href = urlsplit(token.attrGet("href"))
            if href.scheme or href.netloc:
                continue
            if href.path or unquote(href.fragment) not in anchors:
                raise ValueError(f"合订本中无法离线跳转: {token.attrGet('href')}")
            count += 1
    return count


def check_yaml(anchor, sample):
    if not isinstance(sample, dict):
        raise ValueError(f"{anchor} 的 YAML 顶层应为映射")
    if anchor == "ch-6-9" and "eval_run" in sample:
        run = sample["eval_run"]
        if run["summary"]["mean_duration"] is not None or run["dimensions"]["safety_compliance"] is not None:
            raise ValueError(f"{anchor} 的未测字段应为空值")
    if anchor == "ch-7-2" and "incident" in sample and sample["incident"]["roles"]["recorder"] is not None:
        raise ValueError(f"{anchor} 的未指定记录人应为空值")
    if anchor == "ch-8-10" and "pilot" in sample and sample["changes"]["evals"] != []:
        raise ValueError(f"{anchor} 的初始评测清单应为空列表")


def check_reward_scenarios(feature):
    scenarios = [child["scenario"] for child in feature["children"] if "scenario" in child]
    expected = [
        ("背包空间充足时领取全部奖励", 5, "三项奖励均标记为已领取"),
        ("同一奖励重复请求", 4, "第二次请求返回已领取或原领取结果"),
    ]
    actual = [(s["name"], len(s["steps"]), s["steps"][-1]["text"]) for s in scenarios]
    if actual != expected:
        raise ValueError("领取奖励示例的场景、步骤数量或末步文本有误")


def main():
    pages = [(GUIDE, "reading-guide")]
    for _, group in sections():
        pages.extend(group)
    pages.append((PILOT_CASES, "pilot-cases"))
    pages.extend(BACK_MATTER)
    links = check_compiled_navigation(text(COMPILED), pages)
    inventory = Counter()
    parsed = Counter()
    checked = set()
    for path, anchor in pages:
        for language, content in examples(path):
            inventory[language, content] += 1
            parsed[language] += 1
            if language == "yaml":
                sample = yaml.safe_load(content)
                check_yaml(anchor, sample)
                if anchor in YAML_CASES and YAML_CASES[anchor] in sample:
                    checked.add(anchor)
            elif language == "gherkin":
                feature = Parser().parse(content)["feature"]
                if anchor == "ch-2-2" and feature["name"] == "一键领取活动奖励":
                    check_reward_scenarios(feature)
                    checked.add(anchor)
    if checked != set(YAML_CASES) | {"ch-2-2"}:
        raise ValueError("未找到需检查字段类型或步骤归属的示例")
    if Counter(examples(COMPILED)) != inventory:
        raise ValueError("分章与合订本的示例内容或数量不一致")
    print(f"合订本目录及 {links} 个内部链接通过。示例一致。", ", ".join(f"{k}: {v}" for k, v in sorted(parsed.items())))


if __name__ == "__main__":
    main()
