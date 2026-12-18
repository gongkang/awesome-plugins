# 仓库约定

`AGENTS.md` 与 `CLAUDE.md` 保持全文一致。修改任一文件时同步更新另一份，并用 `cmp AGENTS.md CLAUDE.md` 验证。

## 新增插件兼容性检查项

插件放在 `plugins/<plugin-name>/`，必须同时兼容以下三端。清单的 `name` 与插件目录名一致，`version` 和 `author` 在三端保持一致。

| 平台 | 插件内清单 | 配置约定 |
| --- | --- | --- |
| Claude Code | `.claude-plugin/plugin.json` | `skills`、`commands` 使用路径数组 |
| Codex | `.codex-plugin/plugin.json` | `skills` 使用相对路径字符串 `"./skills/"` |
| Antigravity | `.antigravity-plugin/plugin.json` | 提供 `displayName` 和 `suggestedPrompts`，按目录发现技能 |

三端复用 `skills/<skill-name>/SKILL.md`。提供 Claude Code 命令时，同时提供对应技能。

## 技能编写

- 在 `description` 中明确触发场景。正文简练、准确、与宿主无关，保留关键流程、权限边界和交付要求。
- 平台适配、命令、模板和详细示例放入 `references/`，辅助脚本放入 `scripts/`，评测放入 `evals/`。资源路径相对技能目录解析。

## 同步与验证

- 新增、重命名或删除插件时，同步更新 `.claude-plugin/marketplace.json`、`.agents/plugins/marketplace.json` 和 `README.md`。技能变更时核对清单、文档、引用及评测。
- 修改插件结构或清单后，用 `python3 -m json.tool` 校验各清单，确认市场路径、三端元数据和技能入口正确。
- 不提交本地配置、缓存、依赖目录或运行产物。
