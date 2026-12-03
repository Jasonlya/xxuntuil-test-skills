# iOS 平台专项

## 会话能力（模拟器 / 真机）

```java
XCUITestOptions opts = new XCUITestOptions()
    .setAutomationName("XCUITest")
    .setBundleId("com.shop.demo")
    .setAutoAcceptAlerts(true)
    .setShowXcodeLog(true)
    .setWdaLaunchTimeout(Duration.ofSeconds(120))
    .setWdaConnectionTimeout(Duration.ofSeconds(120));
```

真机额外关注：开发者证书、设备信任、`xcodeOrgId` / `xcodeSigningId`（按团队规范填写）。

## 定位补充

```java
// 谓词 — 适合表格、动态列表
driver.findElement(AppiumBy.iOSNsPredicateString(
    "type == 'XCUIElementTypeButton' AND name == '立即支付'"));

// Class Chain — 比 XPath 快
driver.findElement(AppiumBy.iOSClassChain(
    "**/XCUIElementTypeStaticText[`label CONTAINS '运费'`]"));
```

## 系统弹窗

自动：`autoAcceptAlerts(true)`  
手动：`driver.switchTo().alert().dismiss();`

## 键盘

iOS 键盘不会自动收起：

```java
try { driver.hideKeyboard(); }
catch (Exception ignored) {
  driver.findElement(AppiumBy.accessibilityId("Done")).click();
}
```

## 平台手势脚本

```java
driver.executeScript("mobile: scroll", Map.of("direction", "down"));
driver.executeScript("mobile: swipe", Map.of(
    "direction", "left", "element", ((RemoteWebElement) row).getId()));
```

## 模拟器生物识别

```java
driver.executeScript("mobile: enrollBiometric", Map.of("isEnabled", true));
driver.executeScript("mobile: sendBiometricMatch",
    Map.of("type", "faceId", "match", true));
```

## 常见 iOS 专属问题

| 现象 | 处理 |
|------|------|
| WDA 编译失败 | 清 DerivedData；加大 wda 超时 |
| 会话起不来 | 检查 Xcode 命令行工具 `xcode-select -p` |
| 元素可见但点不到 | 先 `mobile: scroll` 滚入视口 |
| 真机掉线 | USB 稳定 hub；避免 Mac 休眠 |
