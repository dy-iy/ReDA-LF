"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re
    text = text.lower().replace('’', chr(39))
    final_neg = re.compile(r'\b(?:won.?t|will not|wouldn.?t|would not|don.?t|do not|didn.?t|did not|never)\b[^.!?]{0,55}\b(?:be back|come back|coming back|go back|going back|return|returning|eat here|shop here|visit again|coming here|going here)\b|\b(?:not|never)\s+(?:coming|going|returning)\b|\b(?:wouldn.?t|would not|can.?t|cannot|not)\s+recommend\b|\bavoid(?:ing)?\s+(?:this|the)\b')
    for m in final_neg.finditer(text):
        if 'unless' not in text[m.start():m.start()+95]:
            return ABSTAIN
    pattern = (r'\b((?:not|never|hardly|wasn.?t|isn.?t)(?:\s+\w+){0,2}\s+)?' r'(?:excellent|wonderful|amazing|great|outstanding)\s+(?:service|staff|experience|customer service)\b' r'|\b(?:the|our) (?:staff|waiter|waitress) (?:was|were) ' r'(?:very |really )?(?:friendly|helpful|attentive)\b')
    neg = re.compile(r'\b(?:not|never|hardly|wasn.?t|isn.?t|aren.?t|didn.?t|don.?t|won.?t|can.?t|cannot|awful|horrible|terrible|worst|bad|rude|poor|disappointing|disappointed|mediocre|slow|ignored|unprofessional|unacceptable|frustrating|complaint|get it together)\b')
    role_neg = re.compile(r'\b(?:staff|waiter|waitress|bartender|hostess|manager|employee|server)\b[^.!?]{0,30}\b(?:was|were|is|are)\s+not\b')
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        before = text[max(0, m.start() - 70):m.start()]
        after = text[m.end():m.end() + 110]
        if neg.search(before) or neg.search(after):
            continue
        if role_neg.search(text):
            continue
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




