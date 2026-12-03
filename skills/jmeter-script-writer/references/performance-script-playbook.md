# 性能脚本生成指南

用于并发、吞吐与稳定性验证场景。

## 压测分级建议

1. 冒烟：确认脚本可跑通（5~10 用户，1~3 分钟）
2. 基线：验证常态性能（20~100 用户，5~15 分钟）
3. 峰值：验证高峰承载（按目标并发，10~30 分钟）
4. 稳定性：长稳运行（1~4 小时）

## 标准结构

1. Test Plan
2. User Defined Variables（统一环境变量）
3. Thread Group 或 Concurrency Thread Group
4. HTTP Request Defaults + Header Manager
5. CSV Data Set Config（高并发下建议独立数据）
6. 核心业务请求（按真实比例编排）
7. Timers（模拟用户思考时间）
8. Assertions（轻量必要断言）
9. Backend Listener / Summary Report（结果采集）

## 线程模型输出模板

```text
线程模型：
- 并发用户：200
- 爬坡：120s
- 持续压测：15m
- 循环策略：forever + scheduler
- 预热：前 2 分钟仅 30% 压力
```

## 指标与验收建议

- 错误率：< 1%
- P95：< 500ms（按业务可调整）
- 吞吐：达到目标 TPS 的 95% 以上
- 资源：CPU 不长期顶满，GC 无异常抖动

## 非 GUI 运行模板

```bash
jmeter -n -t test_plan.jmx -l result.jtl -e -o report
```

必要时补充：

- 分布式压测命令
- JVM 参数建议（如 `HEAP`）
- 监听器减负建议（避免 GUI 监听器影响结果）
