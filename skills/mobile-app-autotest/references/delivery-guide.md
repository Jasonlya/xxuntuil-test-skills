# 移动端自动化交付手册

## 1. 工程脚手架

### Java + Maven

```xml
<!-- mobile-tests/pom.xml 核心依赖 -->
<dependencies>
  <dependency>
    <groupId>io.appium</groupId>
    <artifactId>java-client</artifactId>
    <version>9.2.2</version>
  </dependency>
  <dependency>
    <groupId>org.testng</groupId>
    <artifactId>testng</artifactId>
    <version>7.10.2</version>
    <scope>test</scope>
  </dependency>
</dependencies>
```

### 驱动生命周期（线程安全）

```java
public abstract class MobileTestBase {
  private static final ThreadLocal<AppiumDriver> SESSION = new ThreadLocal<>();

  @BeforeMethod
  public void openSession(@Optional("android") String os) throws Exception {
    AppiumDriver session = SessionFactory.create(os);
    session.manage().timeouts().implicitlyWait(Duration.ofSeconds(8));
    SESSION.set(session);
  }

  @AfterMethod(alwaysRun = true)
  public void closeSession(ITestResult result) {
    AppiumDriver session = SESSION.get();
    if (session == null) return;
    if (result.getStatus() == ITestResult.FAILURE) {
      byte[] png = session.getScreenshotAs(OutputType.BYTES);
      Files.write(Path.of("reports/fail-" + result.getName() + ".png"), png);
    }
    session.quit();
    SESSION.remove();
  }

  protected AppiumDriver app() { return SESSION.get(); }
}
```

## 2. 手势工具类

封装四向滑动、长按、双指缩放，避免用例里复制 W3C Actions 样板代码。

```java
public final class SwipeKit {
  private final AppiumDriver driver;
  public SwipeKit(AppiumDriver driver) { this.driver = driver; }

  public void flickUp(double fromRatio, double toRatio) {
    Rectangle vp = driver.manage().window().getRect();
    int x = vp.x + vp.width / 2;
    int y1 = vp.y + (int)(vp.height * fromRatio);
    int y2 = vp.y + (int)(vp.height * toRatio);
    drag(x, y1, x, y2, 450);
  }

  private void drag(int x1, int y1, int x2, int y2, int ms) {
    var finger = new PointerInput(PointerInput.Kind.TOUCH, "f1");
    var seq = new Sequence(finger, 0);
    seq.addAction(finger.createPointerMove(Duration.ZERO, PointerInput.Origin.viewport(), x1, y1));
    seq.addAction(finger.createPointerDown(PointerInput.MouseButton.LEFT.asArg()));
    seq.addAction(finger.createPointerMove(Duration.ofMillis(ms), PointerInput.Origin.viewport(), x2, y2));
    seq.addAction(finger.createPointerUp(PointerInput.MouseButton.LEFT.asArg()));
    driver.perform(List.of(seq));
  }
}
```

Android 列表定位文本：`AppiumBy.androidUIAutomator("new UiScrollable(...).scrollIntoView(...)")`  
iOS 列表：`driver.executeScript("mobile: scroll", Map.of("direction", "down", "predicateString", "..."))`

## 3. 设备侧能力

| 能力 | 典型 API |
|------|----------|
| 装/卸包 | `installApp` / `removeApp` / `isAppInstalled` |
| 前后台 | `runAppInBackground` / `activateApp` / `terminateApp` |
| 文件 | `pushFile` / `pullFile`（Android 为主） |
| 剪贴板 | `setClipboard` / `getClipboard` |
| 朝向 | `setOrientation` / `rotate` |
| 地理围栏 mock | `setLocation` |
| 深链 | `driver.get("myapp://orders/123")` |
| 网络开关 | `toggleWifi` / `toggleData`（Android） |

## 4. 并行矩阵（TestNG）

```xml
<suite name="device-matrix" parallel="tests" thread-count="3">
  <test name="android-smoke">
    <parameter name="os" value="android"/>
    <parameter name="port" value="4723"/>
    <parameter name="systemPort" value="8200"/>
    <classes><class name="flows.CheckoutFlowTest"/></classes>
  </test>
  <test name="ios-smoke">
    <parameter name="os" value="ios"/>
    <parameter name="port" value="4724"/>
    <classes><class name="flows.CheckoutFlowTest"/></classes>
  </test>
</suite>
```

同一台主机多 Android 会话时，为每个会话分配不同的 `appium:systemPort`。

## 5. CI 流水线（GitHub Actions 思路）

```yaml
name: mobile-smoke
on: [pull_request]
jobs:
  android-emulator:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: temurin, java-version: '17' }
      - uses: reactivecircus/android-emulator-runner@v2
        with:
          api-level: 34
          script: |
            npm i -g appium && appium driver install uiautomator2
            appium --port 4723 &
            sleep 8
            mvn -f mobile-tests/pom.xml test -Dos=android
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: mobile-failures
          path: mobile-tests/reports/
```

云网格任务只需注入 `LT_USERNAME` / `LT_ACCESS_KEY`，无需本地模拟器。

## 6. 推荐目录与命名

- Screen 以页面命名：`CartScreen`、`AddressPickerScreen`
- Flow 以业务命名：`GuestCheckoutFlowTest`
- 定位常量集中到 `screens/locators/` 或各 Screen 私有字段
- 测试数据与账号放 `fixtures/accounts.json`（勿提交生产密钥）

## 7. 交付检查单

1. 核心 P0 流程有独立 Flow 用例  
2. Screen 不直接断言，断言放在 Flow 或 Step 类  
3. 云与本地通过 `SessionFactory` 切换，不散落 URL  
4. 混合应用有 WebView 等待与回退原生步骤  
5. README 写清：装驱动、起服务、跑一条冒烟命令  
