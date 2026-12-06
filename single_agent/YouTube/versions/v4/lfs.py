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
    import re
    text = text.lower()
    if re.search(r'[ｈｗｅｂａｙｔｐ]', text) and re.search(r'ｈｔｔｐ|ｗｗｗ|ｅｂａｙ|ａｄｆ|ｂｉｔ', text):
        return SPAM
    link = re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|ly|co|tv|me|be)\b', text)
    strong = re.search(r'\b(?:adf\.ly|bit\.ly|goo\.gl|tinyurl\.com|tsu\.co|teespring\.com|shhort\.com|bubblews\.com|ebay\.com|facebook\.com/pages)\b', text)
    action = re.search(r'\b(?:check|visit|click|download|sign\s+up|subscribe|suscribe|earn|free|read\s+more|go\s+to|listen|watch|buy|order|purchase|need\s+money|enjoy|add\s+me|follow|support|like\s+(?:my|fr)|thumbs?\s+up)\b', text)
    self_ref = re.search(r'\b(?:my|our)\b.{0,40}\b(?:channel|page|account|videos?|songs?|music|cover|content|profile)\b', text)
    if strong:
        return SPAM
    if link and action:
        return SPAM
    if link and self_ref:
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
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|ly|co|tv|me|be)\b', text):
        return ABSTAIN
    if re.search(r'[ｈｗｅｂａｙｔｐ]', text):
        return ABSTAIN
    if re.search(r'\b(?:subscribe|suscribe|check\s+out|my\s+channel|my\s+videos?|follow\s+me|earn|prize|buy|sale|price|order|download|money|cash|free|whatsapp)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:thumbs?\s+up\s+if|thumbs?\s+this\s+up|like\s+this\s+comment|like\s+this\s+video\s+(?:if|and|then))\b', text):
        return ABSTAIN
    if re.search(r'\b\d{7,}\b|\b1\s+\d{3}\s+\d{3}\s+\d{3}\b', text):
        return ABSTAIN
    opinion = r'\b(?:love|like|hate|great|amazing|beautiful|awesome|best|worst|boring|good|nice|cool|perfect|talented|gorgeous|pretty)\b'
    subject = r'\b(?:song|songs|music|video|videos|voice|dance|performance|singer|beat|lyrics|cover)\b'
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
    import re
    text = text.lower()
    if re.search(r'\bcheck\s*(?:out|this\s+out)\b', text):
        return SPAM
    if re.search(r'\bcheck\s+(?:my|our)\b.{0,30}\b(?:channel|page|video|videos|music|profile|out)\b', text):
        return SPAM
    if re.search(r'\bsearch\s+up\b', text):
        return SPAM
    if re.search(r'\b(?:subscribe|sub|suscribe)\s+(?:to\s+)?(?:my|our|me)\b|\bsub\s+for\s+sub\b|\bsub4sub\b', text):
        return SPAM
    if re.search(r'\b(?:please|pls|plz|pleas)\s+(?:subscribe|sub)\b', text):
        return SPAM
    if re.search(r'\b(?:subscribe|sub|suscribe)\b.{0,30}\b(?:my|our|the)\s+(?:channel|page|account)\b', text):
        return SPAM
    if re.search(r'\b(?:my|our)\s+(?:channel|page|account)\b.{0,30}\b(?:subscribe|sub|suscribe)\b', text):
        return SPAM
    if re.search(r'\bchannel\b.{0,20}\b(?:subscribe|sub|suscribe)\b', text):
        return SPAM
    if re.search(r'\b(?:go|come|comes|look|see|watch|listen|share|support|help)\b.{0,60}\b(?:my|our)\b.{0,30}\b(?:channel|page|account|video|videos|song|songs|music|cover|content|profile)\b', text):
        return SPAM
    if re.search(r'\b(?:my|our)\s+(?:new\s+)?(?:channel|page|account|video|videos|song|songs|music|cover|content)\b.{0,50}\b(?:watch|listen|check|share|subscribe|sub|suscribe|support|view|like)\b', text):
        return SPAM
    if re.search(r'\b(?:watch|listen|see|look|share)\b.{0,25}\b(?:my|our)\b.{0,20}\b(?:videos?|channel|page|songs?|music|cover|account)\b', text):
        return SPAM
    if re.search(r'\b(?:view|like)\b.{0,25}\b(?:subscribe|suscribe)\b', text):
        return SPAM
    if re.search(r'\b(?:thumbs?\s+up\s+if|thumbs?\s+this\s+up|like\s+this\s+comment|like\s+(?:the\s+)?comment\s+(?:then|and))\b', text):
        return SPAM
    if re.search(r'\b(?:paid\s+surveys?|surveys?\s+from\s+home|work\s+from\s+home|extra\s+income|financial\s+freedom)\b', text):
        return SPAM
    if re.search(r'\bmake\b.{0,30}\b\d{3,}\b.{0,25}\b(?:bucks|dollars|monthly|per\s+month|a\s+month)\b', text):
        return SPAM
    if re.search(r'\b\d{8,}\b.{0,50}\b(?:number|nummber|numbr|call|contact|phone|whatsapp|text|share)\b', text):
        return SPAM
    if re.search(r'\b(?:number|nummber|numbr|call|contact|phone|whatsapp)\b.{0,50}\b\d{8,}\b', text):
        return SPAM
    if re.search(r'\b1\s+\d{3}\s+\d{3}\s+\d{3}\b', text):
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
    import re
    text = text.lower().strip()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|nl|in|co|ly|tv|be)\b', text):
        return ABSTAIN
    if re.search(r'[ｈｗｅｂａｙｔｐ]', text):
        return ABSTAIN
    if re.search(r'[$£€]', text):
        return ABSTAIN
    if re.search(r'\b(?:check|visit|search|look\s+up|subscribe|suscribe|sub|follow|buy|sale|price|order|download|money|cash|earn|prize|free|channel|page|profile|video|my\s+videos?|my\s+music|my\s+song|my\s+cover|thumbs?\s+up|like\s+this\s+comment)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:watch|listen|see|look|share)\b.{0,25}\b(?:my|our)\b.{0,20}\b(?:videos?|channel|page|songs?|music|cover|account)\b', text):
        return ABSTAIN
    if re.search(r'\b\d{3,}\b', text):
        return ABSTAIN
    words = re.findall(r'[a-z]+', text)
    if len(text) <= 50 and len(words) <= 7:
        return HAM
    return ABSTAIN

