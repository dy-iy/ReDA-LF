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
    text = text.lower()
    if re.search(r'\b(?:not|never|no)\s+(?:a\s+)?waste\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:this|it|that)?\s*(?:is|was)?\s*(?:a\s+)?(?:total\s+|complete\s+|utter\s+|huge\s+|real\s+)?waste of (?:my |your |the )?(?:time|money|life|a movie|a film)\b',
        r'\b(?:this|it|that)\s+(?:is|was)\s+(?:a\s+)?(?:total\s+|complete\s+|utter\s+|huge\s+|real\s+)?waste\b',
        r'\b(?:you.ll|you will|i|we)\s+waste\s+(?:time|money)\b',
        r'\b(?:don.t|do not|dont)\s+(?:even\s+)?bother\b',
        r'\b(?:don.t|do not|dont)\s+(?:waste|waste your|waste the)\s+(?:time|money|life)\b',
        r'\bsave\s+(?:yourself|your)\s+(?:the\s+)?(?:time|money|trouble|effort)\b',
        r'\b(?:not|never)\s+worth\s+(?:the\s+|your\s+|any\s+)?(?:wait|time|money|effort|trouble|rental|dvd|disc)\b',
        r'\b(?:i|we)\s+(?:want|demand)\s+(?:my|our)\s+money\s+back\b',
        r'\b(?:i|we)\s+(?:regret|regretted)\s+(?:watching|renting|buying|seeing)\s+(?:this|it|the\s+(?:movie|film))\b',
        r'\b(?:stay|keep)\s+away\s+from\s+(?:this|the)\s+(?:movie|film)\b',
        r'\bavoid\s+(?:at all costs|this at all costs)\b',
        r'\b(?:don.t|do not|never)\s+(?:rent|buy)\s+(?:this|the)\s+(?:movie|film|dvd)\b',
        r'\bgive\s+(?:this|it)\s+a\s+miss\b',
        r'\bworst (?:movie|film)\b',
        r'\bunwatchable\b',
    ]
    if any(re.search(p, text) for p in patterns):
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
    if re.search(r'\b(?:not|never|hardly|anything but)\s+(?:really\s+|very\s+|so\s+|that\s+)?(?:bad|terrible|awful|horrible|dreadful|boring|dull|tedious|slow|disappointing|unwatchable)\b', text):
        return ABSTAIN
    if re.search(r'\bnot the worst\b', text):
        return ABSTAIN
    if re.search(r'\bsuck(?:s|ed)?\s+(?:you|me|the viewer|the audience)\s+in(?:to)?\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:a |an )?(?:total |complete |utter |really |just |very |so |quite )?(?:bad|terrible|awful|horrible|dreadful|boring|dull|disappointing|rubbish|garbage|trash|stupid|pointless)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:not|never) (?:even |really |very )?(?:good|interesting|entertaining|worth)\b',
        r'\b(?:this|the) (?:movie|film) (?:isn.t|wasn.t) (?:a |an )?(?:very |really |that )?(?:good|great|interesting|entertaining|worth)\b',
        r'\b(?:i|we) (?:really |absolutely |honestly |personally )?(?:didn.t|did not|don.t|do not) (?:like|enjoy|recommend) (?:this|the|it)\b',
        r'\b(?:i|we) (?:really |absolutely |honestly |personally )?(?:hated|disliked) (?:this|the) (?:movie|film|it)\b',
        r'\b(?:i|we) (?:was|were|felt) (?:very |really |so |quite )?(?:disappointed|bored) (?:by|with) (?:this|the) (?:movie|film|it)\b',
        r'\b(?:this|the|that|it) (?:really |totally |absolutely |just |completely )?(?:sucks|sucked)\b',
        r'\b(?:this|the) (?:movie|film) (?:really |totally |absolutely |just |completely )?(?:sucks|sucked)\b',
        r'\bi (?:was|felt|got) (?:so |really |very |quite |extremely |incredibly )?bored\b',
        r'\b(?:bored|boring) (?:me )?(?:to tears|to death|stiff|silly|out of my mind)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:so |very |really |quite |pretty |extremely |incredibly )?(?:boring|dull|tedious|slow|uninteresting|tiresome)\b',
        r'\b(?:a|an|the|this) (?:really |very |so |quite |pretty |extremely |incredibly )?(?:boring|dull|tedious|slow|tiresome) (?:movie|film)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:a )?(?:total |complete |utter |real )?(?:mess|disaster|failure|train wreck|joke|waste)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:painful|hard|difficult) to watch\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:very |really |quite |extremely )?weak\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 0
    return ABSTAIN

def lf_positive_direct_verdict(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|hardly|far from|isn.t|wasn.t)\s+(?:a\s+|an\s+|the\s+)?(?:masterpiece|classic|gem)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|never|hardly)\s+(?:one of )?(?:the\s+)?(?:best|finest|greatest)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:masterpiece|classic|gem)\s+of\s+(?:crap|shit|garbage|junk|trash)\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:a |an )?(?:really |very |so |quite |just |genuinely |surprisingly |actually )?(?:good|great|excellent|wonderful|brilliant|fantastic|superb|entertaining|enjoyable|fun)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:really |very |so |quite |well |definitely )?worth (?:watching|seeing|the time)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) one of the (?:best|finest|greatest) (?:movies|films)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) not (?:bad|boring|disappointing)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:a |an )?(?:true |real |absolute |flawed |minor |unsung |hidden )?(?:masterpiece|classic|gem)\b',
        r'\b(?:a|an) (?:true |real |absolute |unsung |hidden |minor )?(?:masterpiece|gem)\b',
        r'\b(?:a|an) (?:true |real )classic\b',
        r'\bone of the (?:best|finest|greatest) (?:movies|films|pictures)\b',
        r'\bthe (?:best|finest|greatest) (?:movie|film) (?:i(?:.ve| have|ve)|that i(?:.ve| have|ve)) ever seen\b',
        r'\bthe (?:best|finest|greatest) (?:movie|film) (?:of|in) (?:the )?(?:year|decade|century)\b',
        r'\b(?:one of )?the (?:best|finest|greatest) (?:movies|films) (?:ever|of all time)\b',
        r'\btop (?:rock |horror |sci-fi |science fiction |action |comedy |drama )?(?:movies|films) of all time\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:one of )?my (?:all-time )?favorite\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 1
    return ABSTAIN

