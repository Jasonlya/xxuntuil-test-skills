# JavaScript + WebdriverIO 栈

## 初始化

```bash
npm init wdio@latest ./mobile-tests
# 选择：Appium、Mocha、spec 目录 flows/
npm i @wdio/appium-service @wdio/local-runner -D
```

## wdio.conf.js（本地 Android）

```javascript
const path = require('path');

exports.config = {
  runner: 'local',
  port: 4723,
  path: '/',
  specs: ['./flows/**/*.js'],
  maxInstances: 1,
  capabilities: [{
    platformName: 'Android',
    'appium:automationName': 'UiAutomator2',
    'appium:deviceName': process.env.ANDROID_DEVICE || 'Pixel_8_API_34',
    'appium:app': path.resolve(process.env.APP_APK || './shop-demo.apk'),
    'appium:appPackage': 'com.shop.demo',
    'appium:autoGrantPermissions': true,
    'appium:newCommandTimeout': 180,
  }],
  services: [['appium', { args: { relaxedSecurity: true } }]],
  framework: 'mocha',
  mochaOpts: { timeout: 120000, ui: 'bdd' },
};
```

## 用例（accessibility id 用 `~` 前缀）

```javascript
describe('购物车', () => {
  it('加购后角标为 1', async () => {
    await $('~tab_catalog').click();
    await $('~product_card_0').click();
    await $('~btn_add_cart').click();
    await $('~tab_cart').click();
    const badge = await $('~cart_badge');
    await expect(badge).toHaveText('1');
  });
});
```

## 云配置

Hub、`lt://` 与 `LT:Options` 统一见 `references/runtime-targets.md`。

## 手势

优先 `await element.click()`；滚动用 `mobile: scrollGesture` 或 W3C actions，避免废弃的 `touchAction` API。
