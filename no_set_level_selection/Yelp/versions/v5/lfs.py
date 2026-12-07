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
    text = text.lower().replace('’', chr(39))
    pattern = (
        r'\b((?:not|never|wouldn\'t|don\'t)(?:\s+\w+){0,2}\s+)?'
        r'(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|'
        r'can\'t wait to (?:go back|return)|love this place)\b'
    )
    if not any(match.group(1) is None for match in re.finditer(pattern, text)):
        return ABSTAIN
    guards = [
        r'\b(?:highly recommend|recommend)\b[^.!?]{0,40}\b(?:elsewhere|other|another|away|avoid|skip)\b',
        r'\b(?:doubt|unlikely|not sure|not certain|not likely|idk if|don\'t know if)\b[^.!?]{0,50}\b(?:will|would|be|return|back)\b',
        r'\b(?:won\'t|will not|never|not)\s+(?:\w+\s+){0,3}(?:be back|return|go back|coming back)\b',
        r'\b(?:but|however|unfortunately)\b[^.!?]{0,100}\b(?:bad|terrible|awful|worst|disappoint|rude|mediocre|ignored|not worth|waste|won\'t|doubt)\b',
    ]
    for p in guards:
        if re.search(p, text):
            return ABSTAIN
    return 1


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
    import re
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.6):]
    pos = ['great', 'delicious', 'amazing', 'friendly', 'love', 'excellent', 'perfect', 'fantastic', 'awesome', 'tasty', 'fresh', 'recommend', 'enjoy', 'wonderful', 'impressed', 'favorite', 'best', 'helpful', 'attentive', 'glad', 'superb', 'outstanding', 'generous', 'must try', 'will be back']
    neg = ['worst', 'horrible', 'terrible', 'awful', 'rude', 'bland', 'overpriced', 'soggy', 'disappoint', 'not worth', 'waste of', 'dirty', 'mediocre', 'unfortunately', 'gross', 'stale', 'burnt', 'unacceptable', 'refund', 'never again', "won't be back", "don't recommend", 'waited', 'wrong order']
    ps = 0
    ns = 0
    for w in pos:
        ps += t.count(w) + tail.count(w)
    for w in neg:
        ns += t.count(w) + tail.count(w)
    if ps < 3 or ps - ns < 3:
        return ABSTAIN
    guards = [
        r'(?:not|never|n\'t)\s+(?:\w+\s+){0,2}(?:great|good|amazing|worth|recommend|love|tasty|friendly|impressed)\b',
        r'\b(?:but|however|unfortunately|though)\b[^.!?]{0,100}\b(?:bad|terrible|awful|worst|disappoint|rude|salty|pissed|hate|scum|never|won\'t|not worth|waste|beware|skip|overpriced|bland|soggy|dirty)\b',
        r'\b(?:never|won\'t|would not|don\'t|do not)\s+(?:\w+\s+){0,2}(?:back|return|recommend)\b',
        r'\b(?:waste|save)\s+(?:of\s+)?(?:time|money)\b',
        r'\b(?:stay away|steer clear|avoid this|beware)\b',
    ]
    for p in guards:
        if re.search(p, t):
            return ABSTAIN
    return 1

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
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:highly recommend|i recommend|would recommend|i'?d recommend|will be back|definitely worth|worth checking out|love this place|happy with (?:this|the) (?:place|store|restaurant|shop|hotel|service))\b", t):
        return ABSTAIN
    pats = [r"never (?:be )?(?:coming |going )?back", r"won'?t be (?:back|returning)", r"will not (?:be back|return|go back)", r"not worth (?:the|it|my)", r"save (?:your|my) (?:money|time)", r"don'?t (?:waste|bother)", r"would not recommend", r"wouldn'?t recommend", r"don'?t recommend", r"avoid (?:this|it)\b", r"steer clear of (?:this|that|the) (?:place|restaurant|store|bar|joint|business|hotel|company|shop)", r"stay away", r"never again", r"waste of (?:time|money)"]
    for p in pats:
        m = re.search(p, t)
        if not m:
            continue
        tail = t[m.end():m.end() + 45]
        if re.search(r"\bfor (?:somebody|someone|people|those)\b|\bif (?:you|your)\b", tail):
            continue
        return 0
    return ABSTAIN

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



