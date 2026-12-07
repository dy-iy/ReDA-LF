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
    t = ' ' + text.lower().replace(chr(8217), chr(39)).replace('-', ' ') + ' '
    strong = r'\b(highly recommend|must see|one of the best (movies|films))\b'
    weak = r'\bworth (watching|seeing)\b'
    bad_local = r'\b(if|whether|unless|depending|not sure|don t know|do not know|only thing|could have|would have|might be|may be|not really|not worth|hardly|never|nothing|worst|waste|awful|terrible|horrible|crap|disappointing|disappointment|boring|dull|mess|pass on)\b'
    bad_global = r'\b(worst|waste|awful|terrible|horrible|crap|disappointing|disappointment|boring|dull|mess|pass on|couldn t be bothered|not worth|don t bother)\b'
    for m in re.finditer(strong, t):
        ctx = t[max(0, m.start() - 80):m.end() + 80]
        if re.search(bad_local, ctx) is None:
            return 1
    if re.search(bad_global, t) is None:
        for m in re.finditer(weak, t):
            ctx = t[max(0, m.start() - 80):m.end() + 80]
            if re.search(bad_local, ctx) is None:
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




def lf_pos_net_polarity(text):
    import re
    words = re.findall(r"[a-z]+", text.lower())
    if len(words) < 45:
        return -1
    pos = set(["excellent","wonderful","amazing","brilliant","superb","perfect","masterpiece","enjoyed","enjoyable","enjoy","loved","love","best","charming","delightful","impressive","beautiful","touching","favorite","recommend","clever","engaging","entertaining","hilarious","gem","outstanding","memorable","refreshing","fun","solid"])
    neg = set(["bad","worst","awful","boring","stupid","waste","terrible","horrible","dull","pointless","lame","disappointing","disappointed","predictable","annoying","mess","weak","pathetic","cheesy","tedious","worthless","poor","ridiculous","crap"])
    cut = int(len(words) * 0.65)
    ps = 0
    ns = 0
    for i, w in enumerate(words):
        wt = 2 if i >= cut else 1
        if w in pos:
            ps += wt
        elif w in neg:
            ns += wt
    if ps + ns < 4:
        return -1
    if ps - ns >= 3 and ps >= 2 * ns and ps >= 4:
        return 1
    return -1

def lf_neg_net_polarity(text):
    import re
    words = re.findall(r"[a-z]+", text.lower())
    if len(words) < 45:
        return -1
    neg = set(["bad","badly","worst","worse","awful","boring","bored","stupid","waste","wasted","terrible","horrible","ridiculous","crap","dull","pointless","lame","disappointing","disappointed","predictable","annoying","mess","fails","failed","failure","weak","painful","pathetic","cheesy","nonsense","poorly","poor","tedious","worthless","unwatchable","laughable","cliche","cliched","forgettable","mediocre"])
    pos = set(["good","great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyed","enjoyable","enjoy","love","loved","loves","best","charming","delightful","impressive","solid","beautiful","touching","favorite","recommend","clever","engaging","entertaining","hilarious","gem","memorable","outstanding"])
    cut = int(len(words) * 0.65)
    ns = 0
    ps = 0
    for i, w in enumerate(words):
        wt = 2 if i >= cut else 1
        if w in neg:
            ns += wt
        elif w in pos:
            ps += wt
    if ns + ps < 4:
        return -1
    if ns - ps >= 3 and ns >= 2 * ps:
        return 0
    return -1

def lf_pos_verdict_phrase(text):
    import re
    t = " " + re.sub(r"[^a-z0-9]+", " ", text.lower()) + " "
    phrases = ["highly recommend","strongly recommend","two thumbs up","blew me away","a must see","must see","must watch","loved it","love this movie","love this film","a masterpiece","don t miss it","do not miss","one of the best","one of my favorite","one of my favourites","a joy to watch","worth every minute","did not disappoint","didn t disappoint","never disappoints","a real gem","an absolute gem","well worth watching"]
    for p in phrases:
        start = 0
        while True:
            i = t.find(p, start)
            if i == -1:
                break
            pre = t[max(0, i - 12):i]
            if "not" in pre or "never" in pre or "n t" in pre:
                start = i + 1
                continue
            return 1
    return -1

