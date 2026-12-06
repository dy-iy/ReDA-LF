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
    text = text.lower()
    if re.search(r'\b(not|never|don.?t|doesn.?t|didn.?t|wouldn.?t|won.?t)\s+(recommend|watch|see|buy)\b', text):
        return ABSTAIN
    if re.search(r'\b(waste of time|not worth|avoid this|skip it|don.?t bother|worst movie)\b', text):
        return ABSTAIN
    pattern = (
        r'\b((?:not|never|hardly|wouldn.?t|don.?t)(?:\s+\w+){0,2}\s+)?'
        r'(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b'
    )
    for match in re.finditer(pattern, text):
        if match.group(1) is not None:
            continue
        start, end = match.span()
        window = text[max(0, start - 50):min(len(text), end + 50)]
        if re.search(r'\b(if|unless|might|maybe|perhaps|would|could)\b', window):
            continue
        if re.search(r'\b(but|however|although|though|alas)\b', window):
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




def lf_res_neg_net_lexicon(text):
    import re
    t = text.lower()
    neg = set("bad awful terrible boring dull poor weak wooden laughable ridiculous predictable mediocre disappointing disappointment waste messy pointless annoying cheesy stale convoluted uninspired amateurish stupid dumb horrible worst lame tedious forgettable contrived nonsense".split())
    pos = set("good great excellent superb wonderful brilliant enjoyable entertaining charming impressive fascinating compelling love loved best recommend powerful memorable engaging delightful fun masterpiece perfect".split())
    toks = re.findall(r"[a-z']+", t)
    n = len(toks)
    if n < 40:
        return -1
    cut = int(n * 0.68)
    s = 0
    nh = 0
    ph = 0
    for i in range(n):
        w = toks[i]
        wt = 2 if i >= cut else 1
        prev = toks[i - 1] if i > 0 else ""
        negated = prev in ("not", "never", "no", "n't", "hardly", "barely")
        if w in neg:
            if negated:
                s += wt
                ph += 1
            else:
                s -= wt
                nh += 1
        elif w in pos:
            if negated:
                s -= wt
                nh += 1
            else:
                s += wt
                ph += 1
    if nh >= 3 and s <= -3 and nh > ph:
        return 0
    return -1

def lf_res_pos_net_lexicon(text):
    import re
    t = text.lower()
    toks = re.findall(r"[a-z']+", t)
    n = len(toks)
    if n < 40:
        return -1
    cut = int(n * 0.65)
    tail = ' '.join(toks[cut:])
    if re.search(r'\b(the|one of the) worst\b|\b(waste of time|not worth|do not watch|don\'?t watch|avoid this|sad effort|felt cheated)\b|\b(disappoint(ing|ment|ed)?)\b|\b(not|wasn\'?t|isn\'?t) (very )?good\b', tail):
        return -1
    pos = set("good great excellent superb wonderful brilliant enjoyable entertaining charming impressive fascinating compelling love loved best recommend powerful memorable engaging delightful fun masterpiece perfect beautiful amazing favorite gems gem refreshing satisfying".split())
    neg = set("bad awful terrible boring dull poor weak wooden laughable ridiculous predictable mediocre disappointing disappointment waste messy pointless annoying cheesy stale convoluted uninspired amateurish stupid dumb horrible worst lame tedious forgettable".split())
    s = 0
    ph = 0
    nh = 0
    for i in range(n):
        w = toks[i]
        wt = 2 if i >= cut else 1
        prev = toks[i - 1] if i > 0 else ""
        negated = prev in ("not", "never", "no", "n't", "hardly", "barely") or prev.endswith("n't")
        if w in pos:
            if negated:
                s -= wt
                nh += 1
            else:
                s += wt
                ph += 1
        elif w in neg:
            if negated:
                s += wt
                ph += 1
            else:
                s -= wt
                nh += 1
    if ph >= 3 and s >= 3 and ph > nh:
        return 1
    return -1

def lf_res_neg_concession_verdict(text):
    import re
    t = text.lower()
    neg = set("bad awful terrible boring dull poor weak wooden ridiculous predictable mediocre disappointing waste mess pointless annoying cheesy stale convoluted uninspired amateurish stupid dumb horrible worst lame tedious forgettable fails flat nonsense".split())
    pos = set("good great excellent superb wonderful brilliant enjoyable entertaining charming impressive fascinating compelling love loved best recommend memorable engaging delightful fun beautiful".split())
    score = 0
    nh = 0
    ph = 0
    found = False
    for m in re.finditer(r"\b(but|however|unfortunately|sadly|sad to say|though|overall|in the end|all in all|that said)", t):
        found = True
        win = t[m.end():m.end() + 180]
        for w in re.findall(r"[a-z']+", win):
            if w in neg:
                score -= 1
                nh += 1
            elif w in pos:
                score += 1
                ph += 1
    if not found:
        return -1
    if nh >= 2 and score <= -2 and nh > ph:
        return 0
    return -1

