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


def lf_spam_numeric_push(text):
    import re
    t = text.lower()
    if len(t) < 40:
        return -1
    runs = re.findall(r'\d+', t)
    if not runs:
        return -1
    digits = 0
    for r in runs:
        digits += len(r)
    longruns = 0
    for r in runs:
        if len(r) >= 4:
            longruns += 1
    if not re.search(r'\b(txt|text|send|reply|call|stop|win|free|prize|cash|claim|urgent|cost|mobile|sms|holiday)\b', t):
        return -1
    if longruns >= 1 and digits >= 8:
        return 1
    if longruns >= 2 and digits >= 6:
        return 1
    return -1

def lf_ham_personal_chat(text):
    import re
    t = text.lower()
    if len(t) < 8 or len(t) > 160:
        return -1
    if re.search(r'www\.|http|txt|send stop|reply stop|prize|voucher|ringtone|ppm|po box|16\+|call 09|0870|0871|\bwin\b|\bwon\b|\bcash\b|\bclaim\b|free msg|cost', t):
        return -1
    strong = ("i'm", 'i am', "i'll", "i've", 'gonna', 'wanna', 'dunno', 'i cant')
    weak = ('lol', 'haha', 'mate', 'cheers', 'sorry', 'pls', 'coz', 'lor', 'u r', 'r u', 'my mum', 'my dad', 'see u', 'see you', 'on my way', 'sorted', 'reckon')
    h = 0
    for w in strong:
        if w in t:
            h += 1
    if h == 0:
        return -1
    wk = 0
    for w in weak:
        if w in t:
            wk += 1
    if h >= 2 or wk >= 1 or len(t) < 100:
        return 0
    return -1

def lf_ham_plan_question(text):
    import re
    t = text.lower()
    if len(t) < 10 or len(t) > 140:
        return -1
    if re.search(r'www\.|http|txt|send stop|prize|voucher|ringtone|ppm|po box|16\+|call 09|\bwin\b|\bcash\b|\bclaim\b|unsubscribe|cost', t):
        return -1
    d = 0
    for c in t:
        if c.isdigit():
            d += 1
    if d > 6:
        return -1
    if '?' not in t:
        return -1
    if not re.search(r'\b(r u|are you|can you|do you|did you|will you|shall|where|what time|when|meet|coming|pick|bring|bus|tonight|tomorrow)\b', t):
        return -1
    return 0

def lf_spam_premium_reply(text):
    import re
    t = text.lower()
    score = 0
    if re.search(r'\b(send|txt|text|reply)\b[^a-z0-9]{0,15}\d{4,6}\b', t):
        score += 2
    if re.search(r'\d{2,3}\s?p\b|ppm|p/min|per msg|cost|charg', t):
        score += 1
    if re.search(r'\b(stop|unsubscribe)\b', t):
        score += 1
    if re.search(r'\b(po box|t&cs|tsandcs|terms|16\+|18\+|sae)\b', t):
        score += 1
    if re.search(r'\b(win|prize|cash|free|voucher|holiday|ringtone|reward)\b', t):
        score += 1
    if score >= 3:
        return 1
    return -1

def lf_ham_ack_ping(text):
    import re
    t = text.strip().lower()
    t = re.sub(r'[^a-z ]', ' ', t)
    t = re.sub(r' +', ' ', t).strip()
    if not t or len(t) > 18:
        return -1
    if re.fullmatch(r'(ok+|k|okay|okie|kk|yeah|yep|yup|ya|sure|alright|aight|fine|np|cool|lol|haha|hi|hey|hello|thanks|thx|ty|good|great|nice|no|nope|yes|night|morning|bye|ok lor|ok la|ok le)', t):
        return 0
    return -1



def lf_ham_multi_question_personal(text):
    t = text.lower()
    if t.count('?') >= 2:
        import re
        if re.search(r'\b(you|u|me|my|your|we|i)\b', t) and not re.search(r'(www|http|\.com|free|win|prize|ringtone|subscribe|\b\d{4,}\b)', t):
            return 0
    return -1

def lf_spam_url_promo(text):
    t = text.lower()
    import re
    if re.search(r'(www\.|http://|https://|\.com\b|\.net\b|\.co\.uk\b)', t):
        if re.search(r'\b(click|log ?on|log ?into|download|free|win|prize|ringtone|tones|wallpaper|game|voucher|offer|surprise|awaiting|subscribe|visit)\b', t):
            return 1
    return -1