def lf_pos_praise_lexicon(text):
    import re
    t = text.lower().replace('’', chr(39))
    pos = ['delicious', 'amazing', 'awesome', 'excellent', 'fantastic', 'wonderful', 'perfect', 'best', 'love', 'loved', 'great', 'friendly', 'helpful', 'fresh', 'reasonable', 'worth', 'recommend', 'highly recommend', 'definitely recommend', 'will be back', 'will definitely be back', 'come back', 'go back', 'enjoyed', 'enjoyable', 'favorite', 'favourite', 'impressed', 'satisfied', 'happy', 'pleasant', 'clean', 'quick', 'generous', 'attentive', 'knowledgeable', 'nice']
    neg = ['worst', 'terrible', 'horrible', 'awful', 'rude', 'disappointing', 'disappointed', 'mediocre', 'bland', 'dry', 'cold', 'overpriced', 'rip off', 'poor service', 'bad service', 'unprofessional', 'ignored', 'forgot', 'wrong order', 'dirty', 'not worth', 'never again', 'never coming back', 'will not be back', 'waste', 'slow', 'long wait', 'waited', 'unacceptable', 'frustrating', 'avoid', 'avoiding', 'complaint', 'not great', 'not good', 'not recommend', 'cannot recommend', 'get it together', 'low expectations', 'somewhere else', 'elsewhere', 'weak', 'watery', 'noisy', 'noise', 'uncomfortable', 'underwhelming', 'nothing special', 'not impressed', 'let down', 'stick to', 'partying']
    if re.search(r'\b(?:one|two|1|2)\s+stars?\b', t):
        return -1
    tail = t[int(len(t) * 0.45):]
    final_bad = re.compile(r'\b(?:not sure|not certain|doubt|unlikely|probably not|maybe but|but not|not again|never again|no reason|won.?t|wouldn.?t|will not|would not)\b[^.!?]{0,70}\b(?:go back|come back|return|returning|eat here|order (?:food|again)|visit again|be back|stay here|recommend)\b|\b(?:stick|sticking)\s+(?:to|with)\b[^.!?]{0,60}\b(?:places|standbys|favorites|usual|elsewhere)\b|\b(?:let ?down|underwhelming|nothing special|not impressed|unimpressed|just ok|only ok|low expectations)\b|\b(?:neighbors|guests|people)\b[^.!?]{0,60}\b(?:partying|noisy|loud|until \d{1,2}\s*(?:am|pm))\b|\b(?:weak\w*|watery|watered down)\b[^.!?]{0,35}\b(?:drinks?|cocktails?)\b|\b(?:drinks?|cocktails?)\b[^.!?]{0,35}\b(?:weak\w*|watery|watered down)\b')
    if final_bad.search(tail):
        return -1
    tail_pos = sum(1 for w in pos if w in tail)
    tail_neg = sum(1 for w in neg if w in tail)
    if tail_neg >= 2 and tail_neg > tail_pos:
        return -1
    final_neg2 = re.compile(r'\b(?:doubt|unlikely)\b[^.!?]{0,55}\b(?:return|come back|be back|go back|visit again|eat here|shop here)\b|\b(?:go|stay|eat|shop|look)\s+(?:somewhere else|elsewhere)\b|\b(?:used to be|was once)\b[^.!?]{0,110}\b(?:turned into|no longer|killing it|ruined|ruining)\b|\b(?:wanted to like|wanted to love)\b|\b(?:congrats|congratulations)\b[^.!?]{0,90}\b(?:killing|ruined|ruining)\b')
    if final_neg2.search(t):
        return -1
    final_neg = re.compile(r'\b(?:won.?t|will not|wouldn.?t|would not|don.?t|do not|didn.?t|did not|never)\b[^.!?]{0,55}\b(?:be back|come back|coming back|go back|going back|return|returning|eat here|shop here|visit again|coming here|going here)\b|\b(?:not|never)\s+(?:coming|going|returning)\b|\b(?:wouldn.?t|would not|can.?t|cannot|not)\s+recommend\b|\bavoid(?:ing)?\s+(?:this|the)\b')
    for m in final_neg.finditer(t):
        if 'unless' not in t[m.start():m.start()+95]:
            return -1
    if re.search(r'\b(?:gun|guns|gunshot|shots? fired|police|cops|unsafe|dangerous|blocked off)\b', t):
        return -1
    hits = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            before = t[max(0, m.start() - 32):m.start()]
            if re.search(r'\b(?:not|never|no|hardly|barely|without|isn.?t|wasn.?t|aren.?t|don.?t|didn.?t|doesn.?t|won.?t|can.?t|cannot)\b(?:\s+\w+){0,3}\s*$', before):
                continue
            hits += 1
            break
    if hits == 0:
        return -1
    score = hits
    for w in neg:
        if w in t:
            score -= 1
    tail2 = t[int(len(t) * 0.65):]
    for w in pos:
        if w in tail2:
            score += 1
    for w in neg:
        if w in tail2:
            score -= 1
    m = re.search(r'\b(but|however|although|though)\b', t)
    if m:
        rest = t[m.end():]
        cp = sum(1 for w in pos if w in rest)
        cn = sum(1 for w in neg if w in rest)
        if cp > cn:
            score += 1
        else:
            score -= 1
    if score <= 0:
        return -1
    if hits >= 2 and score >= 2:
        return 1
    if hits == 1 and score >= 3:
        return 1
    return -1

def lf_neg_wait_value_lexicon(text):
    import re
    t = text.lower()
    cues = ["wait", "waited", "waiting", "long wait", "minutes", "hours", "overpriced", "over priced", "pricey", "expensive", "not worth", "too much", "small portion", "small portions", "tiny", "cold", "raw", "undercooked", "overcooked", "forgot", "wrong order", "missing", "slow", "took forever", "never came", "had to ask", "asked for", "refund", "charged", "rude", "poor service", "bad service", "worst", "terrible", "disappointing", "mediocre", "dirty", "unclean"]
    pos = ["great", "good", "delicious", "amazing", "awesome", "excellent", "friendly", "love", "best", "perfect", "worth", "recommend", "fresh", "reasonable", "enjoyed", "happy", "nice"]
    hits = sum(1 for w in cues if w in t)
    score = hits - sum(1 for w in pos if w in t)
    if re.search(r"\b(wait(ed|ing)?|line|delay(ed)?)\b.{0,40}\b(\d+|one|two|three|four|five|ten|fifteen|twenty|thirty|forty|sixty|hour|minute)", t):
        score += 1
    if re.search(r"\b(not|never)\b.{0,20}\b(worth|recommend|again|back)\b", t):
        score += 1
    tail = t[int(len(t) * 0.6):]
    score += sum(1 for w in cues if w in tail)
    score -= sum(1 for w in pos if w in tail)
    if hits >= 2 and score >= 2:
        return 0
    if hits == 1 and score >= 3:
        return 0
    return -1

