# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham召回：非正式拼写、社交问询、联系延续、道歉玩笑四类互补规则，外加高精度付费短码spam规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_social_question_coord` | CoverageSynthesizer | 个人社交/协调性问句，排除推广词与短码，投ham |
| 新增 | `lf_ham_apology_humor` | CoverageSynthesizer | 道歉、玩笑、澄清语气，排除推广与短码，投ham |
