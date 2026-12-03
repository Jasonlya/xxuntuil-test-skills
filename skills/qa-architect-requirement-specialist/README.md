[← 返回合集](../../README.md)

# qa-architect-requirement-specialist

> 文本或截图需求的深度解构、状态机、测试点与开发 Checklist。

`v0.1.0` · 触发词：需求分析、PRD 解构、测试点设计、图片需求分析、截图需求、质量架构、风险预判、状态机梳理 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 拿 PRD / 截图 / 原型图做深度解构与风险预判
- 需要业务全景、状态机、深度测试点四段式文档
- 需要同步给开发的可勾选需求测试点 Checklist

**不用**：

- 生成可直接执行的具体测试用例
- 替代需求评审的最终决策

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh qa-architect-requirement-specialist

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" qa-architect-requirement-specialist
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「按图片序号分析这组需求截图，输出状态机和测试点」
2. 「解构这份 PRD，并同步给一份开发自测 Checklist」
3. 「从质量架构角度预判这个需求的风险」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/qa-architect-requirement-specialist"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

两份 Markdown：需求分析完整文档（【业务全景图】【逻辑与状态机】【深度测试点】【风险建议/缺陷预警】）+ 开发用需求测试点 Checklist；落盘默认 `output/`。

工作流：深度解析（Context / 角色权限 / 状态机）→ 技术风险预判（数据流 / 性能边界 / 异常流）→ 高级测试点 → 四段式文档 + 开发 Checklist。

## 机判闸门

required: 四段式标题 + Checklist；forbidden: TODO / 待定 / 略。

闸门判不了什么：闸门只查四段式输出与 Checklist 是否存在，不判断风险判断是否成立；多图输入必须按图号组织。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：最小正例（含四段式标题与 Checklist 的 Markdown） | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 5 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

闸门只查四段式输出与 Checklist 是否存在，不判断风险判断是否成立；多图输入必须按图号组织。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
