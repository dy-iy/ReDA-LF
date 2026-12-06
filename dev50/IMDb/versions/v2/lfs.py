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
    neg_re = re.compile(r"\b(?:not|never|hardly|no|without|cannot|isn't|wasn't|doesn't|didn't|don't|wouldn't|can't)\b|n't\b")
    for m in strong_rec.finditer(text):
        s, e = m.start(), m.end()
        left = text[max(0, s-45):s]
        right = text[e:e+60]
        if neg_re.search(left[-35:]) or re.search(r"\b(?:avoid|waste|not worth)\b", right):
            continue
        return 1
    for m in weak_rec.finditer(text):
        s, e = m.start(), m.end()
        left = text[max(0, s-55):s]
        right = text[e:e+90]
        phrase = m.group(0)
        clause = left[-55:] + phrase + right
        if neg_re.search(left[-35:]):
            continue
        if re.search(r"\b(?:for that reason|rather than|instead|but not worth|not worth|avoid)\b", right) or re.search(r"\b(?:don't watch|do not watch|do yourself a favor and don't)\b", right):
            continue
        if phrase == "must see" and re.search(r"\b(?:worst|terrible|awful|boring|waste)\b", clause):
            continue
        if phrase.startswith("worth") and re.search(r"\b(?:worst|terrible|awful|boring|waste|bad)\b", clause):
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
    t = text.lower().strip()
    sents = re.split(r'[.!?]\s+', t)
    if len(sents) >= 2:
        last = sents[-1] + ' ' + sents[-2]
    else:
        last = t
    pos = ['great','excellent','good','best','wonderful','enjoyable','love','loved','recommend','worth','fun','classic','masterpiece','entertaining']
    neg = ['worst','bad','terrible','awful','boring','waste','dull','poor','disappointing','pointless','not worth','avoid','forgettable','mediocre']
    p = 0
    n = 0
    for w in pos:
        p += len(re.findall(r'\b' + w + r'\b', last))
    for w in neg:
        n += len(re.findall(r'\b' + w + r'\b', last))
    if p - n >= 2 and p >= 2:
        return 1
    if n - p >= 2 and n >= 2:
        return 0
    return -1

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

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_struct_final_sentence_verdict, lf_pat_neg_verdict_phrase, lf_lb_neg_net_tail]
