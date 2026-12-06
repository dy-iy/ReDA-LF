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


LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer,
       lf_video_opinion, lf_view_discussion, lf_personal_reaction]
