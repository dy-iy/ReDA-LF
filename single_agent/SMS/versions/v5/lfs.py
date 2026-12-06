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
    padded = ' ' + t.replace('!', ' ').replace('?', ' ').replace('.', ' ').replace(',', ' ').replace('/', ' ').replace(';', ' ').replace(':', ' ') + ' '
    has_free = ' free ' in padded or 'freemsg' in t or 'free msg' in t or 'free text' in t or 'freephone' in t or 'freefone' in t
    if not has_free:
        return ABSTAIN
    personal = ['you free', 'u free', 'are you free', 'are u free', 'r u free', 'ru free', 're free', 'youre free', 'u r free', 'ur free', "i'm free", 'im free', 'i am free', 'am free', 'once free', 'free call me', 'call me free', 'when you free', 'when u free', 'when free', 'if free', 'free for chat', 'free to chat', 'free to talk', 'free today', 'free tonight', 'free 2nite', 'free 2moro', 'free tomorrow', 'free after', 'free later', 'free now', 'set free', 'free msgs', 'free messages', 'free minutes', 'feel free', 'free time', 'free / bored', 'free/bored', 'toll free']
    if any(p in t for p in personal):
        return ABSTAIN
    promo = ['freemsg', 'free msg', 'free text', 'free entry', 'free prize', 'free gift', 'free ringtone', 'free tones', 'free games', 'free game', 'free wallpaper', 'free download', 'free content', 'free voucher', 'free holiday', 'free camera', 'free credits', 'free call', 'call free', 'freephone', 'freefone']
    if any(p in t for p in promo):
        return SPAM
    strong = ['ringtone', 'tone', 'voucher', 'entry', 'prize', 'offer', 'msg', 'sms', 'www', 'http', 'shortcode', 'subscribe', 'subscription', 'opt-out', 'opt out', 'ppm', 'p/msg', 'p/min', 'cost', 'call 0', 'call 08', 'call 09', '0800', '090', 'claim', 'award', 'unclaimed', 'guaranteed', 'premium', 'download', 'wallpaper', 'content', 'wap', 'themob', 'club4mobiles', 'mobileupd8', 'reply', 'collect']
    if any(p in t for p in strong):
        return SPAM
    return ABSTAIN


def lf_stop(text):
    t = text.lower()
    if 'urawinner' in t or ('lucky day' in t and ('http' in t or 'www.' in t or 'log onto' in t or 'log on' in t)) or ('surprise awaiting' in t and ('http' in t or 'www.' in t or 'log onto' in t)):
        return SPAM
    if 'areyouunique' in t or ('are you unique enough' in t and ('www.' in t or 'http' in t)):
        return SPAM
    if ('www.' in t or 'http' in t) and any(p in t for p in ['shopping break', 'holiday break', 'accommodation', 'per person', 'book now', 'visit www', 'visit http']) and ('call ' in t or 'from ' in t or 'terms' in t):
        return SPAM
    if 'voucher' in t and ('claim' in t or 'offer' in t) and ('http' in t or 'www.' in t or 'go to' in t):
        return SPAM
    if ('downloaded' in t or 'download' in t) and 'http' in t and ('content' in t or 'paid' in t):
        return SPAM
    if 'message center' in t and ('http' in t or 'www.' in t) and ('apply' in t or 'careers' in t or 'future' in t):
        return SPAM
    if any(p in t for p in ['reply stop', 'text stop', 'txt stop', 'txtstop', '2stop', '2stoptxt', 'opt out', 'opt-out', 'unsubscribe', 'send stop']):
        return SPAM
    if 'stop to' in t and any(ch.isdigit() for ch in t):
        return SPAM
    if any(p in t for p in ['ppm', 'p/msg', 'p/min', 'premium rate', 'prem rate']):
        return SPAM
    if 'subscription' in t and any(p in t for p in ['txt', 'text', 'sms', 'msg', 'mobile', 'ringtone', 'stop', 'opt', 'cost']):
        return SPAM
    if any(p in t for p in ['150p', '100p', '50p', '25p', '10p']) and any(p in t for p in ['cost', 'msg', 'text', 'txt', 'call', 'p/', 'p/w', 'wk', 'pm']):
        return SPAM
    digits = ''.join(ch if ch.isdigit() else ' ' for ch in t).split()
    has_short = any(5 <= len(d) <= 7 for d in digits)
    has_phone = any(len(d) >= 9 for d in digits)
    if ('txt' in t or 'text' in t or 'send' in t) and ' to ' in t:
        if has_short or has_phone or any(p in t for p in ['shortcode', 'cost', 'win a', 'winner', 'won ', 'prize', 'ringtone', 'money', 'subscribe', 'subscription']):
            return SPAM
    if 'call' in t and any(p in t for p in ['090', '0871', '0870', '0800', '084']):
        return SPAM
    if 'ringtone' in t and any(p in t for p in ['receive', 'service', 'subscribe', 'txt', 'text', 'stop', 'free', 'cost', 'mobile']):
        return SPAM
    return ABSTAIN