def lf_res_pos_worth_endorse(text):
    import re
    t = text.lower()
    if re.search(r"not\s+(really\s+)?worth|n'?t\s+(really\s+)?worth", t):
        return -1
    toks = t.split()
    tail = ' '.join(toks[int(len(toks)*0.6):]) if len(toks) > 12 else t
    if re.search(r"\b(waste of (time|money|life)|avoid (this|it)|don'?t (watch|bother)|not worth|blew the (chance|opportunity)|missed (the )?(chance|opportunity)|worst (film|movie)|not a must[- ]see|would not recommend|do not recommend)\b", tail):
        return -1
    pats = [
        r"\bworth (a )?(watch|watching|look|looking|seeing|checking out|the time|your time|every minute)\b",
        r"\b(a )?must[- ]see\b",
        r"\bhighly recommend(ed)?\b",
        r"\bcan'?t recommend (it|this)? ?(enough|highly)\b",
        r"\bdefinitely (worth|check (it|this) out|give it a (try|watch))\b",
        r"\bhad a (good|great|wonderful|fun|blast|lovely) time\b",
        r"\bi (really |truly |absolutely )?(loved|enjoyed) (it|this|every minute|every second)\b",
        r"\bone of the (best|greatest|most enjoyable|most entertaining|most moving)\b",
        r"\bstood the test of time\b",
        r"\bworth every (minute|penny|second)\b",
        r"\b(will not|won'?t|will never) disappoint\b"
    ]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 1
    return -1

def lf_res_neg_potential_waste(text):
    import re
    t = text.lower()
    pats = [
        r"\bcould have been (so much |much )?(better|more|great)",
        r"\bshould have been (so much |much )?(better|more)",
        r"\bwaste of (my |your |our )?(time|money)",
        r"\bnot worth (watching|your time|the time|it|a watch|seeing)",
        r"\bdon'?t bother\b",
        r"\bdo not bother\b",
        r"\bavoid (this|it)\b",
        r"\bfails? to (deliver|entertain|engage|live up|impress|convince)",
        r"\bf(ell|alls) flat\b",
        r"\bwhat a (waste|disappointment|mess|letdown|load)\b",
        r"\bi (really )?wanted to like\b",
        r"\bhad (such )?high hopes\b",
        r"\bno redeeming\b",
        r"\bnever (get|gets|got) (that|the) time back\b",
        r"\bnothing (new|special|original|we haven'?t seen)\b"
    ]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 0
    return -1



def lf_res_pos_nostalgia_enduring(text):
    t = text.lower()
    cut = int(len(t) * 0.7)
    head = t[:cut]
    tail = t[cut:]
    poss = ["i remember watching", "as a child", "as a kid", "grew up with", "childhood", "nostalgia", "still holds up", "holds up well", "a classic", "charming", "delightful", "loved it", "love this", "hilarious", "favorite", "fond memories", "timeless", "heartwarming", "feel good", "watched it again"]
    negs = ["boring", "badly dated", "terrible", "awful", "disappoint", "dull", "stupid", "waste of"]
    ps = 0
    ns = 0
    npc = 0
    for w in poss:
        c = head.count(w) + 2 * tail.count(w)
        if c > 0:
            npc += 1
        ps += c
    for w in negs:
        ns += head.count(w) + 2 * tail.count(w)
    if npc >= 2 and ps >= 3 and ps >= 2 * ns:
        return 1
    return -1

def lf_res_pos_superlative_praise(text):
    t = text.lower()
    cut = int(len(t) * 0.6)
    head = t[:cut]
    tail = t[cut:]
    poss = ["masterpiece", "brilliant", "superb", "outstanding", "excellent", "underrated", "a gem", "must see", "must-see", "highly recommend", "one of the best", "a classic", "terrific", "magnificent", "flawless", "stunning", "riveting", "mesmerizing", "captivating", "breathtaking", "exceptional"]
    negs = ["worst", "terrible", "awful", "boring", "dull", "waste of", "amateurish", "disappoint", "pretentious", "poorly", "laughable"]
    ps = 0
    ns = 0
    npc = 0
    for w in poss:
        c = head.count(w) + 2 * tail.count(w)
        if c > 0:
            npc += 1
        ps += c
    for w in negs:
        ns += head.count(w) + 2 * tail.count(w)
    if npc >= 2 and ps >= 3 and ps >= 2 * ns:
        return 1
    return -1

