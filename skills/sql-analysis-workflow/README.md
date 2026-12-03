[← 返回合集](../../README.md)

# sql-analysis-workflow

> 按八步工作流做 SQL 性能风险的第一轮结构化识别。

`v1.0.0` · 触发词：分析 SQL、慢查询、索引、explain、SQL 风险、全表扫描、深分页 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 用户提供 SQL、EXPLAIN、表结构或数据量，要求判断性能风险
- 接口慢、页面卡顿、偶发超时，怀疑 SQL 层问题
- 日志排查定位到慢 SQL 后继续做 SQL 层分析

**不用**：

- 直接执行 SQL 调优或改线上配置
- 替代 DBA 做容量与索引最终决策

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh sql-analysis-workflow

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" sql-analysis-workflow
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「按八步分析这条慢查询 SQL，附 EXPLAIN 和表结构」
2. 「这个深分页 SQL 有什么性能风险？给我验证方式」
3. 「分析这条 SQL 的全表扫描风险，证据不足就列待补充」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/sql-analysis-workflow"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

SQL 分析报告：风险识别、where/索引/join/order by 分析、风险等级 P0/P1/P2、验证方式、优化建议。

工作流：按 `references/sql_input_contract.yaml` 补上下文 → 严格按 `workflows/sql_analysis.md` 八步执行 → 按 `outputs/SQL分析输出格式.md` 输出。

## 机判闸门

required: 风险等级 / 验证方式 / EXPLAIN 或表结构或数据量证据 / 索引判断；forbidden: 无证据的「必须加索引」断言。

闸门判不了什么：无表结构/数据量/EXPLAIN 时输出待补充清单，不猜根因；闸门只查证据字段与禁用词，不判断索引建议是否正确。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：仓库内 `assets/examples/order_list_slow_report.md` | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 4 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

无表结构/数据量/EXPLAIN 时输出待补充清单，不猜根因；闸门只查证据字段与禁用词，不判断索引建议是否正确。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
