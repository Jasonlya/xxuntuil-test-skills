[← 返回合集](../../README.md)

# mobile-app-autotest

> 生成可维护的 Android / iOS Appium 自动化测试资产。

`v0.1.0` · 触发词：App 自动化、移动端测试、Appium、Android/iOS 测试、真机云、UiAutomator2、XCUITest、WebView、移动 E2E · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 要搭建或扩展 Appium 测试工程（Screen / Flow / 并行 / CI）
- 需要 capabilities、定位策略、失败取证与云真机接入
- 混合应用 WebView 或跨端定位策略设计

**不用**：

- 纯 Web 自动化
- 手工探索性测试
- 真机云厂商账号申请

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh mobile-app-autotest

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" mobile-app-autotest
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「为这个商城 App 生成 Appium 自动化测试工程，覆盖结账流程」
2. 「按 Java + TestNG 生成 Android 与 iOS 双端 Screen Object」
3. 「给我一份云真机网格的 Appium 会话配置」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/mobile-app-autotest"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

`mobile-tests/` 工程：config / screens / flows / utils / fixtures / reports / app-test-manifest.json；Capability 模板在 `assets/templates/`。

工作流：摸清现状 → 选运行面 → 锁定语言/Runner → 梳理可测面与 manifest → 设计定位策略 → 生成资产 → 环境自检 → 中文摘要。

## 机判闸门

required: accessibility 定位 / 显式等待 / UiAutomator2 或 XCUITest 配置；forbidden: Thread.sleep。

闸门判不了什么：闸门只查文本红线，不编译或运行工程；`scripts/check_mobile_env.sh` 需本机有 adb / Xcode / Appium 才有意义。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：最小正例（含 accessibility / WebDriverWait / UiAutomator2 的 Java 片段） | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 3 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

闸门只查文本红线，不编译或运行工程；`scripts/check_mobile_env.sh` 需本机有 adb / Xcode / Appium 才有意义。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
