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


def lf_premium_shortcode_spam(text):
    import re
    t = text.lower()
    digits = len(re.findall(r"[0-9]", t))
    if digits < 5:
        return -1
    action = re.search(r"\b(send|reply|txt|text|call|click|visit|go|join)\b", t)
    if not action:
        return -1
    cost = re.search(r"(150p|ppm|per msg|t&cs|tsandcs|16\+|po box|\b8[0-9]{4}\b|\b09[0-9]{8}\b|\b87[0-9]{3}\b|cost|charge|premium)", t)
    if cost:
        return 1
    if digits >= 12:
        return 1
    return -1

def lf_logistics_question_ham(text):
    import re
    t = text.lower()
    if len(t) > 170:
        return -1
    if re.search(r"(www|http|\.com|txt|sms|win|cash|prize|ringtone|po box|t&cs|150p|stop to|subscribe|claim)", t):
        return -1
    if re.search(r"\b(are we|r we|are you|r u|shall we|going|come|coming|pick|meet|address|bus|train|tomorrow|tonight|later|what time|where|how about)\b", t):
        if "?" in t or re.search(r"\b(can|could|will|would|should|do|did|you|we)\b", t):
            return 0
    return -1

def lf_chatty_balance_ham(text):
    t = " " + text.lower() + " "
    if len(t) > 200:
        return -1
    promo = ("win", "cash", "prize", "free", "ringtone", "www", "http", "po box", "16+", "150p", "ppm", "t&cs", "stop to", "subscri", "claim", "urgent", "congrat", "txt to", "reply yes", "wallpaper", "download", "offer")
    for w in promo:
        if w in t:
            return -1
    friendly = ("i'm", "i'll", "i've", "i'd", " you ", " we ", " my ", " me ", "just", "know", "got", "like", "come", "going", "sorry", "ok", "good", "think", "want", "need", "see", "say", "tell", "text me", "call me", "later", "today", "tomorrow")
    hits = 0
    for w in friendly:
        if w in t:
            hits += 1
    if hits >= 3:
        return 0
    return -1

def lf_link_invite_spam(text):
    import re
    t = text.lower()
    if not re.search(r"(www\.|http|\.com|\.ac/|link)", t):
        return -1
    if re.search(r"\b(reply|click|send|text|join|invit|friend|download|free|ringtone|wallpaper|game|win|prize|chat)\b", t):
        return 1
    return -1

def lf_ack_short_ham(text):
    import re
    t = re.sub(r"[^a-z ]", " ", text.lower())
    words = t.split()
    if not words or len(words) > 4:
        return -1
    allow = ("ok", "okay", "k", "kk", "lol", "yeah", "yes", "no", "yep", "nope", "sure", "alright", "fine", "np", "lor", "can", "haha", "ha", "oh", "hm", "hmm", "cool", "nice", "thanks", "thx", "cya", "bye", "la")
    for w in words:
        if w not in allow:
            return -1
    return 0



def lf_first_person_state_ham(text):
    import re
    t = text.lower()
    if re.search(r'www\.|http|free|prize|winner|claim|ringtone|voucher|reward|urgent|offer|billing|charged|renewed|shortcode|premium|chat now|call now|text now|txt now|18\+', t):
        return -1
    if re.search(r'\b\d{6,}\b', t):
        return -1
    if re.search(r"\b(i'm|im|i am|i was|i feel|i think|i know|i hope|i wish|i just|i got|i have|i've|i'll|i can't|i cant|i don't|i dont|i didn't|i didnt|i love|i like|i miss|i need|i want|i wanna|i sent|i told|i gave|i forgot|i remember|i wonder|i guess)\b", t):
        return 0
    return -1

