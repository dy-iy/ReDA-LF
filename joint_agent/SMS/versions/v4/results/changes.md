# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增占位符/节日/计划三类 ham 规则及账单诈骗/铃声下载 spam；两条问题 LF 收紧商业排除与个人短语守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_personal_chat` | JointAgent | 扩充商业/账单/长号码排除，保留个人聊天核心覆盖并减少误判。 |
| 新增 | `lf_account_statement_scam` | JointAgent | 账单/积分/验证码/过期+电话多特征组合，识别账单诈骗。 |
| 新增 | `lf_ringtone_download_offer` | JointAgent | 铃声/图片/游戏等内容+下载动作+短码或收费价，判spam。 |
| 新增 | `lf_casual_plan_confirm` | JointAgent | 私人时间地点确认或短确认语，排除促销词与长号码。 |
| 新增 | `lf_placeholder_ham` | JointAgent | 覆盖含&lt;#&gt;占位符的日常聊天，排除长号码与收费词，投ham。 |
