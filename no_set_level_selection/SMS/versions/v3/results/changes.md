# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham残差：情感词净分、多问句私人结构、道歉软化模式；另补URL推广与短码扣费两类spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_multi_question_personal` | CoverageSynthesizer | 多问句+人称代词且无URL/短码/促销，覆盖ham情感追问。 |
| 新增 | `lf_spam_url_promo` | CoverageSynthesizer | URL搭配点击/下载/获奖/铃声等推广动词，识别引流spam。 |
| 新增 | `lf_ham_apology_personal` | CoverageSynthesizer | 道歉/软化词+第一二人称且无促销，覆盖ham歉疚闲聊。 |
| 新增 | `lf_spam_shortcode_charge` | CoverageSynthesizer | 发短信/回复到4-6位短码或出现扣费/订阅话术，识别收费spam。 |
| 新增 | `lf_ham_affection_net` | CoverageSynthesizer | 情感/亲昵词净分高且无促销词，覆盖ham亲昵簇。 |
