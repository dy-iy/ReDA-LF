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




def lf_pos_lexicon_weighted(text):
    import re
    t = text.lower()
    pos = ["delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous", "great", "good", "enjoyed", "pleasant", "accommodating", "knowledgeable"]
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund"]
    neg_phrases = ["not impressed", "not good", "not great", "not worth", "ripped off", "hair in", "hair on", "hate", "gripe", "criticism", "disappoint", "worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "gross", "nasty", "unacceptable", "refund", "soggy", "bland", "overpriced", "never again", "won't be back", "will not be back", "not coming back", "doubt we will return", "stay away"]
    pos_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start()-20):m.start()]
            if re.search(r"\b(not|never|hardly|no|n't|doubt|without)\b", pre):
                continue
            pos_hits += 1
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    for w in neg_phrases:
        neg_hits += len(re.findall(re.escape(w), t))
    if neg_hits >= 2:
        return -1
    if pos_hits >= 3 and neg_hits <= 1:
        tail = t[int(len(t)*0.62):]
        tp = 0
        for w in pos:
            for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
                pre = tail[max(0, m.start()-20):m.start()]
                if re.search(r"\b(not|never|hardly|no|n't|doubt|without)\b", pre):
                    continue
                tp += 1
        tn = 0
        for w in neg:
            tn += len(re.findall(r"\b" + re.escape(w), tail))
        for w in neg_phrases:
            tn += len(re.findall(re.escape(w), tail))
        score = (pos_hits - neg_hits) + (tp - tn)
        if score >= 5:
            return 1
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = text.lower().replace("’", "'")
    strong = r"(never again|never coming back|not coming back|won'?t be (?:back|returning)|will not be back|would not (?:go back|return)|wouldn'?t (?:go back|return|recommend)|(?:do not|don'?t) recommend|don'?t waste (?:your )?(?:money|time)|stay away|steer clear|avoid (?:this place|at all costs)|worst (?:experience|service|meal|food|place|restaurant|burger|pizza)|go somewhere else|eat elsewhere|zero stars|0 stars|waste of (?:money|time)|can'?t recommend)"
    weak = r"(?:not worth (?:the |it|your |my )|save your (?:money|time)|find (?:a )?better|one star)"
    for m in re.finditer(strong, t):
        s = m.group(0)
        if "recommend" in s:
            ctx = t[max(0, m.start()-40):min(len(t), m.end()+60)]
            if re.search(r"recommend[^.!?]{0,40}(enough|more|highly enough)", ctx):
                continue
        return 0
    pos_return = re.search(r"\b(?:will|definitely|surely)\s+(?:be back|return|come back)|highly recommend|couldn'?t recommend|can'?t wait to (?:go back|return)|worth checking out|love this place|favorite|best in", t)
    for m in re.finditer(weak, t):
        s = m.group(0)
        a = max(0, m.start()-50)
        b = min(len(t), m.end()+60)
        ctx = t[a:b]
        if re.search(r"(?:won'?t|can'?t|will not|never|not going to)\s+find\s+(?:a\s+)?better", ctx):
            continue
        if "one star" in s and re.search(r"(?:not|more than|above|over)\s+(?:just\s+)?one star", ctx):
            continue
        if pos_return:
            continue
        return 0
    return -1

def lf_neg_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ["disappoint", "rude", "overpriced", "bland", "soggy", "burnt", "dirty", "worst", "terrible", "awful", "mediocre", "unimpressed", "incompetent", "stale", "greasy", "ignored", "unprofessional", "undercooked", "ripoff", "rip off", "gross", "nasty", "lukewarm", "slow", "unacceptable", "inedible"]
    pos = ["great", "good", "delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous"]
    neg_phr = ["not good", "not great", "not impressed", "not a fan", "nothing special", "not worth", "didn't like", "did not like", "do not recommend", "don't recommend", "wouldn't recommend", "won't be back", "not coming back", "never again", "not fresh", "no flavor", "not what i expected", "too long", "waited"]
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    for p in neg_phr:
        neg_hits += 2 * t.count(p)
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    tail = t[int(len(t) * 0.62):]
    tn = 0
    tp = 0
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = (neg_hits - pos_hits) + (tn - tp)
    if neg_hits >= 2 and score >= 3:
        return 0
    return -1

