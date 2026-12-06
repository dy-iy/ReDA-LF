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




def lf_negative_direct_verdict(text):
    import re
    text = text.lower()
    patterns = [
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:a |an )?(?:total |complete |utter |really |just |very |so |quite )?(?:bad|terrible|awful|horrible|dreadful|boring|dull|disappointing|rubbish|garbage|trash|stupid|pointless)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:not|never) (?:even |really |very )?(?:good|interesting|entertaining|worth)\b',
        r'\b(?:this|the) (?:movie|film) (?:isn.t|wasn.t) (?:a |an )?(?:very |really |that )?(?:good|great|interesting|entertaining|worth)\b',
        r'\b(?:i|we) (?:really |absolutely |honestly )?(?:didn.t|did not|don.t|do not) (?:like|enjoy|recommend) (?:this|the) (?:movie|film)\b',
        r'\b(?:i|we) (?:really |absolutely |honestly )?(?:hated|disliked) (?:this|the) (?:movie|film|it)\b',
        r'\b(?:i|we) (?:was|were|felt) (?:very |really |so |quite )?(?:disappointed|bored) (?:by|with) (?:this|the) (?:movie|film|it)\b',
    ]
    if any(re.search(pattern, text) for pattern in patterns):
        return 0
    return ABSTAIN

def lf_positive_direct_verdict(text):
    import re
    text = text.lower()
    patterns = [
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:a |an )?(?:really |very |so |quite |just |genuinely |surprisingly |actually )?(?:good|great|excellent|wonderful|brilliant|fantastic|superb|entertaining|enjoyable|fun)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:really |very |so |quite |well |definitely )?worth (?:watching|seeing|the time)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) one of the (?:best|finest|greatest) (?:movies|films)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) not (?:bad|boring|disappointing)\b',
    ]
    if any(re.search(pattern, text) for pattern in patterns):
        return 1
    return ABSTAIN

def lf_positive_personal_enjoyment(text):
    import re
    text = text.lower()
    patterns = [
        r'\bi (?:really |absolutely |thoroughly |quite |very much )?(?:liked|loved|enjoyed) (?:this|the) (?:movie|film)\b',
        r'\bi (?:really |absolutely |thoroughly )?(?:liked|loved|enjoyed) it\b',
        r'\bi (?:had|have) (?:a )?(?:great|good|fun|wonderful|blast) time (?:watching|with) (?:this|it|the (?:movie|film))\b',
        r'\bi (?:would|.d) (?:definitely |highly |strongly )?(?:recommend|suggest) (?:this|it|the (?:movie|film))\b',
        r'\bi (?:can|could) (?:definitely |highly |strongly )?recommend (?:this|it|the (?:movie|film))\b',
        r'\b(?:this|it) (?:is|was) (?:one of )?my (?:all-time )?favorite (?:movie|film|movies|films)\b',
    ]
    if any(re.search(pattern, text) for pattern in patterns):
        return 1
    return ABSTAIN

def lf_negative_not_recommend(text):
    import re
    text = text.lower()
    patterns = [
        r'\b(?:i|we) (?:wouldn.t|would not|can.t|cannot|don.t|do not) (?:really |honestly )?(?:recommend|suggest) (?:this|it|the (?:movie|film))\b',
        r'\b(?:don.t|do not) (?:waste|bother) (?:your |the )?(?:time|money) (?:on (?:this|it|the movie|the film))?\b',
        r'\b(?:avoid|skip) (?:this|the) (?:movie|film)\b',
        r'\b(?:avoid|skip) this one\b',
        r'\bnot worth (?:the|your|anyone.s|anybody.s) (?:time|money)\b',
        r'\b(?:i|we) (?:really |absolutely )?(?:hated|disliked) (?:this|the) (?:movie|film|it)\b',
    ]
    if any(re.search(pattern, text) for pattern in patterns):
        return 0
    return ABSTAIN

