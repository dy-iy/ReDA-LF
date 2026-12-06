# v3 → v5

本轮决策：修改 LF。本轮优先提高覆盖：放宽无推销市场讨论的 0 类覆盖，同时增强混淆联系方式、裸名/缩写名导师多发言者证言、以及 HTML 包裹的具名顾问推荐识别；主要风险是把普通公开人物讨论误判，因此均要求多发言者、收益/背书或明确查找推荐信号。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 修改 | `lf_repeated_named_expert_social_proof` | 扩展无头衔、全大写和单名导师在多发言者证言/收益声明中的模式，覆盖 Denver/Tony/Steve 等。 |
| 修改 | `lf_contact_with_social_proof` | 识别 Telegram/WhatsApp 变体、符号混淆和电话，并用更严格收益/证言证明减少普通 portfolio 词误报。 |
| 修改 | `lf_benign_crypto_market_chat` | 扩大普通行情讨论覆盖，移除仅 advisor/facebook 等单词造成的过早弃权，加入联系人/证言/查找推荐等真正推销信号才弃权。 |
| 修改 | `lf_named_consultant_referral_cluster` | 去除 HTML 标签再匹配，覆盖带引号/标签的具名顾问推荐。 |
