"""Check the handbook's published examples with markdown-it-py, PyYAML and gherkin-official."""

from collections import Counter

import yaml
from gherkin.parser import Parser
from markdown_it import MarkdownIt

from build_handbook import BOOK, COMPILED, GUIDE, PILOT_CASES, sections, text


MARKDOWN = MarkdownIt("commonmark")
LANGUAGES = {"mermaid", "yaml", "gherkin", "csharp"}
YAML_CASES = {"ch-6-9": "eval_run", "ch-7-2": "incident", "ch-8-10": "pilot"}


def examples(path):
    return [(t.info, t.content) for t in MARKDOWN.parse(text(path))
            if t.type == "fence" and t.info in LANGUAGES]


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
    pages.extend((path, path.stem) for path in sorted(BOOK.glob("附录*.md")))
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
    print("示例一致。", ", ".join(f"{k}: {v}" for k, v in sorted(parsed.items())))


if __name__ == "__main__":
    main()