def lf_positive_recommended(text):
    import re
    text = text.lower()
    if re.search(r'\bnot (?:highly |really |strongly )?recommended\b|\bnot worth\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:highly|definitely|strongly|thoroughly|well) recommended\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:definitely |really |well |certainly )?worth (?:a watch|a look|a rental)\b',
        r'\bworth (?:a|the) (?:watch|look|rental)\b',
        r'\b(?:a )?must[- ](?:see|watch)\b',
        r'\b(?:definitely |really |well )?worth (?:checking out|a try)\b',
    ]
    if any(re.search(pattern, text) for pattern in patterns):
        return 1
    return ABSTAIN



def lf_positive_good_film_phrase(text):
    import re
    text = text.lower()
    if re.search(r'\bnot (?:a |an )?(?:good|great|excellent|wonderful|brilliant|fantastic|entertaining|enjoyable|fun) (?:movie|film)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:a|an) (?:really |very |quite |surprisingly |genuinely |truly )?(?:good|great|excellent|wonderful|brilliant|fantastic|entertaining|enjoyable|fun) (?:movie|film)\b', text):
        return 1
    return ABSTAIN

def lf_negative_bad_film_phrase(text):
    import re
    text = text.lower()
    if re.search(r'\bnot (?:a |an )?(?:bad|terrible|awful|horrible|dreadful) (?:movie|film)\b', text):
        return ABSTAIN
    if re.search(r'\bso bad (?:it s|it is) (?:good|funny|hilarious|entertaining)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:a|an|the|this|that) (?:really |very |quite |pretty |total |complete |utter |just )?(?:bad|terrible|awful|horrible|dreadful) (?:movie|film)\b', text):
        return 0
    return ABSTAIN

def lf_negative_worst_ever(text):
    import re
    text = text.lower()
    if re.search(r'\bnot the worst\b', text):
        return ABSTAIN
    patterns = [
        r'\bone of the worst (?:movies|films|pictures)\b',
        r'\bthe worst (?:movie|film) (?:i(?: ve| have|ve)|that i(?: ve| have|ve)) ever seen\b',
        r'\bworst (?:movie|film) ever\b',
        r'\b(?:this|it) (?:is|was) (?:the )?worst (?:movie|film)\b',
        r'\b(?:a|the) worst (?:movie|film) (?:of|in) (?:the )?(?:year|decade|century)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 0
    return ABSTAIN

def lf_negative_disappointment_letdown(text):
    import re
    text = text.lower()
    if re.search(r'\bnot (?:a )?(?:disappointment|letdown|disappointed)\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:a |major |big |huge |real |complete |total )?(?:disappointment|letdown)\b',
        r'\b(?:could|could ve|could have) been (?:so much |much |a lot )?better\b',
        r'\bnot worth (?:it|the effort|the trouble|the hype)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 0
    return ABSTAIN

def lf_positive_recommend_it_worth(text):
    import re
    text = text.lower()
    if ('recommend' in text or 'suggest' in text) and ('wouldn' in text or 'not recommend' in text or 'never recommend' in text or 'cannot recommend' in text or 'can t recommend' in text):
        return ABSTAIN
    if re.search(r'\bnot worth\b', text):
        return ABSTAIN
    patterns = [
        r'\bi (?:would |can |could )?(?:definitely |highly |strongly |thoroughly |really )?recommend (?:it|this|the (?:movie|film))\b',
        r'\b(?:definitely |highly |strongly |thoroughly )?recommend(?:ed)? (?:it|this (?:movie|film)|the (?:movie|film))\b',
        r'\bworth every (?:penny|cent)\b',
        r'\bdon t miss (?:it|this)\b',
        r'\byou (?:won t|will not) be disappointed\b',
        r'\bworth (?:the|your) (?:time|money|effort)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 1
    return ABSTAIN

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_negative_direct_verdict, lf_positive_direct_verdict, lf_positive_personal_enjoyment, lf_negative_not_recommend, lf_positive_recommended, lf_positive_good_film_phrase, lf_negative_bad_film_phrase, lf_negative_worst_ever, lf_negative_disappointment_letdown, lf_positive_recommend_it_worth]
