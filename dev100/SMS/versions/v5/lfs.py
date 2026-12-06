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



def lf_spam_cost_action(text):
    import re
    t = text.lower()
    cost = re.search(r"(?:cost|costs|p/min|per\s*min|£\s*\d+|\d+\s*p\b|\d+p/min)", t)
    action = re.search(r"\b(?:text|txt|call|ring|dial|reply|send|sms)\b", t)
    if cost and action and re.search(r"\d", t):
        return 1
    return -1

def lf_ham_apology_soft(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:free|win|prize|ringtone|txt|text|call|cost|reply|subscribe|stop|msg|offer|claim|urgent|promo|discount|cash|voucher|code|p/min|per min)\b", t):
        return -1
    if re.search(r"\b\d{5,}\b", t):
        return -1
    if re.search(r"\b(?:sorry|apolog\w*|my bad|oops|nvm|never mind|no worries|its ok|it's ok)\b", t):
        return 0
    return -1

def lf_ham_typo_chat(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:free|win|prize|ringtone|txt|text|call|cost|reply|subscribe|stop|msg|offer|claim|urgent|promo|discount|cash|voucher|code|p/min|per min)\b", t):
        return -1
    if re.search(r"\b\d{5,}\b", t):
        return -1
    markers = re.findall(r"\b(?:gud|mah|lol|haha|hehe|gonna|wanna|kinda|sorta|pls|plz|thanx|thx|u|ur|im|ive|dont|cant|wont|ya|yea|yep|nope|okie|oki)\b", t)
    if len(markers) >= 2:
        return 0
    return -1

def lf_ham_plan_question(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:free|win|prize|ringtone|txt|text|call|cost|p/min|per min|subscribe|claim|voucher|discount|urgent|promo|msg)\b", t):
        return -1
    if re.search(r"\b\d{5,}\b", t):
        return -1
    pron = re.search(r"\b(?:i|i'm|i'll|we|we're|you|u|ur|your)\b", t)
    plan = re.search(r"\b(?:going|gonna|come|coming|meet|pick|bring|wait|ready|around|home|work|tonight|tomorrow|later|now|up|back)\b", t)
    if pron and plan and ('?' in t or re.search(r"\b(?:can|could|do|are|will|shall|should|want)\b", t)):
        return 0
    return -1



def lf_ham_casual_greeting(text):
    import re
    t = text.lower()
    if not re.search(r"\b(hey|hi|hello|yo|hiya|sup|whats up|what's up)\b", t):
        return -1
    if re.search(r"\b(free|win|won|prize|claim|subscribe|offer|ringtone|urgent|guarantee|cash|award|voucher|discount|www|http|reply|stop|txt)\b", t):
        return -1
    if len(t) <= 140 and re.search(r"\b(how are|you ok|u ok|what|when|where|lol|haha|mate|dude|ya|yeah|sorry|see you|meet|come|going|doing)\b", t):
        return 0
    if len(t) <= 60 and '?' not in t:
        return 0
    return -1

def lf_ham_typo_relational(text):
    import re
    t = text.lower()
    if re.search(r"\b(free|prize|claim|subscribe|offer|ringtone|www|http|urgent|txt now|call now|cash|win|voucher|discount)\b", t):
        return -1
    typos = len(re.findall(r"\b(u|ur|urs|k|kk|gud|ya|pls|plz|dun|dont|wanna|gonna|luv|thx|thnx|msg|msgs|aftr|bt)\b", t))
    rel = len(re.findall(r"\b(sorry|thanks|thank|love|miss|wait|ok|okay|lol|haha|please|hope|fine|sure|yes|see|meet|come)\b", t))
    if typos >= 3:
        return 0
    if typos >= 2 and rel >= 1:
        return 0
    return -1

def lf_ham_personal_future_plan(text):
    import re
    t = text.lower()
    if re.search(r"\b(free|prize|claim|win|txt|subscribe|offer|ringtone|www|http|call now|cash|voucher|discount)\b", t):
        return -1
    pat = re.compile(r"\b(i'?ll|i will|i'm gonna|im gonna|we'?ll|gonna|going to|will be|see you|see ya|pick you up|pick me up|pick it up|pick up|meet you|come over|drop by|be there|be back|catch you)\b")
    hits = len(pat.findall(t))
    if hits >= 1 and re.search(r"\b(tomorrow|tonight|later|soon|after|before|min|mins|hour|hrs|\d{1,2})\b", t):
        return 0
    if hits >= 2:
        return 0
    return -1



def lf_ham_ack_agreement(text):
    import re
    t = text.strip().lower()
    if len(t) > 40:
        return -1
    if re.search(r'\b(free|win|prize|claim|subscribe|ringtone|txt|offer|discount|buy|reply stop|unsubscribe)\b', t):
        return -1
    if re.search(r'\d{4,}', t) or 'http' in t or 'www.' in t:
        return -1
    if re.search(r'\b(ok|okay|sure|alright|fine|yup|yeah|yep|cool|great|nice|k)\b', t):
        return 0
    return -1

def lf_ham_moral_quote_net(text):
    import re
    t = ' ' + text.lower() + ' '
    pos = ['life','people','friend','love','heart','smile','happy','together','family','care','help','truth','dream','hope','kind','good','true','best','joy','peace','special','remain']
    neg = ['free','win','prize','claim','subscribe','ringtone','offer','discount','buy now','call now','txt','reply','cash','voucher','guaranteed','urgent','limited','selected','congratulations','award','bonus','cost','charge','rate']
    p = 0
    for w in pos:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            p += 1
    n = 0
    for w in neg:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            n += 1
    if p >= 2 and n == 0 and not re.search(r'\d{4,}', t):
        if 'http' not in t and 'www.' not in t:
            return 0
    return -1

def lf_ham_html_placeholder(text):
    t = text.lower()
    if '&lt;' in t or '&gt;' in t or '&amp;' in t or '&#' in t:
        return 0
    return -1

def lf_ham_colloquial_particle(text):
    import re
    t = text.lower()
    if re.search(r'\b(lor|lah|leh|liao|sial|liow|kan)\b', t):
        if not re.search(r'\b(free|win|prize|claim|subscribe|ringtone|txt|offer|discount)\b', t):
            return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_spam_long_promo_digits, lf_ham_personal_chat, lf_ham_short_ack, lf_spam_cost_action, lf_ham_apology_soft, lf_ham_typo_chat, lf_ham_plan_question, lf_ham_casual_greeting, lf_ham_typo_relational, lf_ham_personal_future_plan, lf_ham_ack_agreement, lf_ham_moral_quote_net, lf_ham_html_placeholder, lf_ham_colloquial_particle]
