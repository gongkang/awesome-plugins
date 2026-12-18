# 采集结果与汇总

## 返回协议

采集者只返回一个 JSON 对象。下列用竖线分隔的状态表示可选值，每次只填一个。每个已尝试站点至多一条记录，不添加未访问站点。保留回答正文和原始结构，排除浏览器快照、界面噪声及流式碎片。

```json
{
  "collector_status": "success | partial | failed",
  "collection_level": "standard | deep",
  "data_scope": "回答覆盖的站点、时间范围或 unknown",
  "completion_reason": "usable_target_reached | exhausted_targets | browser_unavailable",
  "results": [
    {
      "site": "站点名称",
      "status": "success | partial | stale_data | skipped_auth_required | skipped_captcha | skipped_ui_unavailable | skipped_no_answer | skipped_timeout | skipped_browser_unavailable",
      "attempted": true,
      "data_time": "回答或数据对应的时间点；没有则写 unknown",
      "answer_full": "站点的完整回答原文，保留原始排版结构（Markdown 格式，包括表格、分点、链接等），不做摘要压缩",
      "answer_summary": ["3-8 条关键要点，便于快速扫描"],
      "key_facts": ["关键数字、结论、判断；信息密集问题尽量保留足够数字和实体名称"],
      "source_links": ["站点回答中给出的来源链接；没有则为空数组"],
      "caveats": ["登录、验证码、超时、数据滞后、回答不完整等限制"]
    }
  ],
  "fatal_caveats": ["collector 级限制；没有则为空数组"]
}
```

## 主会话验收

- 采集目标满足、有效回答完整且无跳过时，整体标记为 `success`。已有可参考内容但回答不完整、过时或部分目标失败时标记为 `partial`。没有可参考回答或浏览器整体不可用时标记为 `failed`。标准模式正常提前结束的未访问站点不算跳过。
- 校验对象、采集等级、结束原因、站点范围与顺序、记录唯一性、数据时间和状态。按 [采集规则](collection.md) 重新判断可用性。字段缺失或相互矛盾时标出缺口，不臆造答案或来源。
- 浏览器无法启动、列页、导航或维持会话时，使用 `collector_status: failed` 和 `completion_reason: browser_unavailable`，在 `fatal_caveats` 说明具体原因。整体失败、结果无效或全部跳过时直接说明限制，不自行重派或改用其他渠道。
- 单站失败保留原因。仅一站成功时说明来源单一、置信度有限，不能声称已交叉验证。用户未要求诊断时用自然语言解释限制，不直接展示内部状态码。

## 整合答案

1. 先回答用户的问题。单站有完整回答时优先保留 `answer_full` 的原文、表格、分点、段落和来源链接。不要只给几句摘要。多站时合并一致信息，保留关键数字、实体、限定条件和出处。
2. 重大冲突单列分歧和各站立场，说明时间或口径差异。仅在用户要求逐站对比时全面并列。简单问题可用一到三段，复杂分析保留必要表格、证据和观察点。
3. 结尾说明实际覆盖、数据对应时间、可信程度、跳过站点和限制。依据返回材料判断时效，过期或模拟回答仅保留分析框架。涉及投资、医疗或法律等问题时注明适用限制，不能把模型共识当作已独立核实的事实。