def lf_neg_contrast_net(text):
    t = text.lower()
    if len(t) < 160:
        return -1
    pos = ("great","good","delicious","friendly","amazing","awesome","love","loved","best","excellent","perfect","fresh","nice","helpful","recommend","enjoyed","reasonable","favorite","fantastic","tasty")
    neg = ("rude","slow","bad","worst","terrible","horrible","awful","disappointed","disappointing","overpriced","dirty","wrong","waited","never","mediocre","unfriendly","ignored","refund","complaint","meh","unacceptable","poor","bland","dry","stale","underwhelming","nasty","gross","forgot")
    marks = (" but "," however"," though"," although"," unfortunately"," that said"," overall"," in the end","bottom line")
    cut = -1
    for m in marks:
        i = t.rfind(m)
        if i > cut:
            cut = i
    if cut < 0:
        cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    ph = 0
    nh = 0
    pt = 0
    nt = 0
    for w in pos:
        if w in head:
            ph += 1
        if w in tail:
            pt += 1
    for w in neg:
        if w in head:
            nh += 1
        if w in tail:
            nt += 1
    score = (nh - ph) + 2 * (nt - pt)
    if nh + nt >= 3 and nt >= 1 and score >= 3:
        return 0
    return -1

def lf_neg_faint_verdict(text):
    import re
    t = text.lower()
    hard = (r"\bwould not (go back|return|recommend going)\b", r"\bwouldn'?t go back\b", r"\bwon'?t be (going )?back\b", r"\bnever (going )?back\b", r"\bnot worth (the|it)\b", r"\bwaste of (money|time|a trip)\b", r"\bwon'?t return\b", r"\bnever again\b")
    soft = (r"\bnothing special\b", r"\bjust (ok|okay|average|alright)\b", r"\b(ok|okay|average) at best\b", r"\bnot that (great|good)\b", r"\bwasn'?t (that )?(impressed|great|good)\b", r"\bnot impressed\b", r"\bmediocre\b", r"\bunderwhelming\b", r"\bmeh\b", r"\bso-?so\b", r"\bforgettable\b", r"\bnothing to write home about\b")
    for p in hard:
        if re.search(p, t):
            return 0
    s = 0
    for p in soft:
        if re.search(p, t):
            s += 1
    if s >= 2:
        return 0
    return -1

def lf_neg_service_fail_narr(text):
    import re
    t = text.lower()
    hits = 0
    pats = (r"wait(ed|ing)?\b[^.!?]{0,40}\bminute", r"\b(sat|stood) (there|around)\b", r"\bhad to ask\b", r"\b(never|didn'?t) (got|get|receive|bring|come|check)\b", r"\brude\b", r"\broll(ed|ing)? (his|her|their) eyes\b", r"\battitude\b", r"\bignored\b", r"\bwrong (order|item|drink)\b", r"\bnot worth\b", r"\bwon'?t be back\b", r"\bwould not (go back|return)\b", r"\bnever (again|coming back)\b")
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 0
    return -1



def lf_neg_interaction_friction(text):
    t = text.lower()
    interaction = ['told us', 'told me', 'asked for', 'had to ask', 'we asked', 'i asked', 'she said', 'he said', 'they said', 'said they', 'said it was', 'let me ask', 'when we asked', 'told them']
    neg = ['never', 'didn', 'wouldn', 'couldn', 'wasn', 'refused', 'ignored', 'rude', 'unprofessional', 'no apology', 'attitude', 'dismissive', 'argued', 'blamed', 'excuse', 'rolled eyes', 'no one']
    pos = ['friendly', 'polite', 'nice', 'helpful', 'courteous', 'attentive', 'sweet', 'kind']
    inter = 0
    for p in interaction:
        if p in t:
            inter += 1
    if inter == 0:
        return -1
    nh = 0
    for w in neg:
        if w in t:
            nh += 1
    ph = 0
    for w in pos:
        if w in t:
            ph += 1
    if nh >= 2 and nh - ph >= 2:
        return 0
    return -1

