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




def lf_pos_lexicon_balance(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    if re.search(r'\b(?:not worth|wouldnt recommend|would not recommend|dont recommend|do not recommend|avoid this|save your (?:money|time)|skip it|waste of time|fell asleep)\b', t):
        return -1
    pos = ['great','excellent','wonderful','brilliant','amazing','enjoyable','entertaining','superb','beautiful','clever','impressive','recommend','favorite','perfect','funny','hilarious','charming','delightful','gripping','compelling','love','loved','enjoyed','best','good','solid','refreshing','satisfying','memorable','stellar','worthwhile','worth']
    neg = ['worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','predictable','cliched','cliche','poorly','badly','wooden','unfunny','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful']
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 80:
        return -1
    pos_score = 0
    neg_score = 0
    pos_hits = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.65 * n) else 1
        prev = words[max(0, i - 3):i]
        negated = any(x in ('not','never','no','hardly','without','cant','dont','didnt','wouldnt') for x in prev)
        if w in pos and not negated:
            pos_score += weight
            pos_hits += 1
        elif w in neg and not negated:
            neg_score += weight
            neg_hits += 1
    tail = t[-300:]
    tail_pos = any(x in tail for x in ['worth','recommend','enjoy','love','good','great','fun','well','better','pleasant','surprise','satisfying','memorable'])
    if pos_hits >= 4 and pos_score - neg_score >= 5 and (neg_hits == 0 or tail_pos):
        return 1
    return -1

def lf_neg_lexicon_balance(text):
    import re
    t = text.lower().replace("’", "'")
    neg = ["worst","awful","terrible","horrible","boring","dull","stupid","ridiculous","waste","crap","garbage","mess","lame","tedious","disappointing","predictable","cliched","cliche","poorly","badly","wooden","unfunny","annoying","pointless","nonsense","mediocre","contrived","embarrassing","dreadful","painful","sloppy","derivative","forgettable","unbearable","idiotic"]
    pos = ["great","excellent","wonderful","brilliant","amazing","enjoyable","entertaining","superb","beautiful","clever","impressive","recommend","favorite","perfect","funny","hilarious","charming","delightful","gripping","compelling","love","loved","enjoyed","best","good"]
    words = re.findall(r"[a-z']+", t)
    n = len(words)
    if n < 80:
        return -1
    neg_score = 0
    pos_score = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        tail = 2 if i >= int(0.65 * n) else 1
        if w in neg:
            neg_score += tail
            neg_hits += 1
        elif w in pos:
            pos_score += tail
    if neg_hits >= 3 and neg_score - pos_score >= 4:
        return 0
    return -1

def lf_neg_verdict_imperative(text):
    import re
    t = text.lower().replace("’", "'")
    pats = [
        r"\b(?:do yourself a favor and )?(?:don'?t|do not) (?:waste|bother|rent|watch|buy|see)\b",
        r"\bavoid (?:this|it|the film|the movie)\b",
        r"\bsave your (?:money|time)\b",
        r"\bstay away\b",
        r"\bskip (?:this|it)\b",
        r"\bgive (?:it|this) a miss\b",
        r"\bnot worth (?:the |your )?(?:time|money|watching|seeing|it)\b",
        r"\b(?:can'?t|cannot|wouldn'?t|would not) recommend\b",
    ]
    cutoff = int(0.5 * len(t))
    for p in pats:
        for m in re.finditer(p, t):
            if m.start() < cutoff:
                continue
            if "recommend" in m.group(0) and "enough" in t[m.end():m.end() + 25]:
                continue
            return 0
    return -1

def lf_neg_critique_cluster(text):
    import re
    t = text.lower().replace("’", "'")
    terms = ["bad acting","wooden","poorly written","poorly directed","bad script","plot holes","predictable","cliched","cliche","contrived","nonsensical","incoherent","amateurish","overacted","unfunny","dragged","drags on","slow moving","confusing","makes no sense","no chemistry","cardboard characters","flat characters","wasted potential","badly acted","bad dialogue"]
    neg_pre = r"\b(?:not|never|hardly|no|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t|far from|anything but)"
    hits = 0
    for term in terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start() - 35):m.start()]
            if re.search(neg_pre, pre):
                continue
            hits += 1
            break
    if hits >= 2:
        return 0
    return -1

