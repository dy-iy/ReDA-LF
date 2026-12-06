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
    t = text.lower().replace("’", "'")
    neg_verdict = r"\b(?:don'?t|do not|never)\s+(?:waste|bother)\b|\bwaste of (?:time|money)\b|\bnot worth\b|\bstay away\b|\bavoid (?:this|it)\b|\bsave (?:your|the)\b|\bgo elsewhere\b|\brent\b.{0,30}\binstead\b|\bskip (?:it|this)\b|\bnot this one\b|\bproceed with caution\b|\bblew (?:the|his|their|its) chance\b|\bwasted (?:the|an|his|her|their) (?:chance|opportunity)\b|\bmissed (?:the|an) opportunity\b"
    pattern = (r"\b((?:not|never|hardly|wouldn'?t|don'?t)(?:\s+\w+){0,2}\s+)?(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b")
    for m in re.finditer(pattern, t):
        if m.group(1) is not None:
            continue
        after = t[m.end():]
        if re.search(neg_verdict, after):
            continue
        if re.search(r"\b(?:those|these|them|others|instead|elsewhere)\b", after[:45]):
            continue
        if re.search(r"\bbut not (?:this|it)\b", t[max(0, m.start() - 70):m.end() + 40]):
            continue
        before = t[max(0, m.start() - 55):m.start()]
        if re.search(r"\b(?:thought|believed|used to|when i was|as a (?:kid|teen|child)|back then|at the time)\b", before):
            continue
        if re.search(r"\b(?:also|another|other)\s+(?:check out|see|recommend|watch|try)\b", before):
            continue
        if re.search(r"\b(?:another|other|different)\s+(?:film|movie|one|title)\b", before):
            continue
        return 1
    return -1


def lf_positive_enjoyment(text):
    import re
    text = text.lower().replace("’", "'")
    m = re.search(r"\bi (?:really |absolutely |thoroughly )?(?:loved|enjoyed) (?:this|the) (?:movie|film)\b|\bi (?:really |absolutely )?loved (?:every minute|every moment) of (?:it|this film)\b", text)
    if m:
        after = text[m.end():m.end() + 40]
        if re.search(r"\b(?:but|however|although|though)\b", after):
            return ABSTAIN
        if re.search(r"\b(?:not|wasn'?t|isn'?t|didn'?t|worst|bad|poor|awful|disappoint\w*|unwatchable)\b", after):
            return ABSTAIN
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




