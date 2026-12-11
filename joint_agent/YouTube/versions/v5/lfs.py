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




def lf_short_affection_eval(text):
    import re
    t = text.lower().strip()
    if len(t) == 0 or len(t) > 120:
        return -1
    if re.search(r'https?://|www\.|\bww\b|\bcom\b|\bsubscribe\b|\bsub\b|\bsubbed\b|channel|check out|check this|check my|search up|look up|follow me|go follow|my (new )?(song|songs|track|video|vids|music|channel|playlist)|our (vids|songs|video|videos|channel|playlist|link)|promo|buy|download|please like|please comment|pls like|pls comment|\d{6,}', t):
        return -1
    if re.search(r'\b(love|loved|nice|beautiful|perfect|best|awesome|great|amazing|favorite|favourite|wow|like|liked|good|wonderful|fantastic|cute|sweet|happy|miss|makes me|feel)\b', t):
        return 0
    if len(re.findall(r'[a-z]+', t)) <= 3 and not re.search(r'\b(buy|free|money|win|prize|click|link|promo|subscribe)\b', t):
        return 0
    return -1

def lf_check_creator_selfplug(text):
    import re
    t = text.lower()
    if re.search(r'\b(check|share|watch|see|listen to)\b.{0,40}\b(my|our)\b.{0,40}\b(music|video|song|songs|channel|cover|covers|page|playlist|beat|beats|track|tracks)\b', t):
        if not re.search(r'\b(should i|do you|can you|is it|did you|would you)\b', t):
            return 1
    return -1

