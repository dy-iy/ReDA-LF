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

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_negative_direct_verdict, lf_positive_direct_verdict, lf_positive_personal_enjoyment, lf_negative_not_recommend, lf_positive_recommended]
