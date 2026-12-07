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




def lf_pos_overall_tail_balance(text):
    import re
    t = text.lower()
    pos = ['overall','in all','highly recommend','would go back','will go back','loved','love','delicious','friendly','attentive','great','excellent','amazing','perfect','best','worth','pleasant','wonderful','fresh','reasonable','fair price','enjoyed','favorite','superb','fantastic','recommend']
    neg = ['but','however','unfortunately','disappointed','disappointing','rude','slow','bad','terrible','horrible','awful','dirty','overpriced','not worth','never again','worst','bland','cold','ignored','no apology']
    ps = 0
    ns = 0
    for p in pos:
        ps += t.count(p)
    for n in neg:
        ns += t.count(n)
    negpos = ['not worth',"isn't bad",'not bad','not that good','not great','not good','used to love','used to be','far from',"wouldn't recommend","don't recommend","can't recommend",'not recommend',"won't be back","wouldn't go back",'not going back']
    for np in negpos:
        c = t.count(np)
        if c:
            ns += c * 2
    tail = t[int(len(t)*0.65):]
    for p in pos:
        if p in tail:
            ps += 2
    for n in neg:
        if n in tail:
            ns += 2
    if re.search(r"\b(?:used to|far from the best|not worth|wouldn't recommend|don't recommend|won't be back)\b", tail):
        return -1
    if ps >= 4 and ps >= ns * 1.5:
        return 1
    if ps >= 2 and ('overall' in t or 'in all' in t) and ps > ns:
        return 1
    return -1

def lf_neg_strong_complaint_balance(text):
    import re
    t = text.lower()
    neg = ['never again','never go back','will not return','would not return','would not recommend','do not recommend','not worth','waste of money','save your money','save your time','zero stars','one star','worst','terrible','horrible','awful','disappointed','disappointing','rude','unprofessional','dirty','mildew','stench','overpriced','rip off','ripoff','not impressed','underwhelmed','poor service','bad service','no apology','not coming back']
    pos = ['great','excellent','amazing','delicious','friendly','love','loved','highly recommend','worth it','best','wonderful','perfect','fair price','good']
    ns = 0
    ps = 0
    for p in neg:
        ns += t.count(p)
    for p in pos:
        ps += t.count(p)
    tail = t[int(len(t)*0.65):]
    for p in neg:
        if p in tail:
            ns += 1
    for p in pos:
        if p in tail:
            ps += 1
    if ns >= 2 and ns > ps + 1:
        return 0
    if ('zero stars' in t or 'never go back' in t or 'never again' in t) and ns >= 1 and ps <= 2:
        return 0
    return -1

def lf_neg_food_service_failure(text):
    import re
    t = text.lower()
    bad = ['hair in my food','hair in food','mildew','mold','stench','smelled bad','dirty','filthy','unclean','food poisoning','sick after','rotten','stale','undercooked','overcooked','burnt','bland','no flavor','tasteless','cold food','wrong order','missing','forgot','ignored','rude','unprofessional','no response','never came','long wait','waited','had to flag','complained']
    pos = ['delicious','great','excellent','amazing','friendly','recommend','love','best','perfect']
    bs = sum(t.count(p) for p in bad)
    ps = sum(t.count(p) for p in pos)
    if bs >= 2 and ps <= 2:
        return 0
    if ('hair in my food' in t or 'mildew' in t or 'food poisoning' in t or 'stench' in t) and ps <= 2:
        return 0
    if 'not' in t and bs >= 3 and ps <= 1:
        return 0
    return -1

def lf_pos_enthusiastic_recommendation(text):
    import re
    t = text.lower()
    pos = ['highly recommend','definitely recommend','would recommend','cannot wait to go back','will be back','will return','go again','love love','one of my favorite','best .* ever','amazing','excellent','wonderful','perfect','delicious','friendly','great service','great food','fair price','worth it','pleasant','superb','fantastic']
    neg = ['not recommend','would not recommend','never again','terrible','horrible','awful','disappointed','rude','dirty','overpriced','worst']
    ps = 0
    ns = 0
    for p in pos:
        if '.*' in p:
            ps += len(re.findall(p, t))
        else:
            ps += t.count(p)
    for p in neg:
        ns += t.count(p)
    if ('highly recommend' in t or 'definitely recommend' in t) and ns <= 1:
        return 1
    if ps >= 3 and ns == 0:
        return 1
    if ps >= 2 and '!' in text and ns <= 1:
        return 1
    return -1

def lf_neg_rhetorical_warning(text):
    import re
    t = text.lower()
    signals = 0
    for p in ['are you looking for','how about','do yourself a favor','save your money','save your time','do not bother','find a room elsewhere','find another','avoid this','stay away','not worth','waste of','zero stars','i will not go back','will not be back','never again']:
        if p in t:
            signals += 1
    if signals >= 2:
        return 0
    if signals >= 1 and re.search(r'\b(?:worst|terrible|horrible|disgusting|rude)\b', t):
        return 0
    return -1



