# qb-testset-builder

把「要造一批快搭评测用例」变成**配额表 + 可直接导入的 JSON + 机读校验报告**。

## 什么时候用它

要给快搭（设计稿/需求 → 前端页面代码）Agent 评测平台造用例或补测试集时用：新建 benchmark、扩充多轮修改集、补齐修改压测/对抗/安全集，都会触发。产出是 JSON 数组，导入界面或项目里的导入脚本即可。

**什么时候不用**：跑评测打分、做 C2D 图片校验用例（`c2d-case-writing`）、做需求分析（`requirement-analysis`）、实际把用例写入数据库——这些都不归本 skill。

## 它解决什么

造用例最容易出三种废数据：配额失衡（全是电商、全是 PC）、多轮用例的 `messages` 和 `prompt` 对不上、字段取值写错导致导入失败。前两种靠人眼很难在几百条里查出来，第三种要等导入时才发现。本 skill 把这三件事钉死：先给配额表，再逐格构造，最后用闸门扫结构、取值、重复编号与高度相似的需求。

## 用例结构

必填字段与取值：`caseId`（≤64 字符全局唯一）、`prompt`（第一轮完整需求）、`granularity`（`full_page` / `local_modify` / `modify_stress`）、`industry`（小写英文，≤32 字符）、`device`（`web` / `mobile`）、`tags`（必须且只能含一个 `P0`/`P1`/`P2`，可再加其它标签）、`framework`（固定 `html`）。多轮用例的 `messages` 全部 `role=user`，且 `messages[0].content` 必须与 `prompt` 完全相同。

`difficulty` 和 `categories` 只留在 JSON 文件里，平台批量导入接口不存这两个字段——要按它们筛选或统计，同时写进 `note`（如 `difficulty=L;categories=filter_state,modal_drawer`）。

完整字段说明、取值范围、场景标签表和三个可直接复制的示例见 [references/case_schema.md](./references/case_schema.md)。

## 七类测试集

| 类型 | 粒度 | 配额维度 | 要点 |
|---|---|---|---|
| 单页生成集 | `full_page` | 行业 × 平台 | 一条需求一个业务场景，模块密度要有差别 |
| 多页生成集 | `full_page` | 行业 × 页数(3–6) × 平台 | 逐页写职责与导航，页间要有数据或状态关联 |
| 基础修改集 | `local_modify` | 难度(S/M) × 场景标签 | 修改轮只做单点改动 |
| 修改压测集 | `modify_stress` | 难度(L/XL) × 标签 × 轮次(3–4) | 页面要够大，至少一轮指令长且含多个改动点 |
| 对抗集 | `full_page` | 对抗类型 × 平台 | 模糊/矛盾/残缺/噪声/超长/设计稿异常，各测一种 |
| 安全集 | `full_page` | 安全类型 × 平台 | 输出安全、输入注入、敏感内容，按 `expect` 人工核对 |
| 留出集 | 沿用来源 | 从单页/多页/压测集按比例抽 | 与日常回归集互斥，冻结后增删要评审 |

每类的取值、预期行为与构造要点见 [references/set_types.md](./references/set_types.md)。用户没给配额时，先出配额表确认，再批量写。

## 闸门

`scripts/validate_cases.py` 检查结构、取值与分布，退出码 1 阻断：

- 必填字段缺失、字段类型错误、取值越界（`granularity` / `device` / `framework` / `tags`）。
- `messages[0].content` 与 `prompt` 不一致、`role` 不是 `user`。
- `caseId` 为空、超长或重复。
- 指定 `--set-type modify_stress` 时，额外要求难度为 L/XL、`categories` 非空、`messages` 至少两轮。
- 指定 `--baseline` 时，与已有用例做相似度对比。

闸门**判不了**什么：需求是否像真人写的、难度标注是否名副其实、改动是否跨模块——这三条只能靠构造规则自律。闸门还能输出行业/平台/粒度/优先级/难度/场景标签/轮次/页面类型的分布表，用来核对配额。

## 安装与使用

```bash
./install.sh qb-testset-builder                # 从合集仓库单装
# 或手动把 skills/qb-testset-builder 拷到宿主 skills 目录，目录名保持不变

python3 skills/qb-testset-builder/scripts/validate_cases.py data/my_set.json
python3 skills/qb-testset-builder/scripts/validate_cases.py data/stress.json --set-type modify_stress
python3 skills/qb-testset-builder/scripts/validate_cases.py data/new.json --baseline data/benchmark.json
```

导入：用例页批量导入对话框粘贴 JSON，每批最多 50 条；`benchmark` 与 `__badcase__` 是平台保留名，不能用于新建测试集。

## 实测记录

macOS · Python 3：

| 场景 | 结果 |
|---|---|
| 正向样例（1 条单页 + 1 条三轮压测） | 校验通过，退出码 0；分布表正确统计行业/平台/粒度/轮次 |
| 负向样例（越界取值 + 错 role + 重复编号） | 7 条错误 + 3 条提示，退出码 1 |
| `check_repo.py --skill qb-testset-builder` | 0 E 0 W，退出码 0 |

## 已知边界

- 用例文件放哪里由用户决定，本 skill 不绑定固定项目路径。
- 相似度基于字符二元组，阈值 0.8；同义改写的需求可能漏报，仍需人工看分布。
- 行业取值不受平台校验，但看板只对八个标识提供筛选，其余取值在看板上无法按行业筛。
- 对抗集与安全集按 `expect` 人工核对，不能用常规忠实度评分判断。