def lf_pos_praise_cluster(text):
    import re
    t = text.lower().replace("’", "'")
    praise = ["well acted","well written","well directed","well made","well shot","beautifully shot","great acting","great cast","great script","great performances","strong performances","superb performance","excellent performance","top notch","believable","convincing","engaging","charming","heartwarming","delightful","refreshing","satisfying","memorable","stunning","masterpiece","great film","great movie","good film","good movie"]
    crit = ["bad acting","wooden","poorly written","poorly directed","bad script","plot holes","boring","dull","stupid","tedious","annoying","predictable","cliched","unfunny","waste"]
    neg_pre = r"\b(?:not|never|hardly|no|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t)"
    p_hits = 0
    for ph in praise:
        for m in re.finditer(r"\b" + re.escape(ph) + r"\b", t):
            pre = t[max(0, m.start() - 30):m.start()]
            if re.search(neg_pre, pre):
                continue
            p_hits += 1
    c_hits = 0
    for ph in crit:
        c_hits += len(re.findall(r"\b" + re.escape(ph) + r"\b", t))
    if p_hits >= 2 and p_hits > c_hits:
        return 1
    return -1



def lf_neg_tail_net_verdict(text):
    import re
    t = text.lower().replace('’', chr(39))
    neg = ['worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','disappointment','predictable','cliched','cliche','poorly','badly','wooden','unfunny','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','poor','bad','worse','flat','forgettable']
    pos = ['great','excellent','wonderful','brilliant','amazing','enjoyable','entertaining','superb','beautiful','clever','impressive','recommend','favorite','perfect','funny','hilarious','charming','delightful','gripping','compelling','love','loved','enjoyed','best','good','solid','memorable']
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 60:
        return -1
    negators = {'not','never','hardly','no','cannot'}
    neg_score = 0
    pos_score = 0
    neg_hits = 0
    pos_hits = 0
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.55 * n) else 1
        if w in neg:
            neg_score += weight
            neg_hits += 1
        elif w in pos:
            pre = words[max(0, i - 3):i]
            if any(x in negators for x in pre):
                continue
            pos_score += weight
            pos_hits += 1
    if neg_hits >= 3 and neg_hits > pos_hits and neg_score - pos_score >= 5:
        return 0
    return -1

def lf_neg_potential_failure(text):
    import re
    t = text.lower().replace('’', chr(39))
    cues = ['could have been','had potential','has potential','falls apart','fell apart','let down','letdown','missed opportunity','wasted potential','not as good','nowhere near','too slow','too long','fails to','failed to','disappointed','disappointing','regret','waste of time','not worth','poorly made','bad script','bad acting','no character development','predictable','cliched','cliche']
    hits = 0
    for c in cues:
        hits += len(re.findall(r'\b' + re.escape(c) + r'\b', t))
    if hits >= 2:
        pos = ['masterpiece','excellent','wonderful','amazing','brilliant','perfect','favorite','loved','enjoyed','great film','great movie']
        p = 0
        for x in pos:
            p += t.count(x)
        if p <= hits:
            return 0
    return -1

def lf_pos_final_verdict(text):
    import re
    t = text.lower().replace('’', chr(39))
    tail = t[-400:]
    pos_pat = r'\b(?:highly recommend|definitely recommend|worth watching|worth seeing|must see|must watch|one of the best|give it a try|check it out|don.?t miss|do not miss|loved it|enjoyed it|great film|great movie|excellent film|excellent movie)\b'
    neg_pat = r'\b(?:not worth|don.?t bother|do not bother|skip this|skip it|avoid this|waste of time|waste of money|stay away|disappointed|letdown|fell flat)\b'
    if re.search(pos_pat, tail) and not re.search(neg_pat, tail):
        return 1
    return -1