def lf_positive_personal_enjoyment(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:don.t|do not|didn.t|did not|can.t|cannot|hardly|never)\s+(?:really\s+|absolutely\s+|thoroughly\s+)?(?:like|love|enjoy)\b', text):
        return ABSTAIN
    if re.search(r'\bnot\s+(?:a\s+)?fan\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|never|hardly)\s+(?:very\s+|really\s+)?(?:fun|entertaining|enjoyable) to watch\b', text):
        return ABSTAIN
    if re.search(r'\b(?:didn.t|did not|wasn.t|was not)\s+(?:really\s+|very\s+)?(?:entertained|amused|engaged)\b', text):
        return ABSTAIN
    patterns = [
        r'\bi (?:really |absolutely |thoroughly |quite |very much )?(?:liked|loved|enjoyed) (?:this|the) (?:movie|film)\b',
        r'\bi (?:really |absolutely |thoroughly )?(?:liked|loved|enjoyed) it\b',
        r'\bi (?:had|have) (?:a )?(?:great|good|fun|wonderful|blast) time (?:watching|with) (?:this|it|the (?:movie|film))\b',
        r'\bi (?:would|.d) (?:definitely |highly |strongly )?(?:recommend|suggest) (?:this|it|the (?:movie|film))\b',
        r'\bi (?:can|could) (?:definitely |highly |strongly )?recommend (?:this|it|the (?:movie|film))\b',
        r'\b(?:this|it) (?:is|was) (?:one of )?my (?:all-time )?favorite (?:movie|film|movies|films)\b',
        r'\bi (?:really |absolutely |truly |just )?(?:love|like|enjoy) (?:this|the) (?:movie|film)\b',
        r'\bi (?:really |absolutely |truly |just )?love (?:it|this one)\b',
        r'\bi (?:am|m) (?:a )?(?:big )?(?:fan|admirer) of (?:this|the) (?:movie|film)\b',
        r'\bi (?:found|thought) (?:this|the) (?:movie|film) (?:really |very |quite |pretty |genuinely |surprisingly )?(?:entertaining|enjoyable|fun|interesting|engaging|charming|delightful|good|great)\b',
        r'\bi (?:was|felt) (?:very |really |quite |thoroughly |genuinely )?(?:entertained|engaged|amused|charmed|moved)\b',
        r'\bi (?:had|have) (?:a )?(?:really |such a )?(?:great|good|fun|wonderful|blast) time\b',
        r'\b(?:really |very |quite |thoroughly |genuinely )?(?:fun|entertaining) to watch\b',
        r'\bi (?:was|am) (?:pleasantly |really |very )?surprised by (?:this|the) (?:movie|film)\b',
        r'\b(?:this|the) (?:movie|film) (?:kept|held) me (?:entertained|engaged|interested|riveted|glued)\b',
        r'\b(?:this|the) (?:movie|film) (?:is|was) (?:one of )?my (?:all-time )?favorite\b',
    ]
    if any(re.search(p, text) for p in patterns):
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
    if re.search(r'\b(?:not|never|isn.t|wasn.t|aren.t|weren.t)\s+(?:exactly\s+|really\s+|very\s+|quite\s+|surprisingly\s+|genuinely\s+|truly\s+|actually\s+|pretty\s+)?(?:a\s+|an\s+)?(?:good|great|excellent|wonderful|brilliant|fantastic|entertaining|enjoyable|fun|solid|funny|charming|delightful|refreshing)\s+(?:(?:family|horror|action|comedy|drama|thriller)\s+)?(?:movie|film|thriller|comedy|drama)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:could|would|might|may|should)\s+(?:have\s+been|be)\s+(?:a\s+|an\s+)?(?:really\s+|very\s+|quite\s+|surprisingly\s+|genuinely\s+|truly\s+|actually\s+|pretty\s+)?(?:good|great|excellent|wonderful|brilliant|fantastic|entertaining|enjoyable|fun|solid|funny|charming|delightful|refreshing)\s+(?:(?:family|horror|action|comedy|drama|thriller)\s+)?(?:movie|film|thriller|comedy|drama)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:wouldn.t|would not|can.t|cannot|don.t|do not)\s+(?:really\s+)?(?:call|say)\s+(?:it|this|that)\s+(?:a\s+|an\s+)?(?:good|great|excellent|wonderful|entertaining)\s+(?:movie|film)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:a|an|this|the)\s+(?:really\s+|very\s+|quite\s+|surprisingly\s+|genuinely\s+|truly\s+|actually\s+|pretty\s+)?(?:good|great|excellent|wonderful|brilliant|fantastic|entertaining|enjoyable|fun|solid|funny|charming|delightful|refreshing)\s+(?:(?:family|horror|action|comedy|drama|thriller)\s+)?(?:movie|film|thriller|comedy|drama)\b', text):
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



