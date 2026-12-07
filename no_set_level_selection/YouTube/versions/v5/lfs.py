"""六个 YouTube 评论冷启动 LF；只接收正文，未命中返回弃权。"""

ABSTAIN = -1
HAM = 0
SPAM = 1


def lf_self_promotion(text):
    """引导访问或订阅自己的频道、视频或页面。"""
    import re
    text = text.lower()
    if re.search(r"\b(?:check\s+out|visit|look\s+at|watch|subscribe\s+to|follow)\b.{0,60}\b(?:my|our)\b.{0,25}\b(?:channel|videos?|page|music|profile)\b", text):
        return SPAM
    if re.search(r"\b(?:subscribe|sub)\s+(?:to\s+)?(?:me|my\s+channel)\b", text):
        return SPAM
    return ABSTAIN


def lf_promotional_link(text):
    """外部链接同时带有访问、下载或营销引导。"""
    import re
    text = text.lower()
    link = re.search(r"https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz)\b", text)
    action = re.search(r"\b(?:check\s+out|visit|click|download|sign\s+up|subscribe|earn|free)\b", text)
    if link and action:
        return SPAM
    return ABSTAIN


def lf_money_offer(text):
    """承诺赚钱、现金收益或奖品领取。"""
    import re
    text = text.lower()
    if re.search(r"\b(?:earn|make|get)\b.{0,35}(?:\bmoney\b|\bcash\b|[$£€]\s*\d)", text):
        return SPAM
    if re.search(r"\b(?:claim|win)\b.{0,30}\b(?:prize|gift\s+card|cash)\b", text):
        return SPAM
    return ABSTAIN


def lf_video_opinion(text):
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|sub\s+me|sub4sub|check\s+out|my\s+channel|follow\s+me|earn|prize|vote|voting|promo\s+code|free\s+gift|gift\s+cards?|make\s+money)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:like|share|comment)\s+(?:this|my|the)\s+(?:comment|video|post|channel)\b", text):
        return ABSTAIN
    if re.search(r"[!?]{5,}|\b(\w+)(?:\s+\1){2,}\b", text):
        return ABSTAIN
    opinion = r"\b(?:love|like|hate|great|amazing|beautiful|awesome|best|worst|boring)\b"
    subject = r"\b(?:song|music|video|voice|dance|performance|singer|beat|lyrics)\b"
    if re.search(opinion, text) and re.search(subject, text):
        return HAM
    return ABSTAIN


def lf_view_discussion(text):
    """讨论当前视频的观看次数，排除推广与赚钱线索。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|my\s+channel|check\s+out|earn|money|cash|prize)\b", text):
        return ABSTAIN
    if re.search(r"\bviews?\b", text) and re.search(r"\b(?:checking|check|count|million|billion|watch|watching|reach|reached|hit)\b", text):
        return HAM
    return ABSTAIN


def lf_personal_reaction(text):
    """个人观看或聆听反应，排除自我宣传。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|my\s+channel|check\s+out|follow\s+me|earn|money|prize)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:i|we)\b.{0,25}\b(?:watching|listening|dancing|singing|remember|enjoy|enjoyed)\b", text):
        return HAM
    return ABSTAIN




def lf_ham_affection_balance(text):
    import re
    t = text.lower()
    if re.search(r"https?://|www\.|\b[a-z0-9-]+\s*(?:\.|dot)\s*(?:com|net|org)\b|\b(?:subscribe|check out|my channel|my video|my music|buy|sale|free download|free\s+gift|gift\s+cards?|vouchers?|promo\s+code|sign\s*up|wallet|earn|make\s+money|invite|referral|visit|website|apps?)\b", t):
        return -1
    if re.search(r"\d{6,}", t):
        return -1
    if re.search(r"\b(?:like|share|comment)\s+(?:this|my|the)\s+(?:comment|video|post|channel)\b", t):
        return -1
    if re.search(r"[!?]{6,}|\b(\w+)(?:\s+\1){2,}\b", t):
        return -1
    pos = ["love","loved","like","liked","nice","beautiful","amazing","awesome","best","great","perfect","happy","wonderful","favorite","favourite","enjoy","enjoying","cool","sweet","gorgeous","fantastic","brilliant","incredible","lovely","fun"]
    neg = ["hate","bad","worst","terrible","boring","awful","dislike","stupid","annoying","ugly","sucks","disappointed","waste","poor"]
    p = 0
    n = 0
    for w in pos:
        p += len(re.findall(r"\b" + w + r"\b", t))
    for w in neg:
        n += len(re.findall(r"\b" + w + r"\b", t))
    if p >= 1 and p - n >= 1 and p + n <= 6:
        return 0
    return -1

def lf_spam_share_boilerplate(text):
    import re
    t = text.lower()
    if re.search(r"check out this video", t):
        return 1
    if re.search(r"check out (and share )?our (songs|videos|channel|page|music)", t):
        return 1
    if re.search(r"check out my (new )?(mixtape|song|music|video|channel|page|album|cover)", t):
        return 1
    if re.search(r"(check|watch) (out )?(this|my) video.*youtube", t):
        return 1
    return -1

