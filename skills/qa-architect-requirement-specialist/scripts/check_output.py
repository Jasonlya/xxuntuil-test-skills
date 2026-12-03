#!/usr/bin/env python3
"""结构闸门：按同目录 check_config.json 校验产物。退出码 0 放行、1 阻断、2 用法错误。"""

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
CONFIG = BASE / "check_config.json"
SUFFIXES = {".md", ".html", ".htm", ".jmx", ".xml", ".json", ".yaml", ".yml", ".txt", ".java", ".py", ".js", ".ts"}


def collect(target):
    if target.is_file():
        return [target]
    return [p for p in sorted(target.rglob("*")) if p.is_file() and p.suffix.lower() in SUFFIXES]


def main():
    if len(sys.argv) != 2:
        print("用法: python3 scripts/check_output.py <产物文件或目录>", file=sys.stderr)
        return 2
    if not CONFIG.is_file():
        print("闸门配置缺失: scripts/check_config.json", file=sys.stderr)
        return 2
    target = Path(sys.argv[1])
    if not target.exists():
        print(f"产物不存在: {target}", file=sys.stderr)
        return 2
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    files = collect(target)
    if not files:
        print("没有找到可检查的文本文件", file=sys.stderr)
        return 2

    texts = []
    for path in files:
        try:
            texts.append((path, path.read_text(encoding="utf-8", errors="replace")))
        except OSError as exc:
            texts.append((path, ""))
            print(f"读取失败: {path} ({exc})", file=sys.stderr)

    errors = []
    for pattern in cfg.get("require_all", []):
        rx = re.compile(pattern, re.I | re.M)
        if not any(rx.search(text) for _, text in texts):
            errors.append(f"E001 未命中必需模式: {pattern}")

    for pattern in cfg.get("forbid", []):
        rx = re.compile(pattern, re.I | re.M)
        for path, text in texts:
            for lineno, line in enumerate(text.splitlines(), 1):
                if rx.search(line):
                    snippet = line.strip()[:120]
                    errors.append(f"E002 {path}:{lineno} 命中禁用模式 {pattern!r}: {snippet}")

    min_cases = cfg.get("min_case_count", 0)
    if min_cases:
        rx = re.compile(cfg.get("case_pattern", r"^#{2,4}\s+.+"), re.M)
        count = sum(len(rx.findall(text)) for _, text in texts)
        if count < min_cases:
            errors.append(f"E003 条目数 {count} < {min_cases}")

    if errors:
        print(f"闸门阻断: {len(errors)} 项")
        for err in errors:
            print("  " + err)
        return 1

    print(f"闸门放行: {len(files)} 个文件，必需模式 {len(cfg.get('require_all', []))} 项全命中，禁用模式 0 命中")
    return 0


if __name__ == "__main__":
    sys.exit(main())