def lf_personal_media_impact(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(subscribe|channel|check out my|my music|my video|buy|download|promo)\b', t):
        return -1
    if re.search(r'\b(makes? me|reminds? me|takes? me back|brings? back|i (really )?(feel|felt|miss|love|like)|can.?t stop|every time i (hear|watch|listen))\b', t):
        return 0
    return -1

def lf_repetitive_promo_burst(text):
    import re
    t = text.lower()
    if len(t) < 60:
        return -1
    words = re.findall(r'[a-z]+', t)
    if len(words) < 12:
        return -1
    grams = [' '.join(words[i:i+3]) for i in range(len(words)-2)]
    counts = {}
    maxc = 0
    for g in grams:
        counts[g] = counts.get(g, 0) + 1
        if counts[g] > maxc:
            maxc = counts[g]
    if maxc >= 3 and re.search(r'\b(check|subscribe|new|watch|listen|join|follow)\b', t):
        return 1
    if len(re.findall(r'\*{4,}', t)) >= 2 and re.search(r'\b(check|subscribe|new|watch|listen)\b', t):
        return 1
    return -1

def lf_imperative_channel_subscribe(text):
    import re
    t = text.lower()
    if re.search(r'\b(please|pls|kindly)\b', t) and re.search(r'\b(subscribe|sub|check|visit|see|go in|go to)\b', t) and re.search(r'\b(my|our)\b.{0,30}\b(channel|page|pagee|profile|account|video|videos)\b', t):
        if not re.search(r'\b(i|we)\s+(already\s+)?(subscribed|liked|watched)\b', t):
            return 1
    if re.search(r'\bsubscribe\b.{0,25}\b(my|our)\b.{0,25}\b(channel|page|pagee|profile|account)\b', t):
        return 1
    return -1



def lf_checkout_share_youtube(text):
    import re
    t = text.lower()
    m = re.search(r'\bcheck\s*(?:out|this|these)\b', t)
    if not m:
        return -1
    tail = t[m.end():m.end() + 80]
    if re.search(r'\byoutube\b', t) and re.search(r'\b(video|playlist|channel|link)\b', t):
        return 1
    if re.search(r'\b(our|my)\s+(channel|video|videos|vids|song|songs|track|music|playlist|page|link)\b', t):
        return 1
    if re.search(r'\b(girl|guy|boy|channel|playlist|remix|link|page|vid|video)\b', tail) and not re.search(r'\b(i|me|we)\b.{0,15}\b(love|like|enjoy)\b', tail):
        return 1
    return -1

def lf_domain_bait_pointer(text):
    import re
    t = text.lower()
    dom = re.search(r'[a-z0-9][a-z0-9\-]{2,}\.(?:com|co\.uk|net|org|info|tv|ru|me)(?![a-z])', t)
    obf = re.search(r'\bww\s+[a-z]{3,}\s+com\b|\b[a-z]{4,}\s+com\b(?![a-z])', t)
    if not (dom or obf):
        return -1
    if re.search(r'\b(check|search|look|click|follow|subscribe|watch|find|join|beneath|below|here|link)\b', t):
        return 1
    return -1



def lf_comment_upvote_bait(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:thumb|vote|upvote|like)\s+(?:this|my)\s+comment\b', t):
        return 1
    if re.search(r'\b(?:thumb|upvote)\b', t) and re.search(r'\b(?:comment|this)\b', t) and re.search(r'\b(?:please|chance|help|life)\b', t):
        return 1
    return -1

def lf_nostalgia_year_viewing(text):
    import re
    t = text.lower()
    if re.search(r'(?:subscribe|my channel|my account|my cover|my video|check out|http|www\.|search|thumb|share|comment|promo)', t):
        return -1
    if re.search(r'\b(?:who\W*s|who is|who else is|anyone|anybody)\s+(?:watching|listening|here)\b', t) and re.search(r'\b(?:19|20)\d{2}\b', t):
        return 0
    if re.search(r'\bstill\s+(?:listening|watching|here|jamming)\b', t) and re.search(r'\b(?:19|20)\d{2}\b', t):
        return 0
    if re.search(r'\bin\s+(?:19|20)\d{2}\b', t) and re.search(r'\b(?:watching|listening|here)\b', t):
        return 0
    return -1

def lf_search_checkout_cover(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:check out|checkout)\b', t):
        return -1
    if not re.search(r'\b(?:search|look up|google)\b', t):
        return -1
    if re.search(r'\b(?:cover|song|music|video|channel|playlist|remix|parody|listen)\b', t):
        return 1
    return -1



def lf_short_affect_reaction(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return ABSTAIN
    if re.search(r'https?://|www\.|\b(?:subscribe|share|comment|like\s+this\s+comment|follow|channel|buy|price|sale|discount|order|purchase)\b', t):
        return ABSTAIN
    affect = re.search(r'\b(?:sad|happy|sexy|hot|crazy|underrated|meaningful|memories|vibe|love|hate|beautiful|awesome|cute|weird|weirdo|annoying|amazing|best|worst|bad|nice)\b', t)
    if affect:
        return HAM
    return ABSTAIN

def lf_channel_cta_bundle(text):
    import re
    t = text.lower()
    cta = 0
    for p in (r'\bsubscribe\b', r'\bsuscribe\b', r'\bfollow\b', r'\bshare\b', r'\bcomment\b', r'\blike\b', r'\bwatch\b', r'\bcheck\s+(?:out|my|the)\b'):
        if re.search(p, t):
            cta += 1
    selfref = re.search(r'\b(?:my|our)\s+(?:channel|video|page|account|cover|parody)\b|\bcome\s+on\s+my\s+channel\b|\bcheck\s+my\b', t)
    bait = re.search(r'\b(?:like\s+this\s+comment|comment\s+if|share\s+this|subscribe|suscribe|follow\s+me|thumbs?\s+up\s+if)\b', t)
    if cta >= 2 and (selfref or bait):
        return SPAM
    if cta >= 3 and re.search(r'\bchannel\b', t):
        return SPAM
    return ABSTAIN

def lf_price_listing_promo(text):
    import re
    t = text.lower()
    prices = len(re.findall(r'(?:[$€£]\s?\d+|\b\d+\s?(?:usd|dollars?|eur|gbp)\b)', t))
    if prices >= 2 and re.search(r'\b(?:price|buy|purchase|order|sale|deal|discount|shipping|gb|unlocked|wifi|4g|inch|model|core|intel)\b', t):
        return SPAM
    if prices >= 1 and re.search(r'\b(?:purchase|order|buy|for\s+sale|sale|discount|price)\b', t) and re.search(r'\b(?:gb|unlocked|wifi|4g|inch|model|core|intel)\b', t):
        return SPAM
    return ABSTAIN

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_view_discussion, lf_personal_reaction, lf_short_affection_eval, lf_check_creator_selfplug, lf_personal_media_impact, lf_repetitive_promo_burst, lf_imperative_channel_subscribe, lf_checkout_share_youtube, lf_domain_bait_pointer, lf_comment_upvote_bait, lf_nostalgia_year_viewing, lf_search_checkout_cover, lf_short_affect_reaction, lf_channel_cta_bundle, lf_price_listing_promo]
