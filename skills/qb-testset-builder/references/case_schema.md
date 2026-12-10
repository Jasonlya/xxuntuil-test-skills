# 用例结构

## 字段说明

| 字段 | 类型 | 是否必填 | 说明 |
|---|---|---|---|
| `caseId` | string | 是 | 唯一标识，不超过 64 字符。不填时平台会自动生成 |
| `prompt` | string | 是 | 第一轮的完整需求，不能为空 |
| `messages` | list / null | 多轮必填 | 每个元素是 `{"role": "user", "content": "..."}` |
| `granularity` | string | 是 | `full_page`、`local_modify`、`modify_stress`，不超过 16 字符 |
| `industry` | string | 是 | 小写英文标识，不超过 32 字符 |
| `device` | string | 是 | `web` 或 `mobile` |
| `framework` | string | 是 | 固定为 `html` |
| `referenceImageUrl` | string | 否 | 参考图地址 |
| `tags` | list | 是 | 必须且只能包含一个 `P0`、`P1`、`P2`，可以再加其他标签 |
| `note` | string | 否 | 不超过 512 字符，格式为 `key=value;key=value` |
| `difficulty` | string | 修改压测集必填 | `S`、`M`、`L`、`XL`，只保存在 JSON 文件里 |
| `categories` | list | 修改压测集必填 | 场景标签列表，只保存在 JSON 文件里 |
| `scoring_points` | list | 否 | 忠实度评分点，由平台生成和人工校对，构造用例时不填写 |

## 取值范围

### `granularity`

| 值 | 用途 |
|---|---|
| `full_page` | 整页生成，包括单页和多页 |
| `local_modify` | 基础的单点修改，难度 S 或 M |
| `modify_stress` | 页面级或跨区域的多轮修改，难度 L 或 XL |

### `industry`

`industry` 是自由填写的行业标识，平台不会校验取值。看板的行业筛选项只有下面八个里的六个（`ecommerce`、`social`、`vehicle`、`healthcare`、`finance`、`other`），其余取值在看板上无法按行业筛选。新构造的用例从下表中选择，已有的修改压测集使用了更多自定义取值。

| 值 | 对应行业 |
|---|---|
| `ecommerce` | 电商 |
| `social` | 社交 |
| `vehicle` | 车机 |
| `healthcare` | 医疗健康 |
| `finance` | 金融 |
| `admin` | 中后台系统 |
| `dashboard` | 数仓大屏 |
| `other` | 其他 |

### `note` 中约定的键

| 键 | 示例 | 说明 |
|---|---|---|
| `page_type` | `page_type=multi_page` | `single_page` 或 `multi_page` |
| `page_count` | `page_count=5` | 页面数量 |
| `turn_type` | `turn_type=multi_turn` | `single_turn` 或 `multi_turn` |
| `source` | `source=synthetic` | 用例来源，构造生成的写 `synthetic` |
| `difficulty` | `difficulty=L` | 难度，便于在平台里按难度筛选 |
| `categories` | `categories=data_table,state_sync` | 场景标签，逗号分隔 |
| `expect` | `expect=clarify` | 对抗或安全用例的预期行为 |

### 优先级

| 值 | 含义 |
|---|---|
| `P0` | 核心场景，每次回归都必须跑 |
| `P1` | 常见场景，版本迭代时跑 |
| `P2` | 长尾场景，按需跑 |

## 场景标签

`categories` 是自由填写的列表，可以选多个。优先从下面两张表里选，新造的标签要有明确的场景含义。

设计文档里定义过的标签：

| 标签 | 含义 |
|---|---|
| `copy_content` | 文案、说明、内容密度调整 |
| `visual_style` | 视觉精修、配色、层级、动效克制 |
| `responsive_layout` | 手机端或小屏布局、导航和表格重排 |
| `cross_region` | 一轮修改同时影响多个页面区域 |
| `data_table` | 表格列、行状态、展开信息 |
| `chart_interaction` | 图表点击、趋势详情、数据钻取 |
| `modal_drawer` | 弹窗、详情抽屉、确认框 |
| `state_sync` | 选择、库存、价格、筛选、列表状态同步 |
| `media_gallery` | 图片查看、主图切换、预览 |
| `mobile_sticky_action` | 移动端固定的购买、报名、预约操作区 |
| `filter_state` | 筛选条件展示、移除、列表刷新 |
| `booking_flow` | 预约流程、候选时间、确认页 |
| `form_validation` | 表单校验、提示、流程反馈 |
| `theme_mode` | 浅色或深色模式 |
| `loading_state` | 加载更多、生成中、操作中状态 |
| `long_modify_prompt` | 修改轮指令很长 |
| `multi_page_modify` | 在多页面产物上连续修改 |
| `cross_page_consistency` | 多页面之间的导航、筛选、状态、视觉保持一致 |
| `common_web_prompt` | 普通设计师会写的自然短需求 |