def lf_general_public_sentiment_ham(text):
    import re
    text = text.lower()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|nl|in|co|ly|tv|be)\b', text):
        return ABSTAIN
    if re.search(r'[ｈｗｅｂａｙｔｐ]', text):
        return ABSTAIN
    if re.search(r'\b(?:subscribe|suscribe|sub|my\s+channel|my\s+page|check\s*(?:out|this\s+out)|check\s+my|visit|search\s+up|download|buy|sale|price|order|money|cash|earn|prize|free|follow\s+me|thumbs?\s+up|like\s+this\s+comment|whatsapp|phone)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:paid\s+surveys?|work\s+from\s+home|need\s+money|financial\s+freedom)\b', text):
        return ABSTAIN
    if re.search(r'\b\d{7,}\b|\b1\s+\d{3}\s+\d{3}\s+\d{3}\b|\b\d{3,}\s+\d{3,}\s+\d{3,}\b', text):
        return ABSTAIN
    sentiment = r'\b(?:love|like|enjoy|happy|great|amazing|awesome|beautiful|best|nice|cool|perfect|wonderful|cute|funny|miss|remember|nostalgic|favorite|favourite|good|weird|boring|worst|hate|bad|different|epic|angel|talented|gorgeous|pretty|classic|masterpiece|sexy|hot|crazy|incredible|stunning|lovely)\b'
    if re.search(sentiment, text):
        return HAM
    if re.search(r'\b(?:felt\s+old|years?\s+old|still\s+watching|takes\s+me\s+back|think\s+about|reminds?\s+me\s+of|hear\s+this\s+song|watch(?:ed|ing)\s+this|who(?:se)?\s+watching)\b', text):
        return HAM
    return ABSTAIN