def lf_negative_low_rating_verdict(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|hardly)\s+(?:a\s+)?(?:bad|low)\s+rating\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:i|i.d|i would)\s+(?:give|rate)\s+(?:this|it|the\s+(?:movie|film|dvd)|that\s+(?:movie|film))\s+(?:a\s+|an\s+)?(?:[0-4](?:\.\d+)?\s*(?:/|out of)\s*10|[0-4](?:\.\d+)?\s*stars?|one|two|three|four\s+stars?)\b',
        r'\b(?:my|i give|i gave|i rate|i rated)\s+(?:rating|score|vote)?\s*(?:for|of|to)?\s*(?:this|it|the\s+(?:movie|film))\s*(?:is|was|:)?\s*[0-4](?:\.\d+)?\s*(?:/|out of)\s*10\b',
        r'\b(?:this|it|the\s+(?:movie|film))\s+(?:gets|deserves|earns)\s+(?:a\s+)?(?:[0-4](?:\.\d+)?\s*(?:/|out of)\s*10|[0-4](?:\.\d+)?\s*stars?)\b',
        r'\b(?:i|i.d|i would)\s+(?:give|rate)\s+(?:this|it|the\s+(?:movie|film))\s+(?:a\s+)?(?:zero|one|two|three|four)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 0
    return ABSTAIN

def lf_positive_high_rating_verdict(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|hardly)\s+(?:a\s+)?(?:great|high|perfect)\s+(?:rating|score)\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:i|i.d|i would)\s+(?:give|rate)\s+(?:this|it|the\s+(?:movie|film|dvd)|that\s+(?:movie|film))\s+(?:a\s+|an\s+)?(?:[89](?:\.\d+)?|10)\s*(?:/|out of)\s*10\b',
        r'\b(?:i|i.d|i would)\s+(?:give|rate)\s+(?:this|it|the\s+(?:movie|film|dvd))\s+(?:a\s+)?(?:[89]|10)\s*stars?\b',
        r'\b(?:my|i give|i gave|i rate|i rated)\s+(?:rating|score|vote)?\s*(?:for|of|to)?\s*(?:this|it|the\s+(?:movie|film))\s*(?:is|was|:)?\s*(?:[89](?:\.\d+)?|10)\s*(?:/|out of)\s*10\b',
        r'\b(?:this|it|the\s+(?:movie|film))\s+(?:gets|deserves|earns)\s+(?:a\s+)?(?:[89](?:\.\d+)?|10)\s*(?:/|out of)\s*10\b',
        r'\b(?:i|i.d|i would)\s+(?:give|rate)\s+(?:this|it|the\s+(?:movie|film))\s+(?:a\s+)?(?:eight|nine|ten)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 1
    return ABSTAIN

