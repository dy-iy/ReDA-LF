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


def lf_spam_long_promo_digits(text):
    import re
    t = text.lower()
    digits = sum(1 for ch in text if ch.isdigit())
    promo = ("free","prize","cash","award","awarded","won","winner","urgent","collect","complimentary","holiday","pounds","£","$","ringtone","call","reply")
    if len(text) >= 100 and digits >= 4:
        cnt = sum(1 for p in promo if p in t)
        if cnt >= 2:
            return SPAM
    return ABSTAIN

def lf_ham_personal_chat(text):
    import re
    t = text.lower()
    words = re.findall(r"[a-z']+", t)
    personal = {"i","i'm","im","you","u","my","me","we","just","like","know","sorry","wait","good","love","ok","day","doing","really","can't","don't","didn't","ill","i'll","gonna","wanna","lol","haha","thanks","thank"}
    promo = {"free","prize","cash","winner","won","awarded","claim","claiming","collect","ringtone","urgent","subscribe","unsubscribe","optout","landline","shortcode","ppm"}
    pc = sum(1 for w in words if w in personal)
    pr = sum(1 for w in words if w in promo)
    digits = sum(1 for ch in text if ch.isdigit())
    if pc >= 2 and pr == 0 and digits <= 2 and len(text) <= 220:
        return HAM
    return ABSTAIN

def lf_ham_short_ack(text):
    import re
    t = text.strip().lower()
    if re.fullmatch(r"(ok|okay|k|alright|cool|fine|yeah|yep|yes|no|nope|sure|lol|haha|ha ha|ok lor|ok can|okay lor)(\s+(thanks|thank you))?[\s.!?]*", t):
        return HAM
    return ABSTAIN

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_spam_long_promo_digits, lf_ham_personal_chat, lf_ham_short_ack]