def lf_neg_verdict_phrase(text):
    import re
    t = " " + re.sub(r"[^a-z0-9]+", " ", text.lower()) + " "
    phrases = ["waste of time","waste of money","waste of two hours","complete waste","total waste","not worth watching","not worth your time","not worth the time","not worth a look","worst movie","worst film","one of the worst","save your money","don t waste","do not waste","stay away from","avoid this","don t bother","do not bother","wouldn t recommend","cannot recommend","can t recommend","utterly unwatchable"]
    for p in phrases:
        if p not in t:
            continue
        if p in ("worst movie", "worst film") and ("not the worst" in t or "isn t the worst" in t):
            continue
        return 0
    return -1

def lf_contrast_tail_negative(text):
    import re
    words = re.findall(r"[a-z]+", text.lower())
    n = len(words)
    if n < 50:
        return -1
    marks = set(["but","however","unfortunately","though","although","yet","sadly","regrettably"])
    idx = -1
    for i in range(n - 1, -1, -1):
        if words[i] in marks:
            idx = i
            break
    if idx < 0 or idx < int(n * 0.4):
        return -1
    neg = set(["bad","worst","awful","boring","stupid","waste","terrible","horrible","ridiculous","crap","dull","pointless","lame","disappointing","disappointed","predictable","annoying","mess","fails","failed","weak","pathetic","cheesy","nonsense","tedious","worthless","unwatchable","poorly"])
    pos = set(["good","great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyed","love","loved","best","charming","delightful","impressive","beautiful","touching","favorite","recommend","clever","engaging","entertaining","hilarious"])
    ns = 0
    ps = 0
    for w in words[idx + 1:]:
        if w in neg:
            ns += 1
        elif w in pos:
            ps += 1
    if ns >= 2 and ns >= ps + 2:
        return 0
    return -1



