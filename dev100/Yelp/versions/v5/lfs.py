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




def lf_pos_enthusiasm(text):
    t = text.lower()
    ex = t.count("!")
    if ex < 1:
        return -1
    killers = ["never again", "not worth", "won't be back", "would not recommend", "don't bother", "waste of"]
    for k in killers:
        if k in t:
            return -1
    pos = ["great", "awesome", "amazing", "delicious", "love", "best", "perfect", "excellent", "friendly", "recommend", "favorite", "fantastic", "wonderful", "so good", "highly recommend", "must try", "definitely be back", "come back", "yum", "cute", "clean"]
    neg = ["rude", "terrible", "horrible", "awful", "worst", "disappoint", "bland", "dirty", "overpriced", "slow", "dry", "cold"]
    ps = 0
    for w in pos:
        c = t.count(w)
        if c > 3:
            c = 3
        ps += c
    ns = 0
    for w in neg:
        c = t.count(w)
        if c > 3:
            c = 3
        ns += c
    if ps >= 3 and ps >= 2 * ns + 2 and (ex >= 2 or ps >= 4):
        return 1
    return -1

def lf_neg_net_balance(text):
    import re
    t = text.lower()
    neg_words = ["disappoint", "mediocre", "nothing special", "overpriced", "rip off", "rip-off", "rude", "unfriendly", "bland", "greasy", "soggy", "stale", "overcooked", "undercooked", "horrible", "terrible", "awful", "worst", "dirty", "dry", "not worth", "not good", "not great", "not impressed", "never again", "waste of", "not recommend", "no flavor", "meh", "subpar", "underwhelming", "bad service", "poor service", "long wait", "took forever"]
    pos_words = ["great", "good", "delicious", "amazing", "awesome", "excellent", "perfect", "friendly", "love", "loved", "best", "fresh", "reasonable", "recommend", "enjoyed", "favorite", "attentive", "helpful", "tasty", "fantastic", "wonderful", "impressed", "generous", "pleasant", "solid", "worth it", "will be back"]
    ns = 0
    ps = 0
    for w in neg_words:
        c = t.count(w)
        if c > 3:
            c = 3
        ns += c
    for w in pos_words:
        c = t.count(w)
        if c > 3:
            c = 3
        ps += c
    idx = int(len(t) * 0.62)
    tail = t[idx:]
    ns_t = 0
    ps_t = 0
    for w in neg_words:
        ns_t += tail.count(w)
    for w in pos_words:
        ps_t += tail.count(w)
    ns += 1.4 * ns_t
    ps += 1.4 * ps_t
    last = None
    for m in re.finditer(r"\b(?:but|however|though|although|unfortunately|sadly|except|overall)\b", t):
        last = m
    if last is not None:
        seg = t[last.end():]
        ns_c = 0
        ps_c = 0
        for w in neg_words:
            ns_c += seg.count(w)
        for w in pos_words:
            ps_c += seg.count(w)
        ns += 1.8 * ns_c
        ps += 1.8 * ps_c
    if ns >= 3 and ns - 0.8 * ps >= 2.0:
        return 0
    return -1

def lf_neg_verdict_pattern(text):
    import re
    t = text.lower()
    strong = [r'\bnot worth\b', r'\bwaste of (?:money|time)', r'\bnever (?:again|coming back|going back)', r'\bwon.?t be (?:back|returning|going back)', r'\bwill not be (?:back|returning|going back)', r'\bwould(?: not|n.?t) (?:go|come|return) back', r'\b(?:do not|don.?t|can.?t|cannot|wouldn.?t) recommend', r'\b(?:save your money|don.?t bother|skip (?:this|it)|stay away|avoid this)', r'\brip[- ]?off', r'\bnot going back\b']
    weak = [r'\bdisappoint', r'\boverpriced', r'\bmediocre', r'\bnothing special\b', r'\bunderwhelm', r'\bnot impressed\b', r'\bmeh\b', r'\bsubpar\b', r'\bshould.?ve? (?:have )?gone']
    s = 0
    for p in strong:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 55):m.start()]
            post = t[m.start():m.start() + 80]
            if re.search(r'\b(?:people|reviewers?|others?|some|they|yelp)\b.{0,25}\b(?:say|saying|said|claim|claimed|mention|mentioned|call|called)\b', pre):
                continue
            if re.search(r'\b(?:those people|they|reviewers|yelp)\b.{0,35}\b(?:no idea|wrong|disagree|not true|misleading|talking about)\b', post):
                continue
            s += 1
    if s >= 1:
        return 0
    w = 0
    idx = int(len(t) * 0.45)
    for p in weak:
        for m in re.finditer(p, t):
            if m.start() < idx:
                continue
            pre = t[max(0, m.start() - 55):m.start()]
            post = t[m.start():m.start() + 80]
            if re.search(r'\b(?:people|reviewers?|others?|some|they|yelp)\b.{0,25}\b(?:say|saying|said|claim|claimed|mention|mentioned|call|called)\b', pre):
                continue
            if re.search(r'\b(?:those people|they|reviewers|yelp)\b.{0,35}\b(?:no idea|wrong|disagree|not true|misleading|talking about)\b', post):
                continue
            w += 1
    if w >= 2:
        return 0
    return ABSTAIN

