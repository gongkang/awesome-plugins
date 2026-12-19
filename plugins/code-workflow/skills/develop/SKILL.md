---
name: develop
description: 负责 orchestrate 中的设计、编码、重构和配套测试。用户要求交付功能或重构时默认从 orchestrate 进入。单独做设计咨询、可靠性评估、技术选型、制定指南、规范检查或用户点名 develop 时直接使用。
---

# 开发

要求实现时交付代码、测试与验证结果。由 `orchestrate` 跟进时，将实际差异、验证证据和未解决问题交回主会话。仅讨论方案或检查规范时保持只读。

1. 从用户场景明确目标、验收条件与兼容要求。沿业务路径核对项目约定、调用方和已有测试。
2. 选择满足约束的最简单方案。按需查 [系统设计](references/architecture.md)、[模块边界](references/design.md)、[数据与故障处理](references/reliability.md) 或 [重构迁移](references/evolution.md)。
3. 按 [执行策略](references/execution-strategy.md) 直接开发、独立复核或并行分工。风险和依赖变化时重新判断，遵守已有调度，不递归委派。
4. 保留用户改动，先打通完整路径，再补边界与失败场景。按 [验证方式](references/verification.md) 验收，说明实际结果、取舍与缺口。

实现细节按需查 [可读性](references/readability.md) 和目标包的 [TS/JS](references/typescript-javascript.md)、[Python](references/python.md)、[Java](references/java.md) 或 [Go](references/go.md) 实践。其他语言遵循项目约定。制定指南或核对规范时查 [项目指南](references/project-guide.md)。
