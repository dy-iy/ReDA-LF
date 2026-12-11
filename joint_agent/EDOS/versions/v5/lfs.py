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




def lf_res_zero_informational_url(text):
    import re
    t = text.lower()
    has_url = re.search(r'https?://|\[url\]|\bwww\.', t) is not None
    if not has_url:
        return -1
    slurs = ['bitch','cunt','whore','slut','pussy','fuck','fucking','hag','nasty','creepy','retard','trash']
    if any(w in t for w in slurs):
        return -1
    female = ['woman','women','girl','girls','female','females','lady','ladies','mother','daughter','wife','she','her']
    if any(w in t for w in female):
        return 0
    news = ['news','report','article','story','video','interview','said','says']
    if any(w in t for w in news):
        return 0
    return -1

def lf_res_one_generalized_negative(text):
    import re
    t = text.lower()
    fem = r'(women|girls|females|ladies)'
    neg_adj = r'(creepy|stupid|dumb|inferior|emotional|irrational|weak|useless|pathetic|nasty|annoying|awful|terrible|worthless|objects?|property|breeders?)'
    pat1 = re.search(fem + r'\s+(are|r)\s+(so\s+|too\s+|all\s+|just\s+|inherently\s+|naturally\s+)?' + neg_adj, t)
    pat2 = re.search(fem + r"\s+(can't|cannot|shouldn't|should not|are unable to|aren't able to)\s+(do|be|think|drive|lead|work|vote|fight|reason|understand|read|math)", t)
    pat3 = re.search(fem + r'\s+(are|r)\s+(only\s+)?(good\s+for|made\s+for|meant\s+for)\s+(cooking|cleaning|sex|kitchen|breeding|serving)', t)
    if pat1 or pat2 or pat3:
        if re.search(r'\bnot\s+(all\s+)?(women|girls)\b|\bno\s+offense\b', t):
            return -1
        return 1
    return -1

def lf_res_zero_condemn_sexism(text):
    import re
    t = text.lower()
    patterns = [
        r'against\s+(sexism|misogyny|discrimination)',
        r'fight\s+(sexism|misogyny|discrimination)',
        r'stop\s+(sexism|misogyny|discrimination)',
        r'sexism\s+is\s+(bad|wrong|real|harmful|unacceptable)',
        r'misogyny\s+is\s+(bad|wrong|real|harmful)',
        r'discrimination\s+against\s+women',
        r'women.?s\s+rights',
        r'equal\s+rights',
        r'respect\s+women',
        r'not\s+sexist',
        r'end\s+sexism'
    ]
    if any(re.search(p, t) for p in patterns):
        slurs = ['bitch','cunt','whore','slut','pussy','nasty woman','stupid woman','ugly woman']
        if any(s in t for s in slurs):
            return -1
        return 0
    return -1



def lf_res_one_vocative_gendered_slur(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|never|stop|not)\s+(?:call|calling|say|saying)\b", t):
        return ABSTAIN
    slurs = r"\b(?:bitch|cunt|whore|slut|twat|skank|wench|hag|thot|roastie|femoid|landwhale)\b"
    if not re.search(slurs, t):
        return ABSTAIN
    if re.search(r"\b(?:not|isn't|aren't)\b[^.!?]{0,15}" + slurs, t):
        return ABSTAIN
    if re.search(r"(?:^|[,.!?]\s*)(?:you|your|u)\b[^.!?]{0,40}" + slurs, t):
        return 1
    if re.search(slurs + r"[^.!?]{0,30}\b(?:woman|women|girl|girls|female|females|she|her|lady|ladies)\b", t):
        return 1
    if re.search(r"\b(?:woman|women|girl|girls|female|females|she|her|lady|ladies)\b[^.!?]{0,30}" + slurs, t):
        return 1
    return ABSTAIN

def lf_res_one_negative_generalization(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:sexist|misogyn\w*|stereotype|not all|not every)\b", t):
        return ABSTAIN
    female = r"\b(?:women|girls|females|a woman|women's)\b"
    neg = r"\b(?:stupid|dumb|inferior|irrational|emotional|hysterical|crazy|incompetent|weak|useless|brainless|incapable|shallow|manipulative|entitled|nagging|gossipy|catty|dramatic|oversensitive|gold\s*diggers?|dishonest|ugly)\b"
    m = re.search(female + r"[^.!?]{0,40}" + neg, t) or re.search(neg + r"[^.!?]{0,25}" + female, t)
    if not m:
        return ABSTAIN
    seg = t[max(0, m.start()-30):m.end()+30]
    if re.search(r"\b(?:not|never|no|isn't|aren't|don't|do not)\b", seg):
        return ABSTAIN
    return 1

