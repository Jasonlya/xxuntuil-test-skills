# 故障诊断决策树

按**现象**自上而下排查，每步只改一个变量。

## 会话无法创建

```text
SessionNotCreated / 连接拒绝
├─ Appium 进程未起 → appium --port 4723
├─ 端口占用 → lsof -i :4723
├─ 驱动未装 → appium driver install uiautomator2|xcuitest
├─ capabilities 拼写错误 → 对照 assets/templates/
├─ app 路径无效 → 绝对路径 + 文件存在
└─ iOS WDA → 见 platform-ios.md 超时与签名
```

## 元素找不到

```text
NoSuchElement
├─ 定位器错 → Appium Inspector 重新抓取
├─ 在 WebView 却用原生定位 → 先切 context
├─ 元素在屏外 → 滚动后再找
├─ 动画未结束 → 显式等待 visibility
├─ 用了 XPath → 改 accessibility / id
└─ 隐式等待过短 → 调至 8–15s 或显式等待
```

## 点击无效 / 超时

```text
ElementClickIntercepted / StaleElementReference
├─ 键盘遮挡 → hideKeyboard
├─ 坐标漂移 → 用元素 click 而非绝对坐标
├─ 列表复用导致 stale → 重新 find
└─ 点击前等待 clickable
```

## 用例间歇失败（Flaky）

| 根因 | 对策 |
|------|------|
| 固定 sleep 不够/过长 | 全改显式等待 |
| 真机动画 | `disableWindowAnimation` 或关开发者动画 |
| 共享账号并发写 | 数据隔离或 noReset + 独立账号 |
| 网络接口慢 | 等待业务锚点元素而非首屏 |
| 并行端口冲突 | 独立 systemPort / Appium 端口 |

## 混合应用专项

| 根因 | 对策 |
|------|------|
| 无 WEBVIEW context | 等 H5 加载；检查调试开关 |
| chromedriver 版本 | 与 WebView 主版本对齐 |
| 切回原生后找不到 Tab | 确认 `context("NATIVE_APP")` 已执行 |

## 云网格专项

| 根因 | 对策 |
|------|------|
| lt:// 无效 | 重新上传包体 |
| 设备忙 | 换 deviceName 或排队 |
| 超时 60s 不够 | `newCommandTimeout` 180+ |
| 状态未上报 | 执行 `lambda-status` 脚本 |

## 取证清单（失败时自动收集）

1. 截图 PNG  
2. `driver.getPageSource()` 存 XML  
3. 当前 `context` 名称  
4. capabilities 与设备型号  
5. Appium Server 日志最后 50 行  
