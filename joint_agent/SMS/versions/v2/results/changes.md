# v1 → v2

本轮决策：新增 LF。JointAgent: 针对ham低召回新增口语确认、第一人称聊天、个人问句；spam补充费率短码与链接邀约。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_premium_shortcode` | JointAgent | 识别费率、短码发送、退订及PO Box等付费短信特征。 |
| 新增 | `lf_personal_question` | JointAgent | 含人称的日常问句/确认，无营销数字链接，投ham。 |
| 新增 | `lf_link_invite` | JointAgent | URL/点击链接结合回复、下载、邀请等引流动作，投spam。 |
| 新增 | `lf_personal_chat` | JointAgent | 第一/第二人称口语聊天且无促销词，补ham私聊残差。 |
| 新增 | `lf_ok_ack` | JointAgent | 覆盖ok/ok lor等短确认，避开含促销数字的文本，投ham。 |
