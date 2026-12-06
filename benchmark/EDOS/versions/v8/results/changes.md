# v7 → v8

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补1类残差：身份侮辱、动物化、低劣比较；补0类：男性欲望陈述与中性性别提问；PrecisionSurgeon: 删除低精度暴力LF，收紧女性侮辱词报告语境，扩展无女性指代LF的侮辱/亲属词覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_no_female_reference` | PrecisionSurgeon | 保留否定LF，补全复数侮辱词与女性亲属词 |
| 新增 | `lf_sexist_gendered_identity_insult` | CoverageSynthesizer | 残差簇2：以性别身份作贬损（you must be female等） |
| 新增 | `lf_sexist_dehumanizing_female_animal` | CoverageSynthesizer | 残差簇0/未覆盖：将女性比作动物、物品的去人化表达 |
| 新增 | `lf_sexist_women_inferiority_comparison` | CoverageSynthesizer | 残差簇1：女性低劣/不能如男性的绝对化比较 |
| 新增 | `lf_not_sexist_gender_question_no_insult` | MicroRepair | 收紧为完整疑问句且以疑问词开头，并加贬损/说教/刻板守卫 |
