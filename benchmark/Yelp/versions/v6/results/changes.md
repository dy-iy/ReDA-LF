# v5 → v6

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面残差(召回低): 终判否定、电话计费纠纷、混合净负；正面补忠诚与尾部净赞；PrecisionSurgeon: 三个问题LF均保留修改，收紧否定赞语、劝退与返店边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_dismissal_pattern` | PrecisionSurgeon | 弱劝退词加正向返店/推荐守卫，排除否定比较 |
| 新增 | `lf_neg_mixed_net_negative` | CoverageSynthesizer | 尾部加权净负分，捕捉先扬后抑的长评负面 |
| 新增 | `lf_neg_phone_billing_dispute` | CoverageSynthesizer | 电话/计费/预约纠纷叙事结构，覆盖商户类负面 |
| 新增 | `lf_pos_tail_net_praise` | CoverageSynthesizer | 尾部加权净正分，覆盖小缺点但总体满意的长评 |
| 新增 | `lf_neg_final_verdict_lexicon` | CoverageSynthesizer | 终判否定句+负线索占优覆盖混合长评负面 |
