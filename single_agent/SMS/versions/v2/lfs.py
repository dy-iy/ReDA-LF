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
    t = text.lower()
    if 'free' not in t and 'freephone' not in t and 'freefone' not in t:
        return ABSTAIN
    if any(p in t for p in ['you free', 'u free', 'are you free', 'r u free', 'free today', 'free tonight', 'free 2nite', 'free 2moro', 'free tomorrow', 'when you free', 'when u free', 'call me once you free', 'free after', 'free later']):
        return ABSTAIN
    strong = ['txt', 'text', 'ringtone', 'voucher', 'entry', 'win', 'prize', 'offer', 'msg', 'sms', 'www', 'shortcode', 'subscribe', 'subscription', 'opt-out', 'opt out', '150p', 'ppm', 'p/msg', 'cost', 'call 0', 'call 08', 'call 09', 'call free', 'freefone', 'freephone', 'mobileupd8', 'club4mobiles', '0800', '090']
    if any(p in t for p in strong):
        return SPAM
    return ABSTAIN


def lf_stop(text):
    t = text.lower()
    if any(p in t for p in ['reply stop', 'text stop', 'txt stop', 'txtstop', '2stop', '2stoptxt', 'opt out', 'opt-out', 'unsubscribe', 'send stop']):
        return SPAM
    if 'stop to' in t and any(ch.isdigit() for ch in t):
        return SPAM
    if any(p in t for p in ['ppm', 'p/msg', 'p/min', 'premium rate', 'prem rate', 'subscription', 'subscribe', 'shortcode']):
        return SPAM
    if any(p in t for p in ['150p', '100p', '50p', '25p', '10p']) and any(p in t for p in ['cost', 'msg', 'text', 'txt', 'call', 'p/', 'p/w', 'wk', 'pm']):
        return SPAM
    if ('txt' in t or 'text' in t or 'send' in t) and ' to ' in t:
        if any(p in t for p in ['866', '868', '870', '841', '830', '807', '886', 'shortcode', 'cost', 'win', 'free', 'prize', 'chat', 'ringtone', 'tone', 'money']):
            return SPAM
    if 'call' in t and any(p in t for p in ['090', '0871', '0870', '0800']):
        return SPAM
    if 'ringtone' in t and any(p in t for p in ['receive', 'service', 'subscribe', 'txt', 'text', 'stop', 'free', 'cost']):
        return SPAM
    return ABSTAIN


def lf_short_reply(text):
    t = text.strip().lower()
    promo = ['txt', 'text to', 'call 0', 'call 08', 'call 09', 'prize', 'win', 'winner', 'free', 'claim', 'voucher', 'ringtone', 'cost', 'ppm', '150p', 'www', 'subscribe', 'subscription', 'shortcode']
    if any(p in t for p in promo):
        return ABSTAIN
    if t in {'ok', 'okay', 'yup', 'yes', 'no', 'thanks', 'thank you', 'fine', 'cool', 'sure', 'nope', 'yeah', 'yep', 'no problem', 'np', 'k', 'kk', 'alright', 'great', 'yes fine', 'no thanks'}:
        return HAM
    if len(t) <= 70 and any(t.startswith(p) for p in ['yes', 'no', 'ok', 'okay', 'nope', 'yeah', 'yep', 'thanks', 'thank', 'sorry', 'fine', 'cool', 'sure', 'alright', 'great', 'hi', 'hey', 'hello', 'haha', 'lol']):
        return HAM
    if any(w in t for w in ['i love you', 'love u', 'miss you', 'miss u', 'i miss', 'my love', 'good morning', 'good night', 'gudni8', 'see you', 'see u']):
        return HAM
    return ABSTAIN


def lf_family(text):
    t = text.lower()
    promo = ['prize', 'win', 'claim', 'txt to', 'text to', 'call 0', '150p', 'ppm', 'ringtone', 'voucher', 'subscribe', 'shortcode', 'free entry', 'cost']
    if any(w in t for w in ['my mum', 'my mom', 'my dad', 'my brother', 'my sister', 'my wife', 'my husband', 'my son', 'my daughter', 'my mother', 'my father', 'my parents', 'my family', 'your family', 'family', 'mum', 'dad', 'sister', 'brother', 'wife', 'husband', 'daughter', 'mother', 'father', 'parents']):
        if not any(p in t for p in promo):
            return HAM
    return ABSTAIN


def lf_meeting(text):
    t = text.lower()
    promo = ['win', 'prize', 'claim', 'txt to', 'text to', 'call 0', 'call 08', 'call 09', '150p', 'ppm', 'ringtone', 'voucher', 'subscribe', 'subscription', 'shortcode', 'free entry', 'cost', 'offer']
    if any(p in t for p in promo):
        return ABSTAIN
    if 'free' in t and not any(p in t for p in ['you free', 'u free', 'are you free', 'r u free']):
        return ABSTAIN
    if any(p in t for p in ['see you', 'see u', 'on my way', 'meet you', 'meet u', 'meet up', 'catch you', 'catch u', 'c u later', 'see u later', 'come home', 'come over', 'pick you up', 'pick u up', 'what time do u', 'what time do you', 'appt', 'appointment', 'call later', 'text later', 'talk later', 'later on', 'tomorrow', 'tonight', '2moro', '2nite', 'be around', 'around mu', 'what time do u get out', 'what time do you get out']):
        return HAM
    return ABSTAIN


# 列表顺序就是投票矩阵 L 的列顺序。
LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting]
