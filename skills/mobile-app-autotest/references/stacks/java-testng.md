# Java + TestNG 栈

## 依赖与运行

```bash
mvn -f mobile-tests/pom.xml test -Dos=android -DAPP_APK=./app.apk
```

## 完整 Flow 示例（访客加购）

```java
public class GuestAddToCartTest extends MobileTestBase {
  @Test
  public void guest_can_add_item_and_see_cart_badge() {
    var catalog = new CatalogScreen(app());
    catalog.openFirstProduct();
    new ProductDetailScreen(app()).tapAddToCart();
    var cart = new CartScreen(app());
    assertEquals(cart.badgeCount(), 1);
  }
}
```

## Capabilities 外部化

```java
public final class SessionFactory {
  public static AppiumDriver create(String os) throws Exception {
    String url = System.getenv().getOrDefault("APPIUM_URL", "http://127.0.0.1:4723");
  if ("ios".equalsIgnoreCase(os)) {
      var o = new XCUITestOptions()
          .setBundleId("com.shop.demo")
          .setDeviceName(System.getenv("IOS_DEVICE"));
      if (System.getenv("APP_IPA") != null) o.setApp(System.getenv("APP_IPA"));
      return new IOSDriver(new URL(url), o);
    }
    var o = new UiAutomator2Options()
        .setApp(System.getenv("APP_APK"))
        .setAppPackage("com.shop.demo")
        .setAutoGrantPermissions(true);
    return new AndroidDriver(new URL(url), o);
  }
}
```

## TestNG 监听器（失败截图）

```java
public class ScreenshotListener implements ITestListener {
  public void onTestFailure(ITestResult r) {
    Object d = r.getTestContext().getAttribute("driver");
    if (d instanceof TakesScreenshot ts) {
      // 写入 reports/
    }
  }
}
```

## 与 Allure 集成（可选）

失败时 `Allure.addAttachment("screen", new ByteArrayInputStream(bytes))`。
