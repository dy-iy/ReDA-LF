# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 补齐ham残差：占位符对话、社交计划、个人词平衡；补诱导介绍与媒体下载垃圾。；PrecisionSurgeon: 收紧 free 促销触发，排除私人空闲/回电语境；同时保留删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_lexicon_balance_personal` | CoverageSynthesizer | 个人对话词净分明显高于推广词，投ham。 |
| 新增 | `lf_ham_placeholder_ltgt` | CoverageSynthesizer | 含&lt;#&gt;占位符且无推广词的私人对话，投ham。 |
| 新增 | `lf_spam_media_download` | CoverageSynthesizer | 铃声/图片/游戏等媒体内容搭配获取动作，投spam。 |
| 新增 | `lf_ham_plan_social` | CoverageSynthesizer | 社交邀约与出行安排短语，排除推广词后投ham。 |
| 新增 | `lf_spam_fake_intro` | CoverageSynthesizer | 猜猜我是谁、求看主页等诱导性自我介绍，投spam。 |
