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


def lf_spam_premium_rate(text):
    import re
    t = text.lower()
    if re.search(r'\b\d+\s*p\s*/\s*(min|msg|message|text|wk|week)\b', t):
        return 1
    if re.search(r'\b(p\s*/\s*(min|msg|message|text|wk|week)|ppm|premium rate|po box|pobox)\b', t):
        return 1
    if re.search(r'\b(090|087|084|070)\d{6,}\b', t) and re.search(r'\b(call|ring|text|reply|send|now|cost|charge|collect)\b', t):
        return 1
    if re.search(r'\b(text|reply|send|sms)\b[^.]{0,25}\b(to|now)\b[^.]{0,20}\d{4,}\b', t) and re.search(r'\b(cost|charge|p/|prize|free|win|offer|ringtone|quiz|collect)\b', t):
        return 1
    return -1

def lf_ham_conversational_short(text):
    import re
    t = text.lower()
    if len(t) > 170:
        return -1
    if re.search(r'\b(free|prize|win|winner|award|cash|claim|urgent|guaranteed|voucher|ringtone|quiz|subscribe|unsubscribe|opt out|stop|p/min|p/msg|ppm|po box|090|087)\b', t):
        return -1
    cues = re.findall(r'\b(ok|okay|k|yeah|yep|nope|no|yes|sure|fine|alright|lol|haha|hey|hi|hello|thanks|thank|sorry|please|pls|u|ur|you|i|im|ill|got|come|going|know|like|day|good|love|chat)\b', t)
    if len(cues) >= 2:
        return 0
    return -1

def lf_ham_placeholder_chat(text):
    import re
    t = text.lower()
    if '&lt;' not in t or '&gt;' not in t:
        return -1
    if re.search(r'\b(free|prize|win|winner|award|claim|urgent|guaranteed|voucher|ringtone|quiz|subscribe|opt out|stop|p/min|p/msg|ppm|090|087|call now|text to|reply to)\b', t):
        return -1
    cues = re.findall(r'\b(ok|we|u|ur|you|i|im|got|going|gonna|still|on|for|bus|ish|sent|bucks|nvm|actually|know|day|good|like|just)\b', t)
    if len(cues) >= 1:
        return 0
    return -1



def lf_spam_ringtone_gadget_offer(text):
    import re
    t = text.lower()
    strong = re.search(r'\b(ringtone|ringtones|handset|camcorder|polyphonic|wallpaper|logo|games?|unlimited|prize|win|winner|voucher|subscription)\b', t)
    action = re.search(r'\b(reply|txt|text|call|sms|send|download|order)\b', t)
    if strong and action:
        return 1
    if re.search(r'\bfree\b', t) and action and re.search(r'\b(msg|sms|txt|ringtone|offer|prize|win|download|subscription|popcorn|ticket)\b', t):
        return 1
    return -1

def lf_ham_short_ack_casual(text):
    import re
    t = text.lower().strip()
    if len(t) > 45:
        return -1
    if re.search(r'\b(free|win|prize|offer|claim|txt|reply|call now|subscribe|ringtone|sony|voucher)\b', t):
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    if re.search(r'\b(ok|okay|aight|yeah|yep|nope|nah|lol|haha|hehe|lor|lah)\b', t):
        return 0
    return -1

def lf_ham_everyday_logistics(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|claim|win|winner|offer|subscribe|ringtone|voucher|txt|reply|call now|unlimited|promo)\b', t):
        return -1
    if re.search(r'\d{5,}', t):
        return -1
    daily = re.search(r'\b(pizza|food|hungry|egg|eggs|bowls?|shelf|dinner|lunch|breakfast|cook|cooking|eat|eating|mum|mom|dad|shop|market|buy|bought)\b', t)
    chat = re.search(r'\b(i|me|my|we|you|your|wanna|just|some|bit|there|only|left|check)\b', t)
    if daily and chat:
        return 0
    return -1

def lf_ham_contact_number_request(text):
    import re
    t = text.lower()
    if re.search(r'\d{5,}', t):
        return -1
    if re.search(r'\b(prize|free|win|winner|claim|offer|subscribe|ringtone|voucher|premium|reply|call now|unlimited|msg)\b', t):
        return -1
    if re.search(r'\b(my number|this is my number|phone number|new number|send me|text me|drop me a text|ring me|address)\b', t):
        if re.search(r'\b(i|me|my|you|your|we|pls|please|when|bored|working)\b', t):
            return 0
    return -1



def lf_ham_html_entity_placeholder(text):
    import re
    t = text.lower()
    if ('&lt;#&gt;' in t) or ('<#>' in t) or ('&lt;' in t and '&gt;' in t):
        if re.search(r'(free|prize|win|winner|claim|award|ringtone|premium|subscribe|subscription|voucher|offer|download|http|www|txt|mms|poly|\d{7,})', t):
            return -1
        return HAM
    if ('&amp;' in t) and re.search(r'(watching|listening|temple|church|cartoon|film|music|friend|love)', t):
        return HAM
    return -1

