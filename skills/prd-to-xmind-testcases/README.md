[← 返回合集](../../README.md)

# prd-to-xmind-testcases

> 从需求文档生成可导入 XMind 的 Markdown 测试用例大纲。

`v0.1.0` · 触发词：读取需求文件并生成测试用例、生成思维导图测试用例、PRD 转 XMind、把需求转成 XMind 大纲 · 机判闸门：`scripts/check_output.py`

- [什么时候用它](#什么时候用它)
- [怎么用](#怎么用)
- [产物与格式](#产物与格式)
- [机判闸门](#机判闸门)
- [实测记录](#实测记录)
- [已知边界](#已知边界)

## 什么时候用它

- 从 `requirements/` 目录读取 PRD/PDF/docx/txt/md 生成大纲
- 指定任意需求文件路径或直接粘贴正文
- 需要接口/性能专项测试点时按需加载对应规范

**不用**：

- 直接生成 .xmind 二进制文件
- 脱离需求文档凭空造用例

完整边界见 [SKILL.md](./SKILL.md)。

## 怎么用

### 1. 安装

```bash
# 在仓库根目录，只装这一个
./install.sh prd-to-xmind-testcases

# 或装到项目级目录
./install.sh -d "$HOME/proj/.workbuddy/skills" prd-to-xmind-testcases
```

装上后新开一个会话即可触发；目录存在不等于触发成功，用下面任一句试一次。

### 2. 在对话里触发

1. 「读取 requirements 里的需求文件，生成测试用例」
2. 「根据这份 PRD 生成思维导图测试用例」
3. 「把 docs/需求.docx 转成 XMind 测试用例」

### 3. 手动跑闸门

```bash
SKILL="$HOME/.workbuddy/skills/prd-to-xmind-testcases"
python3 "$SKILL/scripts/check_output.py" <产物文件或目录>
```

退出码 0 放行，1 阻断，2 表示用法错误。闸门规则在同目录 `scripts/check_config.json`，可查看但不要随意放宽。

## 产物与格式

Markdown 大纲（# / ## / ### / #### + 列表），层级为功能/模块 → 测试点 → 标题 + 简要步骤/预期；XMind 中走「文件 → 导入 → Markdown」。

工作流：获取输入 → 解析功能/模块 → 按层级与字段生成大纲 → 保存 .md → XMind 导入 Markdown。

## 机判闸门

required: 标题层级 / 用例或测试点 / 步骤 / 预期 / 模块或功能；至少 3 条二至四级标题；forbidden: 待补充 / 占位符 / 省略号。

闸门判不了什么：不支持 XMind 直接粘贴文本，也不生成 .xmind 二进制；无法解析二进制 docx/pdf 时请提供纯文本。

## 实测记录

本机（macOS · Python 3.13 · 2026-12-03）：

| 场景 | 结果 |
|---|---|
| 正例：最小正例（含模块、三条用例、步骤与预期的 Markdown 大纲） | 闸门放行，退出码 0 |
| 反例：缺少必需段落 / 命中禁用词的最小坏样例 | 闸门阻断 5 项，退出码 1 |
| 仓库自检 `python3 scripts/check_repo.py` | 0 E，索引与徽章同步后 0 W |

未做「有 skill vs 无 skill」的产出质量对照，不提供百分比提升。

## 已知边界

不支持 XMind 直接粘贴文本，也不生成 .xmind 二进制；无法解析二进制 docx/pdf 时请提供纯文本。

---

[← 返回合集](../../README.md) · [SKILL.md](./SKILL.md) · [闸门配置](./scripts/check_config.json)
