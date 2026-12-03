# 常见性能测试工具识别要点

便于从截图中识别工具类型并理解常见指标，提高分析准确性。

## JMeter

- **典型界面**：树形线程组、监听器（Summary Report、Graph 等）、表格/曲线展示。
- **常见指标**：Label、# Samples、Average、Min/Max、Std. Dev、Error%、Throughput（TPS）、Received/Sent KB/s。
- **关注点**：Error% 突增、Average/Min/Max 响应时间趋势、Throughput 拐点、聚合报告中的 90th/95th 百分位。

## Gatling

- **典型界面**：控制台输出、HTML 报告（含请求/用户数曲线、响应时间分布、状态码分布）。
- **常见指标**：requests/s、response time (min/mean/max/p95/p99)、success/failed count。
- **关注点**：响应时间百分位曲线、失败请求与时间点对应关系、并发用户数与 TPS 关系。

## LoadRunner / Performance Center

- **典型界面**：Controller、Analysis 图表（Running Vusers、TPS、Response Time、Hits/s 等）。
- **常见指标**：Vusers、Transactions per Second、Average Response Time、Throughput、Errors。
- **关注点**：拐点对应的 Vuser 数、事务响应时间与负载曲线、资源监控（若含）。

## 云压测 / 自研平台

- **常见元素**：QPS/TPS、RT（响应时间）、成功率/错误率、并发数、施压配置（地域、时长）。
- **关注点**：与上述类似，重点看 RT 与 QPS 曲线、错误率随时间或压力变化、是否有资源（CPU/内存/DB）曲线。

## 通用分析思路

- 先确认工具与指标含义，再结合用户描述（场景、目标、关注点）解读截图。
- 瓶颈常见表现：响应时间随负载上升明显、错误率在某一压力阈值后上升、TPS 不再随并发增加、某资源（CPU/内存/IO/DB）接近饱和。
- 在报告中用「从图中可见…」「结合 XX 指标…」等表述，使结论有据可查。