def lf_neg_service_rude_pattern(text):
    import re
    t = text.lower()
    pats = [r"\bworst (?:customer )?service\b", r"\bpoor (?:customer )?service\b", r"\bbad (?:customer )?service\b", r"\bterrible (?:customer )?service\b", r"\brude (?:staff|server|waitress|waiter|manager|employee|cashier|people)\b", r"\b(?:staff|server|waitress|waiter|manager|employee|cashier) (?:was|were|is|are) (?:very )?(?:rude|unprofessional|unhelpful|disrespectful)\b", r"\bnever (?:coming|going) back\b", r"\bwill not (?:be )?(?:coming|going) back\b", r"\bwill never (?:come|go) back\b", r"\bavoid this (?:place|store|restaurant)\b", r"\bdo not recommend\b", r"\bwould not recommend\b", r"\bnot recommend\b"]
    if not any(re.search(p, t) for p in pats):
        return -1
    pos = ["great", "delicious", "amazing", "love", "best", "friendly", "recommend"]
    if sum(1 for w in pos if w in t) >= 3:
        m = re.search(r"\b(but|however|although|though)\b", t)
        if m:
            rest = t[m.end():]
            if sum(1 for w in pos if w in rest) > sum(1 for w in ["rude", "worst", "terrible", "poor", "bad", "never", "not"] if w in rest):
                return -1
    return 0

def lf_neg_complaint_lexicon(text):
    import re
    t = text.lower()
    neg = ["worst", "terrible", "horrible", "awful", "rude", "disappointing", "disappointed", "mediocre", "bland", "dry", "cold", "overpriced", "over priced", "rip off", "ripoff", "poor service", "bad service", "unprofessional", "ignored", "forgot", "wrong order", "dirty", "not worth", "never again", "never coming back", "will not be back", "wouldn't recommend", "would not recommend", "not recommend", "waste of money", "waste of time", "slow service", "long wait", "waited", "unacceptable", "frustrating"]
    pos = ["great", "good", "delicious", "amazing", "awesome", "excellent", "friendly", "love", "best", "perfect", "recommend", "worth", "fresh", "nice", "enjoyed", "reasonable"]
    hits = 0
    score = 0
    for w in neg:
        if w in t:
            hits += 1
            score += 1
    for w in pos:
        if w in t:
            score -= 1
    tail = t[int(len(t) * 0.65):]
    score += sum(1 for w in neg if w in tail)
    score -= sum(1 for w in pos if w in tail)
    m = re.search(r"\b(but|however|unfortunately|though|although)\b", t)
    if m:
        rest = t[m.end():]
        cneg = sum(1 for w in neg if w in rest)
        cpos = sum(1 for w in pos if w in rest)
        if cneg > cpos:
            score += 1
        else:
            score -= 1
    if hits >= 2 and score >= 2:
        return 0
    if hits == 1 and score >= 3:
        return 0
    return -1



def lf_neg_disappointment_lexicon(text):
    t = text.lower()
    neg = ['disappointed', 'disappointing', 'mediocre', 'underwhelming', 'bland', 'overpriced', 'not worth', 'nothing special', 'poor service', 'bad service', 'rude', 'slow service', 'cold food', 'soggy', 'overcooked', 'undercooked', 'tiny portions', 'small portions', 'not impressed', 'wouldn.?t recommend', 'won.?t be back', 'never again', 'waste of money', 'rip off', 'meh', 'lacking', 'unfortunately', 'not good', 'wasn.?t good', 'didn.?t like', 'didn.?t enjoy', 'not happy', 'worst', 'terrible', 'awful', 'horrible', 'dirty', 'stale', 'greasy']
    pos = ['great', 'excellent', 'amazing', 'delicious', 'friendly', 'love', 'perfect', 'best', 'wonderful', 'fantastic', 'recommend', 'fresh', 'cozy', 'attentive', 'awesome', 'incredible', 'yummy', 'pleasant']
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    n = sum(1 for w in neg if w in t)
    p = sum(1 for w in pos if w in t)
    n_tail = sum(1 for w in neg if w in tail)
    p_tail = sum(1 for w in pos if w in tail)
    score = n + 2 * n_tail - p - 2 * p_tail
    strong = ['waste of money', 'rip off', 'won.?t be back', 'never again', 'wouldn.?t recommend', 'worst', 'terrible', 'awful', 'horrible']
    if any(s in t for s in strong):
        return 0
    if n >= 2 and score >= 2:
        return 0
    if n_tail >= 2 and score >= 3:
        return 0
    return -1

