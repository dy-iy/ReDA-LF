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
    t = text.lower()
    pat = r'(?:recommend (?:this|it|them|the place)|definitely recommend|would recommend|will (?:definitely |certainly )?(?:be back|return)|can.?t wait to (?:go back|return)|love this place)'
    neg_phrase = r"(?:wouldn'?t|wouldnt|would not|don'?t|dont|do not|doesn'?t|doesnt|does not|didn'?t|didnt|did not|can'?t(?!\s+wait)|cant(?!\s+wait)|cannot(?!\s+wait)|couldn'?t(?!\s+wait)|couldnt(?!\s+wait)|could not(?!\s+wait)|won'?t|wont|will not|never|no longer|hardly|not(?!\s+(?:only|just|bad|badly|wait)))"
    target = r"(?:recommend|be back|return|come back|coming back|going back|go back|go there|eat there|visit again)"
    for m in re.finditer(pat, t):
        pre = t[max(0, m.start() - 60):m.start()]
        post = t[m.end():m.end() + 120]
        window = t[max(0, m.start() - 100):m.end() + 120]
        if re.search(r'\b(?:not|never|no longer|hardly)\b[^.!?]{0,30}\b(?:recommend|be back|return)\b', pre):
            continue
        neg_hit = re.search(neg_phrase + r'\s+(?:\w+\s+){0,4}' + target, window)
        if neg_hit:
            hit_text = window[neg_hit.start():neg_hit.end()]
            if re.search(r"^(?:can'?t|cant|cannot|couldn'?t|couldnt|could not)", hit_text) and re.search(r'\b(?:enough|highly)\b', window[neg_hit.end():neg_hit.end() + 60]):
                pass
            else:
                continue
        if re.search(r'\b(?:never again|not again|no desire to (?:return|go back|come back)|no intention of (?:returning|going back|coming back)|not planning (?:on )?(?:returning|going back|coming back|to return))\b', window):
            continue
        if re.search(r'\b(?:used to|wanted to|thought i|really wanted to|would love to|hope to)\b[^.!?]{0,20}$', pre):
            continue
        if re.search(r'^\s*[,;:!?]?\s*(?:but|however|though|although|except|until|and now|now i|now it|yet)\b', post):
            continue
        if re.search(r'\b(?:doubt|not sure|unsure|no idea|idk)\b[^.!?]{0,50}\b(?:be back|return|come back|coming back|going back)\b', t[m.end():]):
            continue
        if re.search(r'\b(?:hope|hopefully|if|unless|maybe)\b', post[:60]):
            continue
        if re.search(r'\brecommend\b[^.!?]{0,50}\b(?:any other|another|some other|someone else|elsewhere|competitor)\b', t[m.start():m.end() + 60]):
            continue
        if re.search(r'\b(?:will not|would not|never|no longer)\s+(?:be back|return|come back|going back|recommend)\b', t[m.end():]):
            continue
        if m.group(0).startswith('love') and re.search(neg_phrase + r'[^.!?]{0,20}$', pre):
            continue
        return 1
    return -1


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
    t = text.lower().replace('’', "'")
    marks = list(re.finditer(r'\b(?:but|however|although|though|overall|in the end|bottom line)\b', t))
    if marks:
        tail = t[marks[-1].start():]
    else:
        tail = t[-max(120, len(t)//3):]
    pos = [r'highly recommend', r'definitely (?:go|come|be) back', r'will (?:definitely |surely )?be back', r'can.?t wait to (?:go|come) back', r'love (?:this|the) place', r'\bfavorite\b', r'\bbest\b(?!\s+friend)', r'amazing', r'delicious', r'friendly', r'attentive', r'fresh', r'\bgreat\b', r'perfect', r'worth (?:it|the)', r'\benjoyed\b', r'good value', r'generous portions']
    neg = [r'disappoint', r'\bcold\b', r'\brude\b', r'\bslow\b', r'\bwaited\b', r'overpriced', r'\bbland\b', r'\bdirty\b', r'never again', r'not worth', r'won.?t be back', r'mediocre', r'terrible', r'awful', r'horrible', r'worst', r'not impressed', r'went downhill', r'ignored', r'lied', r'failed', r'not (?:going|coming) back', r'won.?t be (?:making|going|coming|returning)', r'mistake\b.{0,30}\b(?:going|coming|returning|back)']
    if re.search(r'\b(?:not|never|no)\s+(?:a\s+)?(?:good|great|amazing|worth|recommend|impressed|happy|delicious|perfect)\b', t):
        return -1
    ps = 0
    for p in pos:
        if re.search(p, t):
            ps += 1
    pt = 0
    for p in pos:
        if re.search(p, tail):
            pt += 1
    ns = 0
    for p in neg:
        if re.search(p, t):
            ns += 1
    nt = 0
    for p in neg:
        if re.search(p, tail):
            nt += 1
    if nt >= 2:
        return -1
    if nt == 1 and pt < 2:
        return -1
    if ns >= 4:
        return -1
    last = t[-90:]
    if re.search(r'\b(?:won.?t|wouldn.?t|not|never|no longer|last time|mistake)\b', last) and not re.search(r'\b(?:recommend|love|great|amazing|delicious|best|perfect|favorite)\b', last):
        return -1
    score = ps + 2 * pt - ns - 2 * nt
    if pt >= 1 and score >= 3 and ns <= 2:
        return 1
    return -1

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



def lf_neg_final_verdict(text):
    import re
    t = text.lower().replace('’', "'")
    marks = list(re.finditer(r'\b(?:but|however|although|though|unfortunately|overall|in the end|bottom line|so)\b', t))
    if marks:
        tail = t[marks[-1].start():]
    else:
        tail = t[-max(140, len(t)//3):]
    pos = ['great','amazing','delicious','excellent','friendly','wonderful','perfect','fantastic','awesome','love','best','helpful','fresh','tasty','recommend','impressed','enjoyed','good']
    neg = ['never again','not worth','waste of','disappoint','not impressed','went downhill','no longer','last time','won.?t be back','will not be back','not coming back','would not go back','do not go','save your money','let down','letdown','poor','bad','worst','terrible','awful','horrible','rude','slow','cold','overpriced','bland']
    p = 0
    n = 0
    for w in pos:
        if re.search(r'\b'+re.escape(w)+r'\b', tail):
            p += 1
    for w in neg:
        if re.search(w, tail):
            n += 1
    strong = 0
    if re.search(r'\b(?:never again|not worth|waste of|not impressed|went downhill|no longer|let down|last time)\b', tail):
        strong += 1
    if re.search(r'\b(?:won.?t|will not|would not|not)\b.{0,20}\b(?:back|return|recommend|going|come back)\b', tail):
        strong += 1
    if re.search(r'\b(?:disappoint|worst|terrible|awful|horrible|rude|overpriced|bland|slow|cold)\b', tail):
        strong += 1
    if strong >= 1 and n >= 1 and n > p:
        return 0
    if strong >= 2 and n >= 2 and p <= 1:
        return 0
    return -1

def lf_neg_service_narrative(text):
    import re
    t = text.lower().replace('’', "'")
    neg_words = ['rude','unfriendly','disappoint','disappointing','terrible','awful','horrible','worst','bad','slow','cold','dirty','overpriced','bland','soggy','mediocre','ignored','lied','incompetent','unprofessional','poor','nasty','gross','disgusting','frustrating','unacceptable','ridiculous','pathetic']
    pos_words = ['great','excellent','amazing','delicious','friendly','attentive','wonderful','perfect','fantastic','awesome','love','best','helpful','fresh','tasty','recommend','impressed','enjoyed','good']
    neg = 0
    pos = 0
    for w in neg_words:
        if re.search(r'\b'+w+r'\b', t):
            neg += 1
    for w in pos_words:
        if re.search(r'\b'+w+r'\b', t):
            pos += 1
    narrative = 0
    if re.search(r'\b(?:told|asked|said|called)\b.{0,60}\b(?:no|not|never|couldn.?t|wouldn.?t|refused|would not)\b', t):
        narrative += 1
    if re.search(r'\b(?:waited|wait|waiting)\b.{0,40}\b(?:minutes?|hour|hours|forever|long)\b', t):
        narrative += 1
    if re.search(r'\b(?:never|not|won.?t|wouldn.?t)\b.{0,30}\b(?:again|back|return|recommend|going|come back)\b', t):
        narrative += 1
    if re.search(r'\b(?:worst|terrible|awful|horrible|disappoint|rude|unprofessional|ignored|lied)\b', t):
        narrative += 1
    if neg >= 2 and neg > pos and narrative >= 2:
        return 0
    if narrative >= 3 and neg >= 3 and pos <= 1:
        return 0
    return -1

def lf_pos_enthusiasm(text):
    import re
    t = text.lower().replace('’', "'")
    pos_strong = ['love','loved','amazing','awesome','fantastic','excellent','delicious','perfect',r'\bbest\b(?!\s+friend)','favorite','favourite','highly recommend','can.?t wait','will definitely be back','will be back','so good','so happy','very happy','impressed','wonderful','incredible','outstanding']
    neg = ['worst','terrible','horrible','awful','rude','disappoint','disgusting','never again','not worth','overpriced','bland','soggy','unfriendly','went downhill','cold','slow','dirty','mediocre','ignored','lied','bad','nasty','gross','frustrating','unacceptable','ridiculous','not good','not great']
    hits = 0
    for w in pos_strong:
        if re.search(w, t):
            hits += 1
    if hits < 2:
        return -1
    if re.search(r'\b(?:not|never|no)\s+(?:good|great|amazing|worth|recommend|impressed|happy|delicious|perfect)\b', t):
        return -1
    neg_hits = 0
    for w in neg:
        if re.search(r'\b'+re.escape(w)+r'\b', t):
            neg_hits += 1
    if neg_hits >= 2 and neg_hits >= hits:
        return -1
    tail = t[-max(120, len(t)//4):]
    if re.search(r'\b(?:never again|not worth|disappoint|won.?t be back|will not be back|not coming back|went downhill)\b', tail):
        return -1
    if re.search(r'!{2,}', text) and hits >= 2 and neg_hits <= 1:
        return 1
    if hits >= 3 and neg_hits <= 1:
        return 1
    if re.search(r'\b(?:love|amazing|awesome|best|favorite|delicious)\b', tail) and neg_hits <= 1:
        return 1
    return -1



def lf_pos_contrast_resolve_positive(text):
    import re
    t = text.lower()
    boost = ['not disappointed', 'was not disappointed', 'did not disappoint', 'didnt disappoint', 'worth the wait', 'worth every penny', 'better than expected', 'exceeded my expectations', 'exceeded expectations', 'no complaints', 'cannot complain', 'nothing bad to say', 'nothing to complain about', 'hit the spot', 'never disappoints', 'never disappoint', 'definitely be back', 'became a regular', 'become a regular', 'new favorite', 'one of my favorites', 'pleasantly surprised', 'so glad we', 'glad i came', 'glad we came', 'will be back']
    damp = ['not worth', 'never again', 'not going back', 'not be back', 'waste of money', 'worst', 'rude', 'do not recommend', 'will not return']
    n_b = sum(1 for w in boost if w in t)
    n_d = sum(1 for w in damp if w in t)
    if n_d > 0:
        return -1
    if n_b >= 2:
        return 1
    if n_b == 1 and len(t) < 320:
        return 1
    return -1

def lf_neg_service_slow_repeat(text):
    import re
    t = text.lower()
    svc = r'(?:customer service|service|staff|servers?|waitress|waiters?|hostess|management)'
    negw = r'(?:not (?:all that |very |so |that )?(?:good|great|friendly|helpful|attentive|spectacular|professional|nice)|poor|bad|terrible|horrible|awful|slow|rude|unfriendly|inattentive|non-?existent|never came)'
    hit = re.search(r'\b' + negw + r'\b[^.!?]{0,45}' + svc, t) or re.search(r'\b' + svc + r'\b[^.!?]{0,45}\b' + negw, t)
    if not hit:
        return -1
    repeat = ['multiple chances', 'several times', 'each time', 'every time', 'last few times', 'third time', 'second time', 'another chance', 'used to be', 'again']
    esc = ['will not be back', 'not going back', 'never again', 'never coming back', 'not recommend', 'needs a lot of work', 'needs to step up', 'step up their game', 'gone downhill', 'went downhill', 'disappointed', 'not worth', 'last time']
    n_rep = sum(1 for w in repeat if w in t)
    n_esc = sum(1 for w in esc if w in t)
    if n_esc >= 2 or (n_esc >= 1 and n_rep >= 1):
        return 0
    return -1

def lf_neg_hedged_dismissal(text):
    import re
    t = text.lower()
    soft = ['not that great', 'not so great', 'not very good', 'not all that', 'nothing special', 'just ok', 'just okay', 'a bit bland', 'kind of bland', 'not impressed', 'was not impressed', 'underwhelming', 'underwhelmed', 'meh', 'not worth the', 'overpriced', 'over priced', 'too expensive for what', 'not what it used to be', 'gone downhill', 'went downhill', 'left a lot to be desired', 'nothing to write home about', 'subpar', 'so so', 'so-so', 'mediocre']
    hard = ['never again', 'not going back', 'will not be back', 'never coming back', 'do not recommend', 'not recommend it', 'disappointed', 'disappointing', 'bad experience', 'poor service', 'bad service', 'rude staff', 'would not return', 'will not return']
    pos = ['loved it', 'love this', 'delicious', 'amazing', 'excellent', 'perfect', 'fantastic', 'best i', 'will be back', 'be back soon', 'friendly']
    s = sum(1 for w in soft if w in t)
    h = sum(1 for w in hard if w in t)
    p = sum(1 for w in pos if w in t)
    marks = list(re.finditer(r'\b(?:but|however|although|though|unfortunately|yet|overall)\b', t))
    tail = t[marks[-1].start():] if marks else t[int(len(t) * 0.7):]
    ts = sum(1 for w in soft if w in tail) + sum(1 for w in hard if w in tail)
    if s + h >= 3 and ts >= 1 and (s + h + 2 * ts) - p >= 3:
        return 0
    return -1

def lf_neg_complaint_escalation(text):
    import re
    t = text.lower()
    narr = ['i called', 'i was told', 'they told me', 'she told me', 'he told me', 'told me that', 'spoke to the manager', 'asked to speak', 'i asked for', 'i emailed', 'no one answered', 'never received', 'refused to', 'would not honor', 'the manager said', 'i explained']
    bad = ['unprofessional', 'unethical', 'rude', 'disrespectful', 'condescending', 'lost my business', 'lose my business', 'never set foot', 'not be doing business', 'not be back', 'never coming back', 'beware', 'poor customer service', 'liars', 'lied to', 'false advertising', 'took my money']
    n_narr = sum(1 for w in narr if w in t)
    n_bad = sum(1 for w in bad if w in t)
    if n_bad >= 2 and n_narr >= 1:
        return 0
    if n_bad >= 1 and n_narr >= 3:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_neg_avoid_advice, lf_pos_recommend_strong, lf_neg_decline, lf_pos_tail_recommend, lf_neg_letdown_hype, lf_neg_wait_fail, lf_pos_short_verdict, lf_neg_final_verdict, lf_neg_service_narrative, lf_pos_enthusiasm, lf_pos_contrast_resolve_positive, lf_neg_service_slow_repeat, lf_neg_hedged_dismissal, lf_neg_complaint_escalation]