def lf_pos_endorsement_pattern(text):
    import re
    t = text.lower()
    if re.search(r"(never again|not coming back|won'?t be back|one star|0 stars|zero stars)", t):
        return -1
    p = r"(highly recommend|definitely recommend|would definitely recommend|can'?t wait to (?:go back|return|come back)|will definitely be back|definitely be back|definitely coming back|will be back|new favorite|one of my favorites?|love this place|love it here|never disappoints?|never had a bad|worth every penny|blown away|go-?to (?:spot|place|joint)|5 stars|five stars|10 ?/ ?10|top notch|hidden gem|can'?t go wrong|didn'?t disappoint|did not disappoint)"
    if re.search(p, t):
        return 1
    return -1

def lf_neg_service_friction(text):
    import re
    t = text.lower()
    strong = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "unacceptable", "incompetent", "never again", "not worth", "inedible", "disappoint", "frustrating", "unprofessional", "attitude"]
    weak = ["wait", "minutes", "hour", "never", "told", "asked", "said", "forgot", "ignored", "wrong", "cold", "slow", "remade", "refund", "complain", "manager", "left"]
    pos = ["great", "good", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "awesome", "recommend", "favorite"]
    s = 0
    for w in strong:
        s += len(re.findall(r"\b" + re.escape(w), t))
    k = 0
    for w in weak:
        k += len(re.findall(r"\b" + re.escape(w), t))
    p = 0
    for w in pos:
        p += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if s >= 2 and k >= 5 and p <= 2:
        return 0
    return -1



def lf_neg_lukewarm_lexicon(text):
    t = text.lower()
    strong = ["disappoint", "underwhelm", "not worth", "overpriced", "over rated", "overrated", "mediocre", "subpar", "nothing special", "fell short", "missed the mark", "left much to be desired"]
    soft = ["just ok", "just okay", "average at best", "not impressed", "expected more", "expected better", "hoped for better", "meh", "so-so", "fell flat", "was ok but", "was okay but", "not great", "not very good", "not that good", "nothing to write home"]
    score = 0
    for w in strong:
        if w in t:
            score += 2
    for w in soft:
        if w in t:
            score += 1
    if score >= 3:
        return 0
    return -1

def lf_pos_superlative_short(text):
    t = text.lower().strip()
    n = len(t)
    neg_check = ["not the best", "wasn't the best", "isn't the best", "not my favorite", "not my favourite", "not a fan", "disappoint", "never again"]
    for w in neg_check:
        if w in t:
            return -1
    superl = ["the best", "best ever", "one of the best", "best i've", "best i have", "best in town", "best around", "my favorite", "my favourite", "must try", "can't go wrong", "cannot go wrong", "highly recommend", "love this place"]
    hits = 0
    for w in superl:
        if w in t:
            hits += 1
    if hits == 0:
        return -1
    if n <= 220:
        if "but" in t and hits < 2:
            return -1
        return 1
    negs = ["but", "however", "unfortunately", "rude", "poor", "bad"]
    negcount = 0
    for w in negs:
        if w in t:
            negcount += 1
    if hits >= 2 and negcount <= 1:
        return 1
    return -1

def lf_pos_enthusiasm_lexicon(text):
    t = text.lower()
    pos = ["amazing", "awesome", "delicious", "incredible", "fantastic", "wonderful", "excellent", "perfect", "loved", "love this", "favorite", "favourite", "highly recommend", "definitely recommend", "will be back", "coming back", "can't wait", "must try", "so good", "really good", "very good", "great food", "great service", "friendly staff", "attentive", "cozy", "charming", "hidden gem", "hit the spot", "outstanding", "superb"]
    neg = ["disappoint", "rude", "not worth", "overpriced", "never again", "mediocre", "bad service", "poor service", "worst", "cold food", "wrong order"]
    n = len(t)
    if n < 80:
        return -1
    tail = t[int(n * 0.6):]
    s = 0
    for w in pos:
        if w in tail:
            s += 2
        elif w in t:
            s += 1
    for w in neg:
        if w in t:
            s -= 2
    if s >= 4:
        return 1
    return -1

def lf_neg_service_friction_narrative(text):
    t = text.lower()
    if "rude staff" in t or "very rude" in t or "extremely rude" in t or "worst service" in t:
        return 0
    cues = ["never checked", "didn't check", "did not check", "ignored us", "ignored me", "took forever", "waited over", "waited for over", "waited an hour", "waited 30", "wrong order", "messed up our order", "messed up my order", "forgot our order", "forgot my order", "forgot about us", "had to ask", "had to flag", "had to wave", "never brought", "never refilled", "never came back", "condescending", "snooty", "no apology", "didn't apologize", "unfriendly"]
    n = 0
    for w in cues:
        if w in t:
            n += 1
            if n >= 2:
                return 0
    return -1