def lf_ham_apology_personal(text):
    t = text.lower()
    if any(w in t for w in ['sorry','apolog','my bad','forgive','didnt mean','my fault']):
        import re
        if re.search(r'\b(i|me|my|you|u|we)\b', t) and not re.search(r'(www|http|\.com|free|win|prize|ringtone|subscribe|\b\d{4,}\b)', t):
            return 0
    return -1

def lf_spam_shortcode_charge(text):
    t = text.lower()
    import re
    if re.search(r'\b(text|txt|send|reply|sms|wap|call)\b[^.!?]{0,25}\b\d{4,6}\b', t):
        return 1
    if re.search(r'(charges apply|per msg|per message|gprs|network charges|standard rates|premium rate|subscription charge|billed)', t):
        return 1
    return -1

def lf_ham_affection_net(text):
    t = text.lower()
    import re
    personal = ['love','miss','sweetie','babe','honey','darling','happy','smile','kiss','hug','dear','sweetheart','beautiful','cuddle','thinking of you','caring','friend']
    promo = ['free','win','prize','ringtone','tones','www','http','click','download','subscribe','offer','txt','wap','voucher','cash','reward','gift','urgent','guaranteed']
    p = sum(1 for w in personal if re.search(r'\b' + re.escape(w) + r'\b', t))
    q = sum(1 for w in promo if re.search(r'\b' + re.escape(w) + r'\b', t))
    if p >= 2 and q == 0:
        return 0
    return -1



def lf_ham_lexicon_balance_personal(text):
    import re
    t = ' ' + text.lower() + ' '
    personal = [' i ', ' me ', ' my ', ' you ', ' your ', ' u ', ' we ', ' our ', ' us ', ' know ', ' got ', ' come ', ' going ', ' wanna ', ' gonna ', ' ok ', ' yeah ', ' hey ', ' thanks ', ' sorry ', ' lol ', ' haha ', ' tonight ', ' tomorrow ', ' later ', ' home ', ' work ', ' mum ', ' dad ', ' friend ', ' good ', ' nice ', ' love ', ' miss ']
    promo = [' free ', ' win ', ' won ', ' prize ', ' cash ', ' claim ', ' call ', ' text ', ' txt ', ' reply ', ' send ', ' click ', ' http ', ' www.', '.com', ' offer ', ' deal ', ' buy ', ' order ', ' ringtone ', ' download ', ' premium ', ' urgent ', ' guaranteed ', ' bonus ', ' promo ', ' charge ', ' billed ']
    spam_guard = False
    if re.search(r'\b09\d{8,}\b', t):
        spam_guard = True
    if re.search(r'\d+\s*p\s*/\s*(?:msg|message)', t):
        spam_guard = True
    if re.search(r'\b(?:prem|premium)\s*(?:rate|msg|message|subscription)\b', t):
        spam_guard = True
    if re.search(r'\b(?:txt|text|chat|send)\s+(?:to|now)\s+\d{4,}\b', t):
        spam_guard = True
    if re.search(r'\b(?:www\.|https?://)', t):
        spam_guard = True
    if re.search(r'\b(?:subscription|shortcode|short code)\b', t):
        spam_guard = True
    if spam_guard:
        return -1
    score = 0
    hits = 0
    for w in personal:
        c = t.count(w)
        if c:
            score += c
            hits += c
    for w in promo:
        c = t.count(w)
        if c:
            score -= 2 * c
    if hits >= 2 and score > 0:
        return 0
    return -1

def lf_ham_placeholder_ltgt(text):
    import re
    t = text.lower()
    if '&lt;' in t and '&gt;' in t:
        if re.search(r'www\.|http|free|txt|reply|subscribe', t):
            return -1
        return 0
    return -1

def lf_spam_media_download(text):
    import re
    t = text.lower()
    if not re.search(r'\b(ringtone|wallpaper|logo|game|poly|download|tone|pic|picture|video|animation|screensaver)\b', t):
        return -1
    if re.search(r'\b(free|reply|text|send|click|get|order|buy|premium|exclusive|hot|new)\b', t):
        return 1
    return -1

