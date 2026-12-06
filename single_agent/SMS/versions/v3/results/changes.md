# v2 → v3

本轮决策：修改 LF。本轮优先提高低覆盖率，同时修复当前最明显的误报：free 被普通聊天中的 free/freezing 触发，以及 text-to 规则仅凭 free/chat 就投 spam。扩展短会话、约见安排和家庭关系等 ham 模式以覆盖更多正常短信；促销类 ham 规则统一排除短码、长数字、费用、奖品等强推广信号，主要风险是过宽 ham 规则误吞缺少数字的促销文本。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 修改 | `lf_free_offer` | 修复 free 与 freezing、free for chat、set free、free msgs 等私人用法混淆的问题，并保留 free 加奖品、下载、短码、费用等明确促销场景。 |
| 修改 | `lf_stop` | 收紧 text/txt 加 to 触发条件，要求短码、长号码或费用/奖品等强信号，避免普通短信中 free/chat 与 up to 组合被误判为 spam。 |
| 修改 | `lf_short_reply` | 把短回复 LF 扩展为安全的短会话 ham 规则，覆盖更多日常问答、状态、安排类短信，并用促销词和长数字排除 spam。 |
| 修改 | `lf_family` | 扩展家庭与亲密关系词覆盖，并排除 txt wife to、费用、短码、成人推广等垃圾短信信号，减少家庭词导致的冲突。 |
| 修改 | `lf_meeting` | 扩展约见、出行、到校/到家、时间安排等私人 logistics 模式，覆盖大量当前弃权的正常短信，同时排除促销和号码。 |
