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
    text = text.lower()
    pattern = r'\b((?:not|never|wouldn.?t|don.?t)(?:\s+\w+){0,2}\s+)?(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|can.?t wait to (?:go back|return)|love this place)\b'
    for match in re.finditer(pattern, text):
        if match.group(1) is not None:
            continue
        pre = text[max(0, match.start()-40):match.start()]
        post = text[match.end():match.end()+90]
        if re.search(r'\b(?:used to|wanted to|thought i(?:.?d| would)|really wanted to|would love to)\s*$', pre):
            continue
        if re.search(r'^\s*(?:but|however|until|and now|now i|though)\b', post):
            continue
        if re.search(r'\b(?:won.?t|wouldn.?t|never)\s+(?:be back|return|come back|going back)\b', text[match.end():]):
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




def lf_pos_lexicon_balance(text):
    import re
    t = text.lower().replace('’', "'")
    pos = ['great','delicious','amazing','excellent','friendly','love this place','awesome','perfect','fantastic','tasty','favorite','highly recommend','will be back','can not wait','wonderful','impressed','super','best']
    neg = ['worst','horrible','terrible','awful','rude','disappoint','disgusting','never again','waste of money','not worth','overpriced','bland','soggy','unfriendly','no longer','went downhill']
    marks = list(re.finditer(r'\b(but|however|although|though|unfortunately|yet)\b', t))
    b = marks[-1].start() if marks else len(t)
    tail = t[b:]
    pos_score = sum(1 for w in pos if w in t) + sum(1 for w in pos if w in tail)
    neg_score = sum(1 for w in neg if w in t) + 2 * sum(1 for w in neg if w in tail)
    if pos_score >= 2 and pos_score - neg_score >= 2:
        return 1
    return -1

def lf_neg_lexicon_balance(text):
    import re
    t = text.lower().replace('’', "'")
    neg = ['worst','horrible','terrible','awful','rude','disappoint','disgusting','bad experience','poor service','never again','waste of money','ripped off','went downhill','gone downhill','not what it used to be','overpriced','never coming back','never going back','not going back','will not be back','mediocre','unfriendly','soggy','bland','dirty']
    pos = ['great','delicious','amazing','excellent','friendly','love this place','awesome','perfect','fantastic','tasty','favorite','recommend','will be back']
    marks = list(re.finditer(r'\b(but|however|although|though|unfortunately|yet)\b', t))
    b = marks[-1].start() if marks else len(t)
    tail = t[b:]
    neg_score = sum(1 for w in neg if w in t) + sum(1 for w in neg if w in tail)
    pos_score = sum(1 for w in pos if w in t) + sum(1 for w in pos if w in tail)
    if neg_score >= 2 and neg_score - pos_score >= 2:
        return 0
    return -1

def lf_neg_avoid_advice(text):
    import re
    t = text.lower().replace('’', "'")
    pat = r"(stay away|save yourself|don'?t (?:go|come|waste)|do not (?:go|come|waste)|never (?:go|come) (?:back|again|here)|avoid (?:this|here)|skip (?:this|it)|would not recommend|wouldn'?t recommend|waste of (?:time|money)|find (?:somewhere|another|a better)|go somewhere else|not worth (?:it|the))"
    if re.search(pat, t):
        return 0
    return -1

def lf_pos_recommend_strong(text):
    import re
    t = text.lower().replace('’', "'")
    if re.search(r"\b(?:not|never|wouldn'?t|don'?t|didn'?t)\b[^.!?]{0,25}(?:recommend|worth it|regret|go back)\b", t):
        return -1
    pat = r"\b(can'?t go wrong|won'?t (?:regret|be disappointed)|worth every (?:penny|dollar)|must try|a must (?:try|visit|go)|blown away|best (?:i'?ve|i have) (?:ever )?(?:had|been|tried)|can'?t recommend (?:enough|it enough))\b"
    if re.search(pat, t):
        return 1
    return -1

def lf_neg_decline(text):
    import re
    t = text.lower().replace('’', "'")
    pat = r"(used to (?:love|like|enjoy|be great|be good|be my favorite)|not what it used to be|(?:has|have) gone downhill|went downhill|(?:has|have) (?:really )?declined|no longer (?:the same|good|great|worth)|quality has (?:dropped|declined)|not as good as (?:it|before|it used to)|(?:has|have) fallen off)"
    if re.search(pat, t):
        if re.search(r"\b(still|always) (?:love|like|enjoy)\b", t):
            return -1
        return 0
    return -1



