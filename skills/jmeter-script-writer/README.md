[← 返回合集](../../README.md)

# jmeter-script-writer

> 生成或优化 JMeter .jmx 脚本与执行说明。

`v0.1.0` · 触发词：JMeter、压测脚本、接口压测、参数化、关联、断言、线程组、性能测试、脚本调优 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 按接口文档生成功能或性能 .jmx 脚本
- 优化现有脚本（参数化、关联、断言、结构重构）
- 定位 JMeter 报错与稳定性问题

**不用**：

- 真正执行生产压测
- 替用户完成高风险压测审批

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh jmeter-script-writer

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" jmeter-script-writer
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「按这个接口文档生成 JMeter 脚本，带参数化和断言」
2. 「做一个 200 并发 10 分钟的下单压测脚本，目标 P95 < 500ms」
3. 「这份 .jmx 太乱了，重构并加 token 关联」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/jmeter-script-writer"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

四区块：场景理解与假设 / 测试计划树 / 可执行 .jmx 内容 / 执行与验收说明；落盘默认 `output/<场景名>.jmx`。

工作流：识别请求类型 → 补齐最小输入 → 产出测试计划树 → 生成 .jmx → 给执行命令与验收标准 → 性能场景补压测分级。

## 机判闸门

required: ThreadGroup / HTTPSampler / 断言 / 数据策略；forbidden: 默认节点名、example.com、TODO。

闸门判不了什么：闸门只查 .jmx 文本结构，不启动 JMeter 验证脚本可执行性；生产压测必须先提示风险与保护措施。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：最小正例（含 ThreadGroup / HTTPSamplerProxy / ResponseAssertion / CSV 配置的 .jmx） | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 4 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

闸门只查 .jmx 文本结构，不启动 JMeter 验证脚本可执行性；生产压测必须先提示风险与保护措施。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
