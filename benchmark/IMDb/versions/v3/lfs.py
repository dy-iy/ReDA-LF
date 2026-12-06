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
    pattern = (
        r"(?:highly recommend|strongly recommend|must see|a must see|must watch|"
        r"one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))"
    )
    neg_cue = re.compile(
        r"\b(?:not|never|hardly|barely|no|without|avoid|skip|pass on|disappoint\w*|"
        r"waste|awful|terrible|worst|horrible|boring|dreadful|disaster|trash|"
        r"garbage|sucks|sucked|pointless|unwatchable|mediocre|lame)\b|n't\b"
    )
    for m in re.finditer(pattern, text):
        s = m.start()
        pre = text[max(0, s - 45):s]
        if re.search(
            r"(?:not|never|hardly|barely|no|isn't|wasn't|aren't|don't|doesn't|"
            r"didn't|wouldn't|can't|won't|cannot|n't)\s+(?:\w+\s+){0,3}$",
            pre,
        ):
            continue
        lo = 0
        for c in ".!?;":
            i = text.rfind(c, 0, s)
            if i + 1 > lo:
                lo = i + 1
        hi = len(text)
        for c in ".!?;":
            i = text.find(c, m.end())
            if i != -1 and i < hi:
                hi = i
        if neg_cue.search(text[lo:hi]):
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




def lf_pos_net_tail(text):
    import re
    t = text.lower()
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","memorable","entertaining","engaging","refreshing","satisfying","moving","heartwarming","clever","solid","powerful","captivating","fascinating","gem","nice","good"]
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            n_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score += c - 2 * n_neg
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            p_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        score += len(re.findall(r'\b' + w + r'\b', tail))
    if score >= 4 and pos_c >= 4 and pos_c > neg_c:
        return 1
    return -1

def lf_neg_net_tail(text):
    import re
    t = text.lower()
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","solid","powerful","memorable","nice","good"]
    neg_c = 0
    pos_c = 0
    score = 0
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            n_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score += c - 2 * n_neg
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            p_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    for w in neg:
        score += len(re.findall(r'\b' + w + r'\b', tail))
    if score >= 4 and neg_c >= 4 and neg_c > pos_c:
        return 0
    return -1

def lf_neg_verdict_phrase(text):
    import re
    t = text.lower()
    pats = ["not worth (?:watching|seeing|your time|the time)","save your (?:money|time)","don.?t bother","do not bother","stay away","avoid (?:this|it)","skip (?:this|it)","waste of (?:time|money)","one of the worst","complete waste","utter waste","total waste","not worth it","would not recommend","wouldn.?t recommend","cannot recommend","can.?t recommend","do not recommend","don.?t recommend","not recommend","never watch again","wouldn.?t watch again"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_contrast_conclusion(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:but|however|although|though|unfortunately|sadly|yet|overall|in the end|all in all|bottom line)\b', t):
        return -1
    neg = ["disappointing","disappointed","letdown","fails","failed","waste","boring","dull","bad","poor","weak","mess","predictable","forgettable","mediocre","uninspired","lifeless","flat","wooden","contrived","ridiculous","stupid","annoying","tedious","pointless"]
    pos = ["great","excellent","wonderful","amazing","brilliant","good","enjoyable","enjoyed","love","loved","best","beautiful","fun","interesting","compelling","impressive","solid","memorable","recommend","worth"]
    tail = t[int(len(t) * 0.55):]
    tn = 0
    for w in neg:
        tn += len(re.findall(r'\b' + w + r'\b', tail))
    tp = 0
    for w in pos:
        tp += len(re.findall(r'\b' + w + r'\b', tail))
    if tn >= 2 and tn - tp >= 2:
        return 0
    return -1

def lf_pos_verdict_phrase(text):
    import re
    t = text.lower()
    pats = ["worth (?:watching|seeing|your time|the time)","must see","a must see","must watch","a must watch","don.?t miss","do not miss","one of the best","loved it","loved this","loved every minute","enjoyed every minute","had a great time","a real gem","hidden gem","pleasantly surprised","blown away","highly recommend","strongly recommend","definitely recommend","well worth"]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_neg_lex_contrast_tail(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    tail = int(len(t) * 0.65)
    neg_pat = re.compile(r"\b(boring|dull|awful|terrible|horrible|stupid|pointless|ridiculous|lame|predictable|annoying|disappointing|disappointed|tedious|painful|unfunny|cheesy|silly|weak|mess|waste|poor|bad|worse|worst)\b")
    pos_pat = re.compile(r"\b(excellent|brilliant|wonderful|amazing|superb|outstanding|fantastic|terrific|delightful|charming|enjoyable|riveting|compelling|beautiful|memorable|heartwarming|impressive|loved|great|best|perfect)\b")
    neg_s = 0
    for m in neg_pat.finditer(t):
        pre = t[max(0, m.start() - 12):m.start()]
        if re.search(r"(not|never|no)\s+$", pre):
            continue
        neg_s += 2 if m.start() >= tail else 1
    pos_s = 0
    for m in pos_pat.finditer(t):
        pre = t[max(0, m.start() - 12):m.start()]
        if re.search(r"(not|never|no)\s+$", pre):
            continue
        pos_s += 2 if m.start() >= tail else 1
    if neg_s >= 3 and neg_s - pos_s >= 3 and neg_s >= 2 * pos_s:
        return 0
    return -1

def lf_neg_regret_counterfactual(text):
    import re
    t = text.lower()
    strong = re.compile(r"(wanted to like|wish i (hadn t|could)|waste of (my )?time|save your (money|time)|don t bother|do not bother|skip (this|it)|avoid (this|it)|falls apart|fell apart|poorly (written|made|acted)|badly (written|acted|made)|let ?down|not worth (watching|seeing|your))")
    weak = re.compile(r"(could have been (much )?better|should have been (much )?better|i expected (much )?(more|better)|turned out to be|didn t (work|make sense)|doesn t (work|make sense)|no plot|hard to (follow|care)|wasted)")
    if strong.search(t):
        return 0
    if len(weak.findall(t)) >= 2:
        return 0
    return -1

def lf_pos_worth_watching(text):
    import re
    t = text.lower()
    guard = re.compile(r"(not worth|isn t worth|wasn t worth|don t bother|are not worth)")
    if guard.search(t):
        return -1
    pats = re.compile(r"(worth (watching|seeing|a look|your time|checking)|must[- ]see|one of the (best|greatest)|don t miss|won t be disappointed|pleasantly surprised|holds up (well|today)|stood the test of time|a joy to watch|fun to watch|give it a (chance|shot))")
    if pats.search(t):
        return 1
    return -1

def lf_neg_dissent_positive_reviews(text):
    import re
    t = text.lower()
    if len(t) < 200:
        return -1
    dissent = re.compile(r"(positive (comments|reviews|ratings)|good reviews|great reviews|glowing reviews|all the (praise|hype)|people (who )?(like|love|praise) (this|it)|i don t (understand|get|see) (how|why) (anyone|people|this)|can t believe (all )?(the|these|those)? ?(positive|good|great)|overrated|over ?hyped|not as good as (everyone|people|they) (say|claim))")
    negw = re.compile(r"\b(bad|boring|dull|stupid|awful|terrible|mess|waste|poor|worst|pointless|ridiculous|disappointing|silly|lame)\b")
    if dissent.search(t) and len(negw.findall(t)) >= 2:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_lex_contrast_tail, lf_neg_regret_counterfactual, lf_pos_worth_watching, lf_neg_dissent_positive_reviews]
