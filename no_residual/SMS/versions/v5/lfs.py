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



def lf_net_promo_personal(text):
    import re
    if not isinstance(text, str):
        return ABSTAIN
    t = ' ' + text.lower() + ' '
    promo_terms = ['free', 'win', 'winner', 'prize', 'cash', 'claim', 'offer', 'subscribe', 'subscription', 'ringtone', 'per week', 'per msg', 'per min', 'opt out', 'opt-out', 'unsubscribe', 'voucher', 'discount', 'tsandcs', 't&c', '.com', '.co.uk', 'www.']
    promo_actions = ['txt', 'text', 'call now', 'reply', 'send', 'urgent', 'call 0', 'call 09']
    personal = ["i'm", 'i am', 'i just', "i can't", 'i cant', "i don't", 'i dont', 'i gotta', 'i wanna', 'i think', 'i feel', 'gonna', 'wanna', 'sorry', 'lol', 'haha', 'okay', 'ok', 'yeah', 'yup', 'nope', 'nah', 'hmm', 'oops', 'today', 'tomorrow', 'tonight', 'later', 'mum', 'dad', 'friend', 'tired', 'happy', 'sad', 'sleep', 'lunch', 'dinner', 'study']
    ps = 0
    for w in promo_terms:
        if w in t:
            ps += 1
    pa = 0
    for w in promo_actions:
        if w in t:
            pa += 1
    hs = 0
    for w in personal:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hs += 1
    has_digits = re.search(r'\d{3,}', t) is not None
    if ps >= 2 and pa >= 1 and hs <= 1:
        return SPAM
    if pa >= 2 and has_digits and hs == 0:
        return SPAM
    if hs >= 3 and ps == 0 and pa == 0:
        return HAM
    if hs >= 2 and ps == 0 and pa == 0 and len(t) < 95:
        return HAM
    return ABSTAIN

def lf_ham_discourse_particles(text):
    import re
    if not isinstance(text, str):
        return ABSTAIN
    t = text.lower()
    if len(t) > 200:
        return ABSTAIN
    if re.search(r'www\.|http|\.com|\.co\.uk', t):
        return ABSTAIN
    if re.search(r'\d{4,}', t):
        return ABSTAIN
    if re.search(r'\b(free|win|prize|cash|claim|offer|subscribe|subscription|call now|per msg|per week|opt.?out|unsubscribe)\b', t):
        return ABSTAIN
    if re.search(r'\b(txt|text)\b.{0,20}\b\d{4,6}\b', t):
        return ABSTAIN
    if re.search(r'\b(lah|lar|lor|leh|liao|meh|sia|la)\b', t):
        return HAM
    return ABSTAIN

def lf_ham_personal_question(text):
    import re
    if not isinstance(text, str):
        return ABSTAIN
    t = text.lower()
    if len(t) > 140:
        return ABSTAIN
    if re.search(r'\d{4,}', t):
        return ABSTAIN
    if re.search(r'www\.|http|\.com|\.co\.uk', t):
        return ABSTAIN
    if re.search(r'\b(free|win|winner|prize|cash|claim|offer|subscribe|subscription|voucher|bonus|reward|urgent|per msg|per week|opt.?out|unsubscribe)\b', t):
        return ABSTAIN
    if re.search(r'\b(txt|text)\b\s+(to\s+)?\d', t):
        return ABSTAIN
    if '?' in t and re.search(r'\b(u|you|ur|your|ya|we|us)\b', t):
        if re.search(r'\b(what|how|why|where|when|who|which|is|are|was|were|do|does|did|can|could|will|would|should|gonna|going|coming|ready|think|want|wanna|need|got|have|ok)\b', t):
            return HAM
    return ABSTAIN

def lf_ham_first_person_narrative(text):
    import re
    if not isinstance(text, str):
        return ABSTAIN
    t = text.lower().strip()
    if not t or len(t) > 170:
        return ABSTAIN
    if re.search(r'\d{4,}|\d{3,}p\b', t):
        return ABSTAIN
    if re.search(r'www\.|http|\.com|\.co\.uk', t):
        return ABSTAIN
    if re.search(r'\b(free|win|winner|prize|cash|claim|offer|subscribe|subscription|voucher|discount|bonus|reward|urgent|guaranteed|per msg|per week|per min|opt.?out|unsubscribe|tsandcs|t&c)\b', t):
        return ABSTAIN
    if re.search(r'\b(txt|text|send|reply|call)\b\s*(me\s*)?(to\s*)?\d', t):
        return ABSTAIN
    if re.search(r"^(i'm|im|i am|i've|ive|i just|i cant|i can't|i dont|i don't|i gotta|i wanna|i think|i feel|i tot|i dun|my)\b", t):
        return HAM
    if re.search(r"\b(i'm|i am|i just|i cant|i can't|i dont|i don't|i gotta|i wanna|i think|i feel|i tot|i dun)\b", t) and re.search(r"\b(today|tonight|tomorrow|now|later|home|work|school|tired|happy|sad|sleep|eat|lunch|dinner|study|studying|phone|msg|message|sorry|ok|okay|yeah|lol)\b|\?", t):
        return HAM
    return ABSTAIN



