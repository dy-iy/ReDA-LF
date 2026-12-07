"""EDOS 冷启动规则。围绕对女性的态度和表达投票，歧义时弃权。"""

ABSTAIN = -1


def lf_sexist_generalization(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:not all|aren't|are not|isn't true|sexist to|wrong to|stop saying|don't think)\b", text
    ):
        return ABSTAIN
    if re.search(
        r"\b(?:women|females|girls)\b[^.!?\n]{0,30}\b"
        r"(?:inferior|stupid|irrational|worthless|incompetent|too emotional|"
        r"dumb|useless|entitled|manipulative|liars|gold diggers|hysterical)\b"
        r"|\b(?:women|females|girls)\b[^.!?\n]{0,28}\b(?:only|just|all they)\s+"
        r"(?:want|care about|look for|value)\s+(?:money|attention|status|rich men)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_sexist_gender_roles(text):
    """限制女性角色，或将女性当作物品或工具。"""
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:sexist|misogyn\w*|wrong to|stop saying|used to believe)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:women|girls|females)\b[^.!?\n]{0,16}\b(?:belong in (?:the )?kitchen|"
        r"should (?:stay (?:at home|in the kitchen)|be housewives)|"
        r"(?:only|just) good for (?:sex|cooking|breeding)|(?:should|need to) know their place)\b"
        r"|\b(?:women|wives|a woman)\b[^.!?\n]{0,25}\b"
        r"(?:should|must|need to|are supposed to|were made to)\s+(?:cook|clean|raise (?:the )?kids|stay home)\b"
        r"|\b(?:a woman's|women's|her) (?:place|only job) is (?:in the kitchen|at home|to cook)\b"
        r"|\b(?:women|wives|a woman)\b[^.!?\n]{0,18}\b(?:must|should|need to|are supposed to)\s+"
        r"(?:stay submissive|be submissive|be obedient|obey (?:men|their husbands)|submit to men)\b"
        r"|\b(?:get|go) back (?:in|to) (?:the|your) kitchen\b"
        r"|\b(?:women|females|girls|a woman)\b[^.!?\n]{0,32}\b"
        r"(?:are (?:just |nothing but )?(?:objects|property)|only useful for|"
        r"only good for (?:sex|breeding)|(?:used|damaged) goods|hit the wall)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_sexist_exclusion(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:disagree|ridiculous|sexist|wrong to|used to think)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:women|females|girls)\s+(?:(?:really|just|simply)\s+)?"
        r"(?:should not|shouldn't|must not|mustn't|cannot|can't)\s+"
        r"(?:vote|work outside (?:the |their )?home|lead|hold office|make decisions|"
        r"have rights|be (?:leaders|allowed to vote))\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_not_sexist_equal_rights(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|never|obviously not)\s+(?:think|believe|agree|support)\b", text):
        return ABSTAIN
    if re.search(
        r"\bwomen\s+(?:deserve|should have|have)\s+(?:equal|(?:exactly )?the same)\s+"
        r"(?:rights|opportunities|pay)\b"
        r"|\b(?:i (?:fully )?support gender equality|women and men (?:are|should be treated as) equal)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_not_sexist_condemnation(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:stop (?:blaming|harassing|abusing|hating) women|"
        r"(?:misogyny|sexism) is (?:wrong|unacceptable)|"
        r"women are not inferior|(?:that's|that is|this is) (?:blatantly )?(?:misogynistic|sexist)|"
        r"nothing justifies (?:sexual harassment|abusing women))\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_not_sexist_individual_praise(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:but|except|despite|for a woman|for a girl)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:she (?:is|was)|she's|her work is)\s+(?:(?:a|an|very|really)\s+)?"
        r"(?:great|talented|excellent|brilliant|amazing|intelligent|smart|capable|successful)\b"
        r"|\bshe (?:did|does) (?:a|an) (?:great|excellent|amazing) job\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_sexist_gender_slurs(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't call|do not call|stop calling|not all|misogynistic|sexist|he said|she said)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:femoids?|roasties|thots?)\b", text):
        return 1
    if re.search(r"\b(?:women|females|girls|she|her)\b[^.!?\n]{0,45}\b(?:bitches|whores|sluts)\b", text):
        return 1
    return ABSTAIN


