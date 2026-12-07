"""每个 LF 只看一条短信：命中规则就投票，否则弃权。"""

ABSTAIN = -1  # 弃权
HAM = 0       # 正常短信
SPAM = 1      # 垃圾短信


def lf_prize(text):
    """出现奖品和领取动作，投 spam。"""
    text = text.lower()
    if "prize" in text and "claim" in text:
        return SPAM
    return ABSTAIN


def lf_free_offer(text):
    """免费宣传，同时要求拨打或发短信，投 spam。"""
    text = text.lower()
    if "free" in text and ("call" in text or "txt" in text):
        return SPAM
    return ABSTAIN


def lf_stop(text):
    """出现发送 STOP 退订的指令，投 spam。"""
    text = text.lower()
    if "reply stop" in text or "text stop" in text or "txt stop" in text:
        return SPAM
    return ABSTAIN


def lf_short_reply(text):
    """简短确认或感谢，投 ham。"""
    text = text.strip().lower()
    if text in {"ok", "okay", "yup", "yes", "no", "thanks"}:
        return HAM
    return ABSTAIN


def lf_family(text):
    """提到自己的家人，投 ham。"""
    text = text.lower()
    if "my mum" in text or "my dad" in text or "my brother" in text or "my sister" in text:
        return HAM
    return ABSTAIN


def lf_meeting(text):
    """个人见面或出行安排，投 ham。"""
    text = text.lower()
    if "see you" in text or "see u" in text or "on my way" in text:
        return HAM
    return ABSTAIN


# 列表顺序就是投票矩阵 L 的列顺序。


def lf_ham_no_digit_private(text):
    import re
    t = text.lower()
    if re.search(r'\d', t):
        return -1
    if re.search(r'(www\.|http|\.com|\.co\.|\.net)', t):
        return -1
    if len(t) < 8 or len(t) > 200:
        return -1
    if re.search(r'\b(you|your|ur|u|i|me|my|we|us|our|im|ive|gonna|wanna|yeah|ok|okay|thanks|lol|haha|please|pls|see you|c u|tonight|tomorrow)\b', t):
        return 0
    return -1

def lf_spam_paid_subscription(text):
    import re
    t = text.lower()
    if re.search(r'\b\d{3,4}\s*ppm\b|p/?wk|per week|per min|per minute|per msg|per message', t):
        return 1
    if re.search(r'\b(send|txt|text|reply|sub|subscribe)\b[^.]{0,25}\b(to|2)\b\s*\d{4,6}\b', t):
        return 1
    if re.search(r'\b(?:090|0870|0871|0844|0845)\d{5,}\b', t):
        return 1
    return -1

def lf_ham_daily_personal(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}', t):
        return -1
    if re.search(r'\b(win|won|prize|award|claim|voucher|free|ringtone|subscribe|unsubscribe|call|text|txt|reply|code|valid|urgent|guaranteed)\b', t):
        return -1
    if re.search(r'\b(tonight|tomorrow|today|morning|evening|lunch|dinner|breakfast|pub|drink|movie|film|game|work|school|class|home|house|bed|sleep|tired|hungry|weekend)\b', t) and re.search(r'\b(i|we|you|my|our|me|us|your)\b', t):
        return 0
    return -1

def lf_ham_greeting_courtesy(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}', t):
        return -1
    if re.search(r'(www\.|http|\.com|ppm|unsubscribe|stop\s+\d|call\s+\d|text\s+\w+\s+to\s+\d)', t):
        return -1
    if re.search(r'\b(hi|hello|hey|good morning|good night|goodnight|thanks|thank you|cheers|see you|see ya|bye|goodbye|love you|miss you|happy birthday|congrats|well done)\b', t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_ham_no_digit_private, lf_spam_paid_subscription, lf_ham_daily_personal, lf_ham_greeting_courtesy]