def lf_neg_negated_praise(text):
    import re
    t = text.lower()
    pats = [r"\b(?:not|n't|never)\s+(?:\w+\s+){0,2}(?:good|great|impressive|impressed|happy|worth|nice|fresh|friendly|helpful|delicious|clean|recommend|better|best|special|fan|my favorite)\b", r"\bnot what (?:we|i) (?:expected|hoped|wanted)\b", r"\bnothing special\b", r"\bnever again\b", r"\bnot coming back\b", r"\bwon't be (?:back|returning)\b", r"\bwould(?: not|n't) (?:go|come) back\b"]
    hits = 0
    for p in pats:
        hits += len(re.findall(p, t))
    if hits >= 2:
        return 0
    if hits == 1:
        neg2 = ["disappoint", "mediocre", "overpriced", "bland", "dry", "rude", "slow", "dirty", "cold", "meh", "sadly", "unfortunately", "took forever"]
        c = 0
        for w in neg2:
            if w in t:
                c += 1
        if c >= 2:
            return 0
    return -1

def lf_pos_net_balance(text):
    import re
    t = text.lower()
    t = re.sub(r'\x22[^\x22]*\x22', ' ', t)
    pos_words = ['delicious', 'amazing', 'awesome', 'excellent', 'fantastic', 'wonderful', 'perfect', 'friendly', 'attentive', 'helpful', 'great', 'love', 'loved', 'best', 'fresh', 'reasonable', 'recommend', 'enjoyed', 'favorite', 'tasty', 'generous', 'pleasant', 'solid', 'good', 'impressed', 'accommodating', 'welcoming', 'worth it', 'will be back', 'came back']
    neg_words = ['disappoint', 'mediocre', 'nothing special', 'overpriced', 'rude', 'unfriendly', 'bland', 'greasy', 'soggy', 'stale', 'horrible', 'terrible', 'awful', 'worst', 'poor', 'dirty', 'dry', 'not worth', 'not good', 'never again', 'waste of', 'not recommend', 'meh', 'subpar', 'underwhelming', 'sadly']
    ps = 0
    ns = 0
    neg_re = re.compile(r'\b(?:not|no|never|without|hardly|n.?t)\b')
    for w in pos_words:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            pre = t[max(0, m.start() - 20):m.start()]
            if neg_re.search(pre):
                ns += 1
            else:
                ps += 1
    for w in neg_words:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r'\bnot\b', pre):
                ps += 1
            else:
                ns += 1
    idx = int(len(t) * 0.62)
    tail = t[idx:]
    for w in pos_words:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            pre = tail[max(0, m.start() - 20):m.start()]
            if neg_re.search(pre):
                ns += 1.4
            else:
                ps += 1.4
    for w in neg_words:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            pre = tail[max(0, m.start() - 15):m.start()]
            if re.search(r'\bnot\b', pre):
                ps += 1.4
            else:
                ns += 1.4
    last = None
    for m in re.finditer(r'\b(?:but|however|though|although|unfortunately|sadly|except|overall)\b', t):
        last = m
    if last is not None:
        seg = t[last.end():]
        for w in pos_words:
            for m in re.finditer(r'\b' + re.escape(w) + r'\b', seg):
                pre = seg[max(0, m.start() - 20):m.start()]
                if neg_re.search(pre):
                    ns += 1.8
                else:
                    ps += 1.8
        for w in neg_words:
            for m in re.finditer(r'\b' + re.escape(w) + r'\b', seg):
                pre = seg[max(0, m.start() - 15):m.start()]
                if re.search(r'\bnot\b', pre):
                    ps += 1.8
                else:
                    ns += 1.8
    tail2 = t[int(len(t) * 0.55):]
    neg_tail = re.search(r'\b(?:save your(?:self)?|don.?t bother|stay away|avoid this|skip (?:this|it)|walk (?:next door|away)|not worth|waste of|never again|won.?t be back|will not be back|not recommend|killing it|train wreck|went downhill|has turned into)\b', tail2)
    neg_service = re.search(r'\b(?:service|staff|manager|waiter|waitress|employee|server)\b.{0,45}\b(?:bad|rude|unprofessional|terrible|horrible|awful|poor|slow|not stellar|unfriendly)\b', tail2)
    neg_contrast = re.search(r'\b(?:but|however|though|although|unfortunately|sadly)\b.{0,90}\b(?:bad|rude|terrible|horrible|awful|poor|slow|disappoint|not stellar|unprofessional)\b', t[int(len(t) * 0.35):])
    noise = re.search(r'\b(?:noise|noisy|loud|party|partying|neighbors?)\b.{0,40}\b(?:until|late|all night|3am|4am|5am|6am|7am|8am)\b', tail2)
    if (neg_tail or neg_service or neg_contrast or noise) and ps - ns < 5.0:
        return 0
    if re.search(r'\b(?:won.?t be back|never again|not recommend|not worth|avoid this|save your money|don.?t bother|stick to|not fresh|too soft|flavorless|only table|no idea|shame)\b', t):
        if ps - ns < 4.0:
            return ABSTAIN
    if ps >= 3 and ps - 1.0 * ns >= 2.5:
        return 1
    return ABSTAIN