def lf_negative_boredom_verdict(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|hardly|anything but)\s+(?:really\s+|very\s+|so\s+|that\s+)?(?:boring|bored|dull|tedious)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|never)\s+(?:a\s+)?(?:boring|dull|tedious)\s+(?:movie|film)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|never)\s+(?:a\s+)?(?:bore|snooze|chore|snorefest)\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:painfully|mind[- ]numbingly|unbearably|agonizingly|relentlessly|utterly|extremely|incredibly|so)\s+(?:boring|dull|tedious)\b',
        r'\b(?:a|an|one|total|complete|real|utter)\s+(?:bore|snooze|snorefest|chore)\b',
        r'\b(?:bored|boring)\s+(?:me\s+)?(?:to tears|to death|stiff|silly|out of my mind|senseless)\b',
        r'\b(?:boring|dull|tedious)\s+from\s+(?:start to finish|beginning to end|the get[- ]go|the start)\b',
        r'\b(?:i|we)\s+(?:was|were|got)\s+(?:so|really|very|extremely|incredibly|quite)\s+bored\b',
        r'\b(?:i|we)\s+(?:found|thought)\s+(?:this|the|it)\s+(?:movie|film)?\s*(?:was\s+|to be\s+)?(?:incredibly|painfully|very|really|so|quite)?\s*(?:boring|dull|tedious)\b',
        r'\b(?:this|the)\s+(?:movie|film)\s+(?:is|was)\s+(?:a\s+)?(?:real\s+|total\s+|complete\s+)?(?:bore|snooze|snorefest)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 0
    return ABSTAIN

def lf_negative_skip_or_save(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:don.t|do not|dont|never)\s+(?:skip|avoid|miss)\s+(?:this|it|the\s+(?:movie|film|dvd))\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|never|hardly)\s+worth\s+(?:missing|skipping|avoiding)\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:don.t|do not|dont)\s+(?:even\s+)?(?:bother|watch|see|rent|buy)\s+(?:this|it|the\s+(?:movie|film|dvd))\b',
        r'\b(?:skip|avoid)\s+(?:this|it|the\s+(?:movie|film|dvd))\b',
        r'\b(?:save|spare)\s+(?:yourself|your)\s+(?:the\s+|some\s+)?(?:time|money|trouble|effort)\b',
        r'\b(?:not|isn.t|wasn.t|is not|was not)\s+worth\s+(?:watching|seeing|renting|buying|the\s+(?:time|money|effort|trouble))\b',
        r'\b(?:give|giving)\s+(?:this|it)\s+a\s+miss\b',
        r'\b(?:stay|keep)\s+away\s+from\s+(?:this|the)\s+(?:movie|film|dvd)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 0
    return ABSTAIN

def lf_positive_entertaining_verdict(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|hardly|anything but|no)\s+(?:really\s+|very\s+|so\s+|quite\s+)?(?:entertaining|enjoyable|fun|engaging|charming|delightful)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|never)\s+(?:a\s+)?(?:joy|treat|delight|blast)\b', text):
        return ABSTAIN
    patterns = [
        r'\b(?:this|the)\s+(?:movie|film)\s+(?:is|was)\s+(?:a\s+)?(?:real\s+|absolute\s+|genuine\s+)?(?:joy|treat|delight|blast)\b',
        r'\b(?:entertaining|enjoyable|fun|engaging|charming|delightful)\s+from\s+(?:start to finish|beginning to end|the first minute)\b',
        r'\b(?:kept|held)\s+me\s+(?:on the edge of my seat|enthralled|riveted|glued|engaged|entertained)\b',
        r'\b(?:i|we)\s+(?:would|.d)\s+(?:watch|see)\s+(?:it|this)\s+again\b',
        r'\b(?:i|we)\s+(?:could|can)\s+(?:watch|see)\s+(?:it|this)\s+(?:again|over and over)\b',
        r'\b(?:a|an)\s+(?:real|absolute|genuine|delightful)\s+(?:treat|joy|gem)\b',
    ]
    if any(re.search(p, text) for p in patterns):
        return 1
    return ABSTAIN

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_negative_direct_verdict, lf_positive_direct_verdict, lf_positive_personal_enjoyment, lf_negative_not_recommend, lf_positive_recommended, lf_positive_good_film_phrase, lf_negative_bad_film_phrase, lf_negative_worst_ever, lf_negative_disappointment_letdown, lf_positive_recommend_it_worth, lf_negative_low_rating_verdict, lf_positive_high_rating_verdict, lf_negative_boredom_verdict, lf_negative_skip_or_save, lf_positive_entertaining_verdict]
