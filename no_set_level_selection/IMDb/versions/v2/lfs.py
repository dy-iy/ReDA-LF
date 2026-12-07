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

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_polarity, lf_neg_net_polarity, lf_pos_verdict_phrase, lf_neg_verdict_phrase, lf_contrast_tail_negative]
