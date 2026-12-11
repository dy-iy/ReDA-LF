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


def lf_premium_shortcode(text):
    import re
    t = text.lower()
    signals = 0
    if re.search(r"\b(cost|charge|charged|ppm|p/msg|per msg|per minute|premium)\b", t):
        signals += 1
    if re.search(r"\b(send|txt|text|reply)\b.{0,25}\b(to\s*)?\d{5,6}\b", t):
        signals += 1
    if re.search(r"\b(po box|16\+|tsandcs|t&cs|customer services)\b", t):
        signals += 1
    if re.search(r"\b(stop|remove|removal)\b.{0,30}\b(send|txt|text|reply)\b|\b(send|txt|text|reply)\b.{0,20}\bstop\b", t):
        signals += 1
    if signals >= 2:
        return SPAM
    if re.search(r"\b(150p|£\s*\d+|\d+p/(msg|min)|cost\s+\d+p)\b", t):
        return SPAM
    return ABSTAIN

def lf_personal_question(text):
    import re
    t = text.lower().strip()
    if len(t) > 120:
        return ABSTAIN
    if re.search(r"(www|http|txt|send stop|cost|ppm|prize|cash|win|free|urgent|po box|16\+|\d{4,})", t):
        return ABSTAIN
    if re.search(r"^(r|are|can|could|do|did|will|would|shall|should|have|has|is|was)\b", t) or re.search(r"\?\s*$", t):
        if re.search(r"\b(you|we|i|u|ur|me|my|your|our)\b", t):
            return HAM
    return ABSTAIN

def lf_link_invite(text):
    import re
    t = text.lower()
    if not re.search(r"(https?://|www\.|\.com\b|click\b|link\b)", t):
        return ABSTAIN
    if re.search(r"\b(reply|send|text|txt|click|download|get|join|invite|friend|win|free|premium|ringtone|game|members?)\b", t):
        if re.search(r"(www\.|https?://|click\b|link\b|\.com\b)", t):
            return SPAM
    return ABSTAIN