def lf_neg_deterrent_phrase(text):
    import re
    t = text.lower().replace('’', chr(39))
    pats = [
        r'\b(?:don.?t|do not|wouldn.?t|won.?t|never)\s+(?:bother|waste your time|waste your money)\b',
        r'\b(?:skip|avoid|stay away from)\s+(?:this|it|the film|the movie)\b',
        r'\b(?:not|hardly)\s+worth\s+(?:watching|seeing|your time|the time|renting|buying)\b',
        r'\b(?:waste|wasted)\s+of\s+(?:time|money)\b',
        r'\b(?:couldn.?t|could not)\s+(?:wait|finish|stand)\b',
        r'\bturned\s+(?:it|this|the movie|the film)\s+off\b',
        r'\bsave\s+your\s+(?:money|time)\b'
    ]
    if re.search(r'\b(?:don.?t|do not|never)\s+skip\b', t):
        return -1
    if re.search(r'not\s+worth\s+missing\b', t):
        return -1
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_enjoyment_tail(text):
    import re
    t = text.lower().replace('’', chr(39))
    pos = ['excellent','wonderful','amazing','perfect','brilliant','powerful','enjoyed','enjoyable','entertaining','fun','funny','hilarious','charming','delightful','heartwarming','refreshing','satisfying','memorable','favorite','recommend','loved','love','great','good','best','beautiful','impressive','superb','solid','clever']
    neg = ['worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','predictable','cliched','cliche','poorly','badly','wooden','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','bad','poor','worse']
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 60:
        return -1
    negators = {'not','never','hardly','no','cannot'}
    pos_score = 0
    neg_score = 0
    pos_hits = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.6 * n) else 1
        if w in pos:
            pre = words[max(0, i - 3):i]
            if any(x in negators for x in pre):
                continue
            pos_score += weight
            pos_hits += 1
        elif w in neg:
            neg_score += weight
            neg_hits += 1
    if pos_hits >= 4 and pos_score - neg_score >= 6 and pos_score > 1.5 * neg_score:
        return 1
    return -1



def lf_pos_mixed_overall_positive(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 70:
        return -1
    guard = ['not worth','wouldnt recommend','would not recommend','dont recommend','do not recommend','avoid this','save your money','save your time','skip it','fell asleep','couldnt wait for it to end']
    for g in guard:
        if g in t:
            return -1
    pos = ['great','excellent','wonderful','brilliant','amazing','enjoyable','entertaining','superb','beautiful','clever','impressive','recommend','favorite','perfect','funny','hilarious','charming','delightful','gripping','compelling','love','loved','enjoyed','best','good','solid','refreshing','satisfying','memorable','stellar','worthwhile','worth','fun','engaging','absorbing']
    neg = ['worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','predictable','cliched','cliche','poorly','badly','wooden','unfunny','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','unconvincing','uninteresting','forgettable']
    pos_score = 0
    pos_hits = 0
    neg_score = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.6 * n) else 1
        prev6 = words[max(0, i - 6):i]
        if any(x in ('but','however','though','although','yet','still','overall','nevertheless') for x in prev6):
            weight += 1
        negated = any(x in ('not','never','no','hardly','without','cant','dont','didnt','wouldnt') for x in prev6)
        if w in pos and not negated:
            pos_score += weight
            pos_hits += 1
        elif w in neg and not negated:
            neg_score += weight
            neg_hits += 1
    phrases = ['worth watching','worth seeing','worth a look','give it a chance','give it a try','pleasant surprise','better than expected','had a good time','enjoyed it','loved it','recommend it','must see','well worth']
    for p in phrases:
        if p in t:
            pos_score += 2
            pos_hits += 1
    if pos_hits >= 4 and pos_score - neg_score >= 5:
        if neg_hits > 0:
            tail = t[-300:]
            if not any(x in tail for x in ['worth','recommend','enjoy','love','good','great','fun','well','better','pleasant','surprise','satisfying','memorable']):
                return -1
        return 1
    return -1

