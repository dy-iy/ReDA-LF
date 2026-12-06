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
    pos = re.compile(r"\b(?:delicious|fantastic|amazing|excellent|great)\s+(?:food|meal|pizza|sushi|coffee|burger|haircut|repair)\b|\b(?:the|my)\s+(?:food|meal|pizza|sushi|coffee|burger)\s+(?:was|is)\s+(?:really\s+|absolutely\s+)?(?:delicious|excellent|fantastic)\b")
    neg = re.compile(r"\b(?:not|never|hardly|wasn't|isn't|aren't|don't|didn't|won't|can't|cannot|awful|horrible|terrible|worst|bad|rude|poor|disappointing|disappointed|mediocre|bland|cold|dry|overpriced|avoid|waste|sucked|meh)\b")
    contrast = re.compile(r"\b(?:but|however|although|though|unfortunately|yet)\b")
    neg_count = len(neg.findall(text))
    for m in pos.finditer(text):
        before = text[max(0, m.start() - 45):m.start()]
        if re.search(r"\b(?:not|never|hardly|isn't|wasn't|aren't|don't|didn't)\b(?:\s+\w+){0,3}\s*$", before):
            continue
        window = text[max(0, m.start() - 50):min(len(text), m.end() + 70)]
        if neg.search(window) or contrast.search(window) or neg_count >= 2:
            continue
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




def lf_pos_praise_lexicon(text):
    import re
    t = text.lower()
    pos = ["delicious", "amazing", "awesome", "excellent", "fantastic", "wonderful", "perfect", "best", "love", "loved", "great", "friendly", "helpful", "fresh", "reasonable", "worth", "recommend", "highly recommend", "definitely recommend", "will be back", "will definitely be back", "come back", "go back", "enjoyed", "enjoyable", "favorite", "favourite", "impressed", "satisfied", "happy", "pleasant", "clean", "quick", "generous", "attentive", "knowledgeable", "nice"]
    neg = ["worst", "terrible", "horrible", "awful", "rude", "disappointing", "disappointed", "mediocre", "bland", "dry", "cold", "overpriced", "rip off", "poor service", "bad service", "unprofessional", "ignored", "forgot", "wrong order", "dirty", "not worth", "never again", "never coming back", "will not be back", "waste", "slow", "long wait", "waited", "unacceptable", "frustrating"]
    hits = sum(1 for w in pos if w in t)
    if hits == 0:
        return -1
    score = hits - sum(1 for w in neg if w in t)
    tail = t[int(len(t) * 0.65):]
    score += sum(1 for w in pos if w in tail)
    score -= sum(1 for w in neg if w in tail)
    m = re.search(r"\b(but|however|although|though)\b", t)
    if m:
        rest = t[m.end():]
        cp = sum(1 for w in pos if w in rest)
        cn = sum(1 for w in neg if w in rest)
        if cp > cn:
            score += 1
        else:
            score -= 1
    if hits >= 2 and score >= 2:
        return 1
    if hits == 1 and score >= 3:
        return 1
    return -1

def lf_neg_wait_value_lexicon(text):
    import re
    t = text.lower()
    cues = ["wait", "waited", "waiting", "long wait", "minutes", "hours", "overpriced", "over priced", "pricey", "expensive", "not worth", "too much", "small portion", "small portions", "tiny", "cold", "raw", "undercooked", "overcooked", "forgot", "wrong order", "missing", "slow", "took forever", "never came", "had to ask", "asked for", "refund", "charged", "rude", "poor service", "bad service", "worst", "terrible", "disappointing", "mediocre", "dirty", "unclean"]
    pos = ["great", "good", "delicious", "amazing", "awesome", "excellent", "friendly", "love", "best", "perfect", "worth", "recommend", "fresh", "reasonable", "enjoyed", "happy", "nice"]
    hits = sum(1 for w in cues if w in t)
    score = hits - sum(1 for w in pos if w in t)
    if re.search(r"\b(wait(ed|ing)?|line|delay(ed)?)\b.{0,40}\b(\d+|one|two|three|four|five|ten|fifteen|twenty|thirty|forty|sixty|hour|minute)", t):
        score += 1
    if re.search(r"\b(not|never)\b.{0,20}\b(worth|recommend|again|back)\b", t):
        score += 1
    tail = t[int(len(t) * 0.6):]
    score += sum(1 for w in cues if w in tail)
    score -= sum(1 for w in pos if w in tail)
    if hits >= 2 and score >= 2:
        return 0
    if hits == 1 and score >= 3:
        return 0
    return -1

def lf_neg_service_rude_pattern(text):
    import re
    t = text.lower()
    pats = [r"\bworst (?:customer )?service\b", r"\bpoor (?:customer )?service\b", r"\bbad (?:customer )?service\b", r"\bterrible (?:customer )?service\b", r"\brude (?:staff|server|waitress|waiter|manager|employee|cashier|people)\b", r"\b(?:staff|server|waitress|waiter|manager|employee|cashier) (?:was|were|is|are) (?:very )?(?:rude|unprofessional|unhelpful|disrespectful)\b", r"\bnever (?:coming|going) back\b", r"\bwill not (?:be )?(?:coming|going) back\b", r"\bwill never (?:come|go) back\b", r"\bavoid this (?:place|store|restaurant)\b", r"\bdo not recommend\b", r"\bwould not recommend\b", r"\bnot recommend\b"]
    if not any(re.search(p, t) for p in pats):
        return -1
    pos = ["great", "delicious", "amazing", "love", "best", "friendly", "recommend"]
    if sum(1 for w in pos if w in t) >= 3:
        m = re.search(r"\b(but|however|although|though)\b", t)
        if m:
            rest = t[m.end():]
            if sum(1 for w in pos if w in rest) > sum(1 for w in ["rude", "worst", "terrible", "poor", "bad", "never", "not"] if w in rest):
                return -1
    return 0

def lf_neg_complaint_lexicon(text):
    import re
    t = text.lower()
    neg = ["worst", "terrible", "horrible", "awful", "rude", "disappointing", "disappointed", "mediocre", "bland", "dry", "cold", "overpriced", "over priced", "rip off", "ripoff", "poor service", "bad service", "unprofessional", "ignored", "forgot", "wrong order", "dirty", "not worth", "never again", "never coming back", "will not be back", "wouldn't recommend", "would not recommend", "not recommend", "waste of money", "waste of time", "slow service", "long wait", "waited", "unacceptable", "frustrating"]
    pos = ["great", "good", "delicious", "amazing", "awesome", "excellent", "friendly", "love", "best", "perfect", "recommend", "worth", "fresh", "nice", "enjoyed", "reasonable"]
    hits = 0
    score = 0
    for w in neg:
        if w in t:
            hits += 1
            score += 1
    for w in pos:
        if w in t:
            score -= 1
    tail = t[int(len(t) * 0.65):]
    score += sum(1 for w in neg if w in tail)
    score -= sum(1 for w in pos if w in tail)
    m = re.search(r"\b(but|however|unfortunately|though|although)\b", t)
    if m:
        rest = t[m.end():]
        cneg = sum(1 for w in neg if w in rest)
        cpos = sum(1 for w in pos if w in rest)
        if cneg > cpos:
            score += 1
        else:
            score -= 1
    if hits >= 2 and score >= 2:
        return 0
    if hits == 1 and score >= 3:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_praise_lexicon, lf_neg_wait_value_lexicon, lf_neg_service_rude_pattern, lf_neg_complaint_lexicon]
