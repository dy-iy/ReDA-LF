# v2 → v3

本轮决策：新增 LF。JointAgent: 本轮新增5条互补规则，覆盖性别侮辱、概括贬低、物化及中立/谴责边界；并对3条问题LF给出精修与删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_res_one_vocative_gendered_slur` | JointAgent | 瞄准正类：性别辱称作直接称呼或紧邻女性目标时投1，并加否定守卫。 |
| 新增 | `lf_res_one_negative_generalization` | JointAgent | 瞄准正类：女性群体+负面特质概括，排除否定、元讨论与限定词。 |
| 新增 | `lf_res_one_objectifying_trope` | JointAgent | 瞄准正类：物化、生育工具、过期贬低与雌性本质论等跨事件套路。 |
| 新增 | `lf_res_zero_neutral_short_question` | JointAgent | 瞄准负类：短问句/简单回应含女性词但无辱称和贬抑评价时投0。 |