def lf_personal_net_balance_ham(text):
    import re
    t = text.lower()
    if re.search(r'www\.|http|free|prize|winner|claim|ringtone|voucher|reward|urgent|offer|billing|charged|renewed|shortcode|premium|18\+|txt now|text now|call now|chat now', t):
        return -1
    if re.search(r'\b\d{6,}\b', t):
        return -1
    casual = ['i', 'im', 'ill', 'ive', 'were', 'gonna', 'wanna', 'got', 'ok', 'okay', 'yeah', 'yep', 'da', 'know', 'like', 'love', 'sorry', 'thanks', 'please', 'mate', 'lol', 'haha', 'home', 'work', 'later', 'tonight', 'tomorrow', 'meet', 'come', 'pick', 'bring', 'we']
    count = 0
    for w in casual:
        if re.search(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', t):
            count += 1
    if count >= 2:
        return 0
    return -1

def lf_premium_chatline_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\b(chat now|call me now|call now|text now|txt now|wanna chat|wanna meet|cum over|come over|u alone|you alone|feel lonely|lonely|hook up|hookup)\b', t):
        return -1
    if re.search(r'\b\d{7,}\b|\d[\d\s]{8,}\d', t) or (re.search(r'\b(calls?|premium|min)\b', t) and re.search(r'\d', t)):
        return 1
    return -1

def lf_placeholder_convo_ham(text):
    import re
    t = text.lower()
    if '&lt;#&gt;' not in t and '<#>' not in t:
        return -1
    if re.search(r'www\.|http|free|prize|winner|claim|ringtone|voucher|reward|urgent|offer|billing|charged|renewed', t):
        return -1
    if re.search(r'\b\d{6,}\b', t):
        return -1
    if re.search(r"\b(ok|okay|got|gonna|wanna|yeah|yep|nah|da|i'm|im|i'll|ill|we're|were|know|like|come|meet|home|work|later|tonight|tomorrow|sorry|thanks|please|see)\b", t):
        return 0
    return -1



def lf_promo_url_spam(text):
    import re
    t = text.lower()
    if not re.search(r'www\.|https?://|\.co\.uk|\.net\b|\.com\b', t):
        return -1
    promo = ['free', 'win', 'prize', 'cash', 'claim', 'voucher', 'offer', 'ringtone', 'babe', 'choose', 'sex', 'txt', 'reply', 'subscribe', 'poly']
    hits = sum(1 for w in promo if w in t)
    if hits >= 2:
        return 1
    if hits >= 1 and re.search(r'www\.|https?://', t):
        return 1
    return -1

def lf_casual_chat_balance_ham(text):
    import re
    t = ' ' + text.lower() + ' '
    if len(text) > 170:
        return -1
    casual = [' u ', ' ur ', ' ya ', ' dude', ' lol', ' haha', ' gonna', ' wanna', ' kinda', ' mate', ' cheers', ' yeah', ' nope', ' gt ', ' lt ', ' ok ', ' oh ', ' hey', ' c u ', ' see u', ' gtg', ' brb', ' l8r', ' cya', ' ttyl', ' np ', ' gud ', ' lor ', ' leh', ' shiok', ' alamak']
    spammy = ['www', 'http', 'free', 'win', 'prize', 'cash', 'claim', 'award', 'voucher', 'ringtone', 'babe', 'sex', 'premium', 'billing', 'charged', 'urgent', 'guarantee', 'offer', 'subscribe', 'txt ', '£', '$', '€']
    ch = sum(1 for w in casual if w in t)
    sh = sum(1 for w in spammy if w in t)
    if re.search(r'\b09\d{8,}\b', t) or re.search(r'\d{1,3}\s*/\s*min', t) or 'ppm' in t or 'p/min' in t:
        return -1
    if re.search(r'\b(secret\s+admirer|wanna\s+cum)\b', t):
        return -1
    if sh >= 2:
        return -1
    if sh == 1 and ch < 3:
        return -1
    if ch >= 2:
        return 0
    return -1

def lf_short_casual_reply_ham(text):
    import re
    t = text.strip().lower()
    if len(t) > 40:
        return -1
    if re.search(r'www\.|https?://|\d{4,}|\bwin\b|\bprize\b|\bcash\b|claim|voucher|ringtone|\bfree\b|txt|text|reply|subscribe|urgent', t):
        return -1
    tokens = ['c u', 'see u', 'see ya', 'gtg', 'brb', 'l8r', 'cya', 'ttyl', 'np', 'no probs', 'no problem', 'cool', 'sure thing', 'cheers', 'yeah', 'yep', 'nope', 'gud', 'nice one', 'ok lor', 'okok', 'haha', 'lol', 'hehe', 'wah', 'shiok']
    if any(w in t for w in tokens):
        return 0
    return -1

def lf_arrangement_question_ham(text):
    import re
    t = text.lower()
    if len(text) > 130:
        return -1
    if re.search(r'www\.|https?://|billing|charged|renewed|premium|subscribe|prize|\bwin\b|\bcash\b|voucher|ringtone|txt |urgent|claim', t):
        return -1
    cues = ['is that ok', 'is it ok', 'what time', 'how much', 'where shall', 'meet u', 'meet you', 'see u at', 'c u at', 'get in', 'tickets', 'free tonight', 'u free', 'you free', 'what about']
    if any(w in t for w in cues):
        if '?' in text or 'ok' in t or 'then' in t:
            return 0
    return -1



def lf_personal_question_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|win|winner|prize|claim|cash|voucher|ringtone|premium|subscribe|prem|scam|18\+|sex|adult|txt|text\s+\d|call\s+\d|www\.|http|\.com|urgent|ppm|per\s+min)\b', t):
        return -1
    if re.search(r'\d{3,}', t):
        return -1
    if not re.search(r'\b(you|u|your|ur|we|us|me|my|i|he|she|they)\b', t):
        return -1
    if '?' in text or re.search(r'\b(what|how|why|where|who|when|did|are|is|can|could|will|would|do|does|should)\b', t):
        return 0
    return -1