def lf_neg_conclusion_lexicon(text):
    t = text.lower()
    neg = ["not be back", "not coming back", "never again", "never coming back", "skip this", "save your money", "waste of money", "waste of time", "not worth", "would not return", "won't return", "will not return", "should have gone", "wish i had", "regret", "sad to say", "unfortunately", "poor service", "bad service", "rude", "cold food", "wrong order", "took forever", "overpriced", "not going back", "do not recommend", "don't bother"]
    pos = ["highly recommend", "will be back", "loved", "excellent", "amazing", "great food", "great service"]
    n = len(t)
    if n < 60:
        return -1
    tail = t[int(n * 0.6):]
    s = 0
    for w in neg:
        if w in tail:
            s += 2
        elif w in t:
            s += 1
    for w in pos:
        if w in tail:
            s -= 2
        elif w in t:
            s -= 1
    if s >= 3:
        return 0
    return -1



def lf_neg_negated_praise(text):
    import re
    t = text.lower()
    if re.search(r"could ?n'?t be better|can'?t beat|can ?not beat", t):
        return -1
    pat = r"(?:not|n't|never|hardly|nowhere near|far from|nothing)(?:\s+\w+){0,3}\s+(?:good|great|amazing|awesome|worth|impressed|special|fresh|friendly|consistent|better|up to par|up to standard)"
    hits = re.findall(pat, t)
    if not hits:
        return -1
    if len(text) < 40 and len(hits) < 1:
        return -1
    bad = ["not bad", "not half bad", "not too bad"]
    body = len(hits)
    for b in bad:
        if b in t:
            body -= 1
    if body >= 1:
        return 0
    return -1

