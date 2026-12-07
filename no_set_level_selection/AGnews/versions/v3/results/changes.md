# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻Business三个残差子簇（零售消费、高管任命、破产裁员），辅以World伤亡事件与Sci/Tech网络安全。；PrecisionSurgeon: 三个LF均负删除收益，均做语境守卫收紧，减少商业/政策误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_tech_web_security` | CoverageSynthesizer | 垃圾邮件/网络安全/病毒等Web技术信号 |
| 新增 | `lf_world_casualty_incident` | CoverageSynthesizer | 伤亡+爆炸/袭击/灾难双条件，覆盖World事件子簇 |
| 新增 | `lf_business_executive_appointment` | CoverageSynthesizer | 高管/CEO任命辞职，避开政治President泛词 |
| 新增 | `lf_business_bankruptcy_layoffs` | CoverageSynthesizer | 破产、裁员、重组、关店等企业负面事件 |
| 新增 | `lf_business_retail_spending` | CoverageSynthesizer | 零售/假日消费与销售预测，覆盖Business消费子簇 |