def lf_personal_got_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|win|winner|prize|claim|cash|voucher|ringtone|premium|subscribe|prem|scam|18\+|sex|adult|txt|text\s+\d|call\s+\d|www\.|http|\.com|urgent|ppm|per\s+min)\b', t):
        return -1
    if re.search(r'\d{3,}', t):
        return -1
    if re.search(r'\b(i|we)\s+got\b|\bgot\s+(my|your|a|the|back|home|arrested|caught|new|this|it)\b|\bguess\s+who\b', t):
        return 0
    return -1



def lf_adult_premium_call_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\b(sex|sexy|babe|babes|explicit|horny|naughty|xxx|adult)\b', t):
        return -1
    contact = re.search(r'\b(ring|call|text|txt|reply|msg|phone)\b', t)
    paid = re.search(r'(p/min|ppm|per min|prem|premium|subscription|costs?|\d+p|min\b)', t)
    if contact and paid:
        return 1
    return -1

def lf_ringtone_reply_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\b(ringtone|realtone|real tone|polyphonic|tone)\b', t):
        return -1
    if re.search(r'\b(reply|txt|text|send|get|download|order|choose)\b', t):
        return 1
    return -1

def lf_placeholder_number_ham(text):
    import re
    t = text.lower()
    if not re.search(r'&lt;(?:#|decimal|number)&gt;', t):
        return -1
    spam_terms = ['ringtone', 'free', 'prize', 'cash', 'offer', 'subscription', 'urgent', 'claim', 'winner', 'promo', 'discount', 'reply', 'stop']
    if any(w in t for w in spam_terms):
        return -1
    return 0

def lf_forwarded_joke_ham(text):
    import re
    t = text.lower()
    narrative = ['height of', 'moral of the story', 'moral of story', 'a boy', 'a guy', 'a gal', 'a girl', 'luv letter', 'love letter', 'gud ni8', 'good night', 'joke', 'funny', 'haha', 'lol', 'story', 'friend', 'friends']
    score = sum(1 for w in narrative if w in t)
    spam = ['prize', 'cash', 'offer', 'ringtone', 'subscription', 'urgent', 'claim', 'winner', 'promo', 'discount', 'www', 'http', 'stop']
    neg = sum(1 for w in spam if w in t)
    if score >= 2 and neg == 0:
        return 0
    return -1

def lf_casual_agreement_balance_ham(text):
    import re
    t = text.lower()
    words = re.findall(r"[a-z']+", t)
    casual = set('ok okay k yes ya yep sure good fine nice cool great just like lor lah haha lol gud happy'.split())
    spam = set('free prize cash offer ringtone subscription urgent claim winner promo discount reply text txt call www http stop min ppm'.split())
    pos = sum(1 for w in words if w in casual)
    neg = sum(1 for w in words if w in spam)
    if pos >= 2 and neg == 0 and len(words) <= 12:
        return 0
    return -1



def lf_discourse_balance_ham(text):
    import re
    t = text.lower()
    if len(t) < 4:
        return -1
    if re.search(r'http|www|\.com|\.net|\bprize\b|\bclaim\b|\bwin\b|\burgent\b|\btext now\b|\bcall now\b|\d{6,}', t):
        return -1
    casual = ['just','ok','okay','like','well','so','anyway','anyways','though','tho','kinda','sorta','gonna','wanna','yeah','ya','nah','lol','haha','hmm','oh','ah','eh','mate','dude','cheers','guess','maybe','probably','actually','really']
    promo = ['free','offer','prize','claim','urgent','txt','text now','call now','subscribe','stop','win','voucher','cash','reward','promotion','discount','guaranteed','click','www','http','.com','.net']
    c = 0
    for w in casual:
        if w in t:
            c += 1
    p = 0
    for w in promo:
        if w in t:
            p += 1
    if c >= 2 and p == 0:
        return HAM
    if c >= 1 and p == 0 and len(t) <= 35:
        return HAM
    return -1

def lf_complimentary_prize_spam(text):
    import re
    t = text.lower()
    if len(t) < 10:
        return -1
    if not re.search(r'complimentary|congratulations|congrats|you have won|award|voucher|holiday|prize|cash', t):
        return -1
    if not re.search(r'urgent|claim|collect|now|immediately|expire|lose out|final', t):
        return -1
    if not re.search(r'\b0\d{8,}\b|\b\d{5,}\b|text\s+\w+|call\s+\d|sms\s+\w+', t):
        return -1
    return SPAM