def lf_res_neg_faint_praise_letdown(text):
    t = text.lower()
    strong = ["i wanted to like", "i really wanted to like", "i tried to like", "the only thing i liked", "the only good thing", "kept waiting for", "couldn t wait for it to end", "nothing we haven t seen before", "not nearly as good", "could have been much better", "should have been better", "falls short", "fell short", "left me cold", "doesn t quite work", "i was disappointed", "i felt let down"]
    weak = ["only thing", "had its moments", "mildly entertaining", "nothing special", "not very good", "not that good", "a bit of a letdown", "mediocre", "forgettable", "underwhelming", "somewhat disappointing"]
    s = 0
    hit = 0
    for w in strong:
        if w in t:
            hit += 1
            s += 2
    for w in weak:
        if w in t:
            hit += 1
            s += 1
    poss = ["loved it", "a masterpiece", "highly recommend", "one of the best", "must see"]
    for p in poss:
        if p in t:
            s -= 2
    if hit >= 1 and s >= 2:
        return 0
    return -1



def lf_res_neg_letdown_tail(text):
    t = text.lower()
    neg = ['disappoint', 'letdown', 'let down', 'waste of time', 'wasted my time', 'waste your time', 'not worth', 'did not meet', 'didn t meet', 'falls flat', 'fell flat', 'fails to', 'failed to', 'boring', 'dull', 'tedious', 'wooden', 'cheesy', 'cliched', 'predictable', 'mediocre', 'lame', 'awful', 'terrible', 'atrocious', 'pointless', 'rubbish', 'garbage', 'laughable', 'poorly written', 'bad acting', 'bad script', 'no plot', 'nothing new', 'nothing original', 'a mess', 'complete mess']
    pos = ['masterpiece', 'brilliant', 'superb', 'excellent', 'wonderful', 'fantastic', 'loved', 'enjoyed', 'highly recommend', 'favorite', 'beautiful', 'amazing', 'perfect', 'charming', 'delightful', 'impressive', 'well worth', 'must see', 'gem', 'classic', 'really good', 'very good', 'so good']
    t = t.replace('not bad', ' ').replace('not boring', ' ').replace('not dull', ' ').replace('not disappointed', ' ')
    idx = int(len(t) * 0.65)
    head = t[:idx]
    tail = t[idx:]
    nh = sum(min(head.count(w), 2) for w in neg)
    nt = sum(min(tail.count(w), 2) for w in neg)
    ph = sum(min(head.count(w), 2) for w in pos)
    pt = sum(min(tail.count(w), 2) for w in pos)
    score = nh + 2 * nt - ph - 2 * pt
    if nh + nt >= 2 and score >= 2:
        return 0
    return -1

def lf_res_pos_craft_passion_tail(text):
    import re
    t = text.lower()
    t = re.sub(r"\bnot\s+(very\s+|really\s+|that\s+)?(good|great|fun|worth|recommend|interesting|entertaining|funny|scary|convincing|impressive|enjoyable|charming|beautiful|moving|powerful|memorable)\b", " ", t)
    t = re.sub(r"\b(never|hardly|barely)\s+(good|great|fun|worth|recommend|interesting|entertaining|funny|scary|convincing|impressive|enjoyable|charming|beautiful|moving|powerful|memorable)\b", " ", t)
    toks = re.findall(r"[a-z']+", t)
    n = len(toks)
    if n < 12:
        return -1
    cut = int(n * 0.6)
    head = ' '.join(toks[:cut])
    tail = ' '.join(toks[cut:])
    neg_verdict = r"\b(waste of (my |a )?(time|money|life|hours)|not worth|avoid (this|it)|don'?t (watch|bother)|worst (film|movie|i)|thoroughly (bad|awful)|complete (mess|disaster)|cheated out of|fell flat|utterly (boring|dull|pointless)|a shame|not recommend|would not recommend)\b"
    if re.search(neg_verdict, tail):
        return -1
    pos = ['masterpiece', 'brilliant', 'wonderful', 'fantastic', 'superb', 'excellent', 'beautiful', 'moving', 'powerful', 'heartwarming', 'charming', 'delightful', 'genius', 'passion', 'authentic', 'memorable', 'unforgettable', 'stunning', 'remarkable', 'flawless', 'perfect', 'loved it', 'loved this', 'highly recommend', 'well worth', 'must see', 'gem', 'classic', 'holds up', 'stands the test', 'really works', 'works well', 'so good', 'really good', 'very good']
    neg = ['boring', 'dull', 'disappoint', 'waste', 'terrible', 'awful', 'wooden', 'cheesy', 'predictable', 'mediocre', 'lame', 'pointless', 'a mess', 'complete mess', 'bad acting', 'bad script', 'poorly written', 'weak', 'annoying', 'unfunny', 'pretentious', 'fails', 'failed', 'worst', 'hate', 'hated', 'bored', 'stupid', 'cheated', 'avoid', 'unwatchable', 'disaster', 'crap', 'garbage', 'trash', 'painful', 'ridiculous', 'laughable', 'forgettable']
    ph = sum(min(head.count(w), 2) for w in pos)
    pt = sum(min(tail.count(w), 2) for w in pos)
    nh = sum(min(head.count(w), 2) for w in neg)
    nt = sum(min(tail.count(w), 2) for w in neg)
    score = ph + 2 * pt - nh - 2 * nt
    if ph + pt >= 2 and score >= 3 and (pt - nt) >= 1:
        return 1
    return -1

