# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补强spam的社交引流/互换/长文推销，并补ham的怀旧年龄与情感记忆短评。；PrecisionSurgeon: lf_video_opinion 删除候选+边界收紧；affection_balance 加推广/诱饵守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 增加自推、投票、互动诱饵与刷屏守卫，保留观点覆盖 |
| 修改 | `lf_ham_affection_balance` | PrecisionSurgeon | 排除推广词、链接、长数字和互动诱饵，降低误判 |
| 新增 | `lf_long_solicitation_pitch` | CoverageSynthesizer | 长文本+多推销词+自有频道/作品，覆盖长文求助式引流。 |
| 新增 | `lf_age_nostalgia_years` | CoverageSynthesizer | 短评中X年/多年+old/ago/nostalgia，判为ham。 |
