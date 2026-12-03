# 混合应用与 WebView

原生壳 + H5 内嵌时，DOM 与原生控件处于不同 **context**，必须显式切换。

## 上下文模型

```text
NATIVE_APP                    ← 默认，用 AppiumBy / 平台定位器
WEBVIEW_<packagename>         ← 内嵌页，用 By.cssSelector 等 Web 定位器
CHROMIUM / WEBVIEW_chrome     ← 部分 Android 配置下会出现
```

## 推荐顺序（WebdriverIO）

```typescript
const handles = await browser.getContexts();
const web = handles.find(c => String(c).includes('WEBVIEW'));
if (!web) throw new Error('H5 上下文未出现');
await browser.switchContext(web);
await $('button[data-test="coupon-apply"]').click();
await browser.switchContext('NATIVE_APP');
await expect($('~order_total')).toBeDisplayed();
```

## Python 切换

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

def enter_webview(driver, timeout=25):
    WebDriverWait(driver, timeout).until(
        lambda d: any('WEBVIEW' in c for c in d.contexts))
    web = next(c for c in driver.contexts if 'WEBVIEW' in c)
    driver.switch_to.context(web)

def leave_webview(driver):
    driver.switch_to.context('NATIVE_APP')
```

## 开启 H5 调试

**Android（应用侧）**：`WebView.setWebContentsDebuggingEnabled(true)`  
**Capabilities**：按需配置 `chromedriverExecutableDir` 与 `chromeOptions.w3c`

## 排错要点

1. 先打印 `contexts`，确认 WebView 已加载  
2. chromedriver 与 WebView 主版本对齐  
3. 多 WebView 时按包名后缀精确匹配  
4. H5 操作完必须 `NATIVE_APP`，否则后续原生步骤静默失败  
