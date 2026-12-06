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
    guard = re.compile(r"(not worth|isn t worth|wasn t worth|don t bother|are not worth|only worth|worth (watching|seeing)[^.]{0,25}\bonce\b)")
    if guard.search(t):
        return -1
    if re.search(r"(would|i'd|could)\s+give it a (chance|shot)", t):
        return -1
    neg_pat = re.compile(r"\b(worst|awful|terrible|horrible|boring|bad|poor|embarrassing|disappointing|disappointed|avoid|waste|lame|stupid|pointless|dull|unfunny|mess|disaster)\b")
    neg_c = len(neg_pat.findall(t))
    if neg_c >= 2 and not re.search(r"\b(great|excellent|brilliant|masterpiece|amazing|wonderful|love|loved|best)\b", t[int(len(t) * 0.7):]):
        return -1
    if re.search(r"(but|however|although|though)[^.]{0,60}\b(worst|bad|poor|disappointing|embarrassing|avoid|waste|boring|dull|lame)\b", t):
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



def lf_neg_lex_disappointment(text):
    t = text.lower()
    if len(t) < 160:
        return -1
    neg = ['disappoint', 'letdown', 'let down', 'waste', 'cheated', 'boring', 'bored', 'dull', 'terrible', 'awful', 'dreadful', 'horrible', 'mess', 'sloppy', 'predictable', 'bland', 'annoying', 'painful', 'pointless', 'fail', 'no depth', 'flat character', 'stupid', 'ridiculous', 'crap', 'poor', 'worst', 'worse', 'bad', 'unwatchable', 'forgettable', 'mediocre', 'laughable', 'confusing', 'nonsense', 'drivel', 'lame', 'tedious', 'ripoff', 'not worth', 'avoid this']
    pos = ['excellent', 'wonderful', 'brilliant', 'amazing', 'superb', 'outstanding', 'masterpiece', 'compelling', 'captivating', 'engaging', 'satisfying', 'recommend', 'well acted', 'well made', 'impressive', 'charming', 'delightful', 'memorable', 'entertaining', 'fascinating', 'loved it', 'enjoyed', 'perfect', 'not bad']
    n = 0
    for w in neg:
        n += t.count(w)
    p = 0
    for w in pos:
        p += t.count(w)
    idx = int(len(t) * 0.6)
    tail = t[idx:]
    nt = 0
    for w in neg:
        nt += tail.count(w)
    pt = 0
    for w in pos:
        pt += tail.count(w)
    score = (n + 2 * nt) - (p + 2 * pt)
    if n + nt >= 2 and score >= 2 and (nt - pt) >= 0:
        return 0
    return -1

def lf_pos_lex_praise(text):
    t = text.lower()
    if len(t) < 160:
        return -1
    pos = ['excellent', 'wonderful', 'brilliant', 'amazing', 'superb', 'outstanding', 'masterpiece', 'compelling', 'captivating', 'engaging', 'satisfying', 'highly recommend', 'worth watching', 'must see', 'well acted', 'well made', 'impressive', 'charming', 'delightful', 'memorable', 'entertaining', 'fascinating', 'loved it', 'loved this', 'enjoyed', 'perfect', 'one of the best', 'great movie', 'great film', 'great acting', 'great performance', 'great fun', 'great watch', 'brilliant performance', 'excellent performance', 'amazing performance']
    neg = ['boring', 'dull', 'terrible', 'awful', 'dreadful', 'horrible', 'waste', 'disappoint', 'poor', 'predictable', 'bland', 'annoying', 'pointless', 'stupid', 'ridiculous', 'crap', 'worst', 'unwatchable', 'forgettable', 'mediocre', 'fail', 'letdown', 'no depth', 'confusing', 'nonsense', 'not great', 'not good', 'not worth']
    p = 0
    for w in pos:
        p += t.count(w)
    n = 0
    for w in neg:
        n += t.count(w)
    idx = int(len(t) * 0.6)
    tail = t[idx:]
    pt = 0
    for w in pos:
        pt += tail.count(w)
    nt = 0
    for w in neg:
        nt += tail.count(w)
    score = (p + 2 * pt) - (n + 2 * nt)
    if p + pt >= 2 and score >= 3 and (pt - nt) >= 0:
        return 1
    return -1

def lf_neg_adaptation_comparison(text):
    t = text.lower()
    if len(t) < 250:
        return -1
    strong = ['book was better', 'book is better', 'better than the movie', 'better than the film', 'not as good as the book', 'not as good as the novel', 'disappointing adaptation', 'ruined the book', 'butchered the book', 'doesn t capture', 'didn t capture', 'does not capture', 'did not capture', 'fails to capture', 'failed to capture', 'not faithful', 'unfaithful']
    for p in strong:
        if p in t:
            return 0
    pats = ['read the book', 'reading the book', 'read the novel', 'the book was better', 'cut out', 'left out', 'pales in comparison', 'misses the point', 'missed the point', 'changed the story', 'changes the story']
    found = 0
    for p in pats:
        if p in t:
            found = 1
            break
    if found == 0 and 'read' in t and ('book' in t or 'novel' in t):
        found = 1
    if found == 0:
        return -1
    neg = ['disappoint', 'terrible', 'awful', 'waste', 'boring', 'dull', 'poor', 'fail', 'letdown', 'not worth', 'ruined', 'butchered', 'mess', 'sloppy', 'bad', 'worse', 'misses', 'missed', 'wrong', 'lacks', 'lacked', 'missing']
    n = 0
    for w in neg:
        n += t.count(w)
    if n >= 2:
        return 0
    return -1

