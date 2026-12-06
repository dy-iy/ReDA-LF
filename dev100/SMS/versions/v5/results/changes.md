# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：HTML占位符聊天、方言语气词、第一人称观点、道德语录与短确认，全部投ham。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_ack_agreement` | CoverageSynthesizer | 短确认词(ok/sure/alright等)且无促销无数字，投ham。 |
| 新增 | `lf_ham_moral_quote_net` | CoverageSynthesizer | 含life/people/friend等正向词且无促销词的语录式文本，投ham。 |
| 新增 | `lf_ham_html_placeholder` | CoverageSynthesizer | 含&lt;/&gt;/&amp;占位符的多为转贴或聊天文本，投ham。 |
| 新增 | `lf_ham_colloquial_particle` | CoverageSynthesizer | lor/lah/leh等东南亚语气词属私人闲聊，投ham。 |
