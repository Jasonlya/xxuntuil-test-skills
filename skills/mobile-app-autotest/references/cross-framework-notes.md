# 跨端框架备注（RN / Flutter）

## 识别信号

| 线索 | 可能框架 | 定位建议 |
|------|----------|----------|
| `index.android.js`、`react-native` 依赖 | React Native | `accessibilityLabel` / testID |
| `pubspec.yaml`、`flutter` SDK | Flutter | `semanticsLabel` / `ValueKey` |
| 原生 Kotlin/Swift 为主 | 原生 | resource-id / accessibility |

## React Native

- 开发团队应为交互控件设置 `testID`（映射到 Appium `accessibility id`）
- 避免仅靠 `Text` 内容 XPath
- Detox 已是 RN 首选时：用户明确指定 Detox 则**不**强行 Appium，仅在混合原生模块时用 Appium 补测

## Flutter

- 启用 semantics：`MaterialApp(showSemanticsDebugger: true)` 仅调试用
- 正式包使用 `Key` / `Semantics` 暴露给驱动
- 列表滚动优先 `scroll` 语义或 driver 扩展，慎用长 XPath

## 何时退回原生驱动能力

推送通知、深度链接、系统权限弹窗、多 WebView 并存——无论上层框架，会话层仍用 UiAutomator2 / XCUITest。
