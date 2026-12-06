# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补 ham 对话/情绪/占位符子簇，并用高费率与紧急兑奖规则抓 spam 残差。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_premium_rate` | CoverageSynthesizer | 命中按分钟/条计费、090/087 号段或短码回复并带费用词，投 spam |
| 新增 | `lf_ham_conversational_short` | CoverageSynthesizer | 短对话含多枚口语/人称线索且无推广词，投 ham |
| 新增 | `lf_ham_placeholder_chat` | CoverageSynthesizer | 含 &lt;#&gt; 占位符且无推广/兑奖 CTA 的私聊，投 ham |
