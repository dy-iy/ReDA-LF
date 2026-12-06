"""IMDb 冷启动规则。使用明确的影片评价和推荐信号。"""

ABSTAIN = -1


def lf_positive_strong_review(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|brilliant|fantastic|superb|outstanding)\s+(?:movie|film|cinema)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_recommendation(text):
    import re
    text = text.lower().replace("’", "'")
    strong_rec = re.compile(r"\b(?:highly|strongly|definitely|wholeheartedly)\s+recommend(?:ed|ing)?\b|\bone of (?:the )?best (?:movies|films)\b")
    weak_rec = re.compile(r"\b(?:must see|worth (?:watching|seeing))\b")
    neg_re = re.compile(r"\b(?:not|never|hardly|no|without|cannot|isn't|wasn't|doesn't|didn't|don't|wouldn't|can't|won't|aren't|weren't)\b|n't\b")
    alt_re = re.compile(r"\b(?:instead|something else|anything else|other ones|the others|stick(?:ing)? to (?:those|these|them|that|the others)|go watch|watch those)\b")
    global_alt = re.compile(r"\b(?:recommend|suggest)\s+(?:sticking|sticking to|that you stick|you stick)\b|\bstick(?:ing)?\s+(?:to|with)\s+(?:those|these|them|the others)\b")
    cond_re = re.compile(r"\b(?:if|unless|as long as|provided)\b")
    counter_re = re.compile(r"\b(?:might|could|would|should)\s+have\s+(?:been|made|had|gotten)\b")
    neg_pol = re.compile(r"\b(?:worst|terrible|awful|boring|waste|rubbish|bad|dull|lame|disappointing|pointless|forgettable|mediocre|mess)\b")
    avoid_re = re.compile(r"\b(?:avoid|waste of|not worth|stay away|skip|don't watch|do not watch|don't bother|do not bother)\b")
    if global_alt.search(text):
        return ABSTAIN
    for m in strong_rec.finditer(text):
        s, e = m.start(), m.end()
        left = text[max(0, s-80):s]
        right = text[e:e+100]
        phrase = m.group(0)
        clause = left[-100:] + phrase + right[:120]
        if neg_re.search(left[-50:]):
            continue
        if avoid_re.search(right[:80]):
            continue
        if alt_re.search(clause):
            continue
        if counter_re.search(left[-80:]) or counter_re.search(right[:80]):
            continue
        if neg_pol.search(right[:90]):
            continue
        if neg_re.search(right[:80]) and re.search(r"\b(?:but|however|though|although|yet|only)\b", right[:80]):
            continue
        return 1
    for m in weak_rec.finditer(text):
        s, e = m.start(), m.end()
        left = text[max(0, s-80):s]
        right = text[e:e+110]
        phrase = m.group(0)
        clause = left[-100:] + phrase + right[:130]
        if neg_re.search(left[-50:]):
            continue
        if avoid_re.search(right[:80]):
            continue
        if alt_re.search(clause):
            continue
        if counter_re.search(left[-80:]) or counter_re.search(right[:80]):
            continue
        if cond_re.search(right[:45]):
            continue
        if phrase == "must see" and re.match(r"\s*(?:tv|telly|show)\b", right):
            continue
        if neg_pol.search(clause):
            continue
        if neg_re.search(right[:90]) and re.search(r"\b(?:but|however|though|although|yet|only)\b", right[:90]):
            continue
        return 1
    return ABSTAIN


