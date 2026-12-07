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
        r"\b((?:not|never|hardly|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b"
    )
    neg = ["waste of time","waste","awful","terrible","horrible","dreadful","boring","disappointing","not worth","worst","lame","stupid","pointless","confusing","poorly","badly","mediocre","annoying","unwatchable","shame"]
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        cut = int(len(text) * 0.5)
        tail = text[cut:]
        negscore = sum(tail.count(w) for w in neg)
        if negscore >= 2:
            return ABSTAIN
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




def lf_contrast_tail_verdict(text):
    import re
    pos = ['excellent', 'brilliant', 'great', 'wonderful', 'superb', 'enjoyable', 'entertaining', 'compelling', 'recommend', 'best', 'loved', 'love', 'fun', 'beautiful', 'impressive', 'solid', 'charming', 'delightful', 'worth', 'enjoyed']
    neg = ['boring', 'dull', 'bad', 'terrible', 'awful', 'disappointing', 'waste', 'poor', 'weak', 'mess', 'lame', 'stupid', 'predictable', 'mediocre', 'annoying', 'tedious', 'worst', 'forgettable', 'flat', 'fails', 'avoid', 'unconvincing']
    t = ' ' + text.lower() + ' '
    mark = -1
    for w in ['but', 'however', 'though', 'although', 'unfortunately', 'that said', 'all in all', 'overall', 'in the end']:
        for m in re.finditer(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', t):
            if m.start() > mark:
                mark = m.start()
    if mark < 0 or mark > len(t) * 0.92:
        return -1
    seg = t[mark:]
    p = 0
    q = 0
    for w in pos:
        p += len(re.findall(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', seg))
    for w in neg:
        q += len(re.findall(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', seg))
    if q - p >= 1:
        return 0
    if p - q >= 2:
        return 1
    return -1

def lf_neg_verdict_lexicon(text):
    import re
    negs = ['disappointing', 'disappointment', 'boring', 'tedious', 'waste of time', 'waste of', 'not worth', 'poorly made', 'badly made', 'amateurish', 'unwatchable', 'fell flat', 'falls flat', 'fails to', 'not funny', 'not scary', 'not convincing', 'bad acting', 'poor acting', 'lame', 'pointless', 'cliched', 'mediocre', 'forgettable', 'a mess', 'nonsense', 'skip it', 'avoid this', 'do not bother', 'regret watching', 'hard to sit through', 'worst']
    t = ' ' + text.lower() + ' '
    tail = int(len(t) * 0.6)
    score = 0
    clues = 0
    for w in negs:
        for m in re.finditer(re.escape(w), t):
            i = m.start()
            pre = t[max(0, i - 20):i]
            wgt = 2 if i >= tail else 1
            if w in ('not worth', 'not funny', 'not scary', 'not convincing', 'do not bother'):
                score += wgt
            elif ' not ' in pre or ' no ' in pre or 'never' in pre or 'n t ' in pre:
                score -= wgt
            else:
                score += wgt
            clues += 1
    if clues >= 2 and score >= 2:
        return 0
    return -1

def lf_net_polarity_tail_weight(text):
    import re
    pos = ['excellent', 'brilliant', 'wonderful', 'superb', 'outstanding', 'masterpiece', 'beautifully', 'compelling', 'riveting', 'memorable', 'fascinating', 'delightful', 'charming', 'impressive', 'remarkable', 'enjoyable', 'terrific', 'marvelous', 'captivating', 'heartwarming', 'entertaining', 'gripping', 'touching', 'refreshing', 'satisfying']
    neg = ['awful', 'terrible', 'boring', 'dull', 'disappointing', 'disappointed', 'waste', 'poorly', 'badly', 'lame', 'tedious', 'ridiculous', 'dreadful', 'horrible', 'worst', 'stupid', 'pointless', 'contrived', 'predictable', 'uninspired', 'pathetic', 'painful', 'bland', 'cheesy', 'dumb', 'incoherent', 'nonsense', 'annoying', 'amateurish', 'wooden', 'mediocre', 'forgettable']
    t = ' ' + text.lower() + ' '
    tail = int(len(t) * 0.65)
    score = 0
    clues = 0
    for w in pos:
        for m in re.finditer(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', t):
            i = m.start()
            pre = t[max(0, i - 22):i]
            wgt = 2 if i >= tail else 1
            if ' not ' in pre or ' never ' in pre or ' no ' in pre or 'n t ' in pre or 'hardly' in pre or 'barely' in pre:
                score -= wgt
            else:
                score += wgt
            clues += 1
    for w in neg:
        for m in re.finditer(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', t):
            i = m.start()
            pre = t[max(0, i - 22):i]
            wgt = 2 if i >= tail else 1
            if ' not ' in pre or ' never ' in pre or ' no ' in pre or 'n t ' in pre:
                score += wgt
            else:
                score -= wgt
            clues += 1
    if clues < 3:
        return -1
    if score >= 5:
        return 1
    if score <= -5:
        return 0
    return -1

def lf_pos_affection_rewatch(text):
    import re
    phrases = ['loved it', 'loved this', 'loved every', 'i loved', 'my favorite', 'my favourite', 'one of the best', 'enjoyed every', 'really enjoyed', 'thoroughly enjoyed', 'never get tired of', 'over and over', 'a must see', 'must see', 'two thumbs up', 'still holds up', 'a joy to watch', 'well worth', 'worth watching', 'highly recommend', 'a real gem', 'hidden gem', 'top notch', 'beautifully shot', 'great fun', 'so much fun']
    t = ' ' + text.lower() + ' '
    tail = int(len(t) * 0.6)
    score = 0
    for p_ in phrases:
        for m in re.finditer(re.escape(p_), t):
            i = m.start()
            pre = t[max(0, i - 18):i]
            wgt = 2 if i >= tail else 1
            if ' not ' in pre or ' no ' in pre or ' never ' in pre or 'n t ' in pre:
                score -= wgt
            else:
                score += wgt
    if score >= 3:
        return 1
    return -1



def lf_pos_quality_praise_guard(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.6)
    tail = t[cut:]
    praise = ["masterpiece","brilliant","superb","excellent","outstanding","wonderful","magnificent","marvelous","splendid","exceptional","remarkable","beautifully","superbly","flawlessly","a gem","a classic","a triumph","top notch","first rate","well crafted","finely crafted","well acted","great acting","brilliant performance","powerful performance","mesmerizing","captivating","engrossing","delightful","heartwarming","poignant","breathtaking","stunning"]
    bad = ["worst","terrible","awful","dreadful","garbage","trash","unwatchable","horrible","atrocious","pathetic","abysmal"]
    p = 0
    for w in praise:
        p += t.count(w)
        p -= len(re.findall(r"(?:not|never|hardly|barely|far from|anything but)\\s+(?:\\w+\\s+){0,2}" + re.escape(w), t))
    nb = 0
    for w in bad:
        nb += t.count(w) + tail.count(w)
    if nb >= 2:
        return -1
    if p >= 2 and nb <= 1:
        return 1
    return -1

def lf_neg_hyperbolic_dismissal(text):
    t = text.lower()
    ph = ["avoid at all costs","stay away","steer clear","don t bother","do not bother","save your money","save yourself the","waste of time","waste of money","waste of two hours","not worth the","don t waste","do not waste","turned it off","turn it off","couldn t finish","could not finish","walked out","money back","do not be deceived","don t be fooled","avoid this","skip this one","skip it","one to avoid","worst film","worst movie","worst ever","worst i have ever seen","a complete mess","utter garbage","total garbage"]
    guard = ["masterpiece","one of the best","highly recommended","must see","worth watching"]
    hits = 0
    for p in ph:
        if p in t:
            hits += 1
    if hits < 1:
        return -1
    for w in guard:
        if w in t:
            return -1
    return 0

def lf_neg_boredom_dull_lexicon(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.6)
    tail = t[cut:]
    bore = ["boring","bored","dull","tedious","slow paced","slow pace","very slow","too slow","drags","dragged","dragging","put you to sleep","put me to sleep","cure for insomnia","fell asleep","checking my watch","checked my watch","nothing happens","goes nowhere","no plot","plotless","repetitive"]
    fun = ["entertaining","enjoyable","gripping","engaging","exciting","hilarious","charming","delightful"]
    pos = ["great","excellent","wonderful","brilliant","masterpiece","enjoyed","loved","best","recommend","worth seeing","worth watching","good film","good movie","classic","fantastic","superb"]
    b = 0
    tb = 0
    f = 0
    for w in bore:
        b += t.count(w)
        tb += tail.count(w)
    for w in fun:
        f += t.count(w)
    for w in ["never boring","not boring","anything but boring","far from boring","never dull","not dull","never a dull moment","not too boring","never tedious","not tedious"]:
        if w in t:
            b -= 3
    hedged = len(re.findall(r"(?:slightly|a bit|a little|somewhat|occasionally|at times|minor|mildly|sort of|kind of)\s+(?:\w+\s+){0,2}(?:bored|boring|dull|tedious|slow)", t))
    b -= hedged
    for w in pos:
        f += 2 * t.count(w)
    score = b + tb
    if score >= 2 and f <= score:
        return 0
    return -1

def lf_pos_rewatch_endorse_phrase(text):
    t = text.lower()
    ph = ["watch it again","watch this again","watching it again","watched it again","watch it over and over","seen it several times","seen it many times","seen it multiple times","seen it countless times","own the dvd","bought the dvd","own it on dvd","glad i watched","glad i saw","worth every minute","worth my time","worth your time","never get tired of","never gets old","stands the test of time","still holds up","a joy to watch","can t recommend it enough","cannot recommend it enough","two thumbs up","10 out of 10","10/10"]
    bad = ["worst","waste of time","avoid","not worth","do not bother","don t bother","terrible","awful"]
    hits = 0
    for p in ph:
        if p in t:
            hits += 1
    if hits < 1:
        return -1
    for w in bad:
        if w in t:
            return -1
    return 1

def lf_pos_net_tail_positive(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    pos = ["masterpiece","brilliant","superb","excellent","wonderful","terrific","delightful","fascinating","compelling","captivating","charming","impressive","remarkable","beautifully","superbly","flawless","gem","must see","worth watching","highly recommended","well acted","great fun","loved it","enjoyed it","a joy","top notch","finely crafted","holds up","entertaining"]
    neg = ["boring","dull","tedious","awful","terrible","dreadful","lousy","mediocre","predictable","pointless","annoying","stupid","lame","cheap","waste","disappointing","poorly","badly","wooden","amateurish","forgettable","unwatchable","worst","mess"]
    ps = 0
    ts = 0
    ns = 0
    nt = 0
    for w in pos:
        ps += t.count(w)
        ts += tail.count(w)
    for w in neg:
        ns += t.count(w)
        nt += tail.count(w)
    for w in pos:
        ps -= len(re.findall(r"(?:not|never|hardly|barely|isn t|wasn t|doesn t|far from|anything but)\\s+(?:\\w+\\s+){0,2}" + re.escape(w), t))
    score = ps + ts - (ns + nt)
    if ps >= 3 and score >= 3 and ns <= ps - 2:
        return 1
    return -1



def lf_neg_craft_critique_balance(text):
    t = text.lower()
    if len(t) < 250:
        return -1
    neg = ['bad acting', 'wooden acting', 'terrible acting', 'awful acting', 'poor acting', 'bad script', 'poor script', 'weak script', 'bad writing', 'poor writing', 'lazy writing', 'plot holes', 'makes no sense', 'made no sense', 'no sense', 'poorly written', 'poorly directed', 'bad direction', 'wooden', 'unconvincing', 'implausible', 'contrived', 'cliched', 'predictable', 'shallow', 'one dimensional', 'lifeless', 'dull', 'boring', 'tedious', 'drags', 'slow paced', 'falls apart', 'fell apart', 'falls flat', 'fell flat', 'mess', 'pointless', 'stupid', 'ridiculous', 'laughable', 'amateurish', 'cheap looking']
    pos = ['great acting', 'excellent acting', 'superb', 'brilliant', 'masterpiece', 'well written', 'well made', 'well acted', 'beautifully', 'wonderful', 'loved', 'enjoyed', 'worth watching', 'recommend', 'charming', 'delightful', 'impressive', 'solid', 'compelling', 'gripping']
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    n = 0
    p = 0
    for w in neg:
        n += head.count(w) + 2 * tail.count(w)
    for w in pos:
        p += head.count(w) + 2 * tail.count(w)
    if n >= 4 and n - p >= 3:
        return 0
    return -1

def lf_pos_worthwhile_endorse_balance(text):
    t = text.lower()
    if len(t) < 250:
        return -1
    pos = ['worth watching', 'worth seeing', 'well worth', 'worth the time', 'worth a look', 'highly recommend', 'definitely recommend', 'recommend it', 'must see', 'a gem', 'hidden gem', 'pleasantly surprised', 'holds up', 'one of the best', 'really enjoyed', 'thoroughly enjoyed', 'great fun', 'loved every', 'enjoyed every', 'charming', 'delightful', 'rewarding', 'satisfying', 'entertaining', 'impressive']
    neg = ['not worth', 'waste of time', 'a waste', 'fell flat', 'falls flat', 'let down', 'letdown', 'disappoint', 'boring', 'dull', 'predictable', 'poorly', 'wooden', 'plot holes', 'ridiculous', 'annoying', 'forgettable', 'lame', 'tedious', 'pointless', 'don t recommend', 'wouldn t recommend', 'not recommend', 'don t bother', 'skip it', 'avoid this']
    cut = int(len(t) * 0.68)
    head = t[:cut]
    tail = t[cut:]
    p = 0
    n = 0
    for w in pos:
        p += head.count(w) + 2 * tail.count(w)
    for w in neg:
        n += head.count(w) + 2 * tail.count(w)
    if p >= 3 and p - n >= 2:
        return 1
    return -1

def lf_pos_emotional_endorse_pattern(text):
    import re
    t = text.lower().replace(chr(39), ' ').replace(chr(8217), ' ')
    if len(t) < 150:
        return -1
    if re.search(r'\b(not|never|wouldn t|would not|don t|do not|didn t|did not|can t|cannot)\s+(really\s+)?(recommend|enjoy|like|love)\b', t):
        return -1
    pats = [
        r'\bi (really |absolutely |truly |so )?(loved|enjoyed|liked) (this|it)\b',
        r'\bi (highly |strongly )?recommend\b',
        r'\bone of my (all time )?favou?rites?\b',
        r'\byou (will|won t) (not )?be disappointed\b',
        r'\bdo yourself a favou?r\b',
        r'\bdon t miss (this|it)\b',
        r'\bworth (every|the) (minute|time)\b',
        r'\bhad a (great|good|fun) time\b',
        r'\bwatch (it|this) again\b'
    ]
    hits = sum(1 for p in pats if re.search(p, t))
    if hits >= 2:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_contrast_tail_verdict, lf_neg_verdict_lexicon, lf_net_polarity_tail_weight, lf_pos_affection_rewatch, lf_pos_quality_praise_guard, lf_neg_hyperbolic_dismissal, lf_neg_boredom_dull_lexicon, lf_pos_rewatch_endorse_phrase, lf_pos_net_tail_positive, lf_neg_craft_critique_balance, lf_pos_worthwhile_endorse_balance, lf_pos_emotional_endorse_pattern]
