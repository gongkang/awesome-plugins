---
name: health-check
description: 评估项目、模块、单个文件或指定领域的现状，识别已有技术债、架构、可靠性、性能与维护风险，给出治理优先级。无需 Git 差异。仅问本次变更用 review，同时要增量与存量用 orchestrate。
---

# 系统健康评估

评估指定范围的现状，说明先治理什么及原因。无需变更基线，不推断引入时间。

1. 按 [检查维度](references/dimensions.md) 选择范围与深度，默认标准检查。指定模块或领域时只查相关路径。
2. 核实契约、依赖与失败恢复。按需查 [检测方法](references/detection-commands.md)、[性能分析](references/performance-by-stack.md) 和 [关系型数据库专项](references/database-performance.md)。
3. 按 [评估规则](references/assessment.md) 合并同一根因，结合证据、影响范围与恢复成本提出有优先级的治理建议。

默认按 [报告模板](references/report-template.md) 在项目 `docs/` 保存一份带时间戳的报告。只读或仅要口头建议时不落盘。受委派者只返回证据。除报告外不改文件，不修复、提交或擅自访问外部环境。