def lf_neg_nonreturn_warning(text):
    import re
    t = text.lower()
    pats = [
        r'\b(never|not)\s+(go|going|come|coming|return|returning)\s+(here|back|again)\b',
        r'\b(won.t|will not|wouldn.t|would not)\s+(be\s+)?(back|return|returning|coming back|recommend)\b',
        r'\b(do not|don.t|wouldn.t|would not)\s+recommend\b',
        r'\b(not|isn.t|wasn.t|ain.t|is not|was not)\s+worth\s+(it|the|a|my|our)\b',
        r'\b(save\s+(your|the)\s+(money|time|trouble))\b',
        r'\b(avoid|bypass|skip)\s+(this|it|here|that)\b',
        r'\b(you have been warned|buyer beware|at your own risk)\b',
        r'\b(never again|one and done|no plans to (return|come back)|won.t be returning)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_wait_cost_complaint(text):
    import re
    t = text.lower()
    wait_hit = False
    if re.search(r'\b(waited|waiting|wait)\b.{0,60}\b(minutes?|mins?|hours?|hrs?)\b', t):
        wait_hit = True
    if re.search(r'\b\d+\s*(-|to)?\s*\d*\s*(minutes?|mins?|hours?|hrs?)\b.{0,60}\b(wait|waited|waiting)\b', t):
        wait_hit = True
    for p in ['long wait', 'wait was long', 'slow service', 'understaffed', 'short staffed', 'took forever', 'took so long']:
        if p in t:
            wait_hit = True
    if wait_hit:
        if re.search(r'\b(too long|unacceptable|ridiculous|terrible|horrible|awful|bad|poor|slow|not worth|never|avoid|bypass|annoying|frustrating|worst|fail)\b', t):
            return 0
        if 'long wait' in t or 'took forever' in t or 'unacceptable' in t or 'understaffed' in t or 'short staffed' in t:
            return 0
    if re.search(r'\b(overpriced|over priced|rip[- ]?off|too expensive|pricey|charged|fees?)\b', t):
        if re.search(r'\b(not worth|too much|high|steep|ridiculous|unacceptable|bad|poor|terrible|horrible|annoying|frustrating|never|fail|extra)\b', t):
            return 0
    return -1

def lf_pos_endorse_balance(text):
    import re
    t = text.lower()
    pos = ['highly recommend', 'would recommend', 'definitely recommend', 'recommend', 'will be back', 'would come back', 'come back again', 'definitely come back', 'worth it', 'worth the', 'favorite', 'best', 'love', 'loved', 'great', 'excellent', 'amazing', 'delicious', 'friendly', 'fantastic', 'awesome', 'perfect', 'enjoyed', 'impressed', 'happy', 'pleasant', 'satisfied', 'not disappoint', 'did not disappoint', 'not disappointed']
    neg = ['rude', 'slow', 'cold', 'stale', 'overpriced', 'poor', 'horrible', 'terrible', 'awful', 'disappointing', 'unacceptable', 'dirty', 'bad', 'worst', 'bland', 'dry', 'soggy', 'long wait', 'not worth', 'never again', 'will not be back', 'do not recommend']
    strong_neg_re = re.compile(r'\b(?:rude|horrible|terrible|awful|worst|disgusting|inedible|overpriced|unacceptable|dirty|stale|bland|dry|soggy|not worth|never again|will not be back|won.?t be back|would never recommend|do not recommend|don.?t recommend|not recommend|avoid this|save your money|don.?t bother|waste of|huge disappointment|disappointment|fail|not great|good but not|not good|too soft|flavorless|smells bad)\b')
    pos_count = sum(t.count(w) for w in pos)
    neg_count = sum(t.count(w) for w in neg)
    if pos_count < 2:
        return ABSTAIN
    tail = t[int(len(t) * 0.6):]
    tail_pos = sum(tail.count(w) for w in pos)
    tail_neg = sum(tail.count(w) for w in neg)
    strong_neg = strong_neg_re.findall(t)
    future_neg = re.search(r'\b(?:won.?t|will not|never|don.?t think (?:i.?ll|we.?ll)|do not think (?:i.?ll|we.?ll)|doubt (?:i|we) (?:will|.?ll) ever|not sure if (?:i|we) (?:will|.?ll) ever) (?:be )?(?:coming|going|returning|back|return)\b', t)
    if re.search(r'\b(?:will never go back|would never recommend|will not be back|won.?t be back|never return|not recommend|do not recommend|don.?t recommend|not worth|avoid this|save your money|don.?t bother|waste of)\b', t):
        return ABSTAIN
    if future_neg:
        return ABSTAIN
    if strong_neg and len(strong_neg) >= 2 and tail_neg >= tail_pos:
        return ABSTAIN
    if tail_neg > tail_pos and strong_neg:
        return ABSTAIN
    if ('recommend' in t or 'come back' in t or 'will be back' in t or 'worth it' in t) and pos_count >= 2 and not (neg_count >= 3 and tail_neg > tail_pos) and not strong_neg:
        return 1
    if strong_neg:
        if pos_count >= 4 and tail_pos > tail_neg * 2 and not re.search(r'\b(?:but|however|unfortunately|sadly)\b[^.]*\b(?:bad|worst|not|no)\b', t):
            return 1
        return ABSTAIN
    if pos_count >= 3 and pos_count > neg_count and tail_pos >= tail_neg:
        return 1
    return ABSTAIN



def lf_neg_contrast_resolution(text):
    import re
    t = text.lower()
    idx = -1
    for m in re.finditer(r'\b(but|however|unfortunately|although|sadly|that said)\b', t):
        idx = m.start()
    if idx < 0:
        return -1
    tail = t[idx:]
    neg = ['bad', 'poor', 'rude', 'slow', 'cold', 'dry', 'bland', 'overpriced', 'too expensive', 'disappointed', 'disappointing', 'mediocre', 'not worth', 'not good', 'not great', 'not fresh', 'no apology', 'ignored', 'waited', 'long wait', 'took forever', 'dirty', 'unprofessional', 'never again', "won't return", "wouldn't recommend", 'not recommend', 'avoid', 'worst', 'unacceptable', 'letdown', 'nothing special', 'small portion', 'not coming back', 'should have gone', 'rather go']
    pos = ['great', 'good', 'excellent', 'amazing', 'delicious', 'friendly', 'nice', 'love', 'best', 'perfect', 'wonderful', 'fantastic', 'fresh', 'attentive', 'helpful', 'recommend', 'worth', 'will be back', 'go back']
    s = 0
    n = 0
    for p in neg:
        c = tail.count(p)
        if c:
            s += 2 * c
            n += c
    for p in pos:
        c = tail.count(p)
        if c:
            s -= 1 * c
    if n >= 1 and s >= 2:
        return 0
    return -1

def lf_neg_final_verdict_pattern(text):
    import re
    t = text.lower()
    patterns = [r'\bnever (?:going|coming|returning) back\b', r'\bwill not (?:be back|return|go back)\b', r"\bwon't (?:be back|return|go back)\b", r'\bwould not recommend\b', r"\bwouldn't recommend\b", r'\bdo not recommend\b', r"\bdon't recommend\b", r'\bsave your money\b', r'\bnot worth (?:the|it|my|a)\b', r'\bwould rather (?:go|eat|stay)\b', r'\bshould have (?:gone|known|stayed)\b', r'\bzero stars\b', r'\bone star\b', r'\bnever again\b', r'\bavoid (?:this|that) (?:place|restaurant|business)\b', r'\bdo not (?:go|hire|eat)\b', r"\bdon't (?:go|hire|eat)\b", r'\bstick to (?:the|your)\b', r'\bnot coming back\b', r'\bwill not be returning\b', r"\bwon't be returning\b"]
    hits = 0
    for p in patterns:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 0
    return -1

def lf_neg_dissatisfaction_lex(text):
    t = text.lower()
    neg = ['not worth', "wasn't worth", 'waste of money', 'waste of time', 'overpriced', 'over priced', 'too expensive', 'poor service', 'bad service', 'horrible service', 'terrible service', 'worst service', 'rude', 'unprofessional', 'disappointed', 'disappointing', 'mediocre', 'bland', 'dry', 'cold food', 'never going back', 'never come back', 'never returning', 'will not return', "won't be back", 'would not recommend', "wouldn't recommend", 'do not recommend', "don't recommend", 'avoid this place', 'avoid this restaurant', 'zero stars', 'no apology', 'ignored us', 'refused', 'denied service', 'not coming back', 'let down', 'nothing special', 'would rather', 'should have gone', 'rip off', 'ripped off', 'not fresh', 'unacceptable', 'never again', 'not good', 'not great', 'not as good', 'not impressed', 'not happy', 'not satisfied']
    pos = ['great', 'excellent', 'amazing', 'delicious', 'friendly', 'love this place', 'highly recommend', 'best', 'perfect', 'wonderful', 'fantastic', 'good', 'nice', 'fresh', 'attentive', 'helpful', 'worth it', 'will be back', 'recommend']
    score = 0
    clues = 0
    for p in neg:
        c = t.count(p)
        if c:
            score += 2 * c
            clues += c
    for p in pos:
        c = t.count(p)
        if c:
            score -= 1 * c
    tail = t[int(len(t) * 0.65):]
    for p in neg:
        if p in tail:
            score += 1
            clues += 1
    if clues >= 2 and score >= 3:
        return 0
    return -1

def lf_neg_owner_dispute_structural(text):
    t = text.lower()
    actors = ['owner', 'manager', 'employee', 'staff', 'associate', 'server', 'cashier']
    neg = ['rude', 'unprofessional', 'refused', 'denied service', 'yelled', 'yelling', 'cussed', 'cussing', 'threatened', 'threat', 'lawsuit', 'do not hire', "don't hire", 'not professional', 'no customer service', 'bad business', 'zero customers', 'will never', 'do not go', "don't go", 'avoid']
    a = 0
    for w in actors:
        if w in t:
            a += 1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    if a >= 1 and n >= 2:
        return 0
    if n >= 1 and ('do not hire' in t or "don't hire" in t or 'denied service' in t or 'refused' in t):
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_enthusiasm, lf_neg_net_balance, lf_neg_verdict_pattern, lf_neg_negated_praise, lf_pos_net_balance, lf_neg_nonreturn_warning, lf_neg_wait_cost_complaint, lf_pos_endorse_balance, lf_neg_contrast_resolution, lf_neg_final_verdict_pattern, lf_neg_dissatisfaction_lex, lf_neg_owner_dispute_structural]
