# TypeScript + WebdriverIO 栈

在原 JS 栈基础上增加类型安全，适合中大型移动端回归套件。

## 依赖

```bash
npm i -D typescript @wdio/cli @types/mocha @wdio/appium-service
npx tsc --init
```

## wdio.conf.ts

```typescript
import path from 'node:path';
import type { Options } from '@wdio/types';

export const config: Options.Testrunner = {
  runner: 'local',
  port: 4723,
  specs: ['./flows/**/*.ts'],
  capabilities: [{
    platformName: 'Android',
    'appium:automationName': 'UiAutomator2',
    'appium:deviceName': process.env.ANDROID_DEVICE ?? 'Pixel_8_API_34',
    'appium:app': path.resolve(process.env.APP_APK ?? './shop-demo.apk'),
    'appium:appPackage': 'com.shop.demo',
  }],
  services: [['appium', {}]],
  framework: 'mocha',
  mochaOpts: { timeout: 120_000 },
};
```

## Screen 类（类型化封装）

```typescript
import type { Browser } from 'webdriverio';

export class CartScreen {
  constructor(private readonly browser: Browser) {}

  private badge() { return this.browser.$('~cart_badge'); }

  async expectBadgeCount(n: number): Promise<void> {
    await expect(this.badge()).toHaveText(String(n));
  }
}
```

## Flow 用例

```typescript
import { CartScreen } from '../screens/CartScreen';

describe('结账前置', () => {
  it('优惠券生效', async () => {
    await browser.$('~tab_catalog').click();
    await browser.$('~product_card_0').click();
    await browser.$('~btn_add_cart').click();
    await new CartScreen(browser).expectBadgeCount(1);
  });
});
```

## 运行

```bash
npx wdio run wdio.conf.ts
```

## 相对 JS 栈的增益

- Screen / Flow 分层有编译期检查  
- capabilities 可用 `as const` 约束字段  
- 与前端 monorepo 共享 `tsconfig` 路径别名  
