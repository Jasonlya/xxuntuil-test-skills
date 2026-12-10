#!/usr/bin/env python3
"""校验快搭测试用例文件：检查结构、取值和相似度，并输出分布表。

用法:
    python3 validate_cases.py data/my_set.json
    python3 validate_cases.py data/my_set.json --set-type modify_stress
    python3 validate_cases.py data/my_set.json --baseline data/modify_stress_benchmark.json

有错误时退出码为 1。
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

PRIORITY_TAGS = {"P0", "P1", "P2"}
GRANULARITIES = {"full_page", "local_modify", "modify_stress"}
REQUIRED_FIELDS = ("caseId", "prompt", "granularity", "industry", "device", "tags")
DEVICES = {"web", "mobile"}
DIFFICULTIES = {"S", "M", "L", "XL"}
INDUSTRIES = {
    "ecommerce", "social", "vehicle", "healthcare", "finance",
    "admin", "dashboard", "other",
}
# 各类测试集的难度范围
SET_DIFFICULTY = {
    "single_page": set(),
    "multi_page": set(),
    "modify_baseline": {"S", "M"},
    "modify_stress": {"L", "XL"},
    "adversarial": set(),
    "security": set(),
}
SIMILARITY_THRESHOLD = 0.8
MIN_PROMPT_LENGTH = 20
MAX_GROUPS = 12


def _char_bigrams(text: str) -> set[str]:
    compact = "".join(text.split())
    return {compact[i:i + 2] for i in range(len(compact) - 1)}


def _similarity(a: str, b: str) -> float:
    sa, sb = _char_bigrams(a), _char_bigrams(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def _parse_note(note: str) -> dict[str, str]:
    out = {}
    for part in note.split(";"):
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def _validate_case(case: object, index: int, set_type: str | None) -> tuple[list[str], list[str]]:
    prefix = f"第 {index} 条"
    if not isinstance(case, dict):
        return [f"{prefix}：不是对象"], []

    label = prefix + (f"（{case.get('caseId')}）" if case.get("caseId") else "")
    errors: list[str] = []
    warnings: list[str] = []

    missing = [key for key in REQUIRED_FIELDS if key not in case]
    if missing:
        errors.append(f"{label}：缺少必填字段 {missing}")
        return errors, warnings

    case_id = case.get("caseId")
    if not isinstance(case_id, str) or not case_id.strip():
        errors.append(f"{label}：caseId 不能为空")
    elif len(case_id) > 64:
        errors.append(f"{label}：caseId 超过 64 字符")

    prompt = case.get("prompt")
    if not isinstance(prompt, str) or not prompt.strip():
        errors.append(f"{label}：prompt 不能为空")
    elif len(prompt.strip()) < MIN_PROMPT_LENGTH:
        warnings.append(f"{label}：prompt 少于 {MIN_PROMPT_LENGTH} 个字符，需求可能过于简单")

    granularity = case.get("granularity", "full_page")
    if granularity not in GRANULARITIES:
        errors.append(f"{label}：granularity 必须是 {sorted(GRANULARITIES)} 之一")

    industry = case.get("industry", "ecommerce")
    if not isinstance(industry, str) or not industry or len(industry) > 32:
        errors.append(f"{label}：industry 不能为空且不能超过 32 字符")
    elif industry != industry.lower():
        warnings.append(f"{label}：industry 建议使用小写英文标识")

    device = case.get("device", "web")
    if device not in DEVICES:
        errors.append(f"{label}：device 必须是 web 或 mobile")

    framework = case.get("framework", "html")
    if framework != "html":
        errors.append(f"{label}：framework 必须是 html")

    tags = case.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        errors.append(f"{label}：tags 必须是字符串数组")
    else:
        priorities = [t for t in tags if t in PRIORITY_TAGS]
        if len(priorities) != 1:
            errors.append(f"{label}：tags 必须且只能包含一个优先级标签（P0/P1/P2）")

    note = case.get("note", "")
    if not isinstance(note, str):
        errors.append(f"{label}：note 必须是字符串")
    elif len(note) > 512:
        errors.append(f"{label}：note 超过 512 字符")

    prompt = prompt if isinstance(prompt, str) else ""
    messages = case.get("messages")
    if messages is not None:
        if not isinstance(messages, list):
            errors.append(f"{label}：messages 必须是数组或 null")
        elif messages:
            first = messages[0]
            if not isinstance(first, dict) or first.get("content") != prompt:
                errors.append(f"{label}：messages[0].content 必须与 prompt 完全相同")
            for m_index, message in enumerate(messages):
                if not isinstance(message, dict) or message.get("role") != "user":
                    errors.append(f"{label}：messages[{m_index}].role 必须是 user")
                elif not isinstance(message.get("content"), str) or not message["content"].strip():
                    errors.append(f"{label}：messages[{m_index}].content 不能为空")

    if set_type in ("modify_baseline", "modify_stress"):
        difficulty = case.get("difficulty")
        if difficulty not in SET_DIFFICULTY[set_type]:
            errors.append(f"{label}：difficulty 必须是 {sorted(SET_DIFFICULTY[set_type])} 之一")
        categories = case.get("categories")
        if not isinstance(categories, list) or not categories:
            errors.append(f"{label}：categories 不能为空")
        if not isinstance(messages, list) or len(messages) < 2:
            errors.append(f"{label}：多轮修改用例的 messages 至少要有两轮")

    return errors, warnings


def _count(key, cases: list[dict]) -> Counter:
    return Counter(key(c) for c in cases)


def _print_counter(title: str, counter: Counter) -> None:
    print(f"  {title}")
    if not counter:
        print("    （无）")
    ranked = sorted(counter.items(), key=lambda item: (-item[1], str(item[0])))
    for name, count in ranked[:MAX_GROUPS]:
        print(f"    {name}: {count}")
    if len(ranked) > MAX_GROUPS:
        print(f"    其余 {len(ranked) - MAX_GROUPS} 项合计: {sum(c for _, c in ranked[MAX_GROUPS:])}")


def main() -> int:
    parser = argparse.ArgumentParser(description="校验快搭测试用例文件")
    parser.add_argument("path", help="用例 JSON 文件")
    parser.add_argument("--set-type", choices=sorted(SET_DIFFICULTY), help="测试集类型，启用对应的额外校验")
    parser.add_argument("--baseline", action="append", default=[], help="已有用例文件，检查新用例是否与其重复")
    args = parser.parse_args()

    cases = json.loads(Path(args.path).read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        print("错误：文件必须是非空的 JSON 数组")
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    for index, case in enumerate(cases, 1):
        case_errors, case_warnings = _validate_case(case, index, args.set_type)
        errors.extend(case_errors)
        warnings.extend(case_warnings)

    seen: dict[str, int] = {}
    for index, case in enumerate(cases, 1):
        case_id = case.get("caseId") if isinstance(case, dict) else None
        if isinstance(case_id, str) and case_id in seen:
            errors.append(f"第 {index} 条：caseId {case_id} 与第 {seen[case_id]} 条重复")
        elif isinstance(case_id, str):
            seen[case_id] = index

    unknown_industries = sorted({
        c.get("industry") for c in cases
        if isinstance(c, dict) and c.get("industry") not in INDUSTRIES
    }, key=str)
    if unknown_industries:
        warnings.append(
            f"以下行业不在看板筛选项 {sorted(INDUSTRIES)} 内，看板上无法按它们筛选：{unknown_industries}"
        )

    prompts = [c.get("prompt", "") for c in cases if isinstance(c, dict)]
    for i in range(len(prompts)):
        for j in range(i + 1, len(prompts)):
            score = _similarity(prompts[i], prompts[j])
            if score >= SIMILARITY_THRESHOLD:
                warnings.append(
                    f"第 {i + 1} 条与第 {j + 1} 条的需求高度相似（相似度 {score:.2f}）"
                )

    baseline_count = 0
    for baseline_path in args.baseline:
        baseline_file = Path(baseline_path)
        if not baseline_file.exists():
            errors.append(f"基线文件不存在：{baseline_path}")
            continue
        baseline_cases = json.loads(baseline_file.read_text(encoding="utf-8"))
        baseline_count += len(baseline_cases)
        baseline_prompts = [b.get("prompt", "") for b in baseline_cases if isinstance(b, dict)]
        for i, prompt in enumerate(prompts):
            for b_index, baseline_prompt in enumerate(baseline_prompts):
                score = _similarity(prompt, baseline_prompt)
                if score >= SIMILARITY_THRESHOLD:
                    warnings.append(
                        f"第 {i + 1} 条与基线 {baseline_file.name} 第 {b_index + 1} 条高度相似"
                        f"（相似度 {score:.2f}）"
                    )

    print(f"用例数：{len(cases)}")
    print("分布：")
    _print_counter("行业", _count(lambda c: c.get("industry", ""), cases))
    _print_counter("平台", _count(lambda c: c.get("device", ""), cases))
    _print_counter("粒度", _count(lambda c: c.get("granularity", ""), cases))
    _print_counter("优先级", _count(lambda c: next((t for t in c.get("tags", []) if t in PRIORITY_TAGS), "无"), cases))
    if any("difficulty" in c for c in cases):
        _print_counter("难度", _count(lambda c: c.get("difficulty", "无"), cases))
    if any(c.get("categories") for c in cases):
        _print_counter("场景标签", Counter(cat for c in cases for cat in (c.get("categories") or [])))
    _print_counter("轮次", _count(lambda c: len(c.get("messages") or []) or 1, cases))
    note_pages = [_parse_note(c.get("note", "")).get("page_type", "未标注") for c in cases]
    _print_counter("页面类型（来自 note）", Counter(note_pages))
    if baseline_count:
        print(f"已对比的基线用例数：{baseline_count}")

    if warnings:
        print(f"\n提示 {len(warnings)} 条：")
        for warning in warnings:
            print(f"  - {warning}")
    if errors:
        print(f"\n错误 {len(errors)} 条：")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("\n校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
