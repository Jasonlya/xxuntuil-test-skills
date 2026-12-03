[← 返回合集](../../README.md)

# doc-based-testcase-generator

> 从 PRD、需求说明、接口文档生成结构化测试用例文档。

`v0.1.0` · 触发词：根据文档生成测试用例、PRD 生成用例、接口文档设计用例、参考 Excel/Word 模板写用例 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 提供 PRD / 需求说明 / 接口文档，要求生成可执行测试用例
- 需要按正向、反向、边界值、等价类、状态/场景法系统化覆盖
- 指定接口/性能/功能/自动化专项标准，或要求参考 Excel/Word 模板

**不用**：

- C2D 图片校验用例（用 c2d-case-writing）
- 只要需求建模与风险清单（用 qa-architect-requirement-specialist）
- 要 XMind 大纲（用 prd-to-xmind-testcases）

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh doc-based-testcase-generator

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" doc-based-testcase-generator
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「根据这份 PRD 生成测试用例」
2. 「按 assets 里的 Excel 模板整理登录功能测试用例」
3. 「根据接口文档设计接口测试用例，重点覆盖错误码和边界值」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/doc-based-testcase-generator"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

对话内 Markdown 用例；落盘时默认 `testcases/测试用例_<模块>_<日期>.md`；表格至少含用例编号、标题、模块/接口、类型、优先级、前置条件、步骤、预期结果。

工作流：理解输入 → 默认测试设计策略 → 叠加专项标准 → 模板适配 → 输出并自检 → 用户明确要求时才落盘。

## 机判闸门

required: 用例编号 / 前置条件 / 步骤 / 预期结果 / 优先级 / 测试类型；forbidden: 显示正常、效果良好、无问题、待定、暂略、从略；至少 3 条用例。

闸门判不了什么：截图类需求需先转成文字；默认不自动写盘；闸门只查表格结构与禁用词，不判断用例是否真的覆盖需求。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：仓库内 `docs/登录功能测试用例_参考柠檬班模板.md` | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 8 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

截图类需求需先转成文字；默认不自动写盘；闸门只查表格结构与禁用词，不判断用例是否真的覆盖需求。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
