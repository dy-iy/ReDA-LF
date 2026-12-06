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

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|"
        r"can't wait to (?:go back|return)|love this place)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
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




def lf_pos_enthusiasm(text):
    t = text.lower()
    ex = t.count("!")
    if ex < 1:
        return -1
    killers = ["never again", "not worth", "won't be back", "would not recommend", "don't bother", "waste of"]
    for k in killers:
        if k in t:
            return -1
    pos = ["great", "awesome", "amazing", "delicious", "love", "best", "perfect", "excellent", "friendly", "recommend", "favorite", "fantastic", "wonderful", "so good", "highly recommend", "must try", "definitely be back", "come back", "yum", "cute", "clean"]
    neg = ["rude", "terrible", "horrible", "awful", "worst", "disappoint", "bland", "dirty", "overpriced", "slow", "dry", "cold"]
    ps = 0
    for w in pos:
        c = t.count(w)
        if c > 3:
            c = 3
        ps += c
    ns = 0
    for w in neg:
        c = t.count(w)
        if c > 3:
            c = 3
        ns += c
    if ps >= 3 and ps >= 2 * ns + 2 and (ex >= 2 or ps >= 4):
        return 1
    return -1

def lf_neg_net_balance(text):
    import re
    t = text.lower()
    neg_words = ["disappoint", "mediocre", "nothing special", "overpriced", "rip off", "rip-off", "rude", "unfriendly", "bland", "greasy", "soggy", "stale", "overcooked", "undercooked", "horrible", "terrible", "awful", "worst", "dirty", "dry", "not worth", "not good", "not great", "not impressed", "never again", "waste of", "not recommend", "no flavor", "meh", "subpar", "underwhelming", "bad service", "poor service", "long wait", "took forever"]
    pos_words = ["great", "good", "delicious", "amazing", "awesome", "excellent", "perfect", "friendly", "love", "loved", "best", "fresh", "reasonable", "recommend", "enjoyed", "favorite", "attentive", "helpful", "tasty", "fantastic", "wonderful", "impressed", "generous", "pleasant", "solid", "worth it", "will be back"]
    ns = 0
    ps = 0
    for w in neg_words:
        c = t.count(w)
        if c > 3:
            c = 3
        ns += c
    for w in pos_words:
        c = t.count(w)
        if c > 3:
            c = 3
        ps += c
    idx = int(len(t) * 0.62)
    tail = t[idx:]
    ns_t = 0
    ps_t = 0
    for w in neg_words:
        ns_t += tail.count(w)
    for w in pos_words:
        ps_t += tail.count(w)
    ns += 1.4 * ns_t
    ps += 1.4 * ps_t
    last = None
    for m in re.finditer(r"\b(?:but|however|though|although|unfortunately|sadly|except|overall)\b", t):
        last = m
    if last is not None:
        seg = t[last.end():]
        ns_c = 0
        ps_c = 0
        for w in neg_words:
            ns_c += seg.count(w)
        for w in pos_words:
            ps_c += seg.count(w)
        ns += 1.8 * ns_c
        ps += 1.8 * ps_c
    if ns >= 3 and ns - 0.8 * ps >= 2.0:
        return 0
    return -1

def lf_neg_verdict_pattern(text):
    import re
    t = text.lower()
    strong = [r"\bnot worth\b", r"\bwaste of (?:money|time)", r"\bnever (?:again|coming back|going back)", r"\bwon'?t be (?:back|returning|going back)", r"\bwill not be (?:back|returning|going back)", r"\bwould(?: not|n't) (?:go|come|return) back", r"\b(?:do not|don't|can't|cannot|wouldn'?t) recommend", r"\b(?:save your money|don'?t bother|skip (?:this|it)|stay away|avoid this)", r"\brip[- ]?off", r"\bnot going back\b"]
    weak = [r"\bdisappoint", r"\boverpriced", r"\bmediocre", r"\bnothing special\b", r"\bunderwhelm", r"\bnot impressed\b", r"\bmeh\b", r"\bsubpar", r"\bshould'?ve? (?:have )?gone"]
    s = 0
    for p in strong:
        s += len(re.findall(p, t))
    if s >= 1:
        return 0
    w = 0
    for p in weak:
        w += len(re.findall(p, t))
    if w >= 2:
        return 0
    return -1

def lf_neg_negated_praise(text):
    import re
    t = text.lower()
    pats = [r"\b(?:not|n't|never)\s+(?:\w+\s+){0,2}(?:good|great|impressive|impressed|happy|worth|nice|fresh|friendly|helpful|delicious|clean|recommend|better|best|special|fan|my favorite)\b", r"\bnot what (?:we|i) (?:expected|hoped|wanted)\b", r"\bnothing special\b", r"\bnever again\b", r"\bnot coming back\b", r"\bwon't be (?:back|returning)\b", r"\bwould(?: not|n't) (?:go|come) back\b"]
    hits = 0
    for p in pats:
        hits += len(re.findall(p, t))
    if hits >= 2:
        return 0
    if hits == 1:
        neg2 = ["disappoint", "mediocre", "overpriced", "bland", "dry", "rude", "slow", "dirty", "cold", "meh", "sadly", "unfortunately", "took forever"]
        c = 0
        for w in neg2:
            if w in t:
                c += 1
        if c >= 2:
            return 0
    return -1

def lf_pos_net_balance(text):
    import re
    t = text.lower()
    pos_words = ["delicious", "amazing", "awesome", "excellent", "fantastic", "wonderful", "perfect", "friendly", "attentive", "helpful", "great", "love", "loved", "best", "fresh", "reasonable", "recommend", "enjoyed", "favorite", "tasty", "generous", "pleasant", "solid", "good", "impressed", "accommodating", "welcoming", "worth it", "will be back", "came back"]
    neg_words = ["disappoint", "mediocre", "nothing special", "overpriced", "rude", "unfriendly", "bland", "greasy", "soggy", "stale", "horrible", "terrible", "awful", "worst", "poor", "dirty", "dry", "not worth", "not good", "never again", "waste of", "not recommend", "meh", "subpar", "underwhelming", "sadly"]
    ps = 0
    ns = 0
    for w in pos_words:
        c = t.count(w)
        if c > 3:
            c = 3
        ps += c
    for w in neg_words:
        c = t.count(w)
        if c > 3:
            c = 3
        ns += c
    idx = int(len(t) * 0.62)
    tail = t[idx:]
    ps_t = 0
    ns_t = 0
    for w in pos_words:
        ps_t += tail.count(w)
    for w in neg_words:
        ns_t += tail.count(w)
    ps += 1.4 * ps_t
    ns += 1.4 * ns_t
    last = None
    for m in re.finditer(r"\b(?:but|however|though|although|unfortunately|sadly|except|overall)\b", t):
        last = m
    if last is not None:
        seg = t[last.end():]
        ps_c = 0
        ns_c = 0
        for w in pos_words:
            ps_c += seg.count(w)
        for w in neg_words:
            ns_c += seg.count(w)
        ps += 1.8 * ps_c
        ns += 1.8 * ns_c
    if ps >= 3 and ps - 0.8 * ns >= 2.0:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_enthusiasm, lf_neg_net_balance, lf_neg_verdict_pattern, lf_neg_negated_praise, lf_pos_net_balance]