def lf_sub4sub_selfpromo_spam(text):
    import re
    t = text.lower()
    if re.search(r'\bsub4sub\b|\bsub\s*for\s*sub\b|\bsubscribe\s*for\s*subscribe\b', t):
        return SPAM
    if re.search(r'\b(?:please|pls|plz)?\s*(?:sub|subscribe|subcribe|suscribe)\s+(?:to\s+)?(?:me|us|my|our)\b', t):
        return SPAM
    if re.search(r'\b(?:i.?ll|i\s+will|we.?ll|we\s+will)\s+(?:sub|subscribe|subcribe|suscribe)\s+back\b', t):
        return SPAM
    if re.search(r'\b(?:sub|subscribe|subcribe|suscribe)\s+back\b', t):
        return SPAM
    if re.search(r'\b(?:sub|subscribe|subcribe|suscribe)\b.{0,35}\b(?:my|our)\b.{0,25}\b(?:channel|page|account|video|videos|song|songs|music|cover|content)\b', t):
        return SPAM
    if re.search(r'\b(?:my|our)\b.{0,25}\b(?:channel|page|account|video|videos|song|songs|music|cover|content)\b.{0,45}\b(?:sub|subscribe|subcribe|suscribe)\b', t):
        return SPAM
    if re.search(r'\b(?:check|come|go|look|see)\s+(?:me|us)\s+out\b', t):
        return SPAM
    if re.search(r'\bcheck\s+(?:out\s+)?(?:my|our)\b.{0,30}\b(?:channel|page|video|videos|music|cover|songs?|content|profile)\b', t):
        return SPAM
    if re.search(r'\bcheck\s+out\b.{0,45}\b(?:my|our)\b.{0,30}\b(?:channel|page|video|videos|music|cover|songs?|content|profile)\b', t):
        return SPAM
    if re.search(r'\b(?:check|look|see)\s+(?:it|this)\s+out\b.{0,60}\b(?:subscribe|sub|channel|page|video|videos|music|songs?)\b', t):
        return SPAM
    if re.search(r'\b(?:new|small)\b.{0,20}\b(?:on\s+youtube|youtuber|channel)\b', t) and re.search(r'\b(?:subscribe|sub|check|view|watch|support|help)\b', t):
        return SPAM
    if re.search(r'\b(?:i|we)\s+(?:just\s+)?(?:make|made|upload|uploaded)\b.{0,35}\b(?:videos?|channel|content)\b', t) and re.search(r'\b(?:help|check|view|watch|subscribe|support)\b', t):
        return SPAM
    if re.search(r'\b(?:help\s+me\s+out|support\s+me)\b.{0,60}\b(?:check|view|watch|subscribe|channel|video|videos)\b', t):
        return SPAM
    if re.search(r'\b(?:don.?t|do\s+not)\s+forget\s+to\s+(?:subscribe|sub)\b', t):
        return SPAM
    if re.search(r'\b(?:go|come|see|look)\b.{0,40}\b(?:our|my)\s+(?:channel|page|video|videos|music|songs?)\b.{0,50}\b(?:subscribe|sub|check|view|watch)\b', t):
        return SPAM
    return ABSTAIN

def lf_metric_milestone_discussion_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|ly|co|tv|me|be|uk|nl|in)\b', t):
        return ABSTAIN
    if re.search(r'[ｈｗｅｂａｙｔｐ]', t):
        return ABSTAIN
    if re.search(r'\b(?:subscribe|sub|subcribe|suscribe|check\s*(?:out|us|me)|follow\s+me|my\s+channel|my\s+videos?|our\s+(?:channel|videos?)|buy|sale|price|order|money|cash|earn|prize|whatsapp|phone)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:thumbs?\s+up|like\s+this\s+comment|share\s+this\s+video)\b', t):
        return ABSTAIN
    metric = r'\b(?:views?|viewers?|likes?|dislik\w*|comments?|subscribers?|subs?|streams?|plays?)\b'
    if re.search(r'\bfirst\b.{0,50}\b(?:reach|hit|get|make\s+it)\b.{0,40}\b(?:million|billion|thousand|views?|likes?|subscribers?)\b', t):
        return HAM
    if re.search(r'\b(?:video|song|channel|comment|youtube)\b.{0,60}\b(?:million|billion|thousand|k)\b', t) and re.search(r'\b(?:hit|get|got|reach|reached|first|views?|likes?|comments?|subscribers?)\b', t):
        return HAM
    if re.search(metric, t) and re.search(r'\b\d', t):
        return HAM
    if re.search(metric, t) and re.search(r'\b(?:more|less|fake|real|only|just|million|billion|thousand)\b', t):
        return HAM
    return ABSTAIN