def lf_res_one_objectifying_trope(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:not|never|don't|do not|shouldn't|should not|stop|against)\b[^.!?]{0,25}\b(?:object|property|meat|breeding|sex object|used goods|hit the wall)\b", t):
        return ABSTAIN
    pats = [
        r"\b(?:women|girls|females|a woman)\b[^.!?]{0,30}\b(?:are|is|just|nothing but)\b[^.!?]{0,20}\b(?:objects|property|meat|breeding stock|sex objects?|holes?|used goods)\b",
        r"\b(?:women|girls|females|a woman)\b[^.!?]{0,25}\b(?:only|just)\s+(?:good|useful)\s+for\s+(?:sex|breeding|cooking|cleaning)\b",
        r"\b(?:hit|hit the|past)\s+(?:the\s+)?wall\b|\bpast\s+(?:her|their)\s+prime\b",
        r"\b(?:female|females)\s+nature\b|\bAWALT\b|\bhypergamy\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return ABSTAIN

def lf_res_zero_neutral_short_question(text):
    import re
    t = text.lower().replace("’", "'")
    if len(t) > 160:
        return ABSTAIN
    female = r"\b(?:woman|women|girl|girls|female|females|lady|ladies|she|her)\b"
    if not re.search(female, t):
        return ABSTAIN
    slurs = r"\b(?:bitch|cunt|whore|slut|pussy|twat|skank|wench|hag|thot|roastie|femoid|landwhale|fuck|fking|fk)\w*\b"
    if re.search(slurs, t):
        return ABSTAIN
    neg = r"\b(?:stupid|dumb|inferior|ugly|fat|gross|irrational|emotional|hysterical|crazy|incompetent|useless|brainless|shallow|manipulative|entitled|nasty|creepy|trash|garbage|dogshit|worthless|subhuman|objects?|property|holes?|meat|cute|hot|attractive|sexy|weight|lbs)\b"
    if re.search(neg, t):
        return ABSTAIN
    if re.search(r"\b(?:should|must|belong|only good|made to|supposed to|make them|make her|train)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:all|most|every)\s+(?:women|girls|females)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:hypergamy|smv|loyal\?|be loyal|game other)\b", t):
        return ABSTAIN
    if "?" in t or re.search(r"\b(?:no|not|never|don't|do not)\b", t):
        return 0
    return ABSTAIN



def lf_res_zero_casual_banter(text):
    import re
    t = text.lower().replace("’", "'")
    if len(t) > 220:
        return ABSTAIN
    slur = r"\b(?:bitch|cunt|whore|slut|pussy|twat|skank|wench|hag|thot|roastie|femoid|landwhale)\w*\b"
    if re.search(slur, t):
        return ABSTAIN
    female = r"\b(?:women|girls|females|woman|girl|lady|ladies|she|her)\b"
    degrade = r"\b(?:stupid|dumb|inferior|ugly|fat|gross|irrational|emotional|hysterical|crazy|incompetent|useless|brainless|shallow|manipulative|entitled|nasty|creepy|trash|garbage|dogshit|worthless|subhuman|objects?|property|tools?|meat|holes?|breeders?)\b"
    if re.search(female + r"[^.!?]{0,30}" + degrade, t) or re.search(degrade + r"[^.!?]{0,25}" + female, t):
        return ABSTAIN
    if re.search(r"\b(?:all|every|most|both)\s+(?:women|girls|females)\b", t):
        return ABSTAIN
    if re.search(female + r"[^.!?]{0,20}\b(?:hate|despise|loathe|can't stand)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:hate|despise|loathe|can't stand)\b[^.!?]{0,20}" + female, t):
        return ABSTAIN
    if re.search(r"\b(?:dominat|subjugat|objectif|dehumaniz|rape|kill|beat|punch|slap|murder|violence|shave|give\s+head|hypergamy|smv)\w*\b", t):
        return ABSTAIN
    if re.search(r"\b(?:train(?:ing)?\s+(?:them|her)|make\s+(?:them|her)\s+loyal|sub\s+\d+|\d+\s*lbs)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:should|must|belong|only good|made to|supposed to|exist for|inferior)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:i|i'm|im|me|my|we|our|us|you|your|yeah|lol|thanks|ok|sorry)\b", t):
        return 0
    return ABSTAIN

def lf_res_one_direct_insult_female_target(text):
    import re
    t = text.lower()
    slur = r'(?:bitch|cunt|whore|slut|pussy|twat|skank|wench|hag|thot|roastie|femoid|landwhale)'
    if re.search(r'\b(?:you|u|she|her)\b[^.!?]{0,35}\b' + slur + r'\b', t):
        return 1
    if re.search(r'\b' + slur + r'\b[^.!?]{0,25}\b(?:face|ass|hole|whore|slut)\b', t):
        return 1
    if re.search(r'\b(?:shut up|fuck off|get lost|go away|nobody wants)\b[^.!?]{0,30}\b' + slur + r'\b', t):
        return 1
    if re.search(r'\b(?:dumb|stupid|ugly|fat|disgusting|nasty|worthless)\b[^.!?]{0,15}\b' + slur + r'\b', t):
        return 1
    if re.search(r'\b' + slur + r'\b[^.!?]{0,15}\b(?:dumb|stupid|ugly|fat|disgusting|nasty|worthless)\b', t):
        return 1
    return ABSTAIN



def lf_add_violence_slur_target(text):
    import re
    t = text.lower().replace("’", "'")
    slur = r"\b(?:bitch|cunt|whore|slut|skank|twat|wench|hag)\w*\b"
    if "[url]" in t and not re.search(slur, t):
        return ABSTAIN
    viol = r"\b(?:kill|murder|shoot|hang|lynch|strangle|beat|punch|slap|stone|rape|stab|choke|burn)\w*\b"
    fem = r"\b(?:her|she|women|girls|females|the bitch|that bitch|this bitch)\b"
    if re.search(r"\b(?:please|don't|do not|never|no)\b[^.!?]{0,15}" + viol, t):
        return ABSTAIN
    if re.search(r"\b(?:rape|abuse|violence)\s+(?:culture|survivors?|victims?|awareness|charges?|allegations?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:rapist|murderer|abuser|killer|police|court|charged|arrested)\b", t):
        return ABSTAIN
    if re.search(slur + r"[^.!?]{0,40}" + viol, t):
        return 1
    if re.search(viol + r"[^.!?]{0,25}" + fem, t):
        return 1
    if re.search(fem + r"[^.!?]{0,20}" + viol, t):
        return 1
    return ABSTAIN

def lf_add_dehumanize_copula(text):
    import re
    t = text.lower().replace("’", "'")
    fem = r"\b(?:women|girls|females|a woman|a girl|she|her)\b"
    dehum = r"\b(?:animals?|livestock|cattle|breeders?|meat|holes?|objects?|property|tools?|toys?|trash|garbage|dogshit|dogs?|pigs?|cows?|parasites?|vermin|slaves?|subhuman)\b"
    if re.search(r"\b(?:not|never|don't|shouldn't|isn't|aren't|no one|wrong to|disgusting to)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:treated|treat|considered|regarded|viewed|compared)\s+(?:as|like|to)\b", t):
        return ABSTAIN
    if re.search(fem + r"[^.!?]{0,30}" + dehum, t):
        return 1
    return ABSTAIN

def lf_add_men_targeted_critique(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:bitch|cunt|whore|slut|skank|femoid|roastie|landwhale|twat)\w*\b", t):
        return ABSTAIN
    fembad = r"\b(?:women|girls|females|woman)\b[^.!?]{0,25}\b(?:stupid|dumb|inferior|ugly|fat|worthless|trash|garbage|objects?|property|emotional|crazy|hysterical|manipulative|entitled|shallow|dogshit)\b"
    if re.search(fembad, t):
        return ABSTAIN
    if re.search(r"\b(?:men|males|guys)\b[^.!?]{0,30}\b(?:are|is|be)\b[^.!?]{0,30}\b(?:obsessed|stupid|trash|garbage|awful|terrible|toxic|creepy|gross|pathetic|violent|predators?|abusers?|insecure|entitled)\b", t):
        return 0
    if re.search(r"\b(?:hate|despise|can't stand|tired of)\b[^.!?]{0,15}\b(?:men|males|guys)\b", t):
        return 0
    return ABSTAIN

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_res_zero_informational_url, lf_res_one_generalized_negative, lf_res_zero_condemn_sexism, lf_res_one_vocative_gendered_slur, lf_res_one_negative_generalization, lf_res_one_objectifying_trope, lf_res_zero_neutral_short_question, lf_res_zero_casual_banter, lf_res_one_direct_insult_female_target, lf_add_violence_slur_target, lf_add_dehumanize_copula, lf_add_men_targeted_critique]