def lf_res_neg_pretension_substance(text):
    t = text.lower()
    cues = ['style over substance', 'all style and no substance', 'all style no substance', 'all style and little substance', 'pretentious', 'overrated', 'overhyped', 'nothing but a', 'nothing but an', 'does not make a movie', "doesn't make a movie", 'popularity contest', 'gigantic fake', 'complete fake', 'no storyline', 'no story', 'plot holes', 'special effects instead of']
    hits = sum(1 for w in cues if w in t)
    strong = ['style over substance', 'all style and no substance', 'all style no substance', 'pretentious', 'overrated', 'overhyped', 'gigantic fake', 'complete fake', 'no storyline']
    if hits >= 2:
        return 0
    if sum(1 for w in strong if w in t) >= 1:
        tail = t[int(len(t) * 0.6):]
        neg = ['boring', 'dull', 'waste', 'disappoint', 'bad', 'terrible', 'awful', 'poor', 'weak', 'mess', 'avoid', 'fails', 'lame', 'mediocre', 'rubbish', 'ridiculous']
        if sum(1 for w in neg if w in tail) >= 1:
            return 0
    return -1

def lf_res_neg_adaption_letdown(text):
    t = text.lower()
    if not ('book' in t or 'novel' in t or 'adaptation' in t or 'adaption' in t or 'remake' in t):
        return -1
    cues = ['not as good as', "doesn't do justice", 'does not do justice', "didn't do justice", 'did not do justice', 'fails to capture', 'failed to capture', 'misses the point', 'missed the point', 'ruined', 'butchered', 'disappointed', 'disappointing', 'letdown', 'let down', 'pale in comparison', 'inferior', 'waste of', 'not worth']
    hits = sum(1 for w in cues if w in t)
    pos_cues = ['faithful', 'does justice', 'loved the book', 'great adaptation', 'well adapted', 'captures the spirit', 'better than the book']
    if hits >= 1 and sum(1 for w in pos_cues if w in t) == 0:
        return 0
    return -1



def lf_pos_heartfelt_impact(text):
    import re
    t = text.lower().replace('’', "'")
    pos = r'\b(?:heartwarming|heart-warming|uplifting|inspiring|touching|moving|poignant|charming|delightful|feel-good|life-affirming|memorable|beautiful|powerful|profound|sweet|tender|emotional|made me cry|brought tears|laughed out loud|filled with joy|warmth|hopeful|spirit)\b'
    neg = r'\b(?:boring|dull|annoying|cheesy|manipulative|saccharine|painful|awful|terrible|flat|empty|cold|predictable|forced|pretentious|tedious|stupid|lame)\b'
    tail = t[int(len(t) * 0.65):]
    p = len(re.findall(pos, t)) + len(re.findall(pos, tail))
    n = len(re.findall(neg, t)) + len(re.findall(neg, tail))
    if re.search(r'\b(?:not|never|hardly)\s+(?:\w+\s+)?(?:heartwarming|uplifting|inspiring|touching|moving|charming|delightful|memorable|beautiful|powerful|profound|sweet|tender|emotional)\b', t):
        p -= 1
    if p >= 2 and p - n >= 2:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_res_neg_net_lexicon, lf_res_pos_net_lexicon, lf_res_neg_concession_verdict, lf_res_pos_worth_endorse, lf_res_neg_potential_waste, lf_res_pos_nostalgia_enduring, lf_res_pos_superlative_praise, lf_res_neg_faint_praise_letdown, lf_res_neg_letdown_tail, lf_res_pos_craft_passion_tail, lf_res_neg_pretension_substance, lf_res_neg_adaption_letdown, lf_pos_heartfelt_impact]
