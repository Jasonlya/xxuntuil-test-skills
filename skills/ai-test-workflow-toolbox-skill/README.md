[← 返回合集](../../README.md)

# ai-test-workflow-toolbox-skill

> Bug、日志、SQL、回归、Prompt 五类助手的统一入口与联动工作流。

`v1.0.0` · 触发词：AI 测试工具箱、测试工作流工具箱、Bug+日志+SQL 联动分析、综合测试助手 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 一个入口路由到 Bug / 日志 / SQL / 回归 / Prompt 五类分析
- 需要多助手联动（Bug → 日志 → SQL → 回归）的实战排查
- 要求统一风险等级、输出格式与人工复核清单

**不用**：

- 只需要单一专项的最小流程（直接用对应单课 skill）
- 替代缺陷单或迭代管理流程

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh ai-test-workflow-toolbox-skill

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" ai-test-workflow-toolbox-skill
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「用 AI 测试工具箱分析这个 Bug，并联动查日志和 SQL」
2. 「启动回归测试助手，告诉我这个版本发布该测什么」
3. 「用 Prompt 测试助手检查这段助手指令的稳定性」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/ai-test-workflow-toolbox-skill"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

对应 `outputs/` 下的报告（Bug / 日志 / SQL / 回归 / Prompt），或 `examples/联动案例-支付成功订单未支付.md` 风格的联动报告。

工作流：读取总规则 → 按用户意图选一个入口 → 加载对应 workflow / prompt / template / assets → 按输出格式交付 → 附人工复核清单。

## 机判闸门

required: 风险等级 / 人工复核 / 输入摘要或问题现象 / 日志排查方向；forbidden: 断言式根因表述与「显示正常」。

闸门判不了什么：工具箱自带五套资产，单课 workflow 更新时需同步；闸门只查报告骨架，不判断分析链路是否正确。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：仓库内 `examples/bug-analysis/payment-order-mismatch-report.md` | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 5 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

工具箱自带五套资产，单课 workflow 更新时需同步；闸门只查报告骨架，不判断分析链路是否正确。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