def lf_pos_tail_recommend(text):
    import re
    t = text.lower()
    marks = list(re.finditer(r'\b(?:but|however|although|though|overall|in the end|bottom line)\b', t))
    if marks:
        tail = t[marks[-1].start():]
    else:
        tail = t[-max(120, len(t)//3):]
    pos = [r'highly recommend', r'definitely (?:go|come|be) back', r'will (?:definitely |surely )?be back', r'can.?t wait to (?:go|come) back', r'love (?:this|the) place', r'\bfavorite\b', r'\bbest\b', r'amazing', r'delicious', r'friendly', r'attentive', r'fresh', r'\bgreat\b', r'perfect', r'worth (?:it|the)', r'\benjoyed\b', r'good value', r'generous portions']
    neg = [r'disappoint', r'\bcold\b', r'\brude\b', r'\bslow\b', r'\bwaited\b', r'overpriced', r'\bbland\b', r'\bdirty\b', r'never again', r'not worth', r'wouldn.?t recommend', r'won.?t be back', r'mediocre']
    ps = sum(1 for p in pos if re.search(p, t))
    pt = sum(1 for p in pos if re.search(p, tail))
    ns = sum(1 for p in neg if re.search(p, t))
    nt = sum(1 for p in neg if re.search(p, tail))
    score = ps + 2 * pt - ns - 2 * nt
    if pt >= 1 and score >= 2 and nt <= 1 and ns <= 2:
        return 1
    return ABSTAIN

def lf_neg_letdown_hype(text):
    import re
    t = text.lower()
    hits = 0
    for pat in [r'\b(?:really |so )?wanted to (?:love|like)\b', r'\bused to (?:love|like|be (?:great|good|amazing))\b', r'\bnot what it used to be\b', r'\b(?:don.?t|do not|didn.?t) (?:get|understand) the hype\b', r'\bdidn.?t live up to\b', r'\bfell flat\b', r'\bexpected (?:more|better|so much more)\b', r'\bunderwhelm', r'\bnot impressed\b', r'\bwouldn.?t recommend\b', r'\bwon.?t be back\b', r'\bnever (?:coming|going) back\b', r'\bfirst and last time\b', r'\boverrated\b', r'\blet ?down\b']:
        if re.search(pat, t):
            hits += 1
    if hits >= 2:
        return 0
    if hits == 1 and re.search(r'\b(?:disappoint|sad|sorry|bad|poor|worst|never|not worth|mediocre|bland|cold|rude)\b', t):
        return 0
    return ABSTAIN

def lf_neg_wait_fail(text):
    import re
    t = text.lower()
    if re.search(r'\bworth (?:the|that) wait\b|\bno wait\b|\bdidn.?t wait\b|\bshort wait\b', t):
        return ABSTAIN
    wait = re.search(r'\b(?:waited|waiting|wait|took (?:over |about |almost )?\d+\s*(?:min|mins|minute|minutes|hour|hours)|took forever|never (?:came|arrived|showed up|brought))\b', t)
    fails = 0
    for pat in [r'\bnever (?:came|arrived|showed up|brought)\b', r'\brefus(?:ed|e)\b', r'\bno (?:apology|apologies)\b', r'\b(?:didn.?t|did not|never) apologiz', r'\brude\b', r'\bignored\b', r'\bunprofessional\b', r'\bwrong order\b', r'\bcold (?:food|fries|burger|meal)\b', r'\bhung up\b', r'\bunacceptable\b']:
        if re.search(pat, t):
            fails += 1
    if (wait and fails >= 1) or (fails >= 2 and re.search(r'\b(?:bad|poor|terrible|horrible|awful|disappoint|worst)\b', t)):
        return 0
    return ABSTAIN

def lf_pos_short_verdict(text):
    import re
    t = text.lower().strip()
    if len(t) > 160 or len(t) < 3:
        return ABSTAIN
    if re.search(r'\bnot (?:bad|too bad|half bad)\b', t):
        return 1 if len(t) < 120 else ABSTAIN
    if re.search(r'\b(?:not|never|no)\b|\b\w+n.?t\b', t):
        return ABSTAIN
    if re.search(r'\b(?:disappoint|mediocre|bland|cold|rude|slow|dirty|overpriced|meh|worst|horrible|terrible|awful|soggy|stale)\b', t):
        return ABSTAIN
    pos = re.findall(r'\b(?:great|good|delicious|amazing|excellent|awesome|perfect|best|love|loved|tasty|wonderful|fantastic|friendly|nice|fresh|clean|solid|recommend|favorite|bomb|legit)\b', t)
    if len(pos) >= 2:
        return 1
    if len(pos) == 1 and len(t) <= 90:
        return 1
    return ABSTAIN

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_neg_avoid_advice, lf_pos_recommend_strong, lf_neg_decline, lf_pos_tail_recommend, lf_neg_letdown_hype, lf_neg_wait_fail, lf_pos_short_verdict]
