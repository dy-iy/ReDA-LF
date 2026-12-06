# v4 → v5

本轮决策：修改 LF。覆盖仍低，但当前主要瓶颈是中性对话规则把若干明确性别歧视文本误投为0，以及 targeted_insult 对转述暴力/比喻用法误报。本轮扩展泛化、权利否定和中性新闻/政治类规则以增加正确覆盖，同时收紧威胁规则并让中性规则在强性别歧视线索上弃权，降低正负冲突与误标风险。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 修改 | `lf_sexist_generalization` | 扩展显式负面泛化模式，覆盖 women are shallow/perfect、expect obedience、female nature 刻板印象、Chad/hypergamy 话语和权利否定等，同时保留对否定、引用、反驳的弃权。 |
| 修改 | `lf_sexist_exclusion` | 扩展权利否定与自主性剥夺模式，覆盖 women should have no rights、women belong to men、property/obedience 等表达，并加入否定语境保护。 |
| 修改 | `lf_not_sexist_equal_rights` | 把当前几乎空转的中性规则扩展为平等权利、法律新闻和具名女性政治人物中性报道的0类规则，遇到性别歧视线索或权利否定时弃权，以提高正确0覆盖。 |
| 修改 | `lf_sexist_targeted_insult` | 修正误报：对转述他人暴力、疑问句、shoot/cut her 等非威胁用法弃权；同时补全 killed/murdered/raped 等屈折形式和 I hope she gets murdered 等明确威胁。 |
| 修改 | `lf_not_sexist_neutral_conversation` | 在明确性别歧视泛化、权利否定、身体贬损和暴力词（含屈折形式）出现时提前弃权，避免把性别歧视文本投成0；保留真正中性短文本的0票。 |