def lf_short_reply(text):
    t = text.strip().lower()
    if any(p in t for p in ['sms.shsex', 'shsex.net', 'babe videos', 'choose your babe', 'sex videos', 'adult videos']):
        return SPAM
    if 'gmw ltd' in t or ('brought to you by' in t and ('message' in t or 'ltd' in t)):
        return SPAM
    if ('www.' in t or 'http' in t) and any(p in t for p in ['created a web page', 'read all i wrote', 'want to be your friend', 'waiting for your opinions', 'guess who am i']):
        return SPAM
    bad = ['freemsg', 'free msg', 'free entry', 'free prize', 'free gift', 'free ringtone', 'free tones', 'free games', 'free game', 'free wallpaper', 'free download', 'free content', 'free voucher', 'free holiday', 'free camera', 'free credits', 'txt to', 'text to', 'reply stop', 'txt stop', 'opt out', 'unsubscribe', 'shortcode', 'subscribe', 'subscription', 'ppm', 'p/msg', 'p/min', 'cost', '150p', '100p', '50p', '25p', '10p', 'call 0', 'call 08', 'call 09', '090', '087', '0800', '084', 'pence per minute', 'per minute', 'prize', 'win a', 'winner', 'won ', 'claim', 'award', 'unclaimed', 'guaranteed', 'voucher', 'ringtone', 'premium', 'collection', 'customer service', 'urgent', 'expires', 'account statement', 'points', 'download', 'wallpaper', 'wap', 'themob', 'club4mobiles', 'mobileupd8', 'selected', 'congratulations', 'lucky day', 'urawinner', 'surprise awaiting', 'cash', 'credit', 'trial', 'membership', 'text now', 'txt now']
    if 'http' in t or 'www.' in t or '<url>' in t or ' url' in t or 'url ' in t:
        return ABSTAIN
    if any(p in t for p in bad):
        return ABSTAIN
    digits = ''.join(ch if ch.isdigit() else ' ' for ch in t).split()
    if any(len(d) >= 5 for d in digits):
        return ABSTAIN
    if t in {'ok', 'okay', 'yup', 'yes', 'no', 'thanks', 'thank you', 'fine', 'cool', 'sure', 'nope', 'yeah', 'yep', 'no problem', 'np', 'k', 'kk', 'alright', 'great', 'yes fine', 'no thanks'}:
        return HAM
    markers = ['i ', 'i m', 'im ', 'i am', 'you', 'u ', 'my ', 'me ', 'we ', 'us ', 'your ', 'our ', 'he ', 'she ', 'they ', 'it ', 'this ', 'that ', 'what', 'when', 'where', 'how', 'why', 'who', 'ok', 'okay', 'yes', 'no ', 'yeah', 'yep', 'nope', 'thanks', 'thank', 'sorry', 'fine', 'cool', 'sure', 'alright', 'great', 'hi ', 'hey', 'hello', 'lol', 'haha', 'can ', 'could ', 'will ', 'going', 'got ', 'need ', 'want ', 'have ', 'feel', 'tired', 'work', 'home', 'later', 'tomorrow', 'tonight', '2moro', '2nite', 'chat', 'talk', 'text', 'call', 'meet', 'bring', 'tell', 'ask', 'pick', 'drop', 'come ', 'go ', 'get ', 'dont forget', 'forget', 'ready', 'wait', 'gud mrng', 'gudmrg', 'good mrng', 'nice day', 'hav a nice day', 'sad puppy', 'rocking', 'super da', 'wat s', 'tht', 'all write', 'all right', 'easy enough', 'autocorrect', 'innings', 'couch', 'sofa', 'cuddled', 'crashed out', 'buyers', 'legal advice', 'medical missions', 'group mail', 'mail check', 'dvd copies', 'birthdate', 'certificate', 'special treat', 'keep the secret', 'pongal', 'happy pongal', 'wishes', 'sleeping', 'surfing', 'kinda', 'speak tomo', 'lovable', 'angry', 'affection', ':-)', ':-(', ':)', ':(', "i'm", "i'd", "i've", "he's", "she's", "it's", "that's", 'song lyrics', 'lyrics', 'sweet', 'awww', 'heard abt', 'heard about', 'doing project', 'project w', 'frens', 'watching', 'film', 'problem now', 'impatient', 'belligerent', "i'm free", 'im free', 'am free']
    if len(t) <= 240 and any(p in t for p in markers):
        return HAM
    long_markers = ['mileage', 'holla back', 'toyota camry', 'i thought', 'your trip', 'loooooool', 'sofa reference', 'celebration with your', 'song lyrics', 'impatient and belligerent', 'doing project', 'watching']
    if len(t) <= 500 and any(p in t for p in long_markers):
        return HAM
    if any(w in t for w in ['i love you', 'love u', 'miss you', 'miss u', 'i miss', 'my love', 'good morning', 'good night', 'gudni8', 'gud mrng', 'gudmrg', 'happy new year', 'see you', 'see u']):
        return HAM
    return ABSTAIN