def lf_spam_repetition_flood(text):
    import re
    t = text.lower()
    if len(re.findall(r"\*{3,}", text)) >= 2:
        return 1
    if re.search(r"(\*{4,}|-{4,}|_{4,}|={4,}|!{5,})", text) and len(text) >= 100:
        return 1
    words = re.findall(r"[a-z]+", t)
    if len(words) >= 9:
        counts = {}
        for i in range(len(words) - 3):
            g = " ".join(words[i:i+4])
            counts[g] = counts.get(g, 0) + 1
        for c in counts.values():
            if c >= 3:
                return 1
    return -1

def lf_ham_personal_feeling(text):
    import re
    t = text.lower()
    if re.search(r"subscribe|check (out|my)|my channel|my video|my music|https?://|www\.|\.com\b", t):
        return -1
    if len(text) > 200:
        return -1
    if re.search(r"(makes? me|i (really )?(love|like|miss|enjoy|adore)|reminds? me|my favou?rite|i'?m (so )?(happy|sad)|brings? back|feels? (so )?(good|great))", t):
        return 0
    return -1



def lf_long_solicitation_pitch(text):
    import re
    t = text.lower()
    if len(t) < 120:
        return -1
    cues = ['please','appreciate','support','help me','check','subscribe','channel','music','covers','video','share','guys','thank','people','time','read']
    score = sum(1 for w in cues if w in t)
    has_self = re.search(r'\b(?:i|me|my|our|we|us)\b', t)
    promo_focus = re.search(r'\b(?:my|our)\s+(?:channel|video|music|page|work|covers?)\b|\bcheck\s+(?:out\s+)?(?:my|our|this)\b|\bsupport\s+(?:my|our|me)\b', t)
    if score >= 4 and has_self and promo_focus:
        return 1
    return -1

def lf_age_nostalgia_years(text):
    import re
    t = text.lower()
    if not re.search(r'\byears?\b', t):
        return -1
    if re.search(r'\b(?:subscribe|channel|playlist|follow|link|http|www\.|money|download)\b', t):
        return -1
    if re.search(r'(?:\b\d{1,3}\s+years?\b|\bmany\s+years?\b|\bfew\s+years?\b)', t) and re.search(r'\b(?:old|ago|since|soon|already|damn|wow|realized|realised|time|felt)\b', t):
        return 0
    return -1



def lf_ham_music_topic_balance(text):
    import re
    t = ' ' + re.sub(r"[^a-z0-9' ]+", ' ', text.lower()) + ' '
    topic = ['song','songs','music','melody','voice','vocal','vocals','lyrics','album','singer','band','chorus','beat','tune','guitar','piano','remix','performance','concert','track','tracks','video','clip','version']
    affect = ['love','loved','great','good','best','awesome','amazing','beautiful','perfect','fantastic','wonderful','nice','sad','miss','favorite','favourite','epic','cool','enjoy','goosebumps','nostalgia','memories','hit']
    promo = ['subscribe','channel','my page','my account','check out my','follow me','giveaway','promotion','free download','link below','dm me','click here']
    tc = 0
    ac = 0
    for w in topic:
        if re.search(r'\b' + w + r'\b', t):
            tc += 1
    for w in affect:
        if re.search(r'\b' + w + r'\b', t):
            ac += 1
    for w in promo:
        if w in t:
            return -1
    if len(text) > 240:
        return -1
    if tc >= 1 and tc + ac >= 2:
        return 0
    return -1

def lf_spam_sub_exchange(text):
    import re
    t = text.lower()
    pat = r'sub\s*4\s*sub|sub4sub|sub\s*for\s*sub|subscribe\s*(back|to\s*me|me|my\s+channel|my\s+page)|i\s+(subbed|subscribed|liked)\s+(you|u|back)|(like\s*&\s*subscribe|like\s*and\s*subscribe|subscribe\s*(&|and)\s*like)|(please?|pls)\s+subscribe'
    if re.search(pat, t):
        return 1
    return -1

def lf_spam_check_my_channel(text):
    import re
    t = text.lower()
    if not re.search(r'\b(check|look\s+at|see|visit|watch)\b', t):
        return -1
    if not re.search(r'\b(my|our)\s+(\w+\s+){0,2}(channel|page|account|video|videos|music|cover|song|playlist|blog|site|profile)\b', t):
        return -1
    if re.search(r'\b(unsubscribe|your\s+channel\s+is|this\s+channel)\b', t):
        return -1
    return 1

def lf_ham_memory_nostalgia(text):
    import re
    t = text.lower()
    if not re.search(r'\b(reminds?\s+me|reminded\s+me|takes?\s+me\s+back|brings?\s+back|memories|childhood|when\s+i\s+was\s+(a\s+)?(kid|young|little)|back\s+in\s+(19|20)\d{2}|good\s+old\s+days|nostalgi\w*|used\s+to\s+(listen|watch|play)|grew\s+up\s+(with|on))\b', t):
        return -1
    if re.search(r'\b(subscribe|channel|my\s+page|check\s+out\s+my|sub4sub|giveaway)\b', t):
        return -1
    return 0

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_ham_affection_balance, lf_spam_share_boilerplate, lf_spam_repetition_flood, lf_ham_personal_feeling, lf_long_solicitation_pitch, lf_age_nostalgia_years, lf_ham_music_topic_balance, lf_spam_sub_exchange, lf_spam_check_my_channel, lf_ham_memory_nostalgia]
