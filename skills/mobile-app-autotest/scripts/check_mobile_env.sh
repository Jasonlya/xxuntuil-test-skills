#!/usr/bin/env bash
# 移动端 Appium 环境快速体检（无第三方依赖）
set -u

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

ok()   { echo -e "${GREEN}[OK]${NC} $*"; }
warn() { echo -e "${YELLOW}[WARN]${NC} $*"; }
fail() { echo -e "${RED}[FAIL]${NC} $*"; }

echo "=== Mobile Appium Environment Check ==="

# Node / npm
if command -v node >/dev/null 2>&1; then
  ok "Node $(node -v)"
else
  fail "Node 未安装 — Appium 需要 npm 全局安装"
fi

# Appium CLI
if command -v appium >/dev/null 2>&1; then
  ok "Appium $(appium -v 2>/dev/null || echo '?')"
  if appium driver list --installed 2>/dev/null | grep -q uiautomator2; then
    ok "uiautomator2 驱动已安装"
  else
    warn "未检测到 uiautomator2 — 运行: appium driver install uiautomator2"
  fi
  if [[ "$(uname -s)" == "Darwin" ]]; then
    if appium driver list --installed 2>/dev/null | grep -q xcuitest; then
      ok "xcuitest 驱动已安装"
    else
      warn "未检测到 xcuitest — 运行: appium driver install xcuitest"
    fi
  fi
else
  fail "appium 命令不存在 — 运行: npm i -g appium"
fi

# Android
if command -v adb >/dev/null 2>&1; then
  devices=$(adb devices 2>/dev/null | tail -n +2 | grep -v '^$' | wc -l | tr -d ' ')
  if [[ "$devices" -gt 0 ]]; then
    ok "adb 可见设备数: $devices"
    adb devices 2>/dev/null | tail -n +2
  else
    warn "adb 已装但无在线设备/模拟器"
  fi
else
  warn "adb 未找到 — Android 测试需 Android SDK platform-tools"
fi

# Java (Android 常用)
if command -v java >/dev/null 2>&1; then
  ok "Java $(java -version 2>&1 | head -1)"
else
  warn "java 未找到 — 部分 Android 工具链需要 JDK"
fi

# iOS (macOS only)
if [[ "$(uname -s)" == "Darwin" ]]; then
  if command -v xcodebuild >/dev/null 2>&1; then
    ok "Xcode $(xcodebuild -version 2>/dev/null | head -1)"
  else
    warn "xcodebuild 不可用 — iOS 测试需要完整 Xcode"
  fi
  if command -v xcrun >/dev/null 2>&1; then
    sims=$(xcrun simctl list devices available 2>/dev/null | grep -c Booted || true)
    ok "iOS 模拟器工具可用 (Booted: $sims)"
  fi
else
  warn "非 macOS — 无法本地跑 iOS XCUITest"
fi

# Cloud env (optional)
if [[ -n "${LT_USERNAME:-}" && -n "${LT_ACCESS_KEY:-}" ]]; then
  ok "云网格凭证 LT_USERNAME / LT_ACCESS_KEY 已设置"
else
  warn "未设置 LT_* — 云真机测试需配置环境变量"
fi

# Appium port
if command -v lsof >/dev/null 2>&1; then
  if lsof -i :4723 -sTCP:LISTEN >/dev/null 2>&1; then
    ok "端口 4723 已有进程监听 (Appium 可能已启动)"
  else
    warn "4723 未监听 — 测试前请启动: appium"
  fi
fi

echo "=== Done ==="