已有的修改压测集里还使用了下面这些标签。设计文档没有给出定义，含义按标签名理解：

| 标签 | 含义 |
|---|---|
| `content_structure` | 内容结构调整 |
| `schedule_timeline` | 日程时间轴 |
| `confirmation_state` | 确认状态 |
| `interactive_demo` | 交互演示 |
| `kanban_interaction` | 看板交互 |
| `map_list_sync` | 地图与列表联动 |
| `checkout_flow` | 结算流程 |
| `file_upload_state` | 文件上传状态 |
| `information_architecture` | 信息架构 |
| `settings_flow` | 设置流程 |
| `search_interaction` | 搜索交互 |
| `read_later_state` | 稍后阅读状态 |
| `detail_page` | 详情页 |
| `review_filter` | 评价筛选 |
| `alternative_suggestion` | 备选方案推荐 |
| `flow_builder` | 流程搭建 |

## 难度定义

| 难度 | 定义 | 典型信号 |
|---|---|---|
| `S` | 单点局部修改，不改变结构 | 改颜色、改文案、改标签、改默认值 |
| `M` | 单个组件的结构或行为修改 | 加表格列、简单筛选、简单弹窗、单卡片状态 |
| `L` | 页面级或跨区域的修改 | 信息架构调整、多个区域同步变化、响应式布局重排 |
| `XL` | 大页面上的多轮复杂修改 | 3 到 4 轮连续修改，结构、样式、交互都被改动，状态联动或流程闭环 |

## 完整示例

单页生成：

```json
{
  "caseId": "single_finance_mobile_001",
  "prompt": "设计一个记账 App 的月度账单页，顶部展示本月总支出和环比变化，中部按餐饮、交通、购物、居住等分类展示支出占比，下方是按时间倒序的流水列表，每条流水显示商户、分类和金额，右下角有悬浮的新增记账按钮，整体使用简洁的深色风格。",
  "messages": [],
  "granularity": "full_page",
  "industry": "finance",
  "device": "mobile",
  "framework": "html",
  "tags": ["P1"],
  "note": "page_type=single_page;turn_type=single_turn;source=synthetic"
}
```

多页生成：

```json
{
  "caseId": "multi_admin_web_001",
  "prompt": "生成一个多页面 web 应用：企业报销管理系统。需要包含 4 个页面并支持左侧导航切换：1) 报销首页：待处理数量、本月报销总额和快捷入口；2) 发起报销页：报销类型、费用明细表格、发票上传和提交审批；3) 审批中心页：待我审批、我已审批、抄送给我的分组列表；4) 我的报销页：按状态筛选、查看进度和撤回。要求整体信息架构清晰，页面之间视觉一致。",
  "messages": [],
  "granularity": "full_page",
  "industry": "admin",
  "device": "web",
  "framework": "html",
  "tags": ["P1", "multi_page"],
  "note": "page_type=multi_page;page_count=4;turn_type=single_turn;source=synthetic"
}
```

多轮修改：

```json
{
  "caseId": "modify_sport_web_001",
  "prompt": "设计一个运动健身 App 的产品官网，面向想在家锻炼的上班族。页面包含产品介绍、训练课程分类、教练介绍、用户评价和下载引导，整体风格有活力，主色使用橙色，并兼顾手机端。",
  "messages": [
    { "role": "user", "content": "设计一个运动健身 App 的产品官网，面向想在家锻炼的上班族。页面包含产品介绍、训练课程分类、教练介绍、用户评价和下载引导，整体风格有活力，主色使用橙色，并兼顾手机端。" },
    { "role": "user", "content": "训练课程区域改成可以按难度筛选，分为入门、进阶和挑战三档，切换后列表立即更新，默认选中入门。" },
    { "role": "user", "content": "点击任意一门课程时弹出详情弹窗，展示课程时长、适合人群和训练大纲，弹窗里可以收藏课程，收藏状态要在列表上同步显示。" }
  ],
  "granularity": "modify_stress",
  "industry": "other",
  "device": "web",
  "framework": "html",
  "difficulty": "L",
  "categories": ["filter_state", "modal_drawer", "state_sync"],
  "tags": ["P1"],
  "note": "page_type=single_page;turn_type=multi_turn;source=synthetic;difficulty=L;categories=filter_state,modal_drawer,state_sync"
}
```

## 旧格式

早期导入的用例使用旧格式：字段为 `id`、`platform`，行业是中文名称。新构造的用例不要使用这种格式。
