[← 返回合集](../../README.md)

# log-analysis-workflow

> 按七步工作流对日志做结构化第一轮排查。

`v1.0.0` · 触发词：分析日志、日志排查、报错分析、traceId、ELK 日志、ERROR 排查 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 提供原始日志、报错文字、ELK 导出片段，要求排查方向
- Bug 描述含超时、异常、failed、traceId
- 需要关键词、异常类型、调用链、模块定位与风险等级

**不用**：

- 无日志证据时断言根因
- 直接修改代码或线上配置

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh log-analysis-workflow

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" log-analysis-workflow
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「按七步分析这段日志，给出调用链和排查关键词」
2. 「用 traceId=abc123 串一下这条报错链路」
3. 「日志信息不足就列缺失清单，不要猜根因」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/log-analysis-workflow"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

日志排查报告：异常摘要、异常类型、调用链、疑似模块、日志关键词、验证步骤、历史规律、风险等级、缺失信息。

工作流：读取 `workflows/log_analysis.md` → 加载标注「必须引用」的 references → 按七步输出 → 证据不足列缺失信息。

## 机判闸门

required: 异常类型 / 调用链 / 模块 / 风险等级 / 缺失信息；forbidden: 断言式服务根因。

闸门判不了什么：timeout 与 duplicate key 不能混称「系统异常」；闸门只查排查要素是否齐全，不判断调用链推断是否正确。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：仓库内 `assets/examples/payment_lock_timeout_report.md` | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 5 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

timeout 与 duplicate key 不能混称「系统异常」；闸门只查排查要素是否齐全，不判断调用链推断是否正确。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
