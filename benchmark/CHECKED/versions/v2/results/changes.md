# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补fake短情感/专家出征/耸动传言，补real日通报与发布会署名。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_real_daily_cumulative` | CoverageSynthesizer | 日期时段+新增/累计病例数+在院观察，判官方日通报。 |
| 新增 | `lf_fake_sensational_rumor` | CoverageSynthesizer | 耸动/阴谋/复发词压过官方通报词，且无来源时判假。 |
| 新增 | `lf_fake_heroic_short` | CoverageSynthesizer | 短文本+点赞致敬+感叹+视频/话题，且无日期病例数。 |
| 新增 | `lf_real_briefing_speaker` | CoverageSynthesizer | 防控机构/发言人+介绍通报+具体数字或检测动作。 |