def lf_not_sexist_neutral_conversation(text):
    """短求证问题或简单回应，出现性别或攻击线索时弃权。"""
    import re

    text = text.strip().lower().replace("’", "'")
    if re.search(
        r"\b(?:women|woman|girls|girl|females?|wives|wife|she|her|"
        r"sex(?:ist|ism)?|misogyn\w*|femin\w*|bitch\w*|slut\w*|whore\w*|"
        r"stupid|dumb|idiot\w*|hate)\b",
        text,
    ):
        return ABSTAIN
    if len(text) > 180:
        return ABSTAIN
    if re.search(
        r"(?:^|[.!?]\s+)(?:what|why|how|where|when|who|which|can|could|do|does|did|"
        r"is|are|have|has|would|will)\b[^.?!\n]{4,120}\?$",
        text,
    ) or re.fullmatch(
        r"(?:thanks|thank you|good point|i see what you mean|that makes sense)"
        r"(?:\s+(?:a lot|for (?:sharing|explaining|clarifying)))?[.!]?"
        r"|(?:i|we)\s+(?:think|guess|hope|remember|prefer)\b[^.?!\n]{10,65}[.!]?",
        text,
    ):
        return 0
    if re.search(
        r"\b(?:read|watched|played|listened to|enjoyed|recommend)\b[^.!?\n]{0,26}"
        r"\b(?:book|article|movie|film|game|song|podcast|video)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_sexist_targeted_insult(text):
    """直接对女性或第二人称使用具有性别指向的辱称。"""
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:don't call|do not call|stop calling|you can't call|sexist|misogyn\w*|he said|she said)\b",
        text,
    ):
        return ABSTAIN
    if re.search(
        r"\b(?:she(?:'s| is)|(?:that|this) (?:woman|girl) is)\s+"
        r"(?:(?:a|the|such|just|fucking|stupid|crazy|little|dumb)\s+){0,4}"
        r"(?:bitch|cunt|slut|whore|thot)\b"
        r"|\byou\s+(?:(?:are|a|such|fucking|stupid|little)\s+){0,4}(?:slut|whore|thot)\b",
        text,
    ):
        return 1
    return ABSTAIN




def lf_not_sexist_url_report(text):
    import re
    t = text.lower()
    if not re.search(r'\[url\]|http|www\.|\.com', t):
        return -1
    if re.search(r'\b(?:bitch|bitches|cunt|cunts|whore|whores|slut|sluts|skank|skanks|thot|thots|hag|hags|wench|wenches|twat|twats|pussy|slag|slags)\b', t):
        return -1
    if re.search(r'\bb[*#@\-]{1,3}(?:ch|ches)\b', t) or re.search(r'\bsl[*#@\-]{1,3}g\b', t) or re.search(r'\bwh[*#@\-]{1,3}(?:re|ore)s?\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\b[^.!?]{0,35}\b(?:deserve|deserves|should)\b[^.!?]{0,35}\b(?:death|die|rape|mutilation|abuse|beat|beaten|violence|it|this|anal|serve|obey|submit)\b', t):
        return -1
    if re.search(r'\b(?:no need for|get rid of|property|objects?|holes?|brood ?mares?|baby ?makers?)\b[^.!?]{0,30}\b(?:women|woman|girls?|females?)\b', t) or re.search(r'\b(?:women|woman|girls?|females?)\b[^.!?]{0,30}\b(?:are|is|were)\b[^.!?]{0,25}\b(?:objects?|property|holes?|brood ?mares?|baby ?makers?|inferior|worthless|useless|creepy|cat food|kitchen|serve|obey|submit|dumb|crazy|emotional)\b', t):
        return -1
    if re.search(r'\b(?:nasty|ugly|fat|stupid|dumb|slutty|skanky)\s+(?:woman|women|girl|girls|female|females)\b', t):
        return -1
    if re.search(r'\b(?:paper bag|brown bag)\b[^.!?]{0,30}\b(?:woman|women|girl|she|her)\b', t) or re.search(r'\b(?:woman|women|girl|she|her)\b[^.!?]{0,30}\b(?:paper bag|brown bag)\b', t):
        return -1
    if re.search(r'\b(?:it|that|she)[\x27]?s?\s+(?:just|only|still|actually)?\s*(?:a|an)\s+(?:woman|girl)\b', t):
        return -1
    return 0

def lf_sexist_demeaning_trait(text):
    import re
    t = text.lower()
    traits = r'(?:nasty|miserable|stupid|dumb|ugly|fat|pathetic|disgusting|filthy|vile|worthless|useless|hysterical|irrational|overemotional|brainless|inferior|subhuman|crazy)'
    gender = r'(?:woman|women|girl|girls|female|females|bitch|bitches|slut|whore|cunt|hag|wench|skank)'
    gap = r'\W+(?:\w+\W+){0,4}'
    if not (re.search(traits + gap + gender, t) or re.search(gender + gap + traits, t)):
        return -1
    if re.search(r'\b(?:not|never|no)\b\W+(?:\w+\W+){0,3}' + traits, t):
        return -1
    return 1

