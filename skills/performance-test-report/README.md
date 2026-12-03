[← 返回合集](../../README.md)

# performance-test-report

> 把压测截图与描述整理成 HTML 性能分析报告。

`v0.1.0` · 触发词：压测截图、性能测试结果、分析性能报告、生成性能报告、性能测试分析 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 提供一张或多张压测结果截图 + 文字描述
- 需要给领导或开发看的 HTML 报告
- 希望按操作系统→中间件→数据库→应用层次推断瓶颈

**不用**：

- 真正执行压测
- 把截图数据当成性能瓶颈的最终定论

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh performance-test-report

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" performance-test-report
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「根据这几张压测截图生成一份 HTML 性能分析报告」
2. 「按 JMeter 聚合报告写瓶颈分析和优化建议」
3. 「把这份性能结果整理成给领导看的报告」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/performance-test-report"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

HTML 报告：测试概述、截图与说明、性能瓶颈分析、优化建议、总结；默认落盘 `performance-report.html`。

工作流：加载报告结构与指标规范 → 识别工具与关键指标 → 分层推断瓶颈 → 填 HTML 模板 → 写入指定路径。

## 机判闸门

required: HTML 骨架 + 测试概述 / 截图与说明 / 瓶颈 / 优化建议 / 总结；forbidden: 未替换占位符。

闸门判不了什么：闸门只查章节与占位符，不校验指标数值与结论；对话内截图需在报告中写清文字说明。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：最小正例（含五个章节的 HTML 骨架） | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 6 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

闸门只查章节与占位符，不校验指标数值与结论；对话内截图需在报告中写清文字说明。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