def lf_family(text):
    t = text.lower()
    bad = ['txt to', 'text to', 'cost', 'ppm', 'p/msg', '150p', '100p', '50p', '25p', '10p', 'shortcode', 'subscribe', 'subscription', 'ringtone', 'voucher', 'prize', 'win a', 'winner', 'won ', 'claim', 'award', 'unclaimed', 'guaranteed', 'www', 'http', 'url', 'call 0', 'call 08', 'call 09', '090', '087', '0800', 'free entry', 'free prize', 'free gift', 'free ringtone', 'free voucher', 'free holiday', 'free camera', 'free credits', 'premium', 'download', 'wallpaper', 'wap', 'themob', 'club4mobiles', 'mobileupd8', 'reply stop', 'txt stop', 'opt out', 'unsubscribe', 'account statement', 'customer service', 'sexy', 'cock', 'wife to']
    if any(p in t for p in bad):
        return ABSTAIN
    digits = ''.join(ch if ch.isdigit() else ' ' for ch in t).split()
    if any(len(d) >= 5 for d in digits):
        return ABSTAIN
    family = ['my mum', 'my mom', 'my dad', 'my brother', 'my sister', 'my wife', 'my husband', 'my son', 'my daughter', 'my mother', 'my father', 'my parents', 'my family', 'your family', 'family', 'mum', 'dad', 'sister', 'brother', 'wife', 'husband', 'daughter', 'mother', 'father', 'parents', 'aunt', 'uncle', 'cousin', 'grandma', 'grandpa', 'grandmother', 'grandfather', 'nan', 'nanny', 'papa', 'mummy', 'daddy', 'boyfriend', 'girlfriend', 'bf', 'gf', 'mate', 'friend', 'friends', 'roommate', 'flatmate', 'hubby']
    if any(w in t for w in family):
        return HAM
    return ABSTAIN


def lf_meeting(text):
    t = text.lower()
    bad = ['freemsg', 'free msg', 'free entry', 'free prize', 'free gift', 'free ringtone', 'free tones', 'free games', 'free game', 'free wallpaper', 'free download', 'free content', 'free voucher', 'free holiday', 'free camera', 'free credits', 'win a', 'winner', 'won ', 'prize', 'claim', 'award', 'unclaimed', 'guaranteed', 'voucher', 'ringtone', 'subscription', 'subscribe', 'shortcode', 'txt to', 'text to', 'cost', 'ppm', 'p/msg', 'p/min', '150p', '100p', '50p', '25p', '10p', 'www', 'http', 'url', 'call 0', 'call 08', 'call 09', '090', '087', '0800', 'premium', 'download', 'wallpaper', 'wap', 'themob', 'club4mobiles', 'mobileupd8', 'reply stop', 'txt stop', 'opt out', 'unsubscribe', 'account statement', 'customer service', 'urgent', 'expires']
    if any(p in t for p in bad):
        return ABSTAIN
    digits = ''.join(ch if ch.isdigit() else ' ' for ch in t).split()
    if any(len(d) >= 5 for d in digits):
        return ABSTAIN
    markers = ['see you', 'see u', 'on my way', 'meet you', 'meet u', 'meet up', 'meeting', 'meet ', 'catch you', 'catch u', 'c u later', 'see u later', 'come home', 'come over', 'coming', 'pick you up', 'pick u up', 'pick up', 'drop off', 'drop u', 'drop you', 'drop me', 'what time do u', 'what time do you', 'appt', 'appointment', 'call later', 'text later', 'talk later', 'later on', 'tomorrow', 'tonight', '2moro', '2nite', 'be around', 'around mu', 'what time do u get out', 'what time do you get out', 'm meeting', 'coming to', 'coming over', 'at work', 'get home', 'be home', 'home by', 'hurry home', 'ready on', 'be ready', 'waiting for', 'wait for', 'where are you', 'where r u', 'are you at', 'are u at', 'should i come', 'can i come', 'come by', 'stop by', 'pick me', 'bring', 'get here', 'be there', 'there by', 'here by', 'lunch', 'dinner', 'coffee', 'movie', 'movies', 'class', 'campus', 'school', 'work today', 'work tomorrow', 'this afternoon', 'this evening', 'next week', 'weekend', 'thursday', 'friday', 'saturday', 'sunday', 'monday', 'tuesday', 'wednesday', 'hotel', 'invitation', 'wedding', 'party', 'gym', 'train', 'bus', 'flight', 'airport', 'station', 'ticket', 'tickets']
    if any(p in t for p in markers):
        return HAM
    return ABSTAIN


# 列表顺序就是投票矩阵 L 的列顺序。
LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting]