def lf_sexist_generalized_negative(text):
    import re
    t = text.lower()
    gender = r'(?:women|woman|girls|females|ladies)'
    cop = r'(?:are|is|were|are just|are so)'
    pred = r'(?:creepy|cat food|objects|property|inferior|stupid|dumb|crazy|emotional|hysterical|irrational|useless|worthless|pathetic|disgusting|trash|garbage|toys|tools|holes|brood ?mares|baby ?makers)'
    pat = r'\b' + gender + r'\b[^.!?]{0,20}\b' + cop + r'\b[^.!?]{0,20}\b' + pred + r'\b'
    for m in re.finditer(pat, t):
        seg = t[max(0, m.start() - 35):m.end() + 35]
        if re.search(r'\b(?:not|never|no|nobody|none|aren[\x27]?t|isn[\x27]?t|weren[\x27]?t)\b', seg):
            continue
        if re.search(r'\b(?:and|or)\b\W+(?:\w+\W+){0,2}(?:women|woman|girls|females)\b', seg) or re.search(r'\b(?:women|woman|girls|females)\b\W+(?:as well|too|also)\b', seg):
            continue
        if re.search(r'\b(?:this|that|these|those|my|your|his|her)\s+(?:women|woman|girls|females|ladies)\b', seg):
            continue
        if re.search(r'\b(?:doing|said|says|wrote|thinks?|thought|did|does)\b', seg):
            continue
        return 1
    return -1



def lf_sexist_degrading_female_noun(text):
    import re
    t = text.lower()
    neg = r'\b(not|never|no|do not|does not|did not|is not|are not)\b'
    female = r'(women|woman|girls?|females?|she|her|you)'
    slur = r'(sluts?|whores?|bitches|cunts?|thots?|hoes?|skanks?|foids?|femoids?|roasties?|landwhales?)'
    if re.search(neg + r'[^.!?]{0,20}\b' + slur + r'\b', t):
        return -1
    if re.search(r'\b(call(?:ed|ing)?|word|term|slur)\b', t):
        return -1
    if re.search(r'\b' + female + r'\b[^.!?]{0,35}\b' + slur + r'\b', t):
        return 1
    if re.search(r'\b(the|these|those|all)\s+' + slur + r'\b', t):
        return 1
    return -1

def lf_sexist_negative_women_generalization(text):
    import re
    t = text.lower()
    if re.search(r'\b(not|never|no)\s+(all\s+)?(women|girls|females)\b', t):
        return -1
    if re.search(r'\b(women|girls|females)\b[^.!?]{0,30}\b(not|never|no)\b', t):
        return -1
    if re.search(r'\b(all|most|every|these|those|many|a lot of)\s+(women|girls|females)\b[^.!?]{0,45}\b(are|do|want|only|always|never|cannot|should|lie|complain|cry|ruin|stupid|dumb|inferior|emotional|dramatic|manipulative|toxic|trash|worthless|useless|sluts?|whores?|bitches)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|do|want|only|always|never|cannot|should)\b[^.!?]{0,40}\b(stupid|dumb|inferior|emotional|dramatic|manipulative|toxic|trash|worthless|useless|objects?|property|servants?|sluts?|whores?|bitches)\b', t):
        return 1
    return -1

def lf_sexist_female_stereotype(text):
    import re
    t = text.lower()
    if re.search(r'\b(crocodile tears|female logic|woman logic|female brain|typical female|typical woman|classic female|woman driver|barefoot and pregnant|make (me )?a sandwich)\b', t):
        return 1
    if re.search(r'\b(you|he|she)\s+(must|should)\s+be\s+(a\s+)?(woman|female|girl)\b', t):
        return 1
    if re.search(r'\b(run|throw|fight|hit|play|scream|cry)\s+like\s+a\s+girl\b', t):
        return 1
    if re.search(r'\b(she|her|woman|women|girl|female)\b[^.!?]{0,35}\b(crocodile tears|kitchen|sandwich|barefoot)\b', t):
        return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_report, lf_sexist_demeaning_trait, lf_sexist_generalized_negative, lf_sexist_degrading_female_noun, lf_sexist_negative_women_generalization, lf_sexist_female_stereotype]
