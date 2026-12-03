# 术语对照（撰写中文报告时使用）

| 英文 | 中文报告用语 |
|------|-------------|
| Session | 自动化会话 |
| Capability | 会话能力项 |
| Hub | 网格调度地址 |
| Screen Object | 页面对象 |
| Flow | 业务流程用例 |
| Flaky | 间歇性失败 |
| noReset / fullReset | 保留应用状态 / 完全重置 |
| Accessibility Id | 无障碍标识 |
| Context | 运行上下文（原生 / H5） |
| WDA | WebDriverAgent（iOS 桥接进程） |
| UiAutomator2 | 安卓自动化驱动 |
| Real device farm | 云真机池 |
| Smoke | 冒烟 |
| Regression | 回归 |

撰写「测试报告摘要」时统一用左列中文，避免中英混杂。

## 报告摘要模板（Agent 输出用）

```markdown
## 移动端自动化交付摘要
- **应用**：{appId}（{platforms}）
- **运行面**：{local|cloud}
- **语言栈**：{java|python|wdio-ts|...}
- **已覆盖流程**：{flows from manifest}
- **定位风险**：{XPath 数量、无 testID 的页面}
- **环境缺口**：{check_mobile_env.sh 结果摘要}
- **建议下一步**：{补测项}
```