def lf_neg_personal_disappointment(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    patterns = [
        r'\b(?:i\s+(?:was|am)|im)\s+(?:very\s+|really\s+|quite\s+|so\s+)?(?:disappointed|bored|annoyed|frustrated)\b',
        r'\bi\s+(?:found|thought)\s+(?:it|this|the\s+(?:movie|film|show))\s+(?:very\s+|really\s+|quite\s+|so\s+)?(?:boring|dull|stupid|ridiculous|annoying|disappointing|terrible|awful|bad)\b',
        r'\bi\s+(?:didnt|did\s+not|dont|do\s+not)\s+(?:enjoy|like|care\s+for)\b',
        r'\bi\s+(?:couldnt|could\s+not)\s+(?:stand|wait\s+for\s+(?:it|the\s+\w+)\s+to\s+end)\b',
        r'\bi\s+(?:gave\s+up|fell\s+asleep|wasted\s+(?:my\s+)?time|regret\s+(?:watching|seeing))\b',
        r'\bi\s+wish\s+i\s+(?:hadnt|had\s+not)\s+(?:watched|seen|rented)\b',
        r'\bi\s+(?:expected|was\s+expecting)\s+(?:better|more)\b',
        r'\bi\s+(?:was|felt)\s+let\s+down\b',
        r'\b(?:not|wasnt|was\s+not)\s+my\s+cup\s+of\s+tea\b',
        r'\bdidnt\s+work\s+for\s+me\b'
    ]
    for p in patterns:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_net_balance_v2(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 60:
        return -1
    neg = ['bad','worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','disappointed','predictable','cliched','cliche','poorly','badly','wooden','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','unfunny','incoherent','shallow','forgettable','overlong','fails','failed','letdown','disaster','unconvincing','uninteresting','unwatchable','poor']
    pos = ['great','excellent','wonderful','brilliant','amazing','enjoyable','entertaining','superb','beautiful','clever','impressive','recommend','favorite','perfect','funny','hilarious','charming','delightful','gripping','compelling','love','loved','enjoyed','best','good','solid','refreshing','satisfying','memorable','stellar','worthwhile','worth']
    neg_score = 0
    pos_score = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.65 * n) else 1
        prev = words[max(0, i - 3):i]
        negated = any(x in ('not','never','no','hardly','without','cant','dont','didnt','wouldnt') for x in prev)
        if w in neg and not negated:
            neg_score += weight
            neg_hits += 1
        elif w in pos and not negated:
            pos_score += weight
    phrases = ['waste of time','not worth','dont bother','do not bother','wouldnt recommend','would not recommend','avoid this','save your money','save your time','fell asleep','couldnt wait for it to end','could not wait for it to end','falls apart','fell apart','let down','missed opportunity']
    for p in phrases:
        if p in t:
            neg_score += 2
            neg_hits += 1
    if neg_hits >= 4 and neg_score - pos_score >= 5:
        return 0
    return -1

def lf_neg_verdict_phrases_v2(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    patterns = [
        r'\b(?:i|we)\s+(?:would\s+)?(?:not|never)\s+recommend\b',
        r'\b(?:id|wed)\s+(?:not|never)\s+recommend\b',
        r'\b(?:do|would)\s+not\s+bother\b',
        r'\b(?:dont|do not)\s+(?:waste|bother)\b',
        r'\bnot\s+worth\s+(?:watching|seeing|your time|renting|buying)\b',
        r'\bsave\s+(?:your|the)\s+(?:money|time)\b',
        r'\b(?:avoid|skip)\s+(?:this|it|the\s+(?:movie|film|show))\b',
        r'\b(?:i|we)\s+(?:regret|wasted)\b',
        r'\bfell\s+asleep\b',
        r'\bcouldnt\s+wait\s+for\s+(?:it|the\s+\w+)\s+to\s+end\b',
        r'\b(?:overall|in the end|all in all|bottom line)[^.]{0,100}\b(?:disappointing|bad|poor|awful|terrible|boring|dull|waste|not worth)\b'
    ]
    for p in patterns:
        if re.search(p, t):
            return 0
    return -1



def lf_neg_contrast_verdict(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    words = re.findall(r'[a-z]+', t)
    if len(words) < 45:
        return -1
    tail = t[-260:]
    pos_tail = ['highly recommend','must see','worth watching','worth seeing','had a good time','really enjoyed','loved it','one of the best']
    if any(p in tail for p in pos_tail) and not any(x in tail for x in ['but','however','though','unfortunately','disappoint','waste','not enough','fails']):
        return -1
    neg_phrases = ['disappointing','disappointed','boring','dull','tedious','waste of time','not worth','falls flat','falls short','doesnt work','didnt work','couldnt wait for it to end','fell asleep','not enough','poorly made','badly written','wooden acting','makes no sense','only good part','nowhere near','too bad']
    contrast = r'\b(?:but|however|though|although|yet|unfortunately|sadly|overall|nevertheless)\b'
    hits = 0
    for m in re.finditer(contrast, t):
        window = t[m.start():m.start() + 220]
        if any(p in window for p in neg_phrases):
            hits += 1
    if hits >= 1:
        if any(p in tail for p in neg_phrases) or hits >= 2:
            return 0
    return -1

def lf_neg_disappointment_balance(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 55:
        return -1
    tail = t[-350:]
    strong_pos_tail = any(p in tail for p in ['highly recommend', 'must see', 'worth watching', 'worth seeing', 'had a good time', 'really enjoyed', 'loved it'])
    if strong_pos_tail and not any(x in tail for x in ['but', 'however', 'though', 'unfortunately', 'disappoint', 'not enough', 'fails']):
        return -1
    pos = ['great','good','excellent','wonderful','brilliant','amazing','enjoyable','entertaining','funny','fun','love','loved','enjoyed','best','worth','recommend','memorable','charming','clever','impressive','beautiful','satisfying','solid','perfect']
    neg = ['bad','worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','predictable','cliched','cliche','poorly','badly','wooden','unfunny','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','unconvincing','forgettable']
    pos_score = 0
    neg_score = 0
    pos_hits = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.6 * n) else 1
        prev = words[max(0, i - 4):i]
        negated = any(x in ('not','never','no','hardly','without','cant','dont','didnt','wouldnt','isnt','wasnt') for x in prev)
        if w in neg and not negated:
            neg_score += weight
            neg_hits += 1
        elif w in pos and not negated:
            pos_score += weight
            pos_hits += 1
        elif w in pos and negated:
            neg_score += weight
            neg_hits += 1
    for p in ['waste of time','not worth','couldnt wait for it to end','fell asleep','not enough','falls flat','doesnt work','too bad','nowhere near','only good part','makes no sense','no reason to watch','hard to sit through']:
        if p in t:
            neg_score += 3
            neg_hits += 1
    for p in ['worth watching','worth seeing','highly recommend','must see','had a good time','pleasant surprise','better than expected']:
        if p in t:
            pos_score += 2
            pos_hits += 1
    if neg_hits >= 4 and neg_score - pos_score >= 4:
        if pos_hits >= neg_hits + 4 and not any(x in tail for x in ['disappoint','waste','boring','not worth','bad','poor','fail','flat']):
            return -1
        return 0
    return -1

def lf_neg_tail_net_v3(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 70:
        return -1
    tail_start = int(0.6 * n)
    pos = ['great','good','excellent','wonderful','brilliant','amazing','enjoyable','entertaining','funny','fun','love','loved','enjoyed','best','worth','recommend','memorable','charming','clever','impressive','beautiful','satisfying','solid','perfect']
    neg = ['bad','worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','predictable','cliched','cliche','poorly','badly','wooden','unfunny','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','unconvincing','forgettable']
    pos_tail = 0
    neg_tail = 0
    pos_all = 0
    neg_all = 0
    neg_hits = 0
    for i in range(n):
        w = words[i]
        prev = words[max(0, i - 4):i]
        negated = any(x in ('not','never','no','hardly','without','cant','dont','didnt','wouldnt','isnt','wasnt') for x in prev)
        if w in neg and not negated:
            neg_all += 1
            if i >= tail_start:
                neg_tail += 1
                neg_hits += 1
        elif w in pos and not negated:
            pos_all += 1
            if i >= tail_start:
                pos_tail += 1
        elif w in pos and negated:
            neg_all += 1
            if i >= tail_start:
                neg_tail += 1
                neg_hits += 1
    tail = t[-320:]
    strong_pos = ['highly recommend','must see','worth watching','worth seeing','really enjoyed','loved it','had a good time','one of the best','give it a chance']
    if any(p in tail for p in strong_pos):
        if not any(x in tail for x in ['not ','never ','but ','however ','unfortunately','disappoint']):
            return -1
    if neg_hits >= 3 and neg_tail >= 3 and neg_tail > pos_tail and neg_all >= pos_all:
        return 0
    if any(p in tail for p in ['waste of time','not worth','couldnt wait','fell asleep','not enough','falls flat','doesnt work','too bad','nowhere near']) and neg_hits >= 2:
        return 0
    return -1

def lf_pos_understated_praise(text):
    import re
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    words = re.findall(r'[a-z]+', t)
    n = len(words)
    if n < 50:
        return -1
    tail = t[-320:]
    strong_neg_tail = ['not worth','waste of time','wouldnt recommend','do not recommend','dont recommend','avoid this','save your money','save your time','couldnt wait for it to end','fell asleep','falls flat','only good part','too bad','nowhere near']
    if any(p in tail for p in strong_neg_tail):
        if not any(p in tail for p in ['but worth','still worth','worth watching','worth seeing','recommend']):
            return -1
    pos_phrases = ['worth watching','worth seeing','worth a look','pleasant surprise','better than expected','had a good time','really enjoyed','enjoyed it','loved it','recommend it','would recommend','must see','well worth','give it a chance','fun to watch','good fun']
    neg_phrases = ['not worth','waste of time','wouldnt recommend','avoid this','save your money','fell asleep','couldnt wait','disappointing','boring','dull','tedious','poorly made','badly written','wooden acting','makes no sense','falls flat']
    pos_score = 0
    neg_score = 0
    pos_hits = 0
    for p in pos_phrases:
        if p in t:
            pos_score += 3 if p in tail else 2
            pos_hits += 1
    for p in neg_phrases:
        if p in t:
            neg_score += 2
    pos = ['excellent','wonderful','brilliant','amazing','enjoyable','entertaining','superb','beautiful','clever','impressive','recommend','favorite','perfect','funny','hilarious','charming','delightful','gripping','compelling','love','loved','enjoyed','best','good','solid','refreshing','satisfying','memorable','stellar','worthwhile','worth','fun','engaging','absorbing']
    neg = ['worst','awful','terrible','horrible','boring','dull','stupid','ridiculous','waste','crap','garbage','mess','lame','tedious','disappointing','predictable','cliched','cliche','poorly','badly','wooden','unfunny','annoying','pointless','nonsense','mediocre','contrived','embarrassing','dreadful','painful','unconvincing','uninteresting','forgettable']
    for i in range(n):
        w = words[i]
        weight = 2 if i >= int(0.65 * n) else 1
        prev = words[max(0, i - 4):i]
        negated = any(x in ('not','never','no','hardly','without','cant','dont','didnt','wouldnt','isnt','wasnt') for x in prev)
        if w in pos and not negated:
            pos_score += weight
            pos_hits += 1
        elif w in neg and not negated:
            neg_score += weight
        elif w in pos and negated:
            neg_score += weight
    if pos_score >= 8 and pos_hits >= 4 and pos_score - neg_score >= 4:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_neg_verdict_imperative, lf_neg_critique_cluster, lf_pos_praise_cluster, lf_neg_tail_net_verdict, lf_neg_potential_failure, lf_pos_final_verdict, lf_neg_deterrent_phrase, lf_pos_enjoyment_tail, lf_pos_mixed_overall_positive, lf_neg_personal_disappointment, lf_neg_net_balance_v2, lf_neg_verdict_phrases_v2, lf_neg_contrast_verdict, lf_neg_disappointment_balance, lf_neg_tail_net_v3, lf_pos_understated_praise]
