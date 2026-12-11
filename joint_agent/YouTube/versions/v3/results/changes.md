# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 补4条spam通用规则(分享引导/域外导流/社交裸链/丑闻诱饵)+1条ham怀旧互动；精修短好评LF加推广守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_short_affection_eval` | JointAgent | 补check out/search/my new track/sub/裸域名/长数字守卫，消除导流误判 |
| 新增 | `lf_checkout_share_youtube` | JointAgent | 覆盖spam簇:check out+外链/视频/播放列表的分享引流，非本人观点时投spam |
| 新增 | `lf_domain_bait_pointer` | JointAgent | 覆盖spam簇:可疑域名/拆分域名+看这里/搜索等指令的导流 |