def lf_neg_wait_cold_arc(text):
    import re
    t = text.lower()
    wait = re.search(r'(wait|waited|waiting|wait time)', t)
    if not wait:
        return -1
    time = re.search(r'(\d{1,3}\s*(min|mins|minutes|hour|hours|hr)|an hour|one hour|forty five|thirty|twenty|fifteen|ten minutes|over an hour)', t)
    if not time:
        return -1
    neg = ['cold', 'never came', 'never checked', 'forgot', 'wrong', 'had to ask', 'didn', 'did not', 'not once', 'rude', 'slow', 'still waiting', 'no one came', 'nobody came', 'missing', 'dry', 'soggy', 'refund', 'complained', 'took forever', 'so long']
    hits = 0
    for w in neg:
        if w in t:
            hits += 1
    if hits >= 2:
        return 0
    if hits >= 1 and ('cold' in t or 'never' in t):
        return 0
    return -1

def lf_neg_food_value_net(text):
    t = text.lower()
    neg = ['bland', 'tasteless', 'dry', 'overcooked', 'undercooked', 'soggy', 'greasy', 'cold', 'stale', 'frozen', 'microwaved', 'mediocre', 'subpar', 'sub par', 'underwhelming', 'disappointing', 'disappointed', 'not fresh', 'not worth', 'overpriced', 'expensive for', 'small portion', 'tiny portion', 'flavorless', 'rubbery', 'burnt', 'watery', 'too salty', 'needs improvement', 'not recommend', 'not be back', 'never again', 'no flavor']
    pos = ['delicious', 'tasty', 'flavorful', 'fresh', 'great', 'amazing', 'perfect', 'excellent', 'good', 'love', 'loved', 'best', 'reasonable', 'worth it', 'generous', 'friendly']
    idx = int(len(t) * 0.65)
    head = t[:idx]
    tail = t[idx:]
    nh = 0
    for w in neg:
        if w in head:
            nh += 1
    nt = 0
    for w in neg:
        if w in tail:
            nt += 1
    ph = 0
    for w in pos:
        if w in head:
            ph += 1
    pt = 0
    for w in pos:
        if w in tail:
            pt += 1
    ns = nh + 2 * nt
    ps = ph + 2 * pt
    total_neg = nh + nt
    if ns >= 4 and ns - ps >= 2 and total_neg >= 2:
        return 0
    if total_neg >= 3 and ps == 0:
        return 0
    return -1

def lf_pos_dining_praise_net(text):
    t = text.lower()
    pos = ['delicious', 'flavorful', 'perfectly cooked', 'cooked perfectly', 'seasoned well', 'amazing', 'fantastic', 'excellent', 'tender', 'juicy', 'crispy', 'fresh', 'generous portion', 'reasonable price', 'great value', 'friendly service', 'attentive', 'cozy', 'welcoming', 'clean', 'highly recommend', 'will be back', 'definitely be back', 'come back', 'favorite', 'best i', 'best in town', 'hit the spot', 'exceeded expectations', 'made our']
    neg = ['bland', 'dry', 'cold', 'rude', 'slow', 'disappointing', 'overpriced', 'not worth', 'never again', 'worst', 'terrible', 'horrible', 'mediocre', 'soggy', 'greasy', 'undercooked', 'burnt', 'not fresh']
    idx = int(len(t) * 0.65)
    head = t[:idx]
    tail = t[idx:]
    ph = 0
    for w in pos:
        if w in head:
            ph += 1
    pt = 0
    for w in pos:
        if w in tail:
            pt += 1
    nh = 0
    for w in neg:
        if w in head:
            nh += 1
    nt = 0
    for w in neg:
        if w in tail:
            nt += 1
    ps = ph + 2 * pt
    ns = nh + 2 * nt
    if ps >= 4 and ps - ns >= 2 and (ph + pt) >= 2:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_lexpos_net, lf_pos_short_praise, lf_neg_verdict_phrase, lf_lexneg_net, lf_neg_complaint_arc, lf_neg_contrast_net, lf_neg_faint_verdict, lf_neg_service_fail_narr, lf_neg_interaction_friction, lf_neg_wait_cold_arc, lf_neg_food_value_net, lf_pos_dining_praise_net]
