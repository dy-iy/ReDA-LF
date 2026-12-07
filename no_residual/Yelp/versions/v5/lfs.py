"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re

    text = text.lower().replace("’", "'")
    veto = (
        r"\b(disappoint\w*|let ?down|never again|not recommend|wouldn'?t recommend|"
        r"would not recommend|no longer|used to be|waste (?:of )?(?:time|money)|"
        r"save your (?:money|time)|bad food|food (?:was |is )?(?:bad|terrible|awful|bland|salty)|"
        r"too salty|over ?charged|rip ?off|not good|wasn'?t good|worst|mediocre|got sick|"
        r"terrible|horrible|disaster|dangerous|incompetent|unacceptable|probably not)\b"
    )
    if re.search(veto, text):
        return ABSTAIN
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|amazing|great|outstanding)\s+(?:service|staff|experience|customer service)\b"
        r"|\b(?:the|our) (?:staff|waiter|waitress) (?:was|were) "
        r"(?:very |really )?(?:friendly|helpful|attentive)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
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



def lf_pos_affective_warmth_balance(text):
    import re
    t = text.lower()
    pos_patterns = [
        r'\blove this place\b', r'\bloved it\b', r'\blove it\b',
        r'\bfavorite\b', r'\bfavourite\b', r'\bhappy\b', r'\benjoyed\b',
        r'\benjoyable\b', r'\benjoy\b', r'\bglad\b', r'\bwonderful\b',
        r'\bfantastic\b', r'\bdelightful\b', r'\bpleasant\b',
        r'\bcomfortable\b', r'\bwelcoming\b', r'\bfriendly\b',
        r'\bcourteous\b', r'\bprofessional\b', r'\baccommodating\b',
        r'\battentive\b', r'\bgem\b', r'\bhidden gem\b',
        r'\bperfect\b', r'\bamazing\b'
    ]
    neg_patterns = [
        r'\bdisappointed\b', r'\bdisappointing\b', r'\brude\b',
        r'\bterrible\b', r'\bhorrible\b', r'\bawful\b', r'\bworst\b',
        r'\bnot good\b', r'\bnot great\b', r'\bunfortunately\b',
        r'\bsadly\b', r'\bpoor\b', r'\bmediocre\b', r'\bunderwhelming\b',
        r'\bnot worth\b', r'\bunprofessional\b', r'\bunhappy\b',
        r'\bzero stars\b', r'\bdo not\b', r'\bnot recommend\b',
        r'\bwould not\b', r'\bwill not\b', r'\bnot order\b',
        r'\bnot return\b', r'\bnot come back\b', r'\blacking\b',
        r'\boffensive\b', r'\bfails?\b', r'\bwaste\b', r'\bcomplaint\b',
        r'\bnever again\b', r'\bavoid\b',
        r'\bdidn\W?t (?:bother|call|respond|return|help|have|get|work|show|come|bring|take|care|apologize|offer)\b',
        r'\bdoesn\W?t (?:serve|respond|care|seem|work|have|bother|matter|help|prepare|bring|come|return|call|show)\b',
        r'\bdon\W?t (?:hire|recommend|go|return|come|bother|care|serve|have|order)\b',
        r'\bwon\W?t (?:return|recommend|go|come|order)\b',
        r'\bwouldn\W?t (?:return|recommend|go|come|order)\b'
    ]
    pos_score = sum(len(re.findall(p, t)) for p in pos_patterns)
    neg_score = sum(len(re.findall(p, t)) for p in neg_patterns)
    negated_pos = re.findall(r'\b(?:not|never|hardly|barely|isn\W?t|wasn\W?t|aren\W?t|weren\W?t|doesn\W?t|didn\W?t|don\W?t|won\W?t|wouldn\W?t|cannot|can\W?t)\s+(?:\w+\s+){0,2}(?:good|great|friendly|professional|pleasant|perfect|amazing|attentive|accommodating|worth|happy|enjoyable|comfortable|welcoming|helpful)\b', t)
    neg_score += 2 * len(negated_pos)
    strong_neg = re.findall(r'\b(?:zero stars|do not hire|do not recommend|not recommend|would not (?:return|recommend|order|go back|come back)|will not be spending|not worth|not order|didn\W?t bother|cannot continue|never again|terrible|horrible|awful|worst|rude|unprofessional|disappointed|disappointing|offensive|unhappy|waste of|lacking)\b', t)
    tail = t[int(len(t) * 0.65):]
    pos_tail = sum(len(re.findall(p, tail)) for p in pos_patterns)
    neg_tail = sum(len(re.findall(p, tail)) for p in neg_patterns)
    net = (pos_score + 2 * pos_tail) - (neg_score + 2 * neg_tail)
    if pos_score < 2:
        return -1
    if neg_score >= 3 or len(strong_neg) >= 2:
        return -1
    if net < 2:
        return -1
    if neg_tail >= 1 and pos_tail == 0 and net < 5:
        return -1
    if len(strong_neg) >= 1 and neg_tail >= 1 and pos_tail < 2:
        return -1
    return 1