def lf_question_discussion_ham(text):
    import re
    t = text.lower().strip()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|ly|co|tv|me|be|uk|nl|in)\b', t):
        return ABSTAIN
    if re.search(r'[ｈｗｅｂａｙｔｐ]', t):
        return ABSTAIN
    if re.search(r'\b(?:subscribe|sub|subcribe|suscribe|check\s*(?:out|us|me)|follow\s+me|my\s+channel|my\s+videos?|our\s+(?:channel|videos?)|buy|sale|price|order|money|cash|earn|prize|whatsapp|phone|free|download|website|site)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:my|our)\s+(?:channel|page|account|video|videos|song|songs|music|cover|content|dream|name)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:help\s+me|support\s+me|check\s+(?:me|us|it|this|out)|view\s+this|visit|sub4sub|subscribe)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:thumbs?\s+up|like\s+this\s+comment|share\s+this\s+video)\b', t):
        return ABSTAIN
    if '?' in text:
        return HAM
    if re.search(r'\b(?:in\s+my\s+opinion|i\s+think|i\s+feel|imo)\b', t):
        return HAM
    if re.search(r'\b(?:why|what|how|when|where|who|whose|which|anybody|anyone)\b', t):
        return HAM
    return ABSTAIN

def lf_year_nostalgia_ham(text):
    import re
    t = text.lower().strip()
    if re.search(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz|ly|co|tv|me|be|uk|nl|in)\b', t):
        return ABSTAIN
    if re.search(r'[ｈｗｅｂａｙｔｐ]', t):
        return ABSTAIN
    if re.search(r'[$£€]', t):
        return ABSTAIN
    if re.search(r'\b(?:subscribe|sub|subcribe|suscribe|check\s*(?:out|us|me)|follow\s+me|my\s+channel|my\s+videos?|buy|sale|price|order|money|cash|earn|prize|free|download|website|site|whatsapp|phone)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:thumbs?\s+up|like\s+this\s+comment|share\s+this\s+video)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:19[5-9]\d|20[0-2]\d)\b', t):
        if re.search(r'\b(?:back|when|years?|nostalgia|remember|old|childhood|good|great|best|era|pop|music|song|video|life|times?|then|now|watching|watch)\b', t):
            return HAM
        if len(t) <= 30 and not re.search(r'\b\d{7,}\b', t):
            return HAM
    return ABSTAIN

def lf_social_follow_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:follow|add|dm|message|text|contact|hit)\s+(?:me|us)\b.{0,40}\b(?:on|at|via|in)?\b.{0,25}\b(?:instagram|insta|ig|snapchat|snap|twitter|facebook|fb|kik|telegram|whatsapp|tiktok|youtube)\b', t):
        return SPAM
    if re.search(r'\b(?:instagram|insta|ig|snapchat|snap|twitter|facebook|fb|kik|telegram|whatsapp|tiktok|youtube)\b.{0,40}\b(?:follow|add|dm|message|contact)\s+(?:me|us)\b', t):
        return SPAM
    if re.search(r'\b(?:follow\s+me|add\s+me|dm\s+me|contact\s+me)\b', t) and re.search(r'\b(?:instagram|insta|ig|snapchat|snap|twitter|facebook|fb|kik|telegram|tiktok|whatsapp)\b|@\w+', t):
        return SPAM
    if re.search(r'\b(?:check|look|see|watch|view)\s+(?:me|us)\s+out\b', t):
        return SPAM
    if re.search(r'\bhelp\s+me\s+out\b.{0,70}\b(?:check|view|watch|subscribe|channel|video|videos)\b', t):
        return SPAM
    if re.search(r'\b(?:i|we)\s+(?:just\s+)?(?:hit|make|made|upload|uploaded)\b.{0,40}\b(?:subscribers?|videos?|channel|content)\b', t) and re.search(r'\b(?:help|check|view|watch|subscribe|support)\b', t):
        return SPAM
    if re.search(r'\b(?:follow|add|dm)\s+(?:me|us)\b', t) and re.search(r'\b\d{5,}\b|@\w+', t):
        return SPAM
    return ABSTAIN

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_promo_call_to_action_spam, lf_sales_listing_spam, lf_short_harmless_ham, lf_general_public_sentiment_ham, lf_sub4sub_selfpromo_spam, lf_metric_milestone_discussion_ham, lf_question_discussion_ham, lf_year_nostalgia_ham, lf_social_follow_spam]
