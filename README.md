# Awesome Plugins

Claude Code、Codex 与 Antigravity 插件集合

[https://github.com/gongkang/awesome-plugins](https://github.com/gongkang/awesome-plugins)

## 目录结构

```text
awesome-plugins/
├── .agents/
│   └── plugins/
│       └── marketplace.json       # Codex 市场清单
├── .claude-plugin/
│   └── marketplace.json           # Claude Code 市场清单
├── plugins/
│   ├── code-workflow/             # 代码项目开发流程技能
│   │   ├── .antigravity-plugin/
│   │   │   └── plugin.json
│   │   ├── .codex-plugin/
│   │   │   └── plugin.json
│   │   ├── .claude-plugin/
│   │   │   └── plugin.json
│   │   └── skills/
│   │       ├── api-docs/
│   │       ├── api-e2e/
│   │       ├── debug/
│   │       ├── develop/
│   │       ├── grill/
│   │       ├── health-check/
│   │       ├── orchestrate/
│   │       ├── review/
│   │       └── wiki/
│   ├── search/                    # 搜索与资料聚合技能
│   │   ├── .antigravity-plugin/
│   │   │   └── plugin.json
│   │   ├── .codex-plugin/
│   │   │   └── plugin.json
│   │   ├── .claude-plugin/
│   │   │   └── plugin.json
│   │   └── skills/
│   │       └── ai-dialog-search/
│   └── notes/                     # 笔记整理与美化能力
│       ├── .antigravity-plugin/
│       │   └── plugin.json
│       ├── .codex-plugin/
│       │   └── plugin.json
│       ├── .claude-plugin/
│       │   └── plugin.json
│       ├── commands/
│       │   └── beautify-notes.md
│       └── skills/
│           └── beautify-notes/
│               └── SKILL.md
└── README.md
```

## 插件列表

| 插件 | 描述 | 当前能力 |
|------|------|----------|
| `code-workflow` | 代码项目开发流程技能集合 | api-docs, api-e2e, debug, develop, grill, health-check, orchestrate, review, wiki |
| `search` | 搜索与资料聚合技能集合 | ai-dialog-search |
| `notes` | 笔记整理与美化能力集合 | beautify-notes（Claude Code 命令及 Codex、Antigravity 技能） |

### 直接描述开发目标

`orchestrate`（开发任务编排）按语义衔接有依赖的开发阶段，复用前一步的结果，最后按原始需求验收。无需指定技能、模式或执行顺序。单项任务仍由对应技能直接处理。手动点名技能时请使用下方的新名称，旧名称未保留别名。

| 你可以直接说 | 处理方式 |
| --- | --- |
| 修复报价错误，补一个回归测试。 | 由 `debug` 完成修复和验证。 |
| 修好报价后，再评审你这次的改动，确认旧订单不受影响。 | 保留修改前的现场，修复后只评审本次差异，核对旧订单行为。 |
| 检查本次重构带来的回归，也看看订单模块还存在哪些老问题。 | 由 `orchestrate` 合并评审和体检结果，分清新增、加重和原有问题，同一根因只计一次。 |
| 给搜索接口增加店铺筛选，接到列表页上，确认切换店铺后结果正确。 | 先明确接口契约，再完成服务端和页面改动，验证两端的实际行为。 |
| 生成接口实现文档，再根据文档补 HTTP 测试，先别运行。 | 复用最终接口文档编写测试并说明运行方法，不启动服务或发送请求。 |

编排遵守原任务的读写范围、确认要求和宿主权限。自动选择依赖宿主已加载插件及其技能发现能力。

### 开发时如何分工

照常描述需求即可。`develop` 会在看过代码后判断风险和依赖，并随实现和验证结果调整剩余工作。

| 任务特点 | 执行方式 |
| --- | --- |
| 局部改动，验收条件清晰 | 直接实现并自测 |
| 并发扣减等操作存在时序风险 | 通过 Boost 独立检查关键假设与最终行为 |
| 多块工作能独立完成，写入和测试互不干扰 | 通过 Swarm 并行实现，再从实际入口联调 |
| 既有重大取舍，也有独立工作 | 先复核方案，再并行实现，最后复核集成风险 |

跨阶段任务由 `orchestrate` 统一分工。若中途发现共享写入或契约变化，会先暂停受影响的工作，调整后再继续。用户要求单代理或宿主无法委派时，在同一会话内分步完成。独立复核和并行协作都保留原有权限边界。

### 单项技能

`review`（变更评审）回答“这次改动引入或加重了什么问题”。默认对照 HEAD 和工作区的最终差异，包含未忽略的新文件，也可指定暂存区、提交、分支或补丁。默认在对话中返回发现。没有差异就结束评审。

`health-check`（系统健康评估）回答“现在有哪些问题，先治理什么”。可检查整个项目、一个模块、单个文件或指定领域，无需 Git 差异。按实际影响、恢复难度和维护成本给出优先级。默认保存一份 `docs/project-health-report-YYYYMMDD-HHMMSS.md`，要求只读或仅在对话中回答时不写文件。

`debug`（问题排查与修复）从具体故障出发，对照正常和失败样本，定位异常、测试失败、偶发错误或性能退化的原因。只问原因时保持项目只读。要求修复时，做最小修改并用原失败场景验证。

`debug` 和 `review` 也会按需加强复核。反复修复无效时会检查其他解释，涉及并发或事务的高风险改动会重点查找反例。普通任务保持轻量。

`develop`（开发）从预期行为和现有系统出发，确定模块边界与接口契约，分步实现并验证结果。架构选型、兼容迁移、数据一致性和 TS/JS、Python、Java、Go 细节按需读取。仍可制定项目开发指南或按规范检查实现。

`grill`（方案追问）按决策依赖逐轮提问。主会话在宿主支持时用原生问答卡片收集开放回答、方案取舍和最终确认。选择题给出推荐理由。你可以直接用文字补充答案，也可以要求全程文字问答。当前模式没有合适的卡片工具时自动用文字继续。

### Codex 手动调用示例

| 技能 | 示例 |
| --- | --- |
| `$grill` | 追问这个方案，帮我确认关键取舍。 |
| `$develop` | 为列表增加按状态筛选，保留未传筛选条件时的行为并补测试。 |
| `$debug` | 排查搜索结果偶尔回退的问题，改过两次防抖时间都没用。 |
| `$review` | 检查这次库存扣减的修改，重点关注并发行为。 |
| `$api-docs` | 根据源码生成商品搜索接口的实现文档。 |
| `$api-e2e` | 给商品搜索接口补充真实 HTTP 测试，先不运行。 |
| `$wiki` | 更新项目 Wiki 中的订单处理流程。 |
| `$health-check` | 评估订单模块的架构和性能，给出改进建议。 |
| `$orchestrate` | 修复报价错误并补回归测试，再评审这次修复。 |

## 安装

### Claude Code

官方插件市场文档：[Create and distribute a plugin marketplace](https://code.claude.com/docs/en/plugin-marketplaces)

官方插件开发文档：[Create plugins](https://code.claude.com/docs/en/plugins)

```bash
# 添加市场
/plugin marketplace add gongkang/awesome-plugins

# 安装插件
/plugin install code-workflow@awesome-plugins
/plugin install search@awesome-plugins
/plugin install notes@awesome-plugins
```

### Codex

官方插件开发文档：[Build plugins - Codex](https://developers.openai.com/codex/plugins/build)

```bash
# 添加市场
codex plugin marketplace add gongkang/awesome-plugins

# 刷新市场
codex plugin marketplace upgrade awesome-plugins
```

Codex 兼容入口：

- Repo 级市场清单：`.agents/plugins/marketplace.json`
- 插件清单：`plugins/<plugin-name>/.codex-plugin/plugin.json`
- 插件内容路径：`skills` 使用相对插件根目录的 `./skills/`
- 当前 Codex marketplace 发布 `code-workflow`、`search`、`notes`。

### Antigravity

三个插件均使用 `plugins/<plugin-name>/.antigravity-plugin/plugin.json` 作为插件清单，包含 `displayName`、`suggestedPrompts` 等元数据。

Antigravity 按插件根目录下的 `skills/<skill-name>/SKILL.md` 发现技能：`code-workflow` 提供 9 个技能，`search` 提供 `ai-dialog-search`，`notes` 提供 `beautify-notes`。