def lf_casual_closure_ham(text):
    import re
    t = text.lower().strip()
    if len(t) == 0 or len(t) > 70:
        return -1
    if re.search(r'http|www|\.com|\.net|\bfree\b|\bprize\b|\bclaim\b|\bwin\b|\burgent\b|\btext now\b|\bcall now\b|\d{5,}', t):
        return -1
    closers = ['ok','okay','thanx','thanks','take care','cheers','no worries','neva mind','never mind','see ya','see you','nite','sorted','alright','cool','hmm','lol','xx']
    hits = 0
    for w in closers:
        if w in t:
            hits += 1
    if hits >= 1 and len(t) <= 60:
        return HAM
    return -1

def lf_ya_opinion_ham(text):
    import re
    t = text.lower().strip()
    if len(t) < 3 or len(t) > 140:
        return -1
    if re.search(r'http|www|\.com|\.net|\bprize\b|\bclaim\b|\bwin\b|\bfree\b|\burgent\b|\btext now\b|\bcall now\b|\d{6,}', t):
        return -1
    markers = ['ya ', 'yeah ', 'nah ', 'dunno', 'guess', 'dude', 'mate', 'sux', 'poo', 'gonna', 'wanna', 'gotta', 'kinda', 'sorta']
    hits = 0
    for m in markers:
        if m in t:
            hits += 1
    if hits >= 1:
        return HAM
    return -1



def lf_wat_typo_question_ham(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    if re.search(r'\b(prize|win|winner|won|claim|voucher|offer|urgent|premium|prem|ringtone|www|http|txt|sms|free|subscribe|unsubscribe|subscription|reveal|admirer)\b', t):
        return -1
    if re.search(r'\b0\d{7,}\b', t):
        return -1
    if re.search(r'(?:ppm|p/min|/min|per\s*min|minmore|moremobs|mobs|pobox|po\s*box)', t):
        return -1
    markers = set(re.findall(r'\b(wat|wats|wot|whr|hw|hws|gt|gud|pls|plm|oredi|da|lor|tht|ur|u)\b', t))
    if len(markers) >= 2:
        return 0
    if len(markers) == 1 and ('?' in t or re.search(r'\b(i|you|we|my|me|your|it|that|this)\b', t)):
        return 0
    return -1

def lf_dont_casual_clause_ham(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    if not re.search(r'\b(dont|doesnt|didnt)\b', t):
        return -1
    if not re.search(r'\b(i|you|u|we|my|me|ur|your|it|that|this|he|she|they|hopefully|sorry|maybe|tell|got)\b', t):
        return -1
    if re.search(r'\b(prize|win|winner|won|claim|voucher|offer|urgent|premium|ringtone|www|http|txt|sms|stop|reply|subscribe|unsubscribe)\b', t):
        return -1
    return 0

def lf_greeting_wellwish_ham(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    if len(t) > 140:
        return -1
    if re.search(r'\b(prize|win|winner|won|claim|voucher|offer|urgent|premium|ringtone|www|http|txt|sms|free|subscribe|unsubscribe|cash|selected|award|guaranteed)\b', t):
        return -1
    if re.search(r'\b(happy new year|good (day|night|morning)|hope you (had|have)|have a (good|better|great) (day|night)|best wishes|take care)\b', t):
        return 0
    if re.search(r'\b(hi|hello|hey|dear)\b', t) and re.search(r'\b(good|hope|happy|better|night|day|morning|year)\b', t):
        return 0
    return -1

def lf_personal_fact_phone_ham(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    if len(t) > 160:
        return -1
    if re.search(r'\b(prize|win|winner|won|claim|voucher|offer|urgent|premium|ringtone|www|http|txt|sms|free|subscribe|unsubscribe|cash|selected|award|guaranteed)\b', t):
        return -1
    if re.search(r'\b(i|my|me|we|our|us)\b', t) and re.search(r'\b(phone|bought|buy|stop|true|mins|car|home|office|work|night|day|going)\b', t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_first_person_state_ham, lf_personal_net_balance_ham, lf_premium_chatline_spam, lf_placeholder_convo_ham, lf_promo_url_spam, lf_casual_chat_balance_ham, lf_short_casual_reply_ham, lf_arrangement_question_ham, lf_personal_question_ham, lf_personal_got_ham, lf_adult_premium_call_spam, lf_ringtone_reply_spam, lf_placeholder_number_ham, lf_forwarded_joke_ham, lf_casual_agreement_balance_ham, lf_discourse_balance_ham, lf_complimentary_prize_spam, lf_casual_closure_ham, lf_ya_opinion_ham, lf_wat_typo_question_ham, lf_dont_casual_clause_ham, lf_greeting_wellwish_ham, lf_personal_fact_phone_ham]