def lf_neg_expectation_letdown_balance(text):
    t = text.lower()
    neg = ['disappointed', 'disappointing', 'disappointment', 'let down', 'letdown', 'not impressed', 'underwhelming', 'underwhelmed', 'mediocre', 'subpar', 'sub par', 'not what i expected', 'not what we expected', 'fell short', 'falls short', 'not worth', 'unfortunately', 'sadly', 'poor', 'bad experience', 'worst', 'terrible', 'horrible', 'awful', 'not good', 'not great', 'not happy', 'unhappy', 'frustrating', 'frustrated']
    pos = ['excellent', 'amazing', 'friendly', 'love', 'loved', 'recommend', 'perfect', 'delicious', 'best', 'wonderful', 'fantastic', 'enjoyed', 'reasonable', 'courteous', 'polite', 'attentive']
    tail = t[int(len(t)*0.65):]
    neg_score = sum(t.count(w) for w in neg)
    pos_score = sum(t.count(w) for w in pos)
    tail_neg = sum(tail.count(w) for w in neg)
    tail_pos = sum(tail.count(w) for w in pos)
    net = (neg_score + 2*tail_neg) - (pos_score + 2*tail_pos)
    if neg_score >= 2 and net >= 3:
        return 0
    return -1

def lf_pos_exclaim_superlative_structure(text):
    t = text.lower()
    excl = t.count('!')
    pos = ['amazing', 'awesome', 'best', 'love', 'loved', 'perfect', 'delicious', 'fantastic', 'wonderful', 'excellent', 'incredible', 'favorite', 'favourite']
    neg = ['terrible', 'horrible', 'awful', 'worst', 'rude', 'disappointed', 'disappointing', 'bad', 'poor', 'mediocre', 'underwhelming', 'not good', 'not great']
    pos_hits = sum(t.count(w) for w in pos)
    neg_hits = sum(t.count(w) for w in neg)
    if excl >= 2 and pos_hits >= 2 and neg_hits <= 1:
        return 1
    return -1

def lf_neg_price_value_gripe_balance(text):
    t = text.lower()
    neg = ['overpriced', 'over priced', 'rip off', 'ripoff', 'rip-off', 'waste of money', 'not worth the money', 'not worth it', 'not worth', 'too expensive', 'expensive for', 'pricey', 'overcharged', 'upcharge', 'hidden fee', 'hidden fees', 'for what you get', 'poor value', 'not a good value', 'highway robbery', 'costly', 'charged too much', 'way too much']
    pos = ['good value', 'great value', 'reasonable price', 'reasonable prices', 'affordable', 'cheap', 'good deal', 'great deal', 'fair price', 'fair prices', 'bargain']
    tail = t[int(len(t)*0.65):]
    neg_score = sum(t.count(w) for w in neg)
    pos_score = sum(t.count(w) for w in pos)
    tail_neg = sum(tail.count(w) for w in neg)
    tail_pos = sum(tail.count(w) for w in pos)
    net = (neg_score + 2*tail_neg) - (pos_score + 2*tail_pos)
    if neg_score >= 2 and net >= 2:
        return 0
    return -1

def lf_neg_long_question_complaint(text):
    t = text.lower()
    if len(text) < 500:
        return -1
    q = t.count('?')
    neg = ['never', 'worst', 'rude', 'terrible', 'horrible', 'awful', 'disappointed', 'disappointing', 'poor', 'ignored', 'unprofessional', 'unhelpful', 'waste', 'overpriced', 'ripoff', 'wrong', 'problem', 'issue', 'complaint', 'refund', 'unacceptable', 'frustrating', 'disrespectful', 'condescending', 'dismissive', 'unwelcoming', 'not worth', 'not recommend', 'do not recommend', 'would not recommend']
    pos = ['great', 'good', 'excellent', 'amazing', 'friendly', 'love', 'perfect', 'delicious', 'best', 'wonderful', 'fantastic', 'courteous', 'polite']
    neg_hits = sum(t.count(w) for w in neg)
    pos_hits = sum(t.count(w) for w in pos)
    if q >= 2 and neg_hits >= 3 and pos_hits <= 1:
        return 0
    return -1