def lf_ham_plan_social(text):
    import re
    t = text.lower()
    if re.search(r'http|www\.', t):
        return -1
    if re.search(r'\b(free|win|won|prize|cash|claim|txt|text|reply|subscribe|ringtone|download|click|premium|urgent)\b', t):
        return -1
    pats = [r'\bstill on\b', r'\bcome by\b', r'\bcome over\b', r'\bsee you\b', r'\bmeet (up|you|me)\b', r'\bpick (you|me) up\b', r'\bon my way\b', r'\bwhat time\b', r'\bare you (coming|going)\b', r'\bwe (should|can|could|going to)\b', r'\bdo you want to\b', r'\bhow about\b']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_spam_fake_intro(text):
    import re
    t = text.lower()
    pats = [r'guess who', r'first time i (created|made|set up)', r'want to be your friend', r'read all i wrote', r'waiting for your (opinions|reply|response)', r'created a web page', r'check out my (page|profile|site)']
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_ham_short_casual_no_commercial(text):
    import re
    t = text.lower().strip()
    if len(t) > 65 or len(t.split()) > 12:
        return -1
    if re.search(r'(https?://|www\.|\.com|\.net|£|\$|\d{3,}|\bprize\b|\bclaim\b|\bwin\b|\bfree\b|\bclick\b|\bcall\b|\bring\b|\btext\b|\bsms\b|\bmin\b|\bppm\b|\bcharge\b|\bsubscribe\b|\bunsubscribe\b)', t):
        return -1
    if re.search(r'\b(ok|okay|just|like|thanks|thank|thx|good|great|nice|cool|fine|lol|haha|dont|don.t|got|come|need|want|you|ur|i|me|my|we)\b', t):
        return 0
    return -1

def lf_ham_casual_ack_short(text):
    import re
    t = text.lower().strip()
    if len(t) > 85:
        return -1
    if re.search(r'(https?://|www\.|\.com|\.net|£|\$|\bfree\b|\bwin\b|\bprize\b|\bclaim\b|\bclick\b|\bcall now\b|\bring\b|\btext\b.*\bto\b|\b\d{5,}\b|\bppm\b|\bmin\b)', t):
        return -1
    if re.search(r'\b(ok|okay|k|thanx|thanks|thx|take care|be careful|no wahala|dont|don.t|just|like|got|come|need)\b', t) and re.search(r'\b(i|me|my|you|your|ur|we|us|he|she|they|it)\b', t):
        return 0
    return -1

def lf_spam_adult_ring_cost(text):
    import re
    t = text.lower()
    if not re.search(r'(\bsex\b|\bsexy\b|\bexplicit\b|\badult\b|\bbabe\b|\bbabes\b|\bhorny\b|hot girls|18\+|\bxxx\b)', t):
        return -1
    if re.search(r'(\bring\b|\bcall\b|\btext\b|\bsms\b|\bwww\.|\.net|\.com|\bcosts?\b|\b\d{2,}p\b|\bp/min\b|\bper min\b|\b\d{5,}\b)', t):
        return 1
    return -1

def lf_ham_casual_particles(text):
    import re
    t = text.lower().strip()
    if len(t) > 140:
        return -1
    if re.search(r'(https?://|www\.|\.com|\.net|£|\$|\bprize\b|\bclaim\b|\bwin\b|\bfree\b|\bclick\b|\bcall now\b|\bring\b|\b\d{5,}\b|\bppm\b|\bmin\b)', t):
        return -1
    if re.search(r'\b(lor|lah|leh|da|gud|wahala|sian|liao|mah)\b', t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_spam_numeric_push, lf_ham_personal_chat, lf_ham_plan_question, lf_spam_premium_reply, lf_ham_ack_ping, lf_ham_multi_question_personal, lf_spam_url_promo, lf_ham_apology_personal, lf_spam_shortcode_charge, lf_ham_affection_net, lf_ham_lexicon_balance_personal, lf_ham_placeholder_ltgt, lf_spam_media_download, lf_ham_plan_social, lf_spam_fake_intro, lf_ham_short_casual_no_commercial, lf_ham_casual_ack_short, lf_spam_adult_ring_cost, lf_ham_casual_particles]
