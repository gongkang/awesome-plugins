---
name: api-docs
description: 基于源码生成接口实现文档，梳理请求入口、调用链与业务规则。
metadata:
  origin: Custom
---

# 接口实现文档

只分析指定范围的源码，默认每个接口在 `docs/interfaces/` 下生成一份文档，不修改业务代码。

1. 按 [源码分析](references/analysis.md) 核对路由注册、请求入口和调用链，追踪业务规则、数据来源与失败路径。
2. 按 [文档模板](references/document-template.md) 记录实际行为和证据。多场景接口分别描述公共流程、分派条件与各分支实现。
3. 对照源码和已有文档检查完整性，保留仍准确的细节。交付文件清单、接口数量、验证结果及待确认事项。
