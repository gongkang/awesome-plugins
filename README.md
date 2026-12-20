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
│   │   ├── evals/
│   │   │   └── routing.json      # 技能入口评测
│   │   └── skills/
│   │       ├── api-docs/
│   │       ├── api-e2e/
│   │       ├── debug/
│   │       ├── develop/
│   │       ├── grill/
│   │       ├── health-check/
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
| `code-workflow` | 代码项目开发流程技能集合 | api-docs, api-e2e, debug, develop, grill, health-check, review, wiki |
| `search` | 搜索与资料聚合技能集合 | ai-dialog-search |
| `notes` | 笔记整理与美化能力集合 | beautify-notes（Claude Code 命令及 Codex、Antigravity 技能） |

### 直接描述开发目标

**开发任务默认用 `develop`，排查和修复 Bug 默认用 `debug`。** 直接描述你要的行为或遇到的故障即可。自动选择依赖宿主的技能发现能力，也可以手动点名。

`develop` 负责功能、重构、配套测试和联调。规则明确时直接实现，影响验收的取舍未定时用 `grill` 澄清。联调意外失败时用 `debug` 定位，修复后从原入口复测，再继续剩余交付。需求变化时只重验受影响的部分。

| 你可以直接说 | 处理方式 |
| --- | --- |
| 订单已经有满减了，再加个满 50 元包邮，补上测试。 | 如果规则未定，先问满减前 50 元、减后 49 元的订单是否包邮，再按答案实现和验证。 |
| 修复报价错误，补一个回归测试。 | `debug` 复现错误、定位根因并修复，再检查原故障、正常报价和回归用例。 |
| 先聊清楚订单导出的需求，等我确认再开发。 | `grill` 先梳理范围和验收条件，等你确认开工后再由 `develop` 实现。 |
| 修好报价后，再评审你这次的改动，确认旧订单不受影响。 | `debug` 保留修改前的现场，修复后由 `review` 只评审本次差异，核对旧订单行为。 |
| 评审这次改动，有新引入的回归就修掉。 | `review` 先对照基线，确认当前版本仍有符合条件的回归时才用 `debug` 修复并验证。 |
| 检查本次重构带来的回归，也看看订单模块还存在哪些老问题。 | `review` 结合 `health-check` 的结果，分清新增、加重和原有问题，同一根因只计一次。 |
| 给搜索接口增加店铺筛选，接到列表页上，确认切换店铺后结果正确。 | 先明确接口契约，再完成服务端和页面改动，验证两端的实际行为。 |
| 生成接口实现文档，再根据文档补 HTTP 测试，先别运行。 | `api-docs` 根据源码写文档，`api-e2e` 复用文档编写测试，不启动服务或发送请求。 |

### 开发时如何分工

`develop` 先根据逻辑复杂度和变更风险判断是否需要 Boost，再看工作能否并行。即使只改一个函数，规则之间的相互影响也可能需要独立复核。

| 任务特点 | 执行方式 |
| --- | --- |
| 改文案、增加单字段筛选等简单改动 | 直接实现并自测 |
| 业务规则相互覆盖、状态依赖事件顺序、算法要在多个目标间求最优解 | 通过 Boost 推导反例，验证规则组合、事件序列或算法结果 |
| 并发扣减等操作存在时序风险 | 通过 Boost 独立检查关键假设与最终行为 |
| 多块工作能独立完成，写入和测试互不干扰 | 通过 Swarm 并行实现，再从实际入口联调 |
| 既有重大取舍，也有独立工作 | 先复核方案，再并行实现，最后复核集成风险 |

若中途发现共享写入或契约变化，会先暂停受影响的工作，调整后再继续。用户要求单代理或宿主无法委派时，由当前会话做反例自查，说明验证结果和缺口。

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

Antigravity 按插件根目录下的 `skills/<skill-name>/SKILL.md` 发现技能。`code-workflow` 提供 8 个技能，`search` 提供 `ai-dialog-search`，`notes` 提供 `beautify-notes`。
