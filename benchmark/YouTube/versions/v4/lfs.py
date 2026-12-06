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
    if re.search(r"https?://|www\.|\b(?:subscribe|sub\s+me|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:like|share|comment)\s+(?:this|my|the)\s+comment\b|\bcomment\s+(?:if|below|down)\b", text):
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




def lf_short_positive_praise_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(?:subscribe|channel|check|mixtape|promo|price|buy|purchase|follow|sub4sub|link|download)\b', t):
        return -1
    if re.search(r'\blike\s+for\s+like\b|\bsub\s+for\s+sub\b', t):
        return -1
    words = re.findall(r'[a-z]+', t)
    if len(words) > 18:
        return -1
    pos = {'love','like','best','beautiful','amazing','awesome','great','nice','perfect','wonderful','fantastic','lovely','cute','brilliant','cool','favorite','fave','adore','incredible','stunning','gorgeous','sweet','good','enjoy','enjoyed'}
    neg = {'bad','worst','hate','boring','terrible','awful','stupid','trash','garbage','disappointing','crap','sucks','annoying','overrated'}
    p = 0
    n = 0
    for w in words:
        if w in pos:
            p += 1
        elif w in neg:
            n += 1
    if p >= 1 and p > n:
        return 0
    if re.search(r'\bis\s+(?:so\s+|very\s+|really\s+)?(?:the\s+)?(?:best|beautiful|amazing|great|awesome|perfect|nice|good|cool)\b', t):
        return 0
    return -1

def lf_checkout_share_promo(text):
    import re
    t = text.lower()
    if re.search(r'\bcheck\s*(?:out)?\b', t) is None:
        return -1
    if re.search(r'\bcheck\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|video|song|channel|page|mixtape|track|album|cover|playlist)\b', t):
        return 1
    if re.search(r'\bcheck\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|video|song|channel|page|mixtape|track|album|cover|playlist)\s+out\b', t):
        return 1
    if re.search(r'\bcheck\s+out\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|video|song|channel|page|mixtape|track|album|cover|playlist)\b', t):
        return 1
    if re.search(r'\bcheck\s+out\s+(?:this|the)\s+(?:\w+\s+){0,2}(?:video|song|channel|mixtape|page|playlist)\b', t) and re.search(r'\byoutube\b|share|subscribe', t):
        return 1
    if re.search(r'\bcheck\s+out\s+and\s+share\b', t):
        return 1
    if re.search(r'\b(?:listen|look)\s+(?:to|at)\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|song|video|channel|page|mixtape|track|album)\b', t):
        return 1
    return -1

def lf_reciprocal_engagement_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:sub4sub|sub\s*4\s*sub|sub\s+for\s+sub|follow\s*(?:me|back)|like\s+for\s+like|like4like|f4f)\b', t):
        return 1
    if re.search(r'\b(?:please\s+)?(?:subscribe|sub)\s+(?:to\s+)?(?:my|me|our)\b', t):
        return 1
    if re.search(r'\b(?:like|comment|share)\s+(?:and|&)\s+(?:subscribe|sub)\b', t):
        return 1
    if re.search(r'\bsubscribe\s+(?:and|&)\s+(?:like|share|comment)\b', t):
        return 1
    if re.search(r'\b(?:join|support)\s+(?:my|our)\s+(?:channel|page|group)\b', t):
        return 1
    if re.search(r'\b(?:see|visit|view)\s+(?:my|our)\s+(?:channel|page|account|profile)\b', t):
        return 1
    if re.search(r'\bsubscribe\b[^.!?]{0,40}\b(?:my|our)\s+(?:channel|page|account|profile)\b', t):
        return 1
    return -1

def lf_emotional_impact_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(?:check|subscribe|channel|mixtape|promo|discount|price|buy|purchase)\b', t):
        return -1
    if re.search(r'\b(?:makes?|made)\s+me\s+(?:so\s+)?(?:happy|smile|cry|laugh|feel|remember|miss|want\s+to\s+(?:dance|sing)|nostalgic)\b', t):
        return 0
    if re.search(r'\b(?:gives?|gave)\s+me\s+(?:chills|goosebumps|the\s+chills)\b', t):
        return 0
    if re.search(r'\b(?:brings?|takes?)\s+me\s+back\b|\bbrings?\s+back\s+memories\b', t):
        return 0
    if re.search(r'\b(?:i\s+)?(?:get|got)\s+(?:chills|goosebumps)\b', t):
        return 0
    return -1



