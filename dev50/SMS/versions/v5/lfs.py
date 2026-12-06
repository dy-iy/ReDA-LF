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


def lf_promo_cta(text):
    import re
    t = text.lower()
    promo = r'\b(free|complimentary|award|cash|prize|win|won|selected|chosen|urgent|offer|holiday|ringtone|sex|explicit|adult|mobile|customer|collection|claim)\b'
    cta = r'\b(call|ring|reply|text|send|claim|collect|go to|now|urgent|download|subscribe)\b'
    if re.search(promo, t) and re.search(cta, t):
        return 1
    return -1

def lf_casual_net(text):
    import re
    t = text.lower()
    casual = ["i'm","i'll","i've","im","i am","just","ok","okay","love","babe","baby","hey","lol","haha","ur","u","my","me","we","you","gonna","wanna","cant","can't","dont","don't","thanks","thank you","see you","miss","wait","come","home","today","tomorrow"]
    promo = ["free","prize","award","cash","claim","selected","chosen","urgent","offer","ringtone","subscribe","unsubscribe","stop","mobile","customer","holiday","complimentary","win","won","p/min","pobox"]
    c = 0
    for w in casual:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            c += 1
    p = 0
    for w in promo:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            p += 1
    if c >= 2 and p == 0:
        return 0
    return -1

def lf_personal_feedback(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|award|cash|claim|selected|chosen|urgent|offer|ringtone|subscribe|unsubscribe|stop|mobile|customer|holiday|complimentary|sex|explicit|p/min|pobox)\b', t):
        return -1
    if re.search(r'\b(i|i\'m|i\'ll|im|we|you|ur|u)\b', t) and re.search(r'\b(said|thought|like|good|come|day|wait|ok|okay|just|today|tomorrow|home)\b', t):
        return 0
    return -1



def lf_ham_short_informal(text):
    import re
    t = text.lower().strip()
    if len(t) > 80:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\b(free|prize|won|win|claim|offer|subscribe|unsubscribe|stop|txt|text now|call now|urgent|congratulations)\b)', t):
        return -1
    if re.search(r'\b(hey|hi|hello|ok|yeah|nope|lol|haha|hmm|ugh|ah|oh|thanks|thx|cool|nice|sorry|sup|dude)\b', t):
        return 0
    return -1

def lf_ham_first_person_plan(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|won|win|claim|offer|subscribe|unsubscribe|stop|txt|text now|call now|urgent|congratulations|click)\b', t):
        return -1
    if not re.search(r"\b(i'm|im|i'll|ill|i am)\b", t):
        return -1
    if re.search(r'\b(waiting|wait|be there|on my way|at the|going to|coming|pick|send in|call later|get that|get fixed|around)\b', t):
        return 0
    return -1



def lf_ham_daily_narrative(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|winner|won|claim|cash|offer|discount|guarantee|urgent|subscribe|unsubscribe|stop|txt|text now|call now|click|www\.|http|ringtone|loan|credit|insurance)\b', t):
        return -1
    if not re.search(r'\b(i|im|we|my|our|me|us|you|u|ur)\b', t):
        return -1
    acts = r'\b(got|get|went|go|going|come|coming|cme|took|take|bought|buy|found|find|had|have|watch|watching|listen|listening|eat|ate|drink|drank|sleep|slept|work|worked|study|studied|read|reading|play|playing|send|sent|call|called|pick|picked|see|saw|meet|met|wait|waiting|need|want|know|think|feel|felt|forgot|remember|keep|kept)\b'
    if re.search(acts, t) and len(text) <= 180:
        return 0
    return -1

def lf_ham_reflective_tone(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|winner|won|claim|cash|offer|discount|guarantee|urgent|subscribe|unsubscribe|stop|txt|text now|call now|click|www\.|http|ringtone|loan|credit|insurance)\b', t):
        return -1
    if not re.search(r'\b(i|im|you|u|we|my|your|our|me|us)\b', t):
        return -1
    words = re.findall(r'\b(life|special|remain|remember|miss|happy|sad|love|wish|hope|better|careful|worry|feel|felt|heart|friend|dear|true|believe|dream|smile|lonely|strong|together|forever|memory|memories|soul|care|kind|sorry|thank|thanks)\b', t)
    if len(words) >= 2 and len(text) <= 200:
        return 0
    return -1



def lf_ham_dravidian_chat(text):
    import re
    t = text.lower()
    if not t or len(t) > 120:
        return -1
    terms = r'\b(dai|da|yaar|machan|kano|hudgi|bari|ertini|naal|eruku|irukku|iruku|illa|aiyo|paavam|thambi|akka|anna|maga|mone|poda|pannu|vendam|sollu|sollunga|cheyya|cheyyamo|loosu|gud|pataistha|nan)\b'
    if not re.search(terms, t):
        return -1
    return 0

def lf_ham_emoticon_light(text):
    import re
    t = text.strip()
    if not t or len(t) > 80:
        return -1
    emoticons = [':)', ':-)', ';)', ';-)', ':D', ':-D', ':P', ':-P', '=)', '=D', '<3', ':/', ':|', ':(', ':-(']
    if not any(e in t for e in emoticons):
        return -1
    if re.search(r'(?i)\b(free|win|won|prize|claim|offer|call|txt|reply|subscribe|click|www|http|cash|voucher|discount|urgent)\b', t):
        return -1
    if re.search(r'\d', t):
        return -1
    return 0

def lf_ham_casual_marker_short(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 70:
        return -1
    if re.search(r'https?://|www\.|@\w+', t):
        return -1
    if re.search(r'\d', t):
        return -1
    if re.search(r'(?i)\b(free|win|won|prize|claim|offer|call|txt|text|reply|subscribe|click|urgent|voucher|discount|cash|guaranteed|promo|sale)\b', t):
        return -1
    if len(re.findall(r'\w+', t)) < 2:
        return -1
    markers = r'\b(just|got|good|time|today|now|back|home|going|went|done|take|took|need|want|love|miss|know|think|see|tomorrow|tonight|morning|night|work|school|college|bus|train|food|eat|drink|sleep|tired|happy|sad|ok|okay|yeah|yes|no)\b'
    if not re.search(markers, t):
        return -1
    return 0

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_promo_cta, lf_casual_net, lf_personal_feedback, lf_ham_short_informal, lf_ham_first_person_plan, lf_ham_daily_narrative, lf_ham_reflective_tone, lf_ham_dravidian_chat, lf_ham_emoticon_light, lf_ham_casual_marker_short]
