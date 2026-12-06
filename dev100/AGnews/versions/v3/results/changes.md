# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补齐商业并购运营、科技研发硬件、国际官方峰会三类残差子簇，采用词典加权与结构模式互补。；PrecisionSurgeon: 收紧财报、卫星、体育词汇的跨域误触发；两低精度 LF 另备删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_business_earnings` | PrecisionSurgeon | 覆盖低、精度0.5且删除即涨分，宜移除 |
| 删除 | `lf_technology_science` | PrecisionSurgeon | 精度为0且删除涨分，触发词歧义大 |
| 新增 | `lf_tech_research_science` | CoverageSynthesizer | 瞄准研究者/实验/基因/大脑等科研词，覆盖科技残差簇。 |
| 新增 | `lf_world_official_international` | CoverageSynthesizer | 官方/警方/峰会词+外国属性共现，互补现有政安外交规则。 |
| 新增 | `lf_tech_chip_hardware` | CoverageSynthesizer | 芯片/半导体/处理器+设备/消费电子上下文，覆盖硬件科技簇。 |