def lf_neg_decline_comparison(text):
    import re
    t = text.lower()
    decline = [
        r'\bnot (what|how) it used to be\b',
        r'\bused to be (so |really |much |a lot )?(good|great|better|my favorit\w*|awesome)\b',
        r'\b(gone|went|going) downhill\b',
        r'\b(quality|service|food|standards|portions)\b[^.!?\n]{0,20}\b(declined|dropped|slipped|went down|gone down|deteriorated)\b',
        r'\bhas (definitely |really )?(declined|deteriorated)\b',
        r'\bnot as good as\b',
        r'\b(no longer|not anymore)\b[^.!?\n]{0,25}\b(good|great|same|worth|what it)\b',
        r'\b(fell|fall|falls) short\b',
        r'\bunderwhelming\b',
        r'\b(let ?down|letdown)\b',
        r'\bworse than (before|last time|it used to)\b',
        r'\bwent from\b[^.!?\n]{0,40}\bto\b[^.!?\n]{0,30}\b(bad|worse|terrible|awful|mediocre)\b',
        r'\b(disappointed|disappointing|disappointment)\b',
    ]
    hits = 0
    for p in decline:
        if re.search(p, t):
            hits += 1
    if hits == 0:
        return -1
    if hits == 1 and re.search(r"\b(not|never|won'?t|wouldn'?t|didn'?t|did not|does not|doesn'?t|without)\b[^.!?\n]{0,15}\bdisappoint", t):
        return -1
    return 0

def lf_pos_short_praise_balance(text):
    import re
    t = text.lower()
    if len(t) > 480:
        return -1
    negpats = [r'\bbut\b', r'\bhowever\b', r'\balthough\b', r'\bthough\b', r'\boverpriced\b', r'\brude\b', r'\bdirty\b', r'\bdisappoint\w*\b', r'\bnever again\b', r'\bworst\b', r'\bnot (good|great|worth|very)\b', r"\bwouldn'?t\b", r"\bwon'?t\b", r'\bmediocre\b', r'\bslow\b']
    for p in negpats:
        if re.search(p, t):
            return -1
    pos = ['amazing','awesome','delicious','perfect','excellent','fantastic','wonderful','favorite','yummy','tasty','best','love','great','friendly','helpful','fresh','clean','cozy','quick','generous','recommend','worth it','will be back']
    cnt = 0
    for term in pos:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            cnt += 1
    if cnt >= 2:
        return 1
    return -1

def lf_neg_consumer_directive(text):
    import re
    t = text.lower()
    pats = [
        r'\bsave (your|ur|yourself) (money|time|cash)\b',
        r'\bsteer clear\b',
        r"\bdon'?t bother\b",
        r'\b(skip|avoid) (this|it|that|here)\b',
        r'\bnever (again|coming back|returning|going back)\b',
        r'\bnot worth (the|your|a|it)\b',
        r'\b(go|eat|shop|dine|stay|look) (somewhere|anywhere) else\b',
        r"\bwould(n'?t| not) (recommend|return|go back|come back)\b",
        r'\bdo (yourself|urself) a favou?r\b',
        r'\bstay away\b',
        r'\bwaste of (money|time|cash)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_mild_quality_balance(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 80:
        return -1
    neg_terms = ['mediocre','underwhelming','bland','dry','soggy','greasy','lukewarm','stale','overpriced','nothing special','not impressed',"wasn't impressed",'was not impressed','just ok','just okay','average at best','meh','disappointed','disappointing','rude','unfriendly','dirty','sticky','cramped','noisy','inconsistent','hit or miss','forgettable','subpar','sub-par','lacked flavor','not fresh','small portions','skimpy','watery','tough','chewy','burnt','overcooked','undercooked','waited forever','never came back','had to ask','cold food','pricey']
    pos_terms = ['delicious','amazing','excellent','great','friendly','attentive','fresh','tasty','love','perfect','wonderful','fantastic','recommend','best','cozy','clean','helpful','generous','awesome']
    neg_found = 0
    neg_score = 0
    tail_start = int(n * 0.6)
    for term in neg_terms:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            neg_found += 1
            neg_score += 2 if t.find(term) >= tail_start else 1
    if neg_found < 2:
        return -1
    pos_score = 0
    for term in pos_terms:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            pos_score += 2 if t.find(term) >= tail_start else 1
    diff = neg_score - pos_score
    if neg_found >= 3 and diff >= 1:
        return 0
    if neg_found >= 2 and diff >= 2:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_overall_tail_balance, lf_neg_strong_complaint_balance, lf_neg_food_service_failure, lf_pos_enthusiastic_recommendation, lf_neg_rhetorical_warning, lf_neg_decline_comparison, lf_pos_short_praise_balance, lf_neg_consumer_directive, lf_neg_mild_quality_balance]
