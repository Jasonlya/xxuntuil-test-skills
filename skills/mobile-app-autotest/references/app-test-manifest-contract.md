# App 测试清单契约（app-test-manifest.json）

生成大量用例前，先产出机器可读清单，便于覆盖率复盘与后续补测跟踪。

## 字段说明

```json
{
  "appId": "com.shop.demo",
  "platforms": ["android", "ios"],
  "screens": [
    {
      "id": "catalog",
      "name": "商品列表",
      "priority": "P0",
      "entry": { "android": "~tab_catalog", "ios": "~tab_catalog" },
      "criticalElements": ["product_card_0", "search_bar"]
    }
  ],
  "flows": [
    {
      "id": "guest_checkout",
      "name": "访客加购至购物车",
      "priority": "P0",
      "steps": ["打开目录", "选首件商品", "加入购物车", "校验角标"],
      "platforms": ["android", "ios"]
    }
  ],
  "risks": [
  { "item": "优惠券 H5 页", "reason": "WebView 上下文切换", "mitigation": "见 hybrid-webview.md" }
  ]
}
```

## Agent 何时写清单

- 用户要求「全覆盖」「测试方案」「先列测试点」
- App 页面 > 5 个或含支付/登录等 P0 路径
- 需要输出中文测试报告摘要时，报告应引用 manifest 中的 `flows` 与 `risks`

## 与代码目录映射

| manifest 节点 | 代码落点 |
|---------------|----------|
| `screens[]` | `mobile-tests/screens/*Screen.*` |
| `flows[]` | `mobile-tests/flows/*` |
| `risks[]` | 报告「未覆盖/高风险」章节 |