def lf_neg_tail_verdict_lex(text):
    t = ' ' + text.lower().replace(chr(39), ' ').replace('-', ' ') + ' '
    n = len(t)
    tail = t[int(n * 0.55):]
    neg = ['waste of time', 'waste of money', 'not worth', 'don t bother', 'do not bother', 'skip it', 'avoid this', 'avoid it', 'falls flat', 'fell flat', 'a mess', 'complete mess', 'disappointing', 'disappointment', 'pointless', 'tedious', 'dull', 'boring', 'forgettable', 'poorly written', 'bad acting', 'wooden', 'lame', 'mediocre', 'a chore', 'couldn t wait', 'wanted my money back', 'not funny', 'not scary', 'fails to', 'let down', 'underwhelming', 'cliched', 'predictable', 'annoying', 'stupid', 'ridiculous', 'too long', 'dragged']
    pos = ['highly recommend', 'must see', 'worth watching', 'worth your time', 'a gem', 'masterpiece', 'loved it', 'great fun', 'one of the best', 'well worth', 'don t miss', 'really enjoyed', 'brilliant', 'excellent', 'wonderful', 'amazing', 'delightful', 'charming', 'superb', 'entertaining']
    neg_hits = sum(1 for p in neg if p in t)
    pos_hits = sum(1 for p in pos if p in t)
    tail_neg = sum(1 for p in neg if p in tail)
    tail_pos = sum(1 for p in pos if p in tail)
    score = 2 * (tail_neg - tail_pos) + (neg_hits - pos_hits)
    if neg_hits >= 2 and tail_neg >= 1 and score >= 3:
        return 0
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = ' ' + text.lower().replace(chr(39), ' ').replace('-', ' ') + ' '
    pats = [
        r'\bnot worth (the |a )?(time|watching|renting|effort)\b',
        r'\bwaste of (my |the |a )?(time|money|movie|film)\b',
        r'\b(don t|do not) (bother|waste)\b',
        r'\b(avoid|skip) (this|it)\b',
        r'\bcouldn t (even )?(finish|stand|sit through)\b',
        r'\bi want(ed)? my (money|time) back\b',
        r'\bwish i (hadn t|had not) (watched|seen|rented|bothered)\b',
        r'\bno redeeming (qualities|value)\b',
        r'\bfell asleep\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_tail_verdict_lex(text):
    t = ' ' + text.lower().replace(chr(39), ' ').replace('-', ' ') + ' '
    n = len(t)
    tail = t[int(n * 0.55):]
    pos = ['highly recommend', 'must see', 'worth watching', 'worth your time', 'worth a look', 'a gem', 'hidden gem', 'masterpiece', 'one of the best', 'one of my favorite', 'loved it', 'loved this', 'great fun', 'really enjoyed', 'thoroughly enjoyed', 'well worth', 'don t miss', 'pleasantly surprised', 'better than expected', 'still holds up', 'held up well', 'check it out', 'give it a watch', 'won t be disappointed', 'recommend it', 'a joy to watch', 'beautifully made', 'superb', 'brilliant', 'excellent', 'wonderful', 'amazing', 'delightful', 'charming', 'entertaining', 'gripping', 'compelling']
    neg = ['waste of time', 'not worth', 'don t bother', 'avoid this', 'skip it', 'falls flat', 'disappointing', 'pointless', 'tedious', 'dull', 'boring', 'forgettable', 'bad acting', 'poorly written', 'a mess', 'lame', 'mediocre', 'not funny', 'not scary', 'fails', 'annoying', 'stupid']
    pos_hits = sum(1 for p in pos if p in t)
    neg_hits = sum(1 for p in neg if p in t)
    tail_pos = sum(1 for p in pos if p in tail)
    tail_neg = sum(1 for p in neg if p in tail)
    score = 2 * (tail_pos - tail_neg) + (pos_hits - neg_hits)
    if pos_hits >= 2 and tail_pos >= 1 and score >= 3:
        return 1
    return -1

def lf_neg_critique_density_lex(text):
    t = ' ' + text.lower().replace(chr(39), ' ').replace('-', ' ') + ' '
    neg = ['boring', 'dull', 'tedious', 'too slow', 'slow paced', 'dragged', 'predictable', 'cliched', 'cliche', 'formulaic', 'unfunny', 'not funny', 'not scary', 'lacks', 'weak script', 'weak plot', 'weak story', 'bad script', 'bad dialogue', 'cheesy', 'stupid', 'ridiculous', 'annoying', 'pointless', 'forgettable', 'mediocre', 'lame', 'a mess', 'falls apart', 'doesn t work', 'didn t work', 'no plot', 'plot holes', 'badly acted', 'poor acting', 'amateurish']
    pos = ['entertaining', 'engaging', 'gripping', 'compelling', 'charming', 'delightful', 'heartwarming', 'hilarious', 'exciting', 'thrilling', 'refreshing', 'fun to watch', 'great fun', ' fun ', 'enjoyable', 'well acted', 'great acting', 'solid performances', 'beautifully', 'stunning', 'atmospheric', 'clever', 'smart', 'witty', 'touching', 'memorable', 'a classic', 'masterpiece', 'excellent', 'brilliant', 'wonderful', 'superb', 'amazing']
    neg_hits = sum(1 for p in neg if p in t)
    pos_hits = sum(1 for p in pos if p in t)
    if neg_hits >= 3 and (neg_hits - pos_hits) >= 2:
        return 0
    return -1

def lf_pos_endorsement_pattern(text):
    import re
    t = ' ' + text.lower().replace(chr(39), ' ').replace('-', ' ') + ' '
    if 'not worth' in t:
        return -1
    strong = [
        r'\bhighly recommend(ed)?\b',
        r'\bmust see\b',
        r'\bone of the (best|greatest|finest)\b',
        r'\b(can t|cannot) recommend (it )?enough\b',
        r'\bpleasantly surprised\b',
        r'\bbetter than (i )?expected\b',
        r'\bwon t be disappointed\b'
    ]
    weak = [
        r'\bworth (a )?(watch|watching|seeing|renting|your time|the time)\b',
        r'\b(loved|really enjoyed|thoroughly enjoyed) (it|this|every minute)\b',
        r'\bheld up (well|nicely)\b',
        r'\bcheck (it|this) out\b',
        r'\bdon t miss (it|this)\b',
        r'\bgive it a (watch|try|chance)\b'
    ]
    for p in strong:
        if re.search(p, t):
            return 1
    for p in weak:
        m = re.search(p, t)
        if not m:
            continue
        before = t[max(0, m.start() - 45):m.start()]
        after = t[m.end():m.end() + 45]
        if re.search(r'\b(if|probably|maybe|might|not sure|don t know|wonder)\b', before):
            continue
        if re.search(r'\bbut\b', before) or re.search(r'\bbut\b', after):
            continue
        return 1
    return -1



def lf_pos_craft_praise_lex(text):
    import re
    t = text.lower()
    pos = ["excellent","outstanding","superb","brilliant","masterful","remarkable","wonderful","amazing","terrific","fantastic","impressive","memorable","compelling","captivating","touching","moving","beautiful","powerful","well crafted","well made","well written","well acted","great acting","strong performance","believable","charming","delightful","entertaining","enjoyable","engaging","riveting","gripping","fascinating","satisfying","witty","heartfelt"]
    neg = ["boring","dull","awful","terrible","bad","poor","weak","disappointing","pointless","lame","stupid","messy","cheesy","predictable","annoying","wooden","unfunny"]
    score = 0
    hits = 0
    for w in pos:
        n = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        score += n
        hits += n
    for w in neg:
        score -= len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.62):]
    for w in pos:
        score += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    for w in neg:
        score -= len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    if hits >= 3 and score >= 3:
        return 1
    return -1

