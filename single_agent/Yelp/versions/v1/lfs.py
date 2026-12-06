"""Yelp 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re
    text = text.lower()
    if re.search("\\b(?:not|never|hardly|wasn't|isn't)\\b", text):
        return ABSTAIN
    if re.search('\\b(?:excellent|wonderful|amazing|great|outstanding)\\s+(?:service|staff|experience|customer service)\\b', text):
        return 1
    return ABSTAIN


def lf_positive_product(text):
    import re
    text = text.lower()
    if re.search("\\b(?:not|never|hardly|wasn't|isn't)\\b", text):
        return ABSTAIN
    if re.search('\\b(?:delicious|fantastic|amazing|excellent|great)\\s+(?:food|meal|pizza|sushi|coffee|burger|haircut|repair)\\b', text):
        return 1
    return ABSTAIN


def lf_positive_return(text):
    import re
    text = text.lower()
    if re.search("\\b(?:not|never|wouldn't|don't)\\b", text):
        return ABSTAIN
    if re.search("\\b(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|can't wait to (?:go back|return)|love this place)\\b", text):
        return 1
    return ABSTAIN


def lf_negative_service(text):
    import re
    text = text.lower()
    if re.search("\\b(?:not|never|wasn't|isn't)\\b", text):
        return ABSTAIN
    if re.search('\\b(?:terrible|awful|horrible|rude|unprofessional|slow)\\s+(?:service|staff|waiter|waitress|experience|customer service)\\b', text):
        return 0
    return ABSTAIN


def lf_negative_quality(text):
    import re
    text = text.lower()
    if re.search("\\b(?:not|never|wasn't|isn't)\\b", text):
        return ABSTAIN
    if re.search('\\b(?:disgusting|inedible|stale|undercooked|overcooked)\\s+(?:food|meal|pizza|sushi|chicken|burger)\\b', text):
        return 0
    return ABSTAIN


def lf_negative_return(text):
    import re
    text = text.lower()
    if re.search("\\b(?:never (?:go|going|come|coming) back|will (?:not|never) (?:return|be back)|won't be back|do not recommend|don't recommend|avoid this place|worst (?:service|experience|restaurant))\\b", text):
        return 0
    return ABSTAIN


LFS = [
    lf_positive_service,
    lf_positive_product,
    lf_positive_return,
    lf_negative_service,
    lf_negative_quality,
    lf_negative_return,
]