def lf_neg_return_cancel_pattern(text):
    import re
    t = text.lower()
    patterns = [r'\b(won.?t|will not|wouldn.?t|never)\s+(be\s+)?(back|return|come back|go back|going back|visit again|eat here again|shop here again)\b', r'\bnot\s+(coming|going)\s+back\b', r'\bnever\s+(again|return)\b', r'\bcancel(l)?ed?\s+(my|our|the)?\s*(account|membership|order|reservation|subscription)\b', r'\bwill\s+not\s+be\s+returning\b']
    for p in patterns:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_concession_tail_lexicon(text):
    t = text.lower()
    marks = [' but ', ' however ', ' though ', ' although ', ' unfortunately ', ' overall ', ' that said ', ' still, ']
    idx = -1
    for m in marks:
        pos = t.rfind(m)
        if pos > idx:
            idx = pos
    tail = t[idx + 1:] if idx >= 0 else ''
    neg = ['disappointed', 'disappointing', 'overpriced', 'not worth', 'not good', 'wasn.?t good', 'didn.?t like', 'didn.?t enjoy', 'not impressed', 'wouldn.?t recommend', 'won.?t be back', 'never again', 'slow', 'rude', 'cold', 'dry', 'bland', 'mediocre', 'underwhelming', 'lacking', 'poor', 'bad', 'worst', 'terrible', 'awful', 'horrible', 'meh', 'nothing special', 'average', 'unfortunately', 'too expensive', 'small portions', 'tiny portions', 'needs improvement', 'fell short']
    pos = ['great', 'excellent', 'amazing', 'delicious', 'friendly', 'love', 'perfect', 'best', 'wonderful', 'fantastic', 'recommend', 'good', 'nice', 'fresh', 'attentive', 'awesome', 'incredible', 'pleasant', 'enjoyed']
    n_all = sum(1 for w in neg if w in t)
    p_all = sum(1 for w in pos if w in t)
    n_tail = sum(1 for w in neg if w in tail) if tail else 0
    p_tail = sum(1 for w in pos if w in tail) if tail else 0
    score = n_all + 2 * n_tail - p_all - 2 * p_tail
    if tail and n_tail >= 1 and score >= 2:
        return 0
    if n_all >= 3 and score >= 2:
        return 0
    return -1



def lf_neg_service_denial_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"denied service",
        r"did(?: not|n't) have time for (?:me|us)",
        r"told (?:me|us) (?:they|he|she) (?:did(?: not|n't)|could(?: not|n't)|would(?: not|n't))",
        r"never (?:came|returned|brought|checked)",
        r"no one (?:came|helped|answered|greeted)",
        r"had to (?:ask|wait) (?:again|multiple|several|three|two|twice)",
        r"waited (?:over|more than|almost) \\d+ (?:min|minutes|hour)",
        r"took (?:forever|over an hour|more than an hour)",
        r"save yourself (?:the|time|a)",
        r"(?:won't|will not|would not) be (?:back|returning|coming back)",
        r"never (?:again|coming back|return(?:ing)?)",
        r"not worth (?:the|it|my|our)",
        r"worst (?:service|experience|customer service|meal|food)",
        r"unable to (?:help|serve|accommodate)"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_enthusiasm_density(text):
    t = text.lower()
    pos = ["amazing", "delicious", "awesome", "perfect", "great", "excellent", "love", "favorite", "best", "friendly", "fresh", "clean", "fantastic", "wonderful", "incredible", "yummy", "tasty", "happy", "enjoyed", "recommend"]
    neg = ["worst", "rude", "disappointed", "cold", "bad", "poor", "overpriced", "dirty", "never", "not worth"]
    pc = 0
    for w in pos:
        if w in t:
            pc += 1
    nc = 0
    for w in neg:
        if w in t:
            nc += 1
    excl = t.count("!")
    if pc >= 3 and nc <= 1 and (excl >= 1 or len(t) < 400):
        return 1
    return -1



