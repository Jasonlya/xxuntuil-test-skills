# 功能脚本生成指南

用于“接口正确性验证”场景，强调断言完整与可复现。

## 标准结构

1. Test Plan
2. Thread Group（默认 1 用户，1 次循环）
3. HTTP Request Defaults（域名、协议、超时）
4. HTTP Header Manager（鉴权、内容类型）
5. CSV Data Set Config（如需参数化）
6. HTTP Request Sampler（按业务步骤排序）
7. JSON Extractor / Regular Expression Extractor（做关联）
8. Response Assertion（状态码 + 业务字段）
9. View Results Tree（仅调试阶段启用）

## 生成要点

- 若有登录接口：先登录再执行业务接口，token 做变量传递
- 至少添加两类断言：
  - 状态断言：HTTP 200/201 等
  - 业务断言：`code==0`、`success=true`、关键字段存在
- 出现动态字段（token、orderId、traceId）时，必须做提取与复用
- 同一请求体字段重复变化时，建议参数化并给出 CSV 样例头

## 输出模板（文字）

```text
功能脚本设计：
- 目标：验证 XXX 接口在正常参数下返回成功
- 前置：登录获取 token
- 步骤：登录 -> 创建 -> 查询 -> 校验
- 断言：状态码=200，响应 code=0，数据字段 id 非空
```

## 输出模板（JMX 片段）

```xml
<HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="CreateOrder API" enabled="true">
  <stringProp name="HTTPSampler.method">POST</stringProp>
  <stringProp name="HTTPSampler.path">/api/order/create</stringProp>
  <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
</HTTPSamplerProxy>
```

片段输出后应补充：变量来源、断言位置、执行顺序说明。
