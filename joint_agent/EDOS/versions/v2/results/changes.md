# v1 → v2

本轮决策：新增 LF。JointAgent: 新增3条非歧视中性/反驳规则与2条性别歧视刻板/物化规则，补召回盲区。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_res_zero_informational_url` | JointAgent | 含URL/新闻且无性别侮辱词时投0，利用0类高URL信号。 |
| 新增 | `lf_res_one_generalized_negative` | JointAgent | 女性群体+负面属性或能力否定/从属定位，覆盖概括性性别歧视。 |
| 新增 | `lf_res_zero_condemn_sexism` | JointAgent | 识别反对性别歧视/平权话语，排除同时含女性侮辱词时弃权。 |