def lf_neg_tail_contrast_net(text):
    t = text.lower()
    pos = ['good', 'great', 'amazing', 'delicious', 'excellent', 'fresh', 'friendly', 'helpful', 'attentive', 'recommend', 'love', 'loved', 'best', 'perfect', 'nice', 'tasty', 'awesome', 'wonderful', 'enjoyable', 'pleasant', 'reasonable', 'affordable', 'generous', 'favorite', 'happy']
    neg = ['disappointed', 'disappointing', 'rude', 'slow', 'cold', 'bland', 'greasy', 'overcooked', 'undercooked', 'dry', 'stale', 'dirty', 'unprofessional', 'dismissive', 'ignored', 'overpriced', 'not worth', 'never again', "won't return", "wouldn't recommend", 'worst', 'horrible', 'awful', 'mediocre', 'lacking', 'mistake', 'refund', 'complaint', 'sick', 'closed', 'out of business', 'poor', 'bad', 'unacceptable', 'ripped off']
    posc = sum(1 for w in pos if w in t)
    negc = sum(1 for w in neg if w in t)
    tail = t[int(len(t)*0.62):]
    tp = sum(1 for w in pos if w in tail)
    tn = sum(1 for w in neg if w in tail)
    score = negc + 1.5*tn - posc - 1.2*tp
    contrast = [' but ', ' however ', ' unfortunately ', ' though ', ' although ', ' overall ', ' in the end', ' at the end', ' that said', ' nonetheless']
    has_c = any(c in t for c in contrast)
    if negc >= 2 and score >= 1.5 and (tn >= 1 or not has_c):
        return 0
    return -1

def lf_pos_value_price_balance(text):
    t = text.lower()
    pos = ['worth it', 'worth the price', 'worth every penny', 'good value', 'great value', 'reasonable price', 'reasonably priced', 'affordable', 'not expensive', 'not too expensive', 'happy to pay', 'glad to pay', 'fair price', 'priced right', 'good deal', 'great deal', 'bang for', 'inexpensive', "won't break the bank", "doesn't break the bank", 'fairly priced']
    neg = ['overpriced', 'too expensive', 'rip off', 'ripped off', 'not worth', 'pricey', 'steep', 'costly', 'hidden fee', 'upcharge', 'charged too much']
    ph = sum(1 for p in pos if p in t)
    nh = sum(1 for n in neg if n in t)
    if ph >= 1 and ph > nh:
        return 1
    return -1

def lf_neg_ownership_decline(text):
    t = text.lower()
    triggers = ['new owner', 'new management', 'under new', 'changed owner', 'changed management', 'since the new', 'after the new', 'used to be', 'not the same', 'gone downhill', 'went downhill', 'quality has gone', 'quality went', 'remember when', 'miss the old', 'miss when', 'no longer the same', 'different owner', 'different management']
    decline = ['not the same', 'gone downhill', 'went downhill', 'worse', 'declined', 'decline', 'quality has gone', 'quality went', 'disappointing', 'disappointed', 'sick', 'bad', 'poor', 'dry', 'cold', 'bland', 'rude', 'dirty', 'overpriced', 'never again', "won't return", 'miss the old']
    pos = ['great', 'amazing', 'excellent', 'love', 'loved', 'best', 'better', 'perfect']
    if not any(x in t for x in triggers):
        return -1
    nh = sum(1 for w in decline if w in t)
    ph = sum(1 for w in pos if w in t)
    if nh > ph or 'not the same' in t or 'gone downhill' in t or 'went downhill' in t:
        return 0
    return -1

def lf_neg_business_closure_state(text):
    t = text.lower()
    strong = ['out of business', 'permanently closed', 'closed down', 'shut down', 'no longer open', 'no longer in business', 'never open', 'went out of business', 'closed its doors', 'closed their doors', "phone number doesn't work", 'phone number does not work', 'for lease', 'abandoned']
    if any(p in t for p in strong):
        return 0
    if 'closed on' in t or 'closed for' in t:
        if 'closed for business' not in t:
            return -1
    weak = ['is closed', 'are closed', 'now closed', 'have closed', 'has closed', 'currently closed', 'closed until', 'closed permanently']
    if any(p in t for p in weak):
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_praise_lexicon, lf_neg_wait_value_lexicon, lf_neg_service_rude_pattern, lf_neg_complaint_lexicon, lf_neg_disappointment_lexicon, lf_neg_return_cancel_pattern, lf_neg_concession_tail_lexicon, lf_neg_service_denial_pattern, lf_pos_enthusiasm_density, lf_neg_tail_contrast_net, lf_pos_value_price_balance, lf_neg_ownership_decline, lf_neg_business_closure_state]
