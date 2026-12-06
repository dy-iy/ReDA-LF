# v6 → v7

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：闲聊确认、非正式观点、话语标记与简短收尾；另补一条奖品诈骗spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_discourse_balance_ham` | CoverageSynthesizer | 话语标记多且无促销/URL/长数字，净判ham。 |
| 新增 | `lf_complimentary_prize_spam` | CoverageSynthesizer | complimentary/congrats+现金/假期+紧急+号码，投spam。 |
| 新增 | `lf_casual_closure_ham` | CoverageSynthesizer | 短句含道谢/收尾/宽慰语且无推广词，投ham。 |
| 新增 | `lf_ya_opinion_ham` | CoverageSynthesizer | 含ya/yeah/dude/sux等口语观点词，无推广词投ham。 |