def lf_personal_chat(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return ABSTAIN
    if re.search(r'\b(www|http|prize|cash|txt|urgent|stop|cost|ppm|shortcode|po box|16\+|free msg|ringtone|download|unlimited|freefone|account statement|identifier code|expires|un-?redeemed|unredeemed|points|private|any time any network|mins|tariff|handset|camcorder|video phone|stoptxt|upd8)\b', t):
        return ABSTAIN
    if re.search(r'\b0\d{9,}\b', t) or re.search(r'\b\d{8,}\b', t):
        return ABSTAIN
    score = 0
    if re.search(r"\b(i'm|i'll|i've|i'd|my|me|we|us)\b", t):
        score += 1
    if re.search(r'\b(you|your|u|ur)\b', t):
        score += 1
    if re.search(r'\b(think|know|sure|sorry|good|like|come|going|got|get|text|call|ask|tell|let|need|want)\b', t):
        score += 1
    if score >= 2 and len(re.findall(r"[a-z']+", t)) <= 28:
        return HAM
    return ABSTAIN

def lf_ok_ack(text):
    import re
    t = text.strip().lower()
    if len(t) > 25:
        return ABSTAIN
    if re.fullmatch(r"(ok|okay|k|alright|aight|ok lor|lol ok)[\s.!?]*", t):
        return HAM
    if re.match(r"^ok\b", t) and not re.search(r"\b(www|http|free|win|prize|cash|txt|send|stop|cost|\d{4,})\b", t):
        return HAM
    return ABSTAIN



def lf_spam_subscription_charge(text):
    import re
    t = text.lower()
    if re.search(r'\b(subscription|renewed|charged|billing|premium|ringtone|poly|polys|sms|msg|text)\b', t):
        if re.search(r'\b(reply|stop|call|www|http|cost|ppm|per msg|mobile|shortcode)\b', t) or re.search(r'\b\d{4,}\b', t):
            if not re.search(r'\b(hi|hello|dear|love|miss)\b', t):
                return SPAM
    if re.search(r'\b(free|complimentary)\b', t) and re.search(r'\b(msg|text|ringtone|chat|reply|call|www)\b', t) and re.search(r'\b(stop|reply|call|www|now)\b', t):
        return SPAM
    return ABSTAIN

def lf_spam_urgent_cash_landline(text):
    import re
    t = text.lower()
    if re.search(r'\b(urgent|hurry|act now|last chance)\b', t) and re.search(r'\b(cash|holiday|prize|bonus|award|collection|voucher|reward)\b', t):
        if re.search(r'\b09\d{7,9}\b', t) or re.search(r'\b(claim|collect|call)\b', t):
            return SPAM
    if re.search(r'\b(complimentary|free)\b', t) and re.search(r'\b(holiday|cash|voucher|reward)\b', t) and re.search(r'\b(urgent|collection|claim|call)\b', t):
        return SPAM
    return ABSTAIN



def lf_account_statement_scam(text):
    import re
    t = text.lower()
    features = 0
    if re.search(r'\bprivate\b', t):
        features += 1
    if re.search(r'\b(account statement|statement)\b', t):
        features += 1
    if re.search(r'\b(un-?redeemed|unredeemed|points?)\b', t):
        features += 1
    if re.search(r'\b(identifier code|expires)\b', t):
        features += 1
    if re.search(r'\bcall\b', t) and re.search(r'\b0\d{9,}\b|\b\d{8,}\b', t):
        features += 1
    if features >= 3:
        return SPAM
    return ABSTAIN

def lf_ringtone_download_offer(text):
    import re
    t = text.lower()
    content = re.search(r'\b(ringtone|ringtones|polyphonic|poly|tones|wallpaper|logo|game|games|video clip|camcorder|handset)\b', t)
    action = re.search(r'\b(text|txt|reply|download|collect|send|get)\b', t)
    cost = re.search(r'\b(\d{1,2}\s*p\b|ppm|p\.?\s*msg|per msg|per min|charges apply|\d{4,6})\b', t)
    if content and action and cost:
        return SPAM
    return ABSTAIN

def lf_casual_plan_confirm(text):
    import re
    t = text.lower()
    if re.search(r'\b(www|http|prize|cash|txt|urgent|stop|cost|ppm|p\.?msg|shortcode|po box|subscription|renewed|charged|billing|premium|ringtone|poly|download|unlimited|free msg|account statement|identifier code|expires)\b', t):
        return ABSTAIN
    if re.search(r'\b\d{7,}\b', t) or re.search(r'\b08\d{8,}\b', t):
        return ABSTAIN
    plan = re.search(r'\b(still on|going to|come (here|over|round)|meet (me|you|at)|at (seven|eight|nine|ten|\d{1,2}(:\d{2})?)|tonight|tomorrow|this (evening|afternoon|weekend)|pub|village|should i|are you|r u|u wanna|do you want to)\b', t)
    personal = re.search(r"\b(i|i'm|my|me|we|us|you|your|u|ur)\b", t)
    ask = ('?' in t) or re.search(r'\bok\b', t)
    if plan and personal and ask:
        if not re.search(r'\b(any time any network|unlimited|mins|texts|video phone|new video|handset|tariff)\b', t):
            return HAM
    if re.search(r'\b(ok|okay|thanx|thanks|cheers)\b', t) and len(t.split()) <= 8 and not re.search(r'\d{5,}', t):
        return HAM
    return ABSTAIN

def lf_placeholder_ham(text):
    import re
    t = text.lower()
    if not re.search(r'(&lt;#&gt;|&lt;|&gt;|<#>|\bgt\b|\blt\b)', t):
        return ABSTAIN
    if re.search(r'\b(www|http|prize|cash|txt|urgent|stop|cost|ppm|shortcode|po box|subscription|renewed|charged|billing|premium|ringtone|download|unlimited|free msg|account statement|identifier code|expires)\b', t):
        return ABSTAIN
    if re.search(r'\b\d{6,}\b', t):
        return ABSTAIN
    score = 0
    if re.search(r"\b(i|i'm|my|me|we|us|our)\b", t):
        score += 1
    if re.search(r'\b(you|your|u|ur)\b', t):
        score += 1
    if re.search(r'\b(just|got|get|come|going|know|think|like|want|need|ok|day|time|home|here|there)\b', t):
        score += 1
    if score >= 2:
        return HAM
    return ABSTAIN

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode, lf_personal_question, lf_link_invite, lf_personal_chat, lf_ok_ack, lf_spam_subscription_charge, lf_spam_urgent_cash_landline, lf_account_statement_scam, lf_ringtone_download_offer, lf_casual_plan_confirm, lf_placeholder_ham]