def lf_neg_craft_pacing_lex(text):
    import re
    t = text.lower()
    neg = ["boring","bored","dull","slow","drags","dragging","predictable","pointless","incoherent","confusing","messy","wooden","cheesy","corny","cliche","cliched","ridiculous","lame","tedious","uninspired","laughable","poorly written","bad script","weak plot","plot holes","unrealistic","annoying","cringe","amateurish","bad acting","terrible acting","sloppy","senseless","nonsense","too long"]
    pos = ["entertaining","enjoyable","engaging","clever","well written","well acted","compelling","interesting","refreshing","memorable","brilliant","captivating","impressive","gripping","riveting","charming","delightful","solid","funny","fun"]
    score = 0
    hits = 0
    for w in neg:
        n = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        score -= n
        hits += n
    for w in pos:
        n = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        score += n
        hits += n
    tail = t[int(len(t) * 0.62):]
    for w in neg:
        score -= len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    for w in pos:
        score += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    if hits >= 3 and score <= -3:
        return 0
    return -1

def lf_pos_lasting_impact_lex(text):
    import re
    t = text.lower()
    t = re.sub(r'\b(not|no|isn t|wasn t)\s+(a\s+)?(masterpiece|classic|gem)\b', ' ', t)
    pos = ["loved it","loved this","one of the best","one of my favorite","one of my favourite","one of my favourites","must see","must-see","worth watching","worth your time","well worth","a fan","hidden gem","masterpiece","classic","holds up","stood the test of time","stands the test of time","heartwarming","uplifting","inspiring","moved me","made me cry","made me laugh","feel good","feel-good","a joy","stays with you","stay with you","never forget","a treat","pure entertainment","a pleasure","didn t disappoint","did not disappoint"]
    neg = ["boring","dull","awful","terrible","worst","hated","waste","disappointing","pointless","stupid","lame","forgettable"]
    score = 0
    hits = 0
    for w in pos:
        n = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        score += n
        hits += n
    for w in neg:
        score -= len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    if hits >= 2 and score >= 2:
        return 1
    return -1

