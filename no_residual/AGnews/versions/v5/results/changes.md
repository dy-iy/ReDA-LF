# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准商业与科技落后类别，兼顾世界冲突；采用语篇后段加权的净词汇计分，5条互补候选。；PrecisionSurgeon: 三个LF删除均为负收益，故全部保留并收紧边界：政治词加商业守卫，体育排电子游戏/商业语境，科技用硬件与服务分层。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | MicroRepair | 增加游戏/互联网/投票机等科技语境守卫，并扩展tax为taxes。 |
| 新增 | `lf_world_conflict_security_lb` | CoverageSynthesizer | 冲突、袭击与安全部队词汇净分，补充国际冲突安全报道。 |
| 新增 | `lf_tech_software_internet_lb` | CoverageSynthesizer | 软件、网络、设备与安全词汇净分，补足互联网科技报道。 |
| 新增 | `lf_business_corporate_action_lb` | CoverageSynthesizer | 商业并购、股权与公司行动词汇净分，后段加权，覆盖企业动态。 |
| 新增 | `lf_tech_science_discovery_lb` | CoverageSynthesizer | 科研、太空、生物与医学发现词汇净分，覆盖科学研究新闻。 |
