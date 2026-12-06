# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面遗漏：不满、转折终判、业主冲突，辅以强推荐正面；PrecisionSurgeon: 收紧正负平衡与否定判定的边界，抑制混合评论和引述他人导致的误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_endorse_balance` | PrecisionSurgeon | 在推荐词前加入最终负面意图与强负守卫，避免差评尾句被误判。 |
| 新增 | `lf_neg_contrast_resolution` | CoverageSynthesizer | 抓 but/however 后负面收尾，互补整体净极性 |
| 新增 | `lf_neg_final_verdict_pattern` | CoverageSynthesizer | 显式最终否定裁决短语，覆盖 never return 类 |
| 新增 | `lf_neg_dissatisfaction_lex` | CoverageSynthesizer | 覆盖整体不满情绪，后段加权，避免褒贬混合误判 |
| 新增 | `lf_neg_owner_dispute_structural` | CoverageSynthesizer | 业主/员工冲突与拒绝服务结构，补服务投诉 |
