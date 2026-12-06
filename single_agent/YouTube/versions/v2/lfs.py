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
    """对视频、音乐或表演的直接评价，排除推广线索。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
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




def lf_promo_call_to_action_spam(text):
    '''要求查看、搜索他人内容或请求订阅的推广式号召。'''
    import re
    text = text.lower()
    if re.search(r'\bcheck\s*(?:out|this\s+out)\b', text):
        return SPAM
    if re.search(r'\bcheck\s+(?:my|our)\b.{0,30}\b(?:channel|page|video|music|profile|out)\b', text):
        return SPAM
    if re.search(r'\bsearch\s+up\b', text):
        return SPAM
    if re.search(r'\b(?:subscribe|sub)\s+(?:to\s+)?(?:my|me)\b|\bsub\s+for\s+sub\b|\bsub4sub\b', text):
        return SPAM
    if re.search(r'\b(?:view|like)\b.{0,25}\bsubscribe\b', text):
        return SPAM
    return ABSTAIN

def lf_sales_listing_spam(text):
    '''多条价格或商品清单配合购买、网站等商业引导。'''
    import re
    text = text.lower()
    prices = re.findall(r'[$£€]\s*\d+', text)
    if len(prices) >= 2 and re.search(r'\b(?:visit|website|site|purchase|buy|order|online|price)\b', text):
        return SPAM
    if re.search(r'\bprice\s*:\s*[$£€]\s*\d+', text) and re.search(r'\b(?:website|online|purchase|visit|buy|order)\b', text):
        return SPAM
    if re.search(r'\bvisit\s+(?:the\s+)?site\b', text) and re.search(r'[$£€]', text):
        return SPAM
    return ABSTAIN

def lf_short_harmless_ham(text):
    '''不含推广或链接的短评和表情，通常是正常互动。'''
    import re
    text = text.lower().strip()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|nl|in|co|ly|tv)\b', text):
        return ABSTAIN
    if re.search(r'[$£€]', text):
        return ABSTAIN
    if re.search(r'\b(?:check|visit|search|look\s+up|subscribe|sub|follow|buy|sale|price|order|download|money|cash|earn|prize|free|channel|page|profile|video)\b', text):
        return ABSTAIN
    if re.search(r'\b\d{3,}\b', text):
        return ABSTAIN
    words = re.findall(r'[a-z]+', text)
    if len(text) <= 50 and len(words) <= 7:
        return HAM
    return ABSTAIN

def lf_general_public_sentiment_ham(text):
    '''对歌曲、表演或人物的情绪评价，排除商业或订阅引导。'''
    import re
    text = text.lower()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|nl|in|co|ly|tv)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:subscribe|sub|my\s+channel|my\s+page|check\s*(?:out|this\s+out)|check\s+my|visit|search\s+up|download|buy|sale|price|order|money|cash|earn|prize|free|follow\s+me|thumbs?\s+up|like\s+this\s+comment)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:love|like|enjoy|happy|great|amazing|awesome|beautiful|best|nice|cool|perfect|wonderful|cute|funny|miss|remember|nostalgic|favorite|favourite|good|weird|boring|worst|hate|bad|different|epic|angel|talented|gorgeous|pretty|classic|masterpiece)\b', text):
        return HAM
    if re.search(r'\b(?:felt\s+old|years?\s+old|still\s+watching|takes\s+me\s+back)\b', text):
        return HAM
    return ABSTAIN

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_promo_call_to_action_spam, lf_sales_listing_spam, lf_short_harmless_ham, lf_general_public_sentiment_ham]
