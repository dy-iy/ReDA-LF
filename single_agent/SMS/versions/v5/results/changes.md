# v4 → v5

本轮决策：修改 LF。当前覆盖已经很高且已覆盖样本全对，本轮重点提升质量并补齐少量高置信缺口：修正 lf_short_reply 对 awww 等文本里 www 子串的误伤，并增加口语/长文本安全标记以覆盖更多正常私人联系；收紧 lf_free_offer 对个人 free 短语的判断，避免把私人约聊误判为垃圾；在 lf_stop 中增加精确的彩票/URL 推广模式，覆盖当前弃权的垃圾短信。主要风险是新增口语标记可能扩大 ham 投票，因此保留强 spam 关键词拦截，并用 URL、促销、领取等上下文限制新增 spam 规则。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 修改 | `lf_free_offer` | 扩展 personal 列表，加入 i'm free、am free、once free、free call me、call me free、toll free 等私人/正常场景，避免因 free 与 call/reply 同时出现而把私人约聊或正常回访误判为垃圾。 |
| 修改 | `lf_stop` | 增加 urawinner、lucky day、areyouunique、促销 URL、voucher claim、已付款下载提醒、message center 招聘链接等高精度垃圾模式，覆盖当前投票为空但应为 spam 的样例。 |
| 修改 | `lf_short_reply` | 修复 bad 列表中 www 匹配 awww 造成的误弃权，补充 i'm、lyrics、sweet、heard abt、doing project、watching、impatient 等安全口语标记，并对长私人叙事使用高精度 long_markers 覆盖，同时用更完整的 spam 关键词和 URL 拦截控制风险。 |
