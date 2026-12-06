# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖World核外交与商科/科技残差簇，采用共现模式与主题词平衡。；PrecisionSurgeon: 收紧政治与体育词表边界，排除体育/商业/科技语境误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | PrecisionSurgeon | 总统仅处体育/商业/环保语境时弃权，UN经济语境弃权。 |
| 新增 | `lf_world_nuclear_diplomacy` | CoverageSynthesizer | 瞄准伊朗核问题、IAEA与安全理事会外交报道。 |
| 新增 | `lf_business_market_lexicon_balance` | CoverageSynthesizer | 用销售、市场、财报词净分覆盖商业经济残差。 |
| 新增 | `lf_business_corporate_legal` | CoverageSynthesizer | 瞄准SEC、欺诈诉讼、公司高管等商业法治残差。 |
| 新增 | `lf_scitech_research_discovery` | CoverageSynthesizer | 瞄准科研发现、太空环境与生命科学报道。 |