def lf_neg_tail_letdown(text):
    t = text.lower()
    if len(t) < 180:
        return -1
    idx = int(len(t) * 0.55)
    tail = t[idx:]
    neg = ['waste of time', 'waste of my time', 'wasted my time', 'wasted two hours', 'hours of my life', 'felt cheated', 'cheated out of', 'falls apart', 'fell flat', 'let down', 'letdown', 'disappoint', 'wouldn t recommend', 'don t waste', 'avoid this', 'not worth', 'skip it', 'save your money', 'save your time', 'i regret', 'regretted watching', 'wish i hadn t', 'want my money back', 'not recommend']
    pos = ['highly recommend', 'worth watching', 'must see', 'loved it', 'enjoyed it', 'great film', 'great movie', 'one of the best', 'satisfying', 'well worth', 'check it out', 'give it a chance', 'pleasant surprise']
    n = 0
    for w in neg:
        n += tail.count(w)
    p = 0
    for w in pos:
        p += tail.count(w)
    if n >= 2 and n - p >= 1:
        return 0
    return -1



def lf_neg_craft_criticism(text):
    import re
    t = text.lower()
    neg_terms = ['bad acting','wooden acting','stiff acting','terrible acting','poor acting','bad writing','poor writing','weak script','bad script','poor script','terrible dialogue','bad dialogue','wooden','cardboard','one-dimensional','no depth','plot holes','predictable','cliche','cliched','uninspired','dull','tedious','slow-paced','poorly directed','bad direction','amateurish','laughable','incoherent','contrived','implausible','poorly written','badly written','weak plot','thin plot','no chemistry']
    pos_terms = ['good acting','great acting','well written','well-written','clever','smart','brilliant','excellent','superb','wonderful','engaging','compelling','believable','memorable','masterpiece']
    neg_total = 0
    neg_tail = 0
    pos_total = 0
    pos_tail = 0
    tail_start = int(len(t) * 0.65)
    for w in neg_terms:
        pat = r'\b' + re.escape(w) + r'\b'
        ms = list(re.finditer(pat, t))
        neg_total += len(ms)
        neg_tail += sum(1 for m in ms if m.start() >= tail_start)
    for w in pos_terms:
        pat = r'\b' + re.escape(w) + r'\b'
        ms = list(re.finditer(pat, t))
        pos_total += len(ms)
        pos_tail += sum(1 for m in ms if m.start() >= tail_start)
    score = neg_total + 2 * neg_tail - pos_total - 2 * pos_tail
    if neg_total >= 2 and score >= 3 and neg_total > pos_total:
        return 0
    return -1

def lf_pos_rewatch_enduring(text):
    import re
    t = text.lower()
    pats = [r'\b(?:seen|watched) (?:it|this|the film|the movie) (?:many|several|multiple|countless|\d+) times\b', r'\bwatch (?:it|this) (?:every|each) (?:year|christmas|time)\b', r'\bnever (?:get|got) (?:tired|sick) of (?:it|this|watching)\b', r'\b(?:can|could) watch (?:it|this) (?:over and over|again and again|anytime|any time)\b', r'\bone of my (?:all time |all-time )?(?:favorites|favourite)\b', r'\bgrew up (?:watching|with) (?:this|it)\b', r'\bstill (?:holds up|love it|watch it)\b', r'\bcan ?t recommend (?:it|this) enough\b']
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_pos_understatement(text):
    import re
    t = text.lower()
    pats = [r'\bnot (?:that |as |too )?bad\b', r'\bbetter than (?:i )?(?:expected|thought|anticipated)\b', r'\bpleasantly surprised\b', r'\bsurprisingly (?:good|entertaining|fun|decent|well made)\b', r'\bdidn ?t disappoint\b', r'\bdoesn ?t disappoint\b', r'\bmore fun than (?:i )?(?:expected|thought)\b', r'\bcan ?t go wrong\b', r'\bwell worth (?:a|the) (?:watch|look)\b']
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_pos_verdict_phrase, lf_neg_lex_contrast_tail, lf_neg_regret_counterfactual, lf_pos_worth_watching, lf_neg_dissent_positive_reviews, lf_neg_lex_disappointment, lf_pos_lex_praise, lf_neg_adaptation_comparison, lf_neg_tail_letdown, lf_neg_craft_criticism, lf_pos_rewatch_enduring, lf_pos_understatement]
