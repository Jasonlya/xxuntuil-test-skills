# Android 平台专项

## 必备能力字段

```java
UiAutomator2Options opts = new UiAutomator2Options()
    .setAutomationName("UiAutomator2")
    .setAppPackage("com.shop.demo")
    .setAppActivity(".home.HomeActivity")   // 或完整类名
    .setAutoGrantPermissions(true)          // 运行时权限弹窗
    .setDisableWindowAnimation(true)        // 降低动画导致的 flaky
    .setAdbExecTimeout(Duration.ofSeconds(45))
    .setUiautomator2ServerInstallTimeout(Duration.ofSeconds(90));
```

仅测已安装包、不反复安装时：

```java
opts.setAppPackage("com.shop.demo").setNoReset(true);
// 不设 app 路径
```

## 定位补充

```java
// Resource ID
driver.findElement(AppiumBy.id("com.shop.demo:id/btn_add_cart"));

// UiAutomator 文本/描述
driver.findElement(AppiumBy.androidUIAutomator(
    "new UiSelector().descriptionContains(\"加入购物车\")"));

// 滚动直到出现
driver.findElement(AppiumBy.androidUIAutomator(
    "new UiScrollable(new UiSelector().scrollable(true))" +
    ".scrollIntoView(new UiSelector().text(\"优惠券\"))"));
```

## 系统 UI 与通知

```java
driver.openNotifications();
// 处理通知栏元素后
driver.pressKey(new KeyEvent(AndroidKey.BACK));
```

## 多会话注意

并行真机 + 本机 Appium 时，为每个会话设置不同：

```java
opts.setCapability("appium:systemPort", 8201);
```

## 常见 Android 专属问题

| 现象 | 处理 |
|------|------|
| 安装超时 | 增大 `uiautomator2ServerInstallTimeout` |
| 权限挡住按钮 | `autoGrantPermissions` 或测试前手动授权 |
| 键盘遮挡 | `hideKeyboard()` 或 `pressKey(BACK)` |
| WebView 找不到 | App 开启 `WebView.setWebContentsDebuggingEnabled(true)` |
| 国产厂商后台杀进程 | 用例前 `activateApp`，缩短会话间隔 |
