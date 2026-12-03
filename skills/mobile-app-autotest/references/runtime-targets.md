# 运行目标：本地会话与云网格

## 对比选型

| 维度 | 本地 Appium | 云真机农场 |
|------|-------------|------------|
| 成本 | 硬件/模拟器自有 | 按分钟或并发计费 |
| 机型覆盖 | 受本机限制 | 多品牌多版本 |
| 调试 | 快，可 attach 日志 | 录像/网络 HAR 丰富 |
| 适用 | 开发冒烟、PR 门禁 | 发布前回归、碎片化 |

## 本地启动

```bash
appium --address 127.0.0.1 --port 4723
appium driver list --installed   # 应含 uiautomator2 / xcuitest
adb devices                      # Android 真机或模拟器
xcrun simctl list devices        # iOS 模拟器（macOS）
```

客户端连接 URL 统一为 `http://127.0.0.1:4723`（Appium 3 默认 base path `/`）。

## 云网格：应用包上传

以 LambdaTest / TestMu 为例（其他厂商字段名可能不同，思路一致）：

```bash
curl -u "$LT_USERNAME:$LT_ACCESS_KEY" \
  -X POST 'https://manual-api.lambdatest.com/app/upload/realDevice' \
  -F 'name=shop-demo' \
  -F 'appFile=@./build/shop-demo.apk'
# 响应 app_url: lt://XXXXXXXX
```

iOS 上传 `.ipa` 同理。后续 capabilities 里 `app` 填 `lt://...`，不要填本地路径。

## 云网格：Hub 与会话（Android）

```java
Map<String, Object> gridMeta = Map.of(
    "build", "release-2.4",
    "name", "结账冒烟",
    "isRealMobile", true,
    "video", true,
    "network", true,
    "devicelog", true
);

UiAutomator2Options opts = new UiAutomator2Options()
    .setDeviceName("Galaxy S24")
    .setPlatformVersion("14")
    .setApp("lt://UPLOADED_ID");
opts.setCapability("LT:Options", gridMeta);

String hub = String.format("https://%s:%s@mobile-hub.lambdatest.com/wd/hub",
    System.getenv("LT_USERNAME"), System.getenv("LT_ACCESS_KEY"));
AndroidDriver driver = new AndroidDriver(new URL(hub), opts);
```

## 云网格：Hub 与会话（iOS）

```java
XCUITestOptions opts = new XCUITestOptions()
    .setDeviceName("iPhone 15 Pro")
    .setPlatformVersion("17")
    .setApp("lt://UPLOADED_ID");
opts.setCapability("LT:Options", gridMeta);

IOSDriver driver = new IOSDriver(new URL(hub), opts);
```

## 用例状态回写

```java
((JavascriptExecutor) driver).executeScript(
    "lambda-status=" + (passed ? "passed" : "failed"));
```

Python：`driver.execute_script(...)`  
WebdriverIO：`await driver.execute(...)`  

## 并行云设备

TestNG / pytest-xdist / WDIO `maxInstances` 均可；**每个会话独立 capabilities**（不同 `deviceName`），共用同一 Hub 凭证。

## 环境变量清单

| 变量 | 说明 |
|------|------|
| `APP_APK` / `APP_IPA` | 本地包路径 |
| `ANDROID_DEVICE` | 设备名或 UDID |
| `LT_USERNAME` / `LT_ACCESS_KEY` | 云网格账号 |
| `APPIUM_URL` | 非默认端口时覆盖 Hub |