def lf_ham_slang_shorthand_net(text):
    import re
    t = text.lower()
    if len(t) < 12 or len(t) > 220:
        return -1
    if re.search(r'(http|www|\.com|free|prize|win|winner|claim|award|ringtone|premium|subscribe|subscription|voucher|offer|download|txt|mms|poly|\d{5,}|£|\$)', t):
        return -1
    slang = ['gud', 'da', 'u', 'ur', 'pls', 'plz', 'thx', 'thanx', 'aftr', 'b4', '2moro', '2day', 'luv', 'xx', 'kinda', 'gonna', 'wanna', 'aight', 'ya', 'yeah', 'nite', 'evng', 'msg', 'cum', 'wana', 'dun', 'coz', 'cos']
    hits = 0
    for w in slang:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 2:
        return HAM
    return -1

def lf_ham_apology_relationship(text):
    import re
    t = text.lower()
    if len(t) < 25:
        return -1
    if re.search(r'\b(prize|winner|win|claim|award|ringtone|premium|subscribe|subscription|voucher|offer|download|txt|mms|poly)\b', t):
        return -1
    if re.search(r'(http|www|\.com|\d{6,})', t):
        return -1
    apology = ['sorry', 'apolog', 'forgive', "didn't mean", 'didnt mean', 'my fault', 'feel bad', 'i feel', "you don't understand", 'you dont understand', 'upset', 'cry', 'crying', 'mad at', 'hurt', 'miss you', 'love you', 'pushing me', 'over the edge', 'tears']
    hits = 0
    for w in apology:
        if w in t:
            hits += 1
    if hits >= 2:
        return HAM
    if hits >= 1 and re.search(r'\b(i|you|we|my|your)\b', t) and len(t) >= 60:
        return HAM
    return -1



def lf_spam_commercial_disclosure(text):
    t = text.lower()
    a = ['brought to you by', 'not connected to', 'premium rate', 'subscription', 'subscribe', 'unsubscribe', 'opt out', 'charged', 'charge', 'per min', '/min', 'shortcode', 'operator']
    n = sum(1 for w in a if w in t)
    if 'brought to you by' in t and ('ltd' in t or 'not connected' in t):
        return 1
    if n >= 2:
        return 1
    return -1

def lf_ham_personal_logistics_place(text):
    t = text.lower()
    if any(w in t for w in ['www', 'http', 'prize', 'free', 'txt', 'text', 'call', 'msg', 'subscription', 'ringtone', 'claim', 'offer', '£', '$', '090']):
        return -1
    if any(ch.isdigit() for ch in t):
        return -1
    cues = ['waiting', 'pick you', 'pick up', 'address', 'table', 'outside', 'by the', 'at the', 'weekend', 'tonight', 'tomorrow', 'later', 'here', 'there']
    n = sum(1 for w in cues if w in t)
    if n >= 2 and (' i ' in ' ' + t + ' ' or "i'm" in t or ' you ' in ' ' + t + ' ' or ' we ' in ' ' + t + ' '):
        return 0
    return -1

def lf_ham_casual_imperative_advice(text):
    t = text.lower()
    promo = ['prize', 'free', 'txt', 'text', 'call', 'msg', 'subscription', 'ringtone', 'win', 'claim', 'offer', 'rate', 'www', 'http', '£', '$', '090']
    if any(w in t for w in promo):
        return -1
    cues = ['dont', "don't", 'just ', 'go to', 'asked', ' ask', 'let ', 'keep ', 'put ', 'show ', 'make sure', 'try ']
    n = sum(1 for w in cues if w in t)
    if n >= 2 and (' you ' in ' ' + t + ' ' or ' i ' in ' ' + t + ' ' or ' me ' in ' ' + t + ' '):
        return 0
    return -1

def lf_ham_casual_greeting_tc(text):
    t = text.lower()
    if any(w in t for w in ['www', 'http', 'prize', 'free', 'txt', 'call', 'subscription', 'ringtone', 'claim', 'offer', '£', '$', '090']):
        return -1
    greetings = ['gud mrng', 'gud morning', 'gud nite', 'gud night', 'good morning', 'good night', 'have a nice day', 'hav a nice day', 'take care', ' tc ', ' gn ', ' gm ']
    if any(g in ' ' + t + ' ' for g in greetings):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_spam_premium_rate, lf_ham_conversational_short, lf_ham_placeholder_chat, lf_spam_ringtone_gadget_offer, lf_ham_short_ack_casual, lf_ham_everyday_logistics, lf_ham_contact_number_request, lf_ham_html_entity_placeholder, lf_ham_slang_shorthand_net, lf_ham_apology_relationship, lf_spam_commercial_disclosure, lf_ham_personal_logistics_place, lf_ham_casual_imperative_advice, lf_ham_casual_greeting_tc]
