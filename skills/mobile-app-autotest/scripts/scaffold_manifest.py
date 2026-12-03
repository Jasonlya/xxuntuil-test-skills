#!/usr/bin/env python3
"""生成 App 测试清单草稿 app-test-manifest.json（无第三方依赖）。"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone


def build_manifest(app_id: str, platforms: list[str], pretty: bool) -> str:
    doc = {
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "appId": app_id,
        "platforms": platforms,
        "screens": [
            {
                "id": "home",
                "name": "首页",
                "priority": "P0",
                "criticalElements": ["tab_home", "tab_catalog", "tab_cart"],
            }
        ],
        "flows": [
            {
                "id": "smoke_launch",
                "name": "冷启动进入首页",
                "priority": "P0",
                "steps": ["启动应用", "断言底部导航可见"],
                "platforms": platforms,
            }
        ],
        "risks": [
            {
                "item": "待补充",
                "reason": "根据业务填写 WebView/支付/登录等风险",
                "mitigation": "见 references/fault-diagnosis.md",
            }
        ],
    }
    return json.dumps(doc, ensure_ascii=False, indent=2 if pretty else None) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 app-test-manifest.json 草稿")
    parser.add_argument("--app-id", default="com.example.app", help="包名 / bundleId")
    parser.add_argument(
        "--platforms",
        default="android,ios",
        help="逗号分隔，如 android 或 android,ios",
    )
    parser.add_argument("--out", default="-", help="输出路径，默认 stdout")
    parser.add_argument("--pretty", action="store_true", help="缩进格式化")
    args = parser.parse_args()

    platforms = [p.strip() for p in args.platforms.split(",") if p.strip()]
    body = build_manifest(args.app_id, platforms, args.pretty)

    if args.out == "-":
        sys.stdout.write(body)
    else:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
