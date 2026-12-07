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

    t = text.lower().replace('’', "'")
    if re.search(r"\b(?:waste of (?:my |your |the )?(?:time|money)|worst (?:movie|film)|unwatchable|avoid (?:this|it)|pass on (?:this|it)|(?:wouldn'?t|don'?t|do not|didn'?t) recommend)\b", t):
        return ABSTAIN
    if re.search(r"recommend[^.!?]{0,40}\bto (?:no one|nobody)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:not|hardly|never)\s+(?:\w+\s+){0,2}worth\s+(?:watching|seeing)\b", t):
        return ABSTAIN
    pattern = r"\b((?:not|never|hardly|wouldn'?t|don'?t|didn'?t|can'?t)(?:\s+\w+){0,2}\s+)?(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b"
    for m in re.finditer(pattern, t):
        if m.group(1) is not None:
            continue
        pre = t[max(0, m.start() - 120):m.start()]
        if re.search(r"\bif you\b", pre) and re.search(r"\b(?:bad|awful|terrible|cheesy|worst)\b", pre):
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




def lf_contrast_tail_verdict(text):
    import re

    pos = ['excellent', 'brilliant', 'great', 'wonderful', 'superb', 'enjoyable', 'entertaining', 'compelling', 'recommend', 'best', 'loved', 'love', 'fun', 'beautiful', 'impressive', 'solid', 'charming', 'delightful', 'worth', 'enjoyed']
    neg = ['boring', 'dull', 'bad', 'terrible', 'awful', 'disappointing', 'waste', 'poor', 'weak', 'mess', 'lame', 'stupid', 'predictable', 'mediocre', 'annoying', 'tedious', 'worst', 'forgettable', 'flat', 'fails', 'avoid', 'unconvincing', 'wasted', 'wastes']
    t = ' ' + text.lower().replace('’', "'") + ' '
    neg_re = r"\b(?:not|never|no|hardly|isn'?t|wasn'?t|aren'?t|weren'?t|don'?t|doesn'?t|didn'?t|wouldn'?t|can'?t|cannot|far from|anything but)\s+(?:\w+\s+){0,2}$"
    mark = -1
    for w in ['but', 'however', 'though', 'although', 'unfortunately', 'that said', 'all in all', 'overall', 'in the end']:
        for m in re.finditer(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', t):
            if w == 'but':
                pre = t[max(0, m.start() - 14):m.start()]
                post = t[m.end():m.end() + 10]
                if re.search(r'(?:last|nothing|all|everything|anything)\s+$', pre):
                    continue
                if re.search(r'not only\s+$', pre) or re.search(r'^\s+also\b', post):
                    continue
            if m.start() > mark:
                mark = m.start()
    if mark < 0 or mark > len(t) * 0.92:
        return ABSTAIN
    seg = t[mark:]
    p = 0
    for w in pos:
        for m in re.finditer(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', seg):
            pre = seg[max(0, m.start() - 28):m.start()]
            post = seg[m.end():m.end() + 28]
            if re.search(neg_re, pre):
                continue
            if re.search(r'\bto (?:no one|nobody)\b|\bfor (?:no one|nobody)\b', post):
                continue
            p += 1
    q = 0
    for w in neg:
        for m in re.finditer(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', seg):
            pre = seg[max(0, m.start() - 28):m.start()]
            post = seg[m.end():m.end() + 28]
            if re.search(neg_re, pre):
                continue
            if re.search(r'\bto (?:no one|nobody)\b|\bfor (?:no one|nobody)\b', post):
                continue
            q += 1
    if q - p >= 1:
        return 0
    if p - q >= 2:
        return 1
    return ABSTAIN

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

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_contrast_tail_verdict, lf_neg_verdict_lexicon, lf_net_polarity_tail_weight, lf_pos_affection_rewatch]