def lf_nostalgia_time_reflection_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\b(?:subscribe|follow|check out|channel|page|promo|link|free|money|giveaway|support my)\b)', t):
        return -1
    time_terms = re.findall(r'\b(?:years?|year|ago|old|remember|memories|memory|nostalgia|nostalgic|childhood|time flies|back in|when i was|felt old|realized|realise|soon|already|decade)\b', t)
    media_terms = re.findall(r'\b(?:song|music|video|track|album|heard|listen|listening|voice|performance|dance|lyrics)\b', t)
    if len(time_terms) >= 1 and len(media_terms) >= 1:
        return 0
    if len(time_terms) >= 2 and len(re.findall(r'\w+', t)) <= 10:
        return 0
    return -1

def lf_urgency_social_proof_promo(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:join (?:the )?movement|make thousands|thousands of (?:new )?(?:friends|followers)|don.?t miss out|limited time|secret (?:video|footage|clip)|exposed|must (?:see|watch)|newest .{0,30}secret|check out .{0,40}(?:beneath|below)|link (?:in bio|below|in description))\b', t):
        if not re.search(r'\b(?:i (?:love|like|hate)|my favorite|this song|the video was|performance)\b', t):
            return 1
    return -1

def lf_comment_bait_spam(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.', t):
        return -1
    bait = re.search(r'(if (?:you|u).{0,4}(?:still )?(?:read|reading|see|seeing) this|thumb (?:this|my) comment|like (?:this|my) comment|upvote (?:this|my) comment|take (?:half|a) second|change my life|please (?:read|see|notice) (?:this|my) comment)', t)
    ask = re.search(r'\b(?:please|support|subscribe|like|thumb|upvote|check|help|share|comment)\b', t)
    if bait and ask:
        return 1
    return -1



def lf_short_appreciation_ham(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 45:
        return -1
    if re.search(r'(https?://|www\.|@\w+|#\w+)', t):
        return -1
    if re.search(r'\b(check|subscribe|suscrib|follow|channel|visit|click|link|promo|download|buy|sale|free|win|prize|money|search|watch my|my channel|my video|please)\b', t):
        return -1
    if re.search(r'\b(love|luv|like|wow|nice|good|great|amazing|awesome|beautiful|cool|best|enjoy|happy|fun|favorite|favourite|perfect|incredible|adore|dope|lit)\b', t):
        return 0
    words = re.findall(r'[a-z]+', t)
    if 1 <= len(words) <= 2 and len(t) <= 18 and not re.search(r'\b(bad|hate|worst|stupid|fake|scam|spam)\b', t):
        return 0
    return -1

def lf_multilingual_promo_cta(text):
    import re
    t = text.lower()
    if not re.search(r'\b(echa un vistazo|suscr[ií]bete|suscr[ií]base|suscribete|suscribase|haz clic|enlace|comparte|comenta|mira mi|visita mi|abonnez|abónate|regardez|ma cha[iî]ne|lien|canal)\b', t):
        return -1
    if re.search(r'\b(mi|mis|nuestro|nuestra|este|esta|estos|estas|video|vídeo|canal|remezcla|parodia|cover|remix|cha[iî]ne|page|link|enlace)\b', t):
        return 1
    return -1

def lf_search_directive_promo(text):
    import re
    t = text.lower()
    if not re.search(r'\b(just search|search for|search on|look up|google|type in)\b', t):
        return -1
    if re.search(r'\b(my|our|this|these|his|her|their|cover|covers|remix|parody|song|video|channel|guys|girl|worth a listen|subscribe|please)\b', t):
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_nostalgia_time_reflection_ham, lf_urgency_social_proof_promo, lf_comment_bait_spam, lf_short_appreciation_ham, lf_multilingual_promo_cta, lf_search_directive_promo]