def lf_positive_enjoyment(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\bi (?:really |absolutely |thoroughly )?(?:loved|enjoyed) (?:this|the) (?:movie|film)\b"
        r"|\bi (?:really |absolutely )?loved (?:every minute|every moment) of (?:it|this film)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_negative_strong_review(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|isn't|wasn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:terrible|awful|horrible|dreadful|boring|disappointing)\s+(?:movie|film|cinema)\b"
        r"|\b(?:this|the) (?:movie|film) (?:is|was) (?:just |really |very )?"
        r"(?:terrible|awful|dreadful|unwatchable)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_waste(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|isn't|wasn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:waste of (?:my |your |the )?(?:time|money)|worst (?:movie|film)|unwatchable)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_recommendation(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:avoid this (?:movie|film)|not worth (?:watching|seeing)|"
        r"i hated (?:this|the) (?:movie|film)|would not recommend (?:this|the) (?:movie|film)|"
        r"(?:do not|don't) (?:watch|see) (?:this|the) (?:movie|film))\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_struct_final_sentence_verdict(text):
    import re
    t = text.lower().strip().replace("’", "'")
    sents = re.split(r'[.!?]\s+', t)
    if len(sents) >= 2:
        last = sents[-1] + ' ' + sents[-2]
    else:
        last = t
    pos = ['great','excellent','good','best','wonderful','enjoyable','love','loved','recommend','worth','fun','classic','masterpiece','entertaining','fascinating','adorable']
    neg = ['worst','bad','terrible','awful','boring','waste','dull','poor','disappointing','pointless','forgettable','mediocre','rubbish','lame','low','perplexed','shapeless','lifeless','flat','mess']
    neg_re = re.compile(r"\b(?:not|never|hardly|no|without|cannot|isn't|wasn't|doesn't|didn't|don't|wouldn't|can't|won't|aren't|weren't)\b|n't\b")
    counter_re = re.compile(r"\b(?:might|could|would|should)\s+have\s+(?:been|made|had|gotten)\b")
    hard_neg = re.compile(r"\b(?:do(?:n't| not)\s+(?:waste|bother|watch)|waste of time|not worth|stay away|avoid|skip|blew the chance|did not have the courage|style over substance)\b")
    if hard_neg.search(last):
        return 0
    if re.search(r"\bonly stand out\b", last) and re.search(r"\b(?:perplexed|bad|poor|dull|shapeless|mess|lifeless|flat)\b", last):
        return 0
    p = 0
    n = 0
    if re.search(r"\b(?:not|isn't|wasn't|is not|was not)\s+(?:bad|boring|terrible|awful)\b", last):
        p += 1
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', last):
            left = last[max(0, m.start()-24):m.start()]
            if neg_re.search(left):
                n += 1
                continue
            if counter_re.search(left[-30:]):
                continue
            if re.search(r'\b(?:only|but|however|though|although|yet)\b', left[-30:]):
                n += 1
                continue
            p += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', last):
            left = last[max(0, m.start()-24):m.start()]
            if neg_re.search(left):
                continue
            n += 1
    if p - n >= 2 and p >= 2:
        return 1
    if n - p >= 2 and n >= 2:
        return 0
    if n > p:
        return 0
    return ABSTAIN

def lf_pat_neg_verdict_phrase(text):
    import re
    t = text.lower()
    pats = [r'worst (movie|film|picture)', r'waste of (my )?time', r'don.?t waste', r'not worth (watching|the|a)', r'couldn.?t wait for (it|this) to (end|be over)', r'turned (it|this) off', r'fell asleep', r'one of the (worst|most disappointing)', r'avoid (this|it) at all costs', r'nothing (new|original|redeemable)', r'save your money', r'want(ed)? my (money|time) back']
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        if re.search(r'not the worst|isn.?t the worst|far from the worst', t):
            return -1
        return 0
    return -1

def lf_lb_neg_net_tail(text):
    import re
    t = text.lower()
    negs = ['worst','terrible','awful','boring','dull','pointless','waste','wasted','ridiculous','stupid','annoying','predictable','lame','pathetic','horrible','disappointing','disappointed','unfunny','wooden','lifeless','tedious','incoherent','nonsense','crap','garbage','trash','cheesy','clumsy','painful','insulting','fails','failed','mess']
    poss = ['great','excellent','wonderful','brilliant','enjoyable','enjoyed','perfect','amazing','superb','charming','delightful','recommend','memorable','impressive','entertaining','beautiful','classic','funny','fun','love','loved','best','favorite','favourite']
    wn = 0
    wp = 0
    for w in negs:
        wn += len(re.findall(r'\b' + w + r'\b', t))
    for w in poss:
        wp += len(re.findall(r'\b' + w + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    wn2 = 0
    wp2 = 0
    for w in negs:
        wn2 += len(re.findall(r'\b' + w + r'\b', tail))
    for w in poss:
        wp2 += len(re.findall(r'\b' + w + r'\b', tail))
    score = (wn - wp) + (wn2 - wp2)
    if wn >= 3 and score >= 3 and wn >= 2 * wp:
        return 0
    return -1



def lf_new_pat_neg_contrast_downgrade(text):
    import re
    if not text or len(text) < 200:
        return -1
    t = text.lower().replace("’", "'")
    last = None
    for mm in re.finditer(r"\b(?:but|however|unfortunately|though|although|sadly)\b", t):
        last = mm
    if last is None:
        return -1
    if last.start() < 0.35 * len(t):
        return -1
    tail = t[last.start():]
    if len(tail) > 600:
        tail = tail[-600:]
    negpat = re.compile(r"\b(?:waste\w*|boring|dull|terrible|awful|horrible|horrendous|worst|poor\w*|weak|stupid|pointless|disappoint\w*|mediocre|annoying|predictable|contrived|ridiculous|unfunny|lifeless|forgettable|shame\w*|painful|badly|silly|wooden|flawed|letdown|nonsense|lame|bland|tedious|sloppy|uninspired|dumb|garbage|trash|sucks?|hate\w*)\b")
    pospat = re.compile(r"\b(?:great|excellent|brilliant|wonderful|amazing|superb|fantastic|beautiful|enjoy\w*|love\w*|best|masterpiece|gem|charming|delightful|impressive|recommend\w*|funny|entertaining|solid|remarkable|clever|perfect|favorite|stunning|awesome|rejoice|appreciat\w*|better)\b")
    if re.search(r"\b(?:don't|do not|not|never)\s+(?:be\s+)?(?:put off|avoid|dismiss|miss|skip)\b", tail):
        return -1
    if re.search(r"\bone to (?:rejoice|see|watch|love|own)\b", tail):
        return -1
    neg_re = re.compile(r"\b(?:not|never|hardly|no|without|isn't|wasn't|doesn't|didn't|don't|wouldn't|can't|won't)\b|n't\b")
    strong = ('worst', 'waste', 'terrible', 'awful', 'horrible', 'boring', 'dull', 'lame', 'trash', 'garbage', 'pointless', 'disappoint')
    hits = []
    for m in negpat.finditer(tail):
        pre = tail[max(0, m.start()-22):m.start()]
        if neg_re.search(pre):
            continue
        hits.append((m.start(), m.group(0)))
    if not hits:
        return -1
    if len(hits) < 2:
        hp, hw = hits[0]
        if hp < len(tail) - 200 or not hw.startswith(strong):
            return -1
    ph = len(pospat.findall(tail))
    if ph == 0:
        return 0
    return -1

def lf_new_pat_neg_avoid_recommend(text):
    import re
    if not text:
        return -1
    t = text.lower()
    pats = [
        r"don'?t waste (?:your|ur) (?:time|money)",
        r"do not waste (?:your )?(?:time|money)",
        r"waste of (?:my |your |the )?(?:time|money|a movie|a film|a dvd)",
        r"save (?:yourself|your) (?:the )?(?:time|money|trouble|effort)",
        r"give (?:this|it) a (?:wide )?miss",
        r"not worth (?:watching|seeing|renting|buying|the (?:time|money|effort)|your time)",
        r"avoid (?:this|it)(?: at all costs)?",
        r"stay away from (?:this|it)",
        r"skip (?:this|it)(?: one)?\b",
        r"(?:can'?t|cannot) recommend (?:this|it|you)(?!\s+enough)",
        r"(?:wouldn'?t|would not|don'?t|do not) recommend (?:this|it|you)",
        r"hard pass",
        r"want(?:ed)? my (?:two )?(?:hours|time|money) back",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_pat_neg_disappoint_downplay(text):
    import re
    t = text.lower()
    pats = [r"not the worst", r"not very good", r"not that good", r"not particularly good", r"mediocre at best", r"nothing special", r"not worth (?:watching|the|a)", r"could have been (?:better|so much)", r"had (?:so much )?potential but", r"falls? flat", r"doesn t (?:work|deliver)", r"didn t (?:work|deliver)", r"not a good (?:movie|film|show)", r"i was disappointed", r"let down", r"waste of time", r"fails? to (?:deliver|impress|entertain)"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_pat_neg_waste_time_money(text):
    import re
    t = text.lower()
    pats = [r"\bwaste of (my |your |our )?time\b", r"\bwast(e|ed) (my |your )?(time|money|two hours|an hour|2 hours|\d+ minutes)\b", r"\bwaste of (money|talent|budget|potential)\b", r"\bdon ?t waste (your )?(time|money)\b", r"\bdo not waste (your )?(time|money)\b", r"\bnot worth (watching|seeing|your time|your money|the (time|price|ticket))\b", r"\bmy biggest regret\b", r"\bwant(ed)? my (time|money) back\b", r"\bsave your (time|money)\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_struct_final_sentence_verdict, lf_pat_neg_verdict_phrase, lf_lb_neg_net_tail, lf_new_pat_neg_contrast_downgrade, lf_new_pat_neg_avoid_recommend, lf_pat_neg_disappoint_downplay, lf_pat_neg_waste_time_money]
