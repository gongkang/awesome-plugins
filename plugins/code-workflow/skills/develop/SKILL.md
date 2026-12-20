---
name: develop
description: 开发任务的默认入口。新增功能、调整行为、重构、补测试、跨组件联调或继续未完成的开发时使用。也适用于讨论系统设计、评估方案可靠性、技术选型、制定开发指南和检查规范。排查或修复已有故障直接用 debug。
---

# 开发

要求实现时交付代码、测试与验证结果。仅讨论需求、设计或检查规范时保持只读，保留用户指定的确认节点。

1. **核对需求**。只读检查现有契约、调用方和测试，明确预期行为和验收条件。已有依据或用户已委托决定时不重复提问。若仍有影响验收的取舍，用 [grill](../grill/SKILL.md) 澄清，答复前暂停依赖该决定的实现、分工与测试。
2. **判断是否需要 Boost**。定方案或写代码前按 [执行策略](references/execution-strategy.md) 检查复杂度和风险。多条规则有优先级或叠加约束、状态依赖历史和事件顺序、算法需要验证关键不变量或全局最优性，或改动有重大回归风险时，读取并执行 [Boost](references/boost.md)。即使需求明确、只改一个函数也适用。实现中才发现这些情况时立即补做。
3. **设计与实现**。选择满足约束的最简单方案。保留已有改动，跨组件先约定输入输出和错误语义。按依赖单人实现或用 [Swarm](references/swarm.md) 并行分工。先打通完整路径，再补边界与失败场景。
4. **验证与交付**。按 [验证方式](references/verification.md) 从实际入口验收。遇到非预期失败用 [debug](../debug/SKILL.md) 排查，修复后复测原场景，再继续其余交付。接续任务或需求变化时，沿用已确认的决定，只重验受影响的部分。

交付前按最新约定核对最终差异、测试和其他交付物，说明实际结果、取舍和缺口。不自动提交、发布、操作生产数据或发送外部消息。

设计按需查 [系统设计](references/architecture.md)、[模块边界](references/design.md)、[数据与故障处理](references/reliability.md) 或 [重构迁移](references/evolution.md)。实现按需查 [可读性](references/readability.md) 和目标包的 [TS/JS](references/typescript-javascript.md)、[Python](references/python.md)、[Java](references/java.md) 或 [Go](references/go.md) 实践。其他语言遵循项目约定。制定指南或核对规范时查 [项目指南](references/project-guide.md)。
