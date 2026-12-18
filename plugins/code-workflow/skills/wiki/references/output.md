# 快照与输出管理

先确认用户要生成、局部更新、完整覆盖还是只做审计。只审计时读取现有文档并返回发现，不准备目录、不改页面、不刷新清单。

下文中的 `SKILL_DIR` 指当前技能所在目录，`REPO` 和 `OUT` 分别指已确认的项目根目录和 Wiki 输出目录。命令示例中使用实际绝对路径替换这些变量。默认输出到项目的 `docs/wiki/`。

## 留存版本依据

本地仓库以用户选择的版本为准，默认使用当前工作树。只有需要且获准时才访问远程仓库。写入前运行可用的 [快照脚本](../scripts/repo_snapshot.py)，避免把本次生成的文件当作已有证据。

```bash
python3 "$SKILL_DIR/scripts/repo_snapshot.py" "$REPO" --format markdown
```

从快照定位语言、源码根、包边界、构建清单、测试、文档和入口，再查阅实际内容。快照可能漏掉根目录的测试等材料，写“未找到”前还要按项目命名习惯搜索。记录提交、分支、工作树状态和日期。无版本信息时注明未知，不捏造提交。隐藏远程地址中的敏感信息。

## 准备输出

查看目标目录和 `.wiki-manifest.json`，区分受管文件、手工编辑与未登记的文件。先确定要更新的页面。默认和局部更新均使用 [输出脚本](../scripts/prepare_wiki_output.py) 的合并模式，保留其他页面及人工记录。

```bash
python3 "$SKILL_DIR/scripts/prepare_wiki_output.py" prepare "$OUT" --mode merge
```

只有用户要求整体替换生成内容时才使用覆盖模式。先预览待清理路径，核对目录、清单、人工改动与链接指向。遇到范围不明、异常路径或无法保留的手工修改时停止清理，不自行扩大删除范围。

```bash
python3 "$SKILL_DIR/scripts/prepare_wiki_output.py" prepare "$OUT" --mode overwrite --dry-run
```

核对后方可去掉 `--dry-run`。无清单时默认回到合并模式，只有用户明确确认整个目录可替换且专用于生成内容时，才可在预览和执行时同时加 `--all`。脚本不可用时仍遵守相同边界，禁止直接清空目录。

## 登记生成文件

验证内容后，将最终保留的受管文件以相对输出目录的路径逐项传给清单命令。局部更新保留上次清单中仍存在且仍受管的其他页面。替换示例路径，切勿登记人工文件、输出目录外的路径或清单自身。

```bash
python3 "$SKILL_DIR/scripts/prepare_wiki_output.py" manifest "$OUT" README.md 01-system-architecture/README.md
```

不传文件名会收录目录内的全部文件，混合目录禁止省略文件列表。没有受管内容时不要用空参数生成清单。最后核对清单和实际页面，报告无法确认归属或未完成的操作。