def lf_neg_price_value_complaint(text):
    import re
    t = text.lower()
    pats = [r"not worth (?:the|it|what|a)\b", r"over ?priced", r"too expensive", r"way too expensive", r"rip ?off", r"pricey for (?:what|the)", r"waste of money", r"for what (?:you|we) pay", r"price is (?:steep|high|insane)", r"prices are (?:steep|high|insane)", r"hidden (?:fee|charge)", r"expect(?:ed)? more for the (?:price|money)", r"should be cheaper", r"charge[ds]? (?:me|us) (?:extra|for)", r"cost (?:me|us) \$\d+ (?:for|and)"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_return_intent(text):
    import re
    t = text.lower()
    if re.search(r"never again", t):
        return -1
    if re.search(r"(?:never|won'?t|wouldn'?t|not|no longer|probably not|don'?t)\s+(?:\w+\s+){0,3}(?:be back|go back|come back|coming back|going back|return)", t):
        return -1
    intent = [r"will (?:definitely |surely |certainly )?be back", r"(?:we|i)'?ll be back", r"will return", r"definitely (?:go|come|be) back", r"can'?t wait to (?:go|come) back", r"(?:go|come|going|coming) back (?:again|soon|for more)", r"become a regular", r"new favorite", r"our favorite", r"go-?to spot", r"once a week", r"every week", r"frequent(?:ly)? (?:visit|here)", r"see you (?:soon|again)"]
    hits = 0
    for p in intent:
        if re.search(p, t):
            hits += 1
    if hits < 1:
        return -1
    poss = ["great", "delicious", "amazing", "excellent", "awesome", "friendly", "love", "best", "good", "nice", "fresh", "tasty", "enjoyed", "recommend", "perfect"]
    negs = ["rude", "worst", "terrible", "horrible", "awful", "disappointing", "dirty", "overpriced", "bland", "not worth", "refund"]
    hp = 0
    for w in poss:
        if w in t:
            hp += 1
    hn = 0
    for w in negs:
        if w in t:
            hn += 1
    if hp < 2:
        return -1
    if hn * 2 > hp:
        return -1
    return 1

def lf_pos_tail_praise_lexicon(text):
    import re
    t = text.lower()
    poss = ["great", "delicious", "amazing", "excellent", "awesome", "friendly", "love", "best", "tasty", "perfect", "fantastic", "wonderful", "fresh", "attentive", "favorite", "worth it", "good", "nice", "enjoyed", "pleasant", "impressed", "recommend", "generous", "cozy", "clean"]
    negs = ["rude", "worst", "disappointing", "disappointed", "dirty", "overpriced", "mediocre", "not worth", "never again", "bland", "wrong order", "terrible", "horrible", "awful", "refund", "complaint", "cold food"]
    n = len(t)
    if n < 40:
        return -1
    tail = t[int(n * 0.62):]
    h = 0
    for w in poss:
        if w in t:
            h += 1
    ht = 0
    for w in poss:
        if w in tail:
            ht += 1
    hn = 0
    for w in negs:
        if w in t:
            hn += 1
    hnt = 0
    for w in negs:
        if w in tail:
            hnt += 1
    if h < 4 or ht < 1:
        return -1
    if hn * 2 > h:
        return -1
    if hnt >= 2:
        return -1
    if h + 2 * ht - 2 * hn - 3 * hnt >= 7:
        return 1
    return -1



def lf_pos_short_food_praise(text):
    import re
    t = text.lower()
    if len(t) > 500:
        return -1
    if not re.search(r"\b(?:food|pizza|burger|fries|wings|meal|dish|menu|sandwich|tacos?|sushi|coffee|breakfast|lunch|dinner|service|place|restaurant)\b", t):
        return -1
    neg = ["not good","wasn't good","bad","terrible","awful","worst","disappointing","rude","horrible","wouldn't","didn't like","never again","cold","dry"]
    pos = ["good","great","delicious","amazing","awesome","love","loved","best","friendly","excellent","tasty","fantastic","perfect","yummy","fresh","nice","recommend","will be back","go back","delish"]
    pc = sum(1 for w in pos if w in t)
    nc = sum(1 for w in neg if w in t)
    if nc == 0 and pc >= 2:
        return 1
    if nc == 0 and pc >= 1 and len(t) < 200:
        return 1
    return -1

def lf_neg_hype_disappointment(text):
    import re
    t = text.lower()
    markers = [
        r"don'?t (?:really )?get the hype", r"not impressed", r"wasn'?t impressed",
        r"nothing special", r"not that (?:good|great)", r"wasn'?t (?:that |very )?good",
        r"wouldn'?t recommend", r"can'?t recommend", r"not worth",
        r"overrated", r"underwhelming", r"underwhelmed", r"let ?down",
        r"not what i expected", r"expected more", r"not as good as",
        r"\bmeh\b", r"\beh\b", r"so-so", r"just okay", r"just ok\b",
        r"fell flat", r"missed the mark", r"sad to say", r"hate to say", r"wanted to like",
    ]
    hits = 0
    for p in markers:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 0
    if hits == 1 and re.search(r"\b(?:but|however|though|unfortunately|sadly)\b", t):
        return 0
    return -1

def lf_neg_no_return_intent(text):
    import re
    t = text.lower()
    pats = [
        r"won'?t be back", r"will not be back", r"won'?t be returning",
        r"will not return", r"never com(?:e|ing) back", r"never go(?:ing)? back",
        r"not go(?:ing)? back", r"wouldn'?t go back", r"won'?t go back",
        r"won'?t be coming back", r"won'?t return",
        r"first and last time", r"last time (?:coming|here|visiting)",
        r"rather spend my money", r"take my money elsewhere",
        r"should have (?:saved|gone|stayed) (?:my )?(?:money|time)",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_value_satisfaction(text):
    import re
    t = text.lower()
    pos = ["worth the money","worth every penny","worth it","great value","good value",
           "reasonable price","reasonable prices","affordable","good deal","great deal",
           "satisfied","pleasantly surprised","exceeded my expectations","no complaints",
           "can't complain","cannot complain","happy with","money well spent","well worth"]
    neg = ["not worth","rip off","ripoff","too expensive","waste of money","disappointed"]
    pc = sum(1 for w in pos if w in t)
    nc = sum(1 for w in neg if w in t)
    if nc > 0:
        return -1
    if pc >= 2:
        return 1
    if pc >= 1 and re.search(r"\b(?:great|excellent|amazing|love|loved|best)\b", t):
        return 1
    return -1



def lf_neg_mixed_net_negative(text):
    t = text.lower()
    if len(t) < 250:
        return -1
    neg = ["disappoint", "mediocre", "bland", "dry", "overcooked", "undercooked", "soggy", "greasy", "rude", "unfriendly", "ignored", "mistake", "wrong order", "never again", "not worth", "too expensive", "small portion", "dirty", "uncomfortable", "noisy", "terrible", "awful", "poor", "worst", "meh", "not impressed", "nothing special", "long wait", "waited"]
    pos = ["delicious", "amazing", "awesome", "excellent", "fantastic", "friendly", "attentive", "fresh", "flavorful", "perfect", "love", "loved", "great", "good", "best", "wonderful", "enjoyed", "cozy", "generous"]
    tail = t[int(len(t) * 0.6):]
    ns = 0
    ps = 0
    for w in neg:
        if w in t:
            ns += 2 if w in tail else 1
    for w in pos:
        if w in t:
            ps += 2 if w in tail else 1
    if ns >= 2 and ns - ps >= 2:
        return 0
    return -1

def lf_neg_phone_billing_dispute(text):
    t = text.lower()
    phone = ["called", "on the phone", "over the phone", "spoke to", "spoke with", "no call back", "never called back", "didn't call back", "did not call back", "no response", "never responded", "returned my call", "left a message"]
    issue = ["charged", "billing", "refund", "cancel", "cancellation", "unprofessional", "unethical", "manager", "owner", "corporate", "told me", "said they", "benefit of the doubt", "nothing available", "no appointments", "not available", "reschedule", "policy"]
    pos = ["great", "love", "friendly", "amazing", "best", "excellent", "recommend"]
    has_phone = False
    for p in phone:
        if p in t:
            has_phone = True
            break
    if not has_phone:
        return -1
    i = 0
    for w in issue:
        if w in t:
            i += 1
    if i < 2:
        return -1
    p = 0
    for w in pos:
        if w in t:
            p += 1
    if i >= p + 2:
        return 0
    return -1

def lf_pos_tail_net_praise(text):
    t = text.lower()
    pos = ["delicious", "flavorful", "fresh", "tasty", "amazing", "awesome", "excellent", "fantastic", "perfect", "friendly", "attentive", "helpful", "cozy", "comfortable", "generous", "worth it", "worth the", "reasonable price", "good value", "will be back", "be back", "can't wait", "cannot wait", "love this place", "loved it", "enjoyed", "hit the spot", "spot on", "made up for"]
    neg = ["disappoint", "rude", "bland", "dry", "cold", "slow", "mediocre", "terrible", "awful", "worst", "dirty", "expensive", "never again", "not worth"]
    tail = t[int(len(t) * 0.6):]
    ps = 0
    ns = 0
    for w in pos:
        if w in t:
            ps += 2 if w in tail else 1
    for w in neg:
        if w in t:
            ns += 1
    if ps >= 3 and ps - ns >= 2:
        return 1
    return -1

def lf_neg_final_verdict_lexicon(text):
    t = text.lower()
    verdict = ["never again", "not coming back", "never coming back", "won't be back", "wont be back", "will not be back", "won't be returning", "will not be returning", "wouldn't go back", "would not go back", "don't bother", "do not bother", "save your money", "save your time", "not worth the", "not worth my", "not worth it", "waste of money", "waste of time", "our last visit", "my last visit", "will not be doing business"]
    neg = ["disappoint", "rude", "mediocre", "bland", "dry", "cold", "unprofessional", "ignored", "terrible", "awful", "horrible", "poor", "bad", "worst", "meh", "unfortunately", "mistake", "wrong"]
    pos = ["good", "great", "love", "delicious", "friendly", "amazing", "awesome", "best", "fresh", "perfect", "nice"]
    v = 0
    for p in verdict:
        if p in t:
            v += 1
    if v == 0:
        return -1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    p2 = 0
    for w in pos:
        if w in t:
            p2 += 1
    if n >= 1 and n + 2 * v >= p2 + 2:
        return 0
    return -1



def lf_neg_redirect_pattern(text):
    import re
    t = text.lower()
    pats = [r"don'?t bother", r"save (?:your|the) (?:money|time|trouble)", r"don'?t waste (?:your|my|the)", r"waste of (?:money|time)", r"go (?:somewhere|elsewhere) else", r"there are (?:much )?better", r"skip (?:this|it)", r"avoid (?:this|it) (?:place|at all)", r"not worth (?:the|it|your)", r"pass on this", r"won'?t be (?:going )?back", r"never (?:going )?back", r"never again", r"would not go back", r"wouldn'?t go back", r"don'?t come here", r"stay away from"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 0
    return -1

def lf_neg_wait_service_lexicon(text):
    t = text.lower()
    strong = ["took forever", "took so long", "never came", "never got our", "never brought", "wrong order", "had to ask", "no one came", "nobody came", "still waiting", "took over an hour", "waited over an hour", "waited an hour", "extremely slow", "very slow", "so slow"]
    weak = ["waited", "waiting", "slow", "forgot", "ignored", "ignoring", "rude", "inattentive", "minutes", "had to wait", "asked twice", "asked again", "not friendly"]
    pos = ["quick", "fast", "prompt", "attentive service", "very attentive", "friendly", "courteous", "accommodating", "worth the wait", "no wait", "right away"]
    s = 0
    for w in strong:
        if w in t:
            s += 2
    for w in weak:
        if w in t:
            s += 1
    p = 0
    for w in pos:
        if w in t:
            p += 1
    if s >= 3 and s > 2 * p:
        return 0
    return -1

def lf_neg_lukewarm_disappoint(text):
    t = text.lower()
    neg = ["not great", "not good", "not impressed", "wasn't impressed", "nothing special", "nothing to write home", "just ok", "just okay", "only ok", "mediocre", "underwhelming", "disappointed", "disappointing", "disappointment", "bland", "soggy", "subpar", "below average", "expected more", "expected better", "not worth", "overcooked", "undercooked", "meh", "wouldn't recommend", "would not recommend", "lackluster", "not as good", "fell short", "missed the mark", "not a fan"]
    pos = ["delicious", "amazing", "perfect", "excellent", "fantastic", "loved", "best"]
    s = 0
    for w in neg:
        if w in t:
            s += 1
    p = 0
    for w in pos:
        if w in t:
            p += 1
    if s >= 2 and s > p:
        return 0
    return -1

def lf_pos_experience_praise(text):
    t = text.lower()
    pos = ["friendly", "helpful", "welcoming", "clean", "cozy", "comfortable", "great", "amazing", "love", "loved", "best", "favorite", "delicious", "fresh", "perfect", "excellent", "fantastic", "wonderful", "enjoyed", "pleasant", "went above and beyond", "would recommend", "definitely recommend"]
    neg = ["rude", "dirty", "disappointed", "bland", "overpriced", "worst", "terrible", "awful", "horrible", "never again", "not worth", "waited", "unfriendly", "not friendly", "not clean", "not great"]
    s = 0
    for w in pos:
        if w in t:
            s += 1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    if s >= 3 and s > 2 * n:
        return 1
    tail = t[int(len(t) * 0.65):]
    ts = 0
    for w in pos:
        if w in tail:
            ts += 1
    tn = 0
    for w in neg:
        if w in tail:
            tn += 1
    if ts >= 2 and ts > tn + 1 and s > n:
        return 1
    return -1

def lf_pos_exceeded_hype(text):
    import re
    t = text.lower()
    bad = ["not worth", "never again", "wouldn't go back", "would not go back", "not coming back", "don't recommend", "wouldn't recommend"]
    for w in bad:
        if w in t:
            return -1
    pats = [r"exceeded (?:my|our|all) expectations", r"blew me away", r"didn'?t disappoint", r"did not disappoint", r"lived up to (?:the|my) (?:hype|expectations)", r"worth (?:the wait|every penny)", r"new favorite", r"hands down (?:the )?best", r"spot on", r"on point", r"to die for", r"can'?t wait to (?:go back|come back|return|visit again)", r"definitely be back", r"will definitely (?:be back|return|come back)", r"make (?:this|it) a regular", r"one of my favorites", r"my go-?to"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_lukewarm_lexicon, lf_pos_superlative_short, lf_pos_enthusiasm_lexicon, lf_neg_service_friction_narrative, lf_neg_conclusion_lexicon, lf_neg_negated_praise, lf_neg_price_value_complaint, lf_pos_return_intent, lf_pos_tail_praise_lexicon, lf_pos_short_food_praise, lf_neg_hype_disappointment, lf_neg_no_return_intent, lf_pos_value_satisfaction, lf_neg_mixed_net_negative, lf_neg_phone_billing_dispute, lf_pos_tail_net_praise, lf_neg_final_verdict_lexicon, lf_neg_redirect_pattern, lf_neg_wait_service_lexicon, lf_neg_lukewarm_disappoint, lf_pos_experience_praise, lf_pos_exceeded_hype]
