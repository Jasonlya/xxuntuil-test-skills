# Python + pytest 栈

## 安装

```bash
pip install Appium-Python-Client pytest pytest-xdist allure-pytest
```

## conftest.py — 会话 fixture

```python
import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def mobile_driver(request):
    platform = request.config.getoption("--os", default="android")
    server = os.environ.get("APPIUM_URL", "http://127.0.0.1:4723")

    if platform == "ios":
        from appium.options.ios import XCUITestOptions
        opts = XCUITestOptions()
        opts.bundle_id = "com.shop.demo"
        if os.environ.get("APP_IPA"):
            opts.app = os.environ["APP_IPA"]
    else:
        opts = UiAutomator2Options()
        opts.app = os.environ["APP_APK"]
        opts.app_package = "com.shop.demo"
        opts.auto_grant_permissions = True

    driver = webdriver.Remote(server, options=opts)
    driver.implicitly_wait(8)
    yield driver
    driver.quit()

def pytest_addoption(parser):
    parser.addoption("--os", action="store", default="android")
```

## 用例示例

```python
def test_apply_coupon_in_cart(mobile_driver):
    d = mobile_driver
    wait = WebDriverWait(d, 20)

    d.find_element(AppiumBy.ACCESSIBILITY_ID, "tab_catalog").click()
    wait.until(EC.element_to_be_clickable(
        (AppiumBy.ACCESSIBILITY_ID, "product_card_0"))).click()
    d.find_element(AppiumBy.ACCESSIBILITY_ID, "btn_add_cart").click()
    d.find_element(AppiumBy.ACCESSIBILITY_ID, "tab_cart").click()

    coupon = wait.until(EC.visibility_of_element_located(
        (AppiumBy.ACCESSIBILITY_ID, "input_coupon")))
    coupon.send_keys("SAVE10")
    d.find_element(AppiumBy.ACCESSIBILITY_ID, "btn_apply_coupon").click()

    total = wait.until(EC.visibility_of_element_located(
        (AppiumBy.ACCESSIBILITY_ID, "label_order_total")))
    assert "折后" in total.text
```

## 云网格

上传包体、Hub 地址与 `LT:Options` 见 `references/runtime-targets.md`，此处不重复粘贴。

## 并行

```bash
pytest mobile-tests/flows -n 2 --os=android --dist loadscope
```

每个 worker 需独立 `systemPort`（通过环境变量区分）。