def lf_pos_flawed_but_worth(text):
    import re
    t = text.lower()
    hedge = ["not perfect","not without","flawed but","despite its flaws","despite the flaws","despite its faults","has its flaws","not a masterpiece","no masterpiece","doesn t take itself too seriously","for what it is","guilty pleasure","cheesy but","so bad it s good","in a good way","still worth","still enjoyable","still fun"]
    pos = ["good","great","fun","funny","enjoyable","entertaining","loved","love","recommend","worth","best","excellent","charming","solid","amusing","delightful","works","gem","favorite","favourite","impressive","hilarious","satisfying"]
    neg = ["bad","boring","awful","terrible","worst","dull","stupid","pointless","waste","hate","hated","disappointing","lame","mess","poor","unfunny"]
    hedge_hits = 0
    for w in hedge:
        hedge_hits += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    if hedge_hits == 0:
        return -1
    score = 0
    for w in pos:
        score += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    for w in neg:
        score -= len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    if score >= 2:
        return 1
    return -1



def lf_neg_expectation_gap_lex(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 200:
        return -1
    cut = int(n * 0.65)
    body, tail = t[:cut], t[cut:]
    neg_pats = [r"could have been", r"could'?ve been", r"should have been", r"had (?:so much )?potential", r"wasted potential", r"falls flat", r"fell flat", r"fail(?:s|ed)? to (?:deliver|live up|engage|impress|entertain)", r"doesn'?t work", r"didn'?t work", r"does not work", r"not worth (?:watching|your|the)", r"missed (?:the )?(?:opportunity|mark)", r"let ?down", r"disappoint", r"underwhelm", r"mediocre", r"forgettable", r"predictable", r"cliche", r"cliched", r"half[- ]baked", r"all over the place", r"goes nowhere", r"nothing new", r"by the numbers", r"lacks? (?:depth|focus|originality|coher)", r"no chemistry", r"poorly (?:written|directed|acted|paced)", r"falls? apart", r"drags on", r"too long"]
    pos_pats = [r"worth (?:watching|seeing|your time)", r"highly recommend", r"one of the best", r"loved it", r"must see", r"great film", r"brilliant"]
    score = 0
    hits = 0
    for p in neg_pats:
        c = len(re.findall(p, body))
        ct = len(re.findall(p, tail))
        if c:
            score += c
            hits += c
        if ct:
            score += 2 * ct
            hits += ct
    pen = 0
    for p in pos_pats:
        pen += len(re.findall(p, body)) + 2 * len(re.findall(p, tail))
    score -= pen
    if hits >= 2 and score >= 2:
        return 0
    return -1

def lf_neg_regret_hostility_pattern(text):
    import re
    t = text.lower()
    if len(t) < 150:
        return -1
    guard_pos = [r"guilty pleasure", r"so bad it'?s good", r"worth (?:watching|seeing)", r"highly recommend"]
    for p in guard_pos:
        if re.search(p, t):
            return -1
    strong = [r"wish i hadn'?t", r"wish i didn'?t", r"wish i could get", r"(?:want|give me back) my (?:two |2 )?hours", r"hard to sit through", r"couldn'?t (?:even )?finish", r"turned (?:it )?off", r"fell asleep", r"hated (?:this|it|every minute)", r"what a waste", r"an insult to", r"cheated (?:out of|me)", r"waste of (?:my )?(?:time|money|life)", r"don'?t bother", r"avoid (?:this|it)", r"skip (?:this|it)"]
    weak = [r"embarrassing", r"pathetic", r"laughable", r"ridiculous", r"painful", r"unbearable", r"stupid", r"idiotic", r"awful", r"terrible", r"garbage", r"trash", r"drivel", r"nonsense", r"pointless"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    w = 0
    for p in weak:
        if re.search(p, t):
            w += 1
    if s >= 1 and w >= 1:
        return 0
    if s >= 2:
        return 0
    if w >= 4:
        return 0
    return -1

def lf_pos_emotional_praise_lex(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 200:
        return -1
    cut = int(n * 0.6)
    body, tail = t[:cut], t[cut:]
    pos_pats = [r"loved (?:it|this|every minute|the film|the movie)", r"one of (?:my|the) (?:all time )?(?:favorites?|favourite|best)", r"must[- ]see", r"highly recommend", r"worth (?:watching|seeing|your time|a look)", r"a joy to watch", r"heartwarm", r"charming", r"beautifully (?:shot|made|crafted|done|acted)", r"brilliant", r"masterpiece", r"captivat", r"stunning", r"superb", r"fantastic", r"delightful", r"touching", r"poignant", r"powerful (?:film|performance|story|ending|movie)", r"memorable", r"a treat", r"left me (?:speechless|in tears|smiling)", r"truly (?:special|moving|great)"]
    neg_pats = [r"not (?:that |so |very )?(?:good|great|moving|funny|worth)", r"n'?t (?:good|great|worth|impress)", r"boring", r"dull", r"disappoint", r"waste", r"terrible", r"awful", r"mediocre", r"forgettable", r"predictable", r"pretentious", r"overrated"]
    score = 0
    hits = 0
    for p in pos_pats:
        c = len(re.findall(p, body))
        ct = len(re.findall(p, tail))
        if c:
            score += c
            hits += c
        if ct:
            score += 2 * ct
            hits += ct
    neg = 0
    for p in neg_pats:
        neg += len(re.findall(p, body)) + len(re.findall(p, tail))
    score -= neg
    if hits >= 2 and score >= 3:
        return 1
    return -1

def lf_neg_faint_praise_structural(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    cues = [r"not (?:that|as|too|all that) bad", r"not (?:that|as) terrible", r"not the worst", r"could be worse", r"could have been worse", r"could'?ve been worse", r"(?:decent|okay|ok|fine|alright|passable|watchable)[^.]{0,40}but", r"started (?:out )?(?:well|great|okay|fine|promising)", r"had (?:its|some) (?:good )?moments", r"not without its (?:moments|charms|merits)", r"marginally (?:entertaining|amusing|funny|better|interesting)", r"(?:wanted|tried|expected) to (?:like|enjoy) (?:this|it)"]
    outcome = [r"disappoint", r"boring", r"dull", r"tedious", r"waste", r"mess", r"cheated", r"embarrass", r"falls? flat", r"fails?", r"forgettable", r"mediocre", r"not worth", r"skip", r"avoid"]
    strong_pos = [r"worth (?:watching|seeing|a look)", r"highly recommend", r"one of the best", r"must see", r"loved (?:it|this)", r"a great (?:film|movie)"]
    for p in strong_pos:
        if re.search(p, t):
            return -1
    hits = 0
    for p in cues:
        if re.search(p, t):
            hits += 1
    oh = 0
    for p in outcome:
        if re.search(p, t):
            oh += 1
    if hits >= 2 and oh >= 1:
        return 0
    if hits >= 3 and oh >= 2:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_polarity, lf_neg_net_polarity, lf_pos_verdict_phrase, lf_neg_verdict_phrase, lf_contrast_tail_negative, lf_neg_tail_verdict_lex, lf_neg_dismissal_pattern, lf_pos_tail_verdict_lex, lf_neg_critique_density_lex, lf_pos_endorsement_pattern, lf_pos_craft_praise_lex, lf_neg_craft_pacing_lex, lf_pos_lasting_impact_lex, lf_pos_flawed_but_worth, lf_neg_expectation_gap_lex, lf_neg_regret_hostility_pattern, lf_pos_emotional_praise_lex, lf_neg_faint_praise_structural]