def lf_spam_promo_disclaimer(text):
    t = text.lower()
    import re
    if re.search(r'(brought to you by|not connected to|final attempt|2nd attempt|second attempt|customer service representative|valid \d+\s*hrs|from land line|landline)', t):
        return 1
    return -1

def lf_ham_social_plan(text):
    t = text.lower()
    social = ['bbq','barbecue','party','dinner','lunch','brunch','breakfast','coffee','drinks','meet up','meetup','hang out','chill','movie','watch','game','match','study','visit','come over','come along','bring','pick up','drop off','ride','tonight','tomorrow','weekend','saturday','sunday','friday','at mine','my place','your place','see you','join us']
    promo = ['free','prize','win','won','claim','offer','subscription','txt ','text to','call now','urgent','guaranteed','cash','£','$','ppm','p/msg','optout','msgrcvd','customer service','awarded','voucher','discount']
    pos = 0
    for w in social:
        if w in t:
            pos += 1
    neg = 0
    for w in promo:
        if w in t:
            neg += 1
    if neg == 0 and pos >= 2:
        return 0
    if neg == 0 and pos == 1 and len(t) < 80 and any(p in t for p in [' u ',' ur ',' you ',' i ',' my ',' we ',' me ']):
        return 0
    return -1

def lf_ham_reminder_request(text):
    t = text.lower()
    import re
    if re.search(r'\b(remember to|don.?t forget|dont forget|let me know|let us know|remind( me)?|ask \w+ about|tell (him|her|them|me)|pick up|bring (the|your|a)|don.?t be late|see you|meet (me|us) at)\b', t):
        if not re.search(r'\b(free|prize|won|claim|offer|txt|text to|call now|urgent|guaranteed|cash|ppm|optout|customer service)\b', t):
            return 0
    return -1



def lf_ham_social_question_coord(text):
    import re
    t = text.lower().strip()
    if len(t) < 5 or len(t) > 150:
        return -1
    if re.search(r'https?://|www\.|\.com|\.co\.uk', t):
        return -1
    if re.search(r'\b(win|prize|claim|voucher|offer|free|download|click|subscribe|unsubscribe|ringtone|members|promo|cost|ppm|premium|txt)\b', t):
        return -1
    if re.search(r'\d{5,}', t):
        return -1
    if re.search(r'\btext\s+[a-z0-9]{1,12}\s+(?:to|2)\s+\d{3,6}\b', t):
        return -1
    pat = r"\b(how are (you|u)|hows (u|you|things|it going)|what (are|r) (you|u) (doing|up to)|where (are|r) (you|u)|are (you|u) (coming|going|around|ok|alright|up for|in)|shall (i|we)|do (you|u) want|would (you|u) like|can (you|u) (make|come|meet|do|get)|did (you|u) (get|see|go|have)|let me know|text me when|ring me when|see you|see u|c u|any chance|fancy)\b"
    if re.search(pat, t):
        return 0
    return -1

def lf_ham_apology_humor(text):
    import re
    t = text.lower()
    if len(t) < 6 or len(t) > 180:
        return -1
    if re.search(r'https?://|www\.|\.com|\.co\.uk', t):
        return -1
    if re.search(r'\b(win|prize|claim|voucher|offer|free|download|click|subscribe|unsubscribe|ringtone|members|promo|cost|ppm|premium|stop to)\b', t):
        return -1
    if re.search(r'\d{5,}', t):
        return -1
    if re.search(r"\b(sorry|apologise|apologize|my fault|my bad|didnt mean|didn't mean|no offence|no offense|just kidding|kidding|joke|joking|meant to be|only joking|wind up|wind-up)\b", t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_ham_no_digit_private, lf_spam_paid_subscription, lf_ham_daily_personal, lf_ham_greeting_courtesy, lf_net_promo_personal, lf_ham_discourse_particles, lf_ham_personal_question, lf_ham_first_person_narrative, lf_spam_promo_disclaimer, lf_ham_social_plan, lf_ham_reminder_request, lf_ham_social_question_coord, lf_ham_apology_humor]
