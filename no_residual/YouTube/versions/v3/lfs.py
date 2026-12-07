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
    if re.search(r"https?://|www\.|\b(?:subscribe|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:like\s+this\s+comment|share\s+this\s+video|comment\s+(?:this|the)\s+video|hit\s+(?:the\s+)?(?:like|replay)\s+button|smash\s+that\s+like)\b", text):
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




def lf_short_praise_approval(text):
    import re
    t = text.lower().strip()
    if len(t) > 70:
        return -1
    promo = ['check','subscribe','link','visit','free','money','earn','channel','download','click','join','share','follow','app','website','gift','voucher','offer']
    for p in promo:
        if p in t:
            return -1
    if re.search(r'\b(dont|don.?t|hate|worst|bad|terrible|awful|boring)\b', t):
        return -1
    if re.search(r'\b(love|best|great|awesome|amazing|beautiful|perfect|nice|good|cool|epic|legendary|masterpiece|favorite|favourite|wow|excellent|fantastic|brilliant|enjoy|like)\b', t):
        return 0
    return -1

def lf_engagement_bait_cta(text):
    import re
    t = text.lower()
    if re.search(r'\b(please|pls|plz)\s+(check|watch|read|look|visit|subscribe|like|share|support)\b', t):
        return 1
    if re.search(r'\b(check|watch)\s+(my|our)\s+(video|channel|song|music|playlist|page|content|cover|app)\b', t):
        return 1
    if re.search(r'\b(subscribe|like|share|comment)\s+(?:to\s+)?(?:my|our)\b', t):
        return 1
    if re.search(r'\b(?:like\s+this\s+comment|share\s+this\s+(?:video|post)|comment\s+(?:this|the)\s+video)\b', t):
        return 1
    if re.search(r'\b(thumbs? up|leave a like|hit the like|smash that like)\b', t):
        return 1
    if re.search(r'\b(give|show)\s+(me|us)\s+(a\s+)?(chance|support)\b', t):
        return 1
    if re.search(r'\b(any of you|you guys|someone|everyone)\b.{0,50}\b(check|watch|read|subscribe|like|share)\b', t):
        return 1
    if re.search(r'\b(check out|share)\b.{0,30}\b(my|our)\b', t):
        return 1
    return -1

def lf_long_promo_boilerplate(text):
    import re
    t = text.lower()
    if len(t) < 140:
        return -1
    promo = ['check','visit','link','free','money','earn','subscribe','channel','video','app','website','gift','online','join','share','download','offer','prize','voucher','card','click']
    count = 0
    for p in promo:
        if p in t:
            count += 1
    if count >= 3:
        return 1
    if len(t) >= 220 and count >= 2:
        return 1
    if count >= 2 and re.search(r'\b\d{5,}\b|www\.|https?://|\.com|\.net|\.org|blogspot|bit\.ly', t):
        return 1
    return -1

def lf_social_recruit_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(add|follow|message|inbox|dm)\s+me\b', t):
        return 1
    if re.search(r'\b(follow|join)\s+(me|us|our|my)\b', t):
        return 1
    if re.search(r'\bjoin\s+the\s+movement\b', t):
        return 1
    if re.search(r'\b(make|meet)\s+(thousands of\s+)?(new\s+)?friends\b', t):
        return 1
    if re.search(r'\b(sub4sub|follow4follow|like4like|sub for sub|follow for follow)\b', t):
        return 1
    if re.search(r'\b(friend request|friend me|be my friend)\b', t):
        return 1
    if re.search(r'\b(join|check out)\s+(our|my)\s+(group|page|network|community|server|channel)\b', t):
        return 1
    if re.search(r'\b(social|friendship|dating)\s+(network|site|app)\b', t):
        return 1
    return -1



def lf_short_emotional_no_promo(text):
    import re
    if not text or len(text) > 120:
        return -1
    t = text.lower()
    positive = ['love','loved','like','liked','adore','favorite','amazing','beautiful','awesome','great','nice','best','perfect','cute','sweet','wonderful','incredible','cool','good','fantastic','brilliant','lovely','enjoy','enjoying']
    promo = ['subscribe','channel','check out','link','money','download','follow','visit','page','business','job','earn','income','promo','shout out','thumb','upvote','like my','my video','my music','my channel','go to','www','http','.com','buy','sell','offer','deal','free','win','prize','giveaway','contest']
    pos_count = sum(1 for w in positive if w in t)
    promo_count = sum(1 for w in promo if w in t)
    if pos_count >= 1 and promo_count == 0:
        return 0
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_praise_approval, lf_engagement_bait_cta, lf_long_promo_boilerplate, lf_social_recruit_spam, lf_short_emotional_no_promo]
