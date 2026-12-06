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
    import re
    t = text.lower()
    ex = text.count("!")
    if ex == 0:
        return -1
    pos = ["delicious", "great", "love", "amazing", "best", "awesome", "perfect", "favorite", "yum", "nice", "recommend", "fresh", "friendly", "happy", "good"]
    neg = ["don't", "didn't", "wasn't", "disappoint", "rude", "worst", "terrible", "horrible", "never", "bland", "overpriced", "poor", "forgot", "avoid", "waste", "not worth"]
    p = 0
    n = 0
    for w in pos:
        if w in t:
            p += 1
    for w in neg:
        if w in t:
            n += 1
    pos_alt = "|".join(pos)
    if re.search(r"\b(?:not|never|no|hardly|barely|isn't|wasn't|aren't|weren't|don't|didn't|doesn't|won't|wouldn't|can't|couldn't)\b[^.!?]{0,35}\b(?:" + pos_alt + r")\b", t):
        p = max(0, p - 1)
    tail = re.split(r"[.!?]+|\bbut\b|\bhowever\b|\balthough\b|\bthough\b|\bunfortunately\b|\bexcept\b|\buntil\b", t)[-1]
    if re.search(r"\b(?:never|not|won't|wouldn't|don't|didn't|wasn't|worst|terrible|horrible|rude|disappoint|poor|bland|overpriced|forgot|avoid|waste)\b", tail):
        return -1
    if n >= 2 and n >= p:
        return -1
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



def lf_neg_complaint_escalation(text):
    import re
    t = text.lower()
    patterns = [r"\bout of business\b", r"\b(closed|closing) (down|for good)?\b", r"\bnever (again|coming back|returning)\b", r"\bwon'?t be (back|returning)\b", r"\bnot worth\b", r"\bwaste of (time|money)\b", r"\bcancel(l)?ed my (account|membership|reservation)\b", r"\b(care less|indifferent|couldn'?t care less)\b", r"\b(rude|unfriendly|terrible|awful|horrible|worst)\b", r"\b(waited|waiting) (over|more than|\d+)\b", r"\b(took|takes) (forever|too long|\d+ minutes)\b", r"\bwrong order\b", r"\b(didn'?t|never) (get|receive|bring)\b", r"\bwhat a disappointment\b", r"\bavoid (this|the)\b"]
    hits = sum(1 for p in patterns if re.search(p, t))
    if hits >= 2:
        return 0
    if hits >= 1 and re.search(r"\b(not worth|waste of|never again|avoid|out of business|care less|indifferent|rude|terrible|awful|horrible|worst)\b", t):
        return 0
    return -1

def lf_pos_warm_experience_lb(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.65):]
    pos = ["love", "loved", "amazing", "great", "delicious", "friendly", "helpful", "recommend", "favorite", "perfect", "excellent", "best", "wonderful", "nice", "fresh", "cozy", "fun", "enjoyed", "enjoy", "impeccable", "gem", "hooked", "can't beat", "go-to", "must try", "what's not to love", "laid back", "kid friendly", "affordable"]
    neg = ["bad", "terrible", "awful", "horrible", "worst", "rude", "slow", "dirty", "disappointed", "disappointing", "overpriced", "not worth", "never again", "won't be back", "wouldn't recommend", "bland", "cold", "stale", "mediocre", "meh", "poor"]
    pos_hits = sum(t.count(w) for w in pos)
    pos_tail = sum(tail.count(w) for w in pos)
    neg_hits = sum(t.count(w) for w in neg)
    neg_tail = sum(tail.count(w) for w in neg)
    neg_tail_guard = re.search(r"\b(don'?t|doesn'?t|didn'?t|won'?t|wouldn'?t|not|never|no longer)\b[^.!?]{0,80}\b(return|come|coming|recommend|go back|as often|again|anytime soon|worth it|as good)\b", tail) or re.search(r"\b(never again|won'?t be back|wouldn'?t recommend|not worth|waste of (time|money))\b", tail)
    if neg_tail_guard:
        return -1
    score = pos_hits + 1.5 * pos_tail - 1.2 * neg_hits - 1.5 * neg_tail
    if pos_hits >= 2 and score >= 3:
        return 1
    if pos_tail >= 1 and re.search(r"\b(won'?t be disappointed|highly recommend|can'?t beat|what'?s not to love|new favorite|must try)\b", tail):
        return 1
    return -1

def lf_pos_recommend_revisit(text):
    import re
    t = text.lower()
    strong = [r"\bhighly recommend\b", r"\bdefinitely recommend\b", r"\bwould recommend\b", r"\bcan'?t wait to (go back|return|come back)\b", r"\bwill definitely be back\b", r"\bwill be back\b", r"\bgoing back\b", r"\btry (it|this place)\b", r"\bmust try\b", r"\bnew favorite\b", r"\bmy favorite\b", r"\bwhat'?s not to love\b", r"\bwon'?t be disappointed\b", r"\bcan'?t beat\b", r"\b5 stars?\b", r"\bfive stars?\b", r"\blove (this|it|the)\b", r"\bso good\b", r"\bso happy\b", r"\bglad (we|i) (came|stopped|tried)\b"]
    hits = sum(1 for p in strong if re.search(p, t))
    if hits >= 2:
        return 1
    if hits == 1 and not re.search(r"\b(but|however|unfortunately|though)\b", t):
        return 1
    return -1

def lf_neg_tail_verdict_lb(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.60):]
    neg = ["not good", "wasn't good", "not great", "not impressed", "disappointed", "disappointing", "mediocre", "meh", "terrible", "worst", "awful", "horrible", "bad experience", "would not recommend", "wouldn't recommend", "wouldn't go back", "won't be back", "never again", "avoid", "overpriced", "rip off", "waste of money", "poor service", "rude", "slow", "dirty", "cold", "bland", "stale", "dry", "soggy"]
    pos = ["good", "great", "amazing", "delicious", "excellent", "friendly", "love", "best", "perfect", "recommend", "fresh", "nice", "wonderful", "favorite", "impressive"]
    neg_hits = sum(t.count(w) for w in neg)
    tail_neg = sum(tail.count(w) for w in neg)
    pos_hits = sum(t.count(w) for w in pos)
    pos_tail = sum(tail.count(w) for w in pos)
    score = neg_hits + 2 * tail_neg - (pos_hits + pos_tail)
    if tail_neg >= 2 and score >= 2:
        return 0
    if tail_neg >= 1 and re.search(r"\b(not (good|great|worth)|wouldn'?t recommend|would not recommend|won'?t be back|never again|avoid|waste of money|rip off)\b", tail):
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_neg_never_return_phrase, lf_pos_exclaim_enthusiasm, lf_lb_neg_long_review, lf_lb_neg_tail_verdict, lf_pos_gem_favorite, lf_neg_complaint_escalation, lf_pos_warm_experience_lb, lf_pos_recommend_revisit, lf_neg_tail_verdict_lb]
