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




def lf_neg_never_return_phrase(text):
    import re
    t = text.lower()
    pats = [
        r"never (again|coming back|going back|return)",
        r"(won't|will not|would not|wouldn't) (be )?(back|return|coming back|going back)",
        r"not (worth (it|the)|coming back|going back)",
        r"would(n't| not) recommend",
        r"(don't|do not) (waste|bother)",
        r"save (your|the) (money|time|trouble)",
        r"no plans? to (return|come back|go back)",
        r"last (time|visit) (here|there|for me|coming)",
        r"(avoid|skip) this (place|one|restaurant|spot)"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_exclaim_enthusiasm(text):
    t = text.lower()
    ex = text.count("!")
    if ex == 0:
        return -1
    pos = ["delicious", "great", "love", "amazing", "best", "awesome", "perfect", "favorite", "yum", "nice", "recommend", "fresh", "friendly", "happy", "good"]
    neg = ["don't", "didn't", "wasn't", "disappoint", "rude", "worst", "terrible", "horrible", "never", "bland", "overpriced"]
    p = 0
    n = 0
    for w in pos:
        if w in t:
            p += 1
    for w in neg:
        if w in t:
            n += 1
    if ex >= 2 and p >= 2 and p > n:
        return 1
    if len(text) < 140 and p >= 1 and n == 0:
        return 1
    return -1

def lf_lb_neg_long_review(text):
    t = text.lower()
    neg = ["disappoint", "not worth", "overpriced", "rude", "horrible", "terrible", "awful", "worst", "mediocre", "bland", "dirty", "bad service", "slow service", "poor service", "never again", "not going back", "won't be back", "will not be back", "waste of money", "waste of time", "not recommend", "below average", "unfriendly", "unprofessional", "rip off", "ripoff", "greasy", "soggy", "undercooked", "overcooked", "no flavor", "not fresh", "had better", "meh"]
    pos = ["great", "delicious", "amazing", "excellent", "friendly", "fantastic", "love", "perfect", "awesome", "wonderful", "the best", "fresh", "tasty", "recommend", "attentive", "clean", "nice", "pleasant", "helpful"]
    n = 0
    p = 0
    for w in neg:
        if w in t:
            n += 1
    for w in pos:
        if w in t:
            p += 1
    tail = t[int(len(t) * 0.65):]
    for w in neg:
        if w in tail:
            n += 1
    for w in pos:
        if w in tail:
            p += 1
    if n >= 3 and n - p >= 2:
        return 0
    return -1



def lf_lb_neg_tail_verdict(text):
    import re
    if len(text) < 220:
        return -1
    t = text.lower()
    negs = ['rude','worst','terrible','horrible','disappointing','disappointed','overpriced','dirty','bland','mediocre','unfriendly','unprofessional','ignored','waited','never again','not worth','awful','nasty','sucked','crap','annoying','refund','complaint','not coming back','will not be back','never coming back','do not bother','waste of','poor service','bad service','horrible service','slow service','cold food','no flavor','never going back','never go back']
    poss = ['great','amazing','delicious','friendly','awesome','love','best','perfect','recommend','fresh','tasty','excellent','wonderful','helpful','nice','fantastic','pleasant','enjoy','favorite','reasonable','cozy','clean','good','yum']
    split = int(len(t) * 0.6)
    head = t[:split]
    tail = t[split:]
    nh = 0
    for w in negs:
        nh += len(re.findall(r'\b' + re.escape(w) + r'\b', head))
    nt = 0
    for w in negs:
        nt += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    ph = 0
    for w in poss:
        ph += len(re.findall(r'\b' + re.escape(w) + r'\b', head))
    pt = 0
    for w in poss:
        pt += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    neg = nh + 2 * nt
    pos = ph + 2 * pt
    if neg >= 3 and neg >= pos + 2:
        return 0
    return -1

def lf_pos_gem_favorite(text):
    import re
    t = text.lower()
    pats = [r'\bhidden gem\b', r'\bnew favorite\b', r'\bfavorite place\b', r'\bblown away\b', r'\bhighly recommend\b', r'\bdefinitely recommend\b', r'\bstrongly recommend\b', r'\bwould recommend\b', r'\bcan.?t wait to (go back|come back|return)\b', r'\bbest (i.?ve|i have) ever\b', r'\bworth every penny\b', r'\bdid not disappoint\b', r'\bdidn.?t disappoint\b', r'\bhit the spot\b', r'\bon point\b', r'\babsolutely love\b', r'\blove this place\b', r'\bwill be back\b', r'\bwould go back\b', r'\bwill definitely be back\b']
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_neg_never_return_phrase, lf_pos_exclaim_enthusiasm, lf_lb_neg_long_review, lf_lb_neg_tail_verdict, lf_pos_gem_favorite]
