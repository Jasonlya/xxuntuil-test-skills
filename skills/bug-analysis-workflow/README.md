[← 返回合集](../../README.md)

# bug-analysis-workflow

> 按固定十段结构输出 Bug 分析报告。

`v1.0.0` · 触发词：分析 Bug、Bug 分析、缺陷分析、排查方向、回归范围、拆 Bug · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 有 Bug 描述，需要结构化排查报告
- 需要日志/SQL 排查方向、历史 Bug 关联、回归范围与风险等级
- 输入过简（如「订单有问题」）时先追问补齐

**不用**：

- 无证据时直接给修复方案
- 替代缺陷单与评审流程

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh bug-analysis-workflow

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" bug-analysis-workflow
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「按十段结构分析这个 Bug，并给出回归范围」
2. 「拆一下「支付成功订单未支付」的排查方向」
3. 「输入不够就先问我，不要直接给结论」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/bug-analysis-workflow"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

固定十段 Markdown：`# Bug 分析报告` + 1 输入摘要 / 2 问题现象 / 3 影响模块 / 4 日志排查建议 / 5 SQL 排查建议 / 6 历史 Bug 关联 / 7 回归范围 / 8 风险等级 / 9 待验证假设 / 10 人工复核清单。

工作流：加载 `references/` 全部参考文件 → 输入校验 → 现象 → 模块 → 日志方向 → SQL 方向 → 历史 Bug → 回归范围 → 风险等级 → 人工复核清单。

## 机判闸门

required: 十个固定二级标题逐条命中；forbidden: 「一定是」「就是根因」「无问题」。

闸门判不了什么：现象段禁「可能/应该是/大概」，猜测放「待验证假设」；闸门只查结构与禁用词，不判断模块定位是否准确。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：仓库内 `examples/payment-order-mismatch-report.md` | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 10 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

现象段禁「可能/应该是/大概」，猜测放「待验证假设」；闸门只查结构与禁用词，不判断模块定位是否准确。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
