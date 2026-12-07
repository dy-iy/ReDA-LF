"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|amazing|great|outstanding)\s+(?:service|staff|experience|customer service)\b"
        r"|\b(?:the|our) (?:staff|waiter|waitress) (?:was|were) "
        r"(?:very |really )?(?:friendly|helpful|attentive)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_product(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:delicious|fantastic|amazing|excellent|great)\s+(?:food|meal|pizza|sushi|coffee|burger|haircut|repair)\b"
        r"|\b(?:the|my) (?:food|meal|pizza|sushi|coffee|burger) (?:was|is) "
        r"(?:really |absolutely )?(?:delicious|excellent|fantastic)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_return(text):
    import re
    t = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wouldn'?t|don'?t|didn'?t)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|"
        r"can'?t wait to (?:go back|return|come back)|love this place)\b"
    )
    pos_lex = ["great", "good", "delicious", "amazing", "friendly", "excellent", "perfect", "fantastic", "awesome", "tasty", "fresh", "enjoy", "wonderful", "impressed", "favorite", "best", "helpful", "attentive", "superb", "outstanding", "generous"]
    neg_strong = ["horrible", "terrible", "awful", "worst", "rude", "disgusting", "nasty", "yuck", "crap", "hated", "hate", "unacceptable", "never again", "stay away", "waste of", "not worth", "won't be back", "never be back", "never going back", "not recommend", "don't recommend"]
    nneg = sum(1 for w in neg_strong if w in t)
    npos = sum(1 for w in pos_lex if w in t)
    for m in re.finditer(pattern, t):
        if m.group(1) is not None:
            continue
        pre = t[max(0, m.start() - 45):m.start()]
        if re.search(r"\b(?:used to|wanted to|really wanted to|wish|would love to|would have|should have|talked about|dreamed of|hoped to|tried to)\s+(?:\w+\s+){0,2}$", pre):
            continue
        phrase = m.group(0)
        if "recommend" in phrase:
            post = t[m.end():m.end() + 50]
            if re.search(r"\b(?:any other|another|elsewhere|somewhere else|other (?:place|service|company|restaurant|option))\b", post):
                continue
        if re.search(r"can'?t wait", phrase):
            if nneg >= 2 and npos == 0:
                continue
        return 1
    return ABSTAIN


def lf_negative_service(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:terrible|awful|horrible|rude|unprofessional|slow)\s+"
        r"(?:service|staff|waiter|waitress|experience|customer service)\b"
        r"|\b(?:the|our) (?:service|staff|waiter|waitress) (?:is|was|were) (?:very |really )?"
        r"(?:terrible|awful|horrible|rude|unprofessional)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_quality(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:disgusting|inedible|stale|undercooked|overcooked)\s+(?:food|meal|pizza|sushi|chicken|burger)\b"
        r"|\b(?:the|my) (?:food|meal|pizza|sushi|chicken|burger) (?:was|came out) "
        r"(?:completely |still )?(?:cold|inedible|undercooked|overcooked|burnt)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_return(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:never (?:go|going|come|coming) back|will (?:not|never) (?:return|be back)|"
        r"won't be back|do not recommend|don't recommend|avoid this place|"
        r"worst (?:service|experience|restaurant))\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_lexpos_net(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.6):]
    pos = ["great", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "fantastic", "awesome", "tasty", "fresh", "recommend", "enjoy", "wonderful", "impressed", "favorite", "best", "helpful", "attentive", "glad", "superb", "outstanding", "generous", "must try", "will be back"]
    neg = ["worst", "horrible", "terrible", "awful", "rude", "bland", "overpriced", "soggy", "disappoint", "not worth", "waste of", "dirty", "mediocre", "unfortunately", "gross", "stale", "burnt", "unacceptable", "refund", "never again", "won't be back", "don't recommend", "waited", "wrong order"]
    ps = 0
    ns = 0
    for w in pos:
        ps += t.count(w) + tail.count(w)
    for w in neg:
        ns += t.count(w) + tail.count(w)
    if ps >= 3 and ps - ns >= 3:
        return 1
    return -1

def lf_pos_short_praise(text):
    t = text.lower()
    if len(t) > 400:
        return -1
    pos = ["great", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "fantastic", "awesome", "tasty", "fresh", "good", "nice", "best", "helpful", "recommend", "enjoy", "wonderful", "yum", "super"]
    neg = ["worst", "horrible", "terrible", "rude", "bland", "disappoint", "not", "never", "bad", "awful", "dirty", "overpriced", "soggy", "stale", "meh", "unfortunately"]
    ps = 0
    for w in pos:
        ps += t.count(w)
    ns = 0
    for w in neg:
        ns += t.count(w)
    if ps >= 2 and ns == 0:
        return 1
    if t.count("!") >= 2 and ps >= 2 and ns == 0:
        return 1
    if ps >= 3 and ps - ns >= 3:
        return 1
    return -1

def lf_neg_verdict_phrase(text):
    import re
    t = text.lower()
    if "highly recommend" in t or "will be back" in t:
        return -1
    pats = [r"never (?:be )?(?:coming |going )?back", r"won'?t be (?:back|returning)", r"will not (?:be back|return|go back)", r"not worth (?:the|it|my)", r"save (?:your|my) money", r"don'?t (?:waste|bother)", r"would ?n'?o?t? ?recommend", r"don'?t recommend", r"avoid (?:this|it)", r"stay away", r"steer clear", r"never again", r"waste of (?:time|money)"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_lexneg_net(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.65):]
    neg = ["disappoint", "worst", "horrible", "terrible", "awful", "rude", "bland", "overpriced", "soggy", "never again", "not worth", "waste of", "dirty", "mediocre", "unfortunately", "gross", "stale", "burnt", "no flavor", "poor", "unacceptable", "refund", "ripped off", "not going back", "won't be back", "don't recommend"]
    pos = ["great", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "fantastic", "awesome", "tasty", "fresh", "recommend", "enjoy", "wonderful", "impressed", "favorite", "best", "helpful", "attentive", "glad"]
    ns = 0
    ps = 0
    for w in neg:
        ns += t.count(w) + tail.count(w)
    for w in pos:
        ps += t.count(w) + tail.count(w)
    if ns >= 2 and ns - ps >= 3:
        return 0
    return -1

def lf_neg_complaint_arc(text):
    t = text.lower()
    narr = ["told", "asked", "said", "waited", "wait", "minutes", "manager", "finally", "refund", "charged", "called", "wrong order"]
    negs = ["bad", "worst", "disappoint", "rude", "cold", "wrong", "soggy", "bland", "overpriced", "unfortunately", "terrible", "awful", "ignored", "never came"]
    pos = ["great", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "fantastic", "awesome", "tasty", "fresh", "recommend", "enjoy", "wonderful"]
    nc = 0
    for w in narr:
        nc += t.count(w)
    ns = 0
    for w in negs:
        ns += t.count(w)
    ps = 0
    for w in pos:
        ps += t.count(w)
    if nc >= 3 and ns >= 3 and ns - ps >= 2:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_lexpos_net, lf_pos_short_praise, lf_neg_verdict_phrase, lf_lexneg_net, lf_neg_complaint_arc]