def lf_neg_slow_wait_service_balance(text):
    t = text.lower()
    neg = ["waited","waiting","long wait","wait time","wait was","slow","took forever","forever to","took over 20","took over 30","took over 45","over an hour","took an hour","ignored","never came","no one came","understaffed","short staffed","inattentive","unattentive","forgot our","forgot my","wrong order","messed up our","messed up my","had to ask twice","had to ask again","backed up","came out cold","arrived cold"]
    pos = ["fast","quick","prompt","attentive","friendly","great service","quick service","no wait","short wait"]
    nc = 0
    for w in neg:
        nc += t.count(w)
    pc = 0
    for w in pos:
        pc += t.count(w)
    if nc < 2:
        return -1
    tail = t[int(len(t)*0.55):]
    tn = 0
    for w in neg:
        tn += tail.count(w)
    tp = 0
    for w in pos:
        tp += tail.count(w)
    score = nc + tn
    pscore = pc + tp
    if score >= 3 and score >= pscore + 1:
        return 0
    return -1

def lf_neg_hygiene_filth_balance(text):
    t = text.lower()
    neg = ["filthy","filth","dirty","gross","disgusting","unclean","unsanitary","sticky","grimy","smelly","stinks","stank","odor","reek","hair in","roach","cockroach","bugs","mold","moldy","mildew","stained","rancid","spoiled","rotten","food poisoning","dusty","hygiene","neglected","infested"]
    pos = ["clean","spotless","fresh","delicious","amazing","friendly","tasty","love","perfect","excellent","great"]
    nc = 0
    for w in neg:
        nc += t.count(w)
    pc = 0
    for w in pos:
        pc += t.count(w)
    if nc < 2:
        return -1
    tail = t[int(len(t)*0.6):]
    tn = 0
    for w in neg:
        tn += tail.count(w)
    tp = 0
    for w in pos:
        tp += tail.count(w)
    score = nc + tn
    pscore = pc + tp
    if score >= 3 and score >= pscore + 2:
        return 0
    return -1

def lf_neg_final_verdict_never_again(text):
    t = text.lower()
    strong = ["never again","not coming back","wont be back","won't be back","wont be coming back","won't be coming back","will not be back","will not be coming back","not be coming back","won't return","will not return","would not return","wouldn't return","first and last","waste of money","waste of time","not worth it","not worth the","rip off","ripoff","should have gone","should've gone","don't bother","do not bother","save your money","save your time","last time i","last visit","never coming back","never return","never going back","never eat here","never come here","avoid this place","stay away"]
    neg = ["disappointed","disappointing","regret","bad","worst","terrible","awful","rude","cold","bland","overpriced","dirty","slow","poor"]
    pos = ["great","good","delicious","amazing","love","recommend","friendly","best","excellent","perfect","fresh"]
    sc = 0
    for w in strong:
        sc += t.count(w)
    if sc < 1:
        return -1
    nc = sc
    for w in neg:
        nc += t.count(w)
    pc = 0
    for w in pos:
        pc += t.count(w)
    if nc >= 2 and nc >= pc + 1:
        return 0
    return -1

def lf_pos_consistent_praise_balance(text):
    t = text.lower()
    pos = ["delicious","amazing","great","excellent","fantastic","awesome","love","loved","perfect","friendly","fresh","tasty","wonderful","best","recommend","cozy","charming","nice","good","beautiful","generous","attentive","prompt","clean","flavorful","juicy","crispy","yummy","incredible","outstanding","stellar","superb","delightful","satisfying","hearty","reasonable","affordable","worth"]
    neg = ["worst","terrible","horrible","awful","disgusting","rude","dirty","never again","waste","inedible","cold","soggy","bland","overpriced","slow","stale","dry","undercooked","overcooked","missing","wrong"]
    pc = 0
    for w in pos:
        pc += t.count(w)
    for w in ["not good","not great","not delicious","not worth","not amazing","not fresh"]:
        pc -= t.count(w)
    nc = 0
    for w in neg:
        nc += t.count(w)
    if pc < 4:
        return -1
    if nc == 0:
        return 1
    if pc >= 5 and pc >= nc + 3:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_overall_tail_balance, lf_neg_strong_complaint_balance, lf_neg_food_service_failure, lf_pos_enthusiastic_recommendation, lf_neg_rhetorical_warning, lf_neg_decline_comparison, lf_pos_short_praise_balance, lf_neg_consumer_directive, lf_neg_mild_quality_balance, lf_pos_affective_warmth_balance, lf_neg_expectation_letdown_balance, lf_pos_exclaim_superlative_structure, lf_neg_price_value_gripe_balance, lf_neg_long_question_complaint, lf_neg_slow_wait_service_balance, lf_neg_hygiene_filth_balance, lf_neg_final_verdict_never_again, lf_pos_consistent_praise_balance]