def lf_pos_netpolarity_tail(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    if re.search(r"\b(?:don'?t|do not|never|didn'?t)\s+(?:\w+\s+){0,3}(?:waste|bother|see|watch|rent|buy)\b|\bavoid (?:this|it|the (?:film|movie))\b|\bwaste of (?:time|money)\b|\bnot worth\b|\bstay away\b|\bcheated out of\b|\bfelt cheated\b|\brubbish\b|\bgarbage\b|\bcheesy\b", t):
        return -1
    pos = ['best', 'great', 'excellent', 'wonderful', 'brilliant', 'superb', 'fantastic', 'amazing', 'outstanding', 'delightful', 'enjoyable', 'loved', 'love', 'charming', 'impressive', 'remarkable', 'masterpiece', 'gem', 'recommend', 'worth', 'clever', 'moving', 'touching', 'powerful', 'memorable', 'fun', 'entertaining', 'favorite', 'beautifully', 'perfect', 'enjoyed', 'enjoy', 'satisfying', 'refreshing', 'gripping']
    neg = ['worst', 'terrible', 'awful', 'horrible', 'dreadful', 'atrocious', 'lousy', 'garbage', 'trash', 'boring', 'dull', 'tedious', 'bland', 'predictable', 'ridiculous', 'laughable', 'pathetic', 'annoying', 'disappointing', 'disappointment', 'poorly', 'badly', 'pointless', 'mess', 'crap', 'stupid', 'dumb', 'lame', 'unwatchable', 'painful', 'cheesy', 'weak', 'fails', 'failed', 'worse', 'wasted', 'nonsense']
    cut = int(len(t) * 0.62)
    head = t[:cut]
    tail = t[cut:]
    negp = r"(?:not|isn'?t|wasn'?t|aren'?t|don'?t|didn'?t|doesn'?t|never|hardly|barely|by no means)\s+(?:\w+\s+){0,3}$"
    cp_h = 0
    cp_t = 0
    cn_h = 0
    cn_t = 0
    for w in pos:
        for mo in re.finditer(r'\b' + w + r'\b', head):
            if not re.search(negp, head[:mo.start()]):
                cp_h += 1
        for mo in re.finditer(r'\b' + w + r'\b', tail):
            if not re.search(negp, tail[:mo.start()]):
                cp_t += 1
    for w in neg:
        cn_h += len(re.findall(r'\b' + w + r'\b', head))
        cn_t += len(re.findall(r'\b' + w + r'\b', tail))
    if cn_t >= 3 and cn_t >= cp_t:
        return -1
    score = (cp_h + 2 * cp_t) - (cn_h + 2 * cn_t)
    if cp_h + cp_t >= 3 and cp_t >= 2 and score >= 5:
        return 1
    return -1

def lf_neg_netpolarity_tail(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    neg = ["worst", "terrible", "awful", "horrible", "dreadful", "atrocious", "lousy", "garbage", "trash", "boring", "dull", "tedious", "bland", "predictable", "ridiculous", "laughable", "pathetic", "annoying", "disappointing", "disappointment", "poorly", "badly", "pointless", "mess", "crap", "stupid", "dumb", "lame", "unwatchable", "painful", "cheesy", "weak", "fails", "failed", "worse", "wasted", "nonsense", "cliched"]
    pos = ["best", "great", "excellent", "wonderful", "brilliant", "superb", "fantastic", "amazing", "outstanding", "delightful", "enjoyable", "loved", "love", "charming", "impressive", "remarkable", "masterpiece", "classic", "recommend", "worth", "clever", "moving", "touching", "powerful", "memorable", "fun", "entertaining", "favorite", "beautifully", "perfect", "enjoyed", "enjoy"]
    cut = int(len(t) * 0.62)
    head = t[:cut]
    tail = t[cut:]
    cn_h = 0
    cn_t = 0
    cp_h = 0
    cp_t = 0
    for w in neg:
        p = r'\b' + w + r'\b'
        cn_h += len(re.findall(p, head))
        cn_t += len(re.findall(p, tail))
    for w in pos:
        p = r'\b' + w + r'\b'
        cp_h += len(re.findall(p, head))
        cp_t += len(re.findall(p, tail))
    score = (cn_h + 2 * cn_t) - (cp_h + 2 * cp_t)
    if cn_h + cn_t >= 3 and score >= 4:
        return 0
    return -1

def lf_contrast_last_clause(text):
    import re
    t = text.lower()
    if len(t) < 200:
        return -1
    idx = -1
    for m in ['but', 'however', 'overall', 'all in all', 'in the end', 'bottom line', 'to sum up', 'in conclusion', 'nevertheless']:
        p = r'\b' + m + r'\b'
        for mo in re.finditer(p, t):
            if mo.start() > idx:
                idx = mo.start()
    if idx < 0:
        idx = int(len(t) * 0.7)
    seg = t[idx:]
    if re.search(r"\b(?:instead|stick(?:ing)? to|read the book|those ones|watch (?:the|that|those)|see (?:the|that)|other (?:films|movies)|don'?t (?:waste|bother|see|watch)|avoid (?:this|it)|waste of (?:time|money)|not worth)\b", seg):
        return -1
    pos = ['good', 'great', 'best', 'excellent', 'wonderful', 'brilliant', 'beautiful', 'moving', 'charming', 'fun', 'entertaining', 'impressive', 'recommend', 'worth', 'favorite', 'powerful', 'nice', 'enjoyed', 'enjoy', 'loved', 'love', 'solid']
    neg = ['bad', 'worst', 'terrible', 'awful', 'boring', 'dull', 'poor', 'weak', 'disappointing', 'pointless', 'mess', 'waste', 'ridiculous', 'lame', 'annoying', 'predictable', 'flat', 'worse', 'forgettable', 'fails', 'stupid']
    cp = 0
    cn = 0
    for w in pos:
        cp += len(re.findall(r'\b' + w + r'\b', seg))
    for w in neg:
        cn += len(re.findall(r'\b' + w + r'\b', seg))
    if cp + cn >= 3 and cp - cn >= 2:
        return 1
    if cp + cn >= 3 and cn - cp >= 2:
        return 0
    return -1

def lf_neg_skip_verdict(text):
    import re
    t = text.lower()
    pats = [r"don'?t bother", r"do not bother", r"stay away from", r"give (?:this|it) a miss", r"skip (?:this|it)\b", r"save your (?:money|time)", r"not worth (?:watching|seeing|your|the)\b", r"wouldn'?t recommend", r"would not recommend", r"can'?t recommend", r"you'?d be better off", r"avoid (?:this|it)\b", r"could not wait for it to end", r"couldn'?t wait for it to end"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1 and not re.search(r"must[- ]see|lived up to|a joy to watch", t):
        return 0
    return -1

def lf_pos_strong_endorse(text):
    import re
    t = text.lower()
    if re.search(r"not worth|isn'?t worth|wasn'?t worth", t):
        return -1
    pats = [r"must[- ]see", r"well worth (?:watching|seeing|a look)", r"worth watching", r"one of the best", r"one of my favou?rites", r"two thumbs up", r"definitely worth", r"a joy to watch", r"lived up to (?:the|my|all)", r"had a (?:really )?(?:good|great) time", r"check (?:this|it) out", r"(?:really|truly|absolutely) (?:loved|enjoyed) (?:this|it|every minute)"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1 and not re.search(r"\b(worst|terrible|awful|horrible|dreadful)\b", t):
        return 1
    return -1



def lf_pos_charm_delight(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.65)
    head, tail = t[:cut], t[cut:]
    pos = ['charming','delightful','heartwarming','feel good','feel-good','a joy to watch','joy to watch','made me smile','made me laugh','left me smiling','loved every minute','loved every moment','i loved it','i really enjoyed','thoroughly enjoyed','enjoyed every minute','entertaining','endearing','adorable','cute','sweet','uplifting','cheerful','fun for the whole family','family friendly','family-friendly','magical','wonderful']
    neg = ['boring','dull','tedious','annoying','cringe','cringeworthy','painful','unfunny','not funny','stupid','dumb','hated it','hated every','couldn.t stand','could not stand']
    p = 0
    n = 0
    for w in pos:
        p += head.count(w) + 2 * tail.count(w)
    for w in neg:
        n += head.count(w) + 2 * tail.count(w)
    if p >= 3 and p - n >= 2:
        return 1
    return -1

def lf_neg_avoid_imperative(text):
    import re
    t = text.lower()
    pats = [
        r'\bavoid (this|it|this one)\b',
        r'\bavoid at all costs\b',
        r'\bstay away from\b',
        r'\bsteer clear\b',
        r'\bgive (this|it|this one) a (miss|wide berth)\b',
        r'\bskip (this|it|this one)\b',
        r'\bdon.t bother (watching|with)\b',
        r'\bdo not bother (watching|with)\b',
        r'\bnot worth (watching|renting|your time|the time)\b',
        r'\bsave your (money|time)\b',
        r'\bdon.t waste your (time|money)\b',
        r'\bdo yourself a favou?r and (skip|avoid|miss)\b',
        r'\bnever watch (this|it) again\b',
        r'\bwould not recommend\b',
        r'\bwouldn.t recommend\b',
        r'\bcan.t recommend (this|it)\b(?! enough)'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_neg_craft_defect_net(text):
    t = text.lower()
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg_terms = ['bad', 'poor', 'terrible', 'awful', 'atrocious', 'amateurish', 'wooden', 'cheap', 'mess', 'failure', 'fail', 'fails', 'disappointing', 'laughable', 'unconvincing', 'weak', 'worst', 'stupid', 'ridiculous', 'dull', 'boring', 'not great', 'not good', 'not worth', 'not funny', 'not interesting', 'not recommended', 'no good', 'nothing special', 'falls flat', 'fall flat', 'fell flat', 'don t bother']
    pos_terms = ['excellent', 'brilliant', 'superb', 'outstanding', 'wonderful', 'memorable', 'impressive', 'remarkable', 'terrific', 'magnificent', 'masterpiece', 'finest', 'not bad']
    neg_score = 0
    pos_score = 0
    for w in neg_terms:
        neg_score += head.count(w) + 2 * tail.count(w)
    for w in pos_terms:
        pos_score += head.count(w) + 2 * tail.count(w)
    if neg_score + pos_score < 3:
        return -1
    if neg_score - pos_score >= 2:
        return 0
    return -1

def lf_neg_narrative_flaws_tail(text):
    t = text.lower()
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg_terms = ['slow', 'dragged', 'dragging', 'boring', 'pointless', 'predictable', 'messy', 'confusing', 'contrived', 'thin plot', 'weak plot', 'underdeveloped', 'uninteresting', 'dull', 'tedious', 'no story', 'lack of story', 'falls apart', 'fall apart', 'fell apart', 'doesn t make sense', 'didn t make sense', 'makes no sense', 'plot holes', 'bad writing', 'poor writing', 'weak script', 'bad script', 'predictable plot', 'confusing plot', 'messy plot']
    pos_terms = ['well written', 'great story', 'good story', 'engaging', 'compelling', 'fascinating', 'intriguing', 'well paced', 'tight script', 'clever', 'smart', 'original', 'unpredictable', 'suspenseful', 'gripping']
    neg_score = 0
    pos_score = 0
    for w in neg_terms:
        neg_score += head.count(w) + 2 * tail.count(w)
    for w in pos_terms:
        pos_score += head.count(w) + 2 * tail.count(w)
    if neg_score + pos_score < 3:
        return -1
    if neg_score - pos_score >= 2:
        return 0
    return -1



def lf_pos_mixed_tail_verdict(text):
    import re
    t = text.lower()
    if len(t) < 300:
        return -1
    if not re.search(r"\b(but|however|although|though|despite|still|nevertheless|overall|all in all|in the end|even so)\b", t):
        return -1
    parts = re.split(r"[.!?]\s", t)
    tail = " ".join(parts[-2:]) if len(parts) >= 2 else t
    if len(tail) < 40:
        return -1
    pos = ["great", "excellent", "wonderful", "brilliant", "enjoyable", "enjoyed", "love", "loved", "loves", "recommend", "worth", "best", "good", "fun", "charming", "delightful", "solid", "impressive", "superb", "pleasant", "satisfying", "works", "beautiful", "funny", "entertaining", "memorable"]
    neg = ["bad", "boring", "dull", "weak", "poor", "waste", "awful", "terrible", "disappointing", "disappointed", "fail", "fails", "failed", "pointless", "mess", "worst", "annoying", "stupid", "lazy", "predictable", "flat", "not good", "not worth", "nothing"]
    p = 0
    for w in pos:
        for m in re.finditer(r"\b" + w, tail):
            pre = tail[max(0, m.start() - 10):m.start()]
            if pre.endswith("not ") or pre.endswith("n't ") or pre.endswith("never "):
                p -= 1
            else:
                p += 1
    q = 0
    for w in neg:
        q += len(re.findall(r"\b" + w, tail))
    if p >= 2 and p - q >= 1:
        return 1
    return -1

def lf_neg_waste_boredom_net(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    neg = ["waste of time", "wasted my time", "wasted two hours", "a waste", "bored", "boring", "fell asleep", "walked out", "turned it off", "regret", "cheated", "dragged", "painfully", "painful to watch", "tedious", "too long", "slog", "unfunny", "not funny", "stupid", "annoying", "lifeless", "pointless", "couldn't wait"]
    pos = ["loved", "enjoyed", "brilliant", "excellent", "masterpiece", "wonderful", "great", "superb", "delightful", "favorite", "recommend", "enjoyable", "best", "fun"]
    cnt_n = 0
    for w in neg:
        cnt_n += len(re.findall(re.escape(w), t))
    cnt_p = 0
    for w in pos:
        cnt_p += len(re.findall(re.escape(w), t))
    if cnt_n >= 3 and cnt_n - cnt_p >= 2:
        return 0
    return -1

def lf_neg_defect_phrase_net(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    defects = ["bad acting", "poor acting", "wooden", "overact", "over the top", "bad script", "weak script", "poor script", "bad writing", "poorly written", "badly written", "bad direction", "poorly directed", "plot holes", "no plot", "no story", "lack of", "falls flat", "fell flat", "doesn't work", "does not work", "didn't work", "no chemistry", "one dimensional", "one-dimensional", "cardboard", "cliched", "formulaic", "contrived", "dragged on", "tedious", "unfunny", "not funny"]
    praise = ["masterpiece", "brilliant", "excellent", "wonderful", "superb", "loved", "great film", "highly recommend", "must see", "best"]
    cnt_d = 0
    for w in defects:
        cnt_d += len(re.findall(re.escape(w), t))
    cnt_p = 0
    for w in praise:
        cnt_p += len(re.findall(re.escape(w), t))
    if cnt_d >= 3 and cnt_d - cnt_p >= 2 and cnt_p <= 2:
        return 0
    return -1

def lf_pos_craft_praise_net(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 250:
        return -1
    pos = ["masterpiece", "brilliant", "superb", "wonderful", "excellent", "outstanding", "remarkable", "compelling", "gripping", "fascinating", "memorable", "stunning", "delightful", "terrific", "magnificent", "impressive", "captivating", "engaging", "charming", "flawless", "beautifully", "splendid", "enjoyable", "refreshing"]
    neg = ["boring", "dull", "tedious", "predictable", "pointless", "laughable", "annoying", "disappointing", "terrible", "awful", "horrible", "dreadful", "waste", "poor", "weak", "stupid", "ridiculous", "mess", "worst", "unwatchable"]
    tail_start = int(n * 0.62)
    pc = tp = nc = tn = 0
    for w in pos:
        for m in re.finditer(r"\b" + w, t):
            pre = t[max(0, m.start() - 10):m.start()]
            if pre.endswith("not ") or pre.endswith("n't ") or pre.endswith("never ") or pre.endswith("no "):
                nc += 1
                if m.start() >= tail_start:
                    tn += 1
            else:
                pc += 1
                if m.start() >= tail_start:
                    tp += 1
    for w in neg:
        for m in re.finditer(r"\b" + w, t):
            pre = t[max(0, m.start() - 10):m.start()]
            if pre.endswith("not ") or pre.endswith("n't ") or pre.endswith("never "):
                pc += 1
                if m.start() >= tail_start:
                    tp += 1
            else:
                nc += 1
                if m.start() >= tail_start:
                    tn += 1
    if pc >= 3 and (pc + 2 * tp) - (nc + 2 * tn) >= 4:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_netpolarity_tail, lf_neg_netpolarity_tail, lf_contrast_last_clause, lf_neg_skip_verdict, lf_pos_strong_endorse, lf_pos_charm_delight, lf_neg_avoid_imperative, lf_neg_craft_defect_net, lf_neg_narrative_flaws_tail, lf_pos_mixed_tail_verdict, lf_neg_waste_boredom_net, lf_neg_defect_phrase_net, lf_pos_craft_praise_net]
