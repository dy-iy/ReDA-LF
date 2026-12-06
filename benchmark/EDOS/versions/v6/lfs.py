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




def lf_not_sexist_url_gender_no_insult(text):
    import re
    t = text.lower()
    if not re.search(r'https?://|\[url\]|\burl\b', t):
        return -1
    if re.search(r'\b(?:bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|skank|skanks|thot|thots|hoe|hoes|wench|wenches|hag|hags|feminazi|feminazis|femoid|femoids|bastard|dick|fuck|shit|slag|slags|hooker|hookers|bimbo|bimbos|landwhale|landwhales|dyke|dykes|dike|dikes)\b', t):
        return -1
    if re.search(r'\bb[*\W_]{1,3}ch(?:es)?\b', t):
        return -1
    if re.search(r'\b(?:nasty|stupid|ugly|dumb|inferior|irrational|dirty|disgusting|creepy|emotional|crazy|incompetent|worst|terrible|awful)\b', t) and re.search(r'\b(?:women|woman|girls?|female)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|female|she|her)\b[^.!?\n]{0,40}\b(?:worst|irrational|inferior|objects?|property|useless|creepy|dirty|whores|disgusting|incompetent|demon|monster|animal|meat|toy)\b', t):
        return -1
    if re.search(r'\b(?:ignore|avoid|treat them like|divulge)\b[^.!?\n]{0,25}\b(women|woman|girls?)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?)\s+(?:are|r)\s+(?:all\s+)?(?:so\s+|too\s+|just\s+)?(?:creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|bitches|whores|sluts|cunts)\b', t):
        return -1
    if re.search(r'\b(?:woman|female)\s+(?:boss|driver|president|ceo|leader|manager|doctor|lawyer|pilot|soldier|engineer)\b[^\n]{0,50}\b(?:worst|bad|terrible|incompetent|emotional|irrational|stupid|crazy|awful)\b', t):
        return -1
    if re.search(r'\b(?:it.?s|she.?s|and)\s+(?:a\s+)?woman\b[!.]', t):
        return -1
    if re.search(r'\b(?:vagina|uterus|genitals?|breasts?)\b', t) and re.search(r'\b(?:wife|women|woman|girl|female|she|her)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\s+(?:are|r)\s+(?:the\s+)?(?:reason|to\s+blame|cause|root)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\b[^\n]{0,60}\b(?:doomed|extinction|destroy(?:ing|ed)?|ruin(?:ing|ed)?|collapse)\b', t):
        return -1
    if re.search(r'\b(?:don.?t|do\s+not)\s+believe\s+what\s+(?:women|girls?)\s+(?:say|claim|think)\b', t):
        return -1
    if re.search(r'\b(?:women|girls?)\s+(?:say|claim)\b[^\n]{0,40}\b(?:but|rather|instead)\b[^\n]{0,40}\b(?:do|act)\b', t):
        return -1
    if re.search(r'\b(?:loving|accepting|naive|sensitive)\b[^\n]{0,30}\b(?:women|girls?)\b[^\n]{0,80}\b(?:doomed|extinction|destroy|ruin)\b', t):
        return -1
    if re.search(r'\b(?:women|girls?)\b[^\n]{0,40}\b(?:paper\s+bag|brown\s+bag)\b', t):
        return -1
    if re.search(r'\b(women|woman|girl|girls|female|she|her|lady|ladies|wife)\b', t):
        return 0
    return -1

def lf_sexist_derogatory_female_terms(text):
    import re
    t = text.lower()
    if re.search(r'\b(wench|harpy|shrew|skank|thot|hoe|hag|feminazi|femoid|roastie|landwhale|gold\s*digger|basic\s*bitch|old\s*hag|nasty\s+(woman|women|girl|bitch)|stupid\s+(woman|women|girl|bitch)|ugly\s+(woman|women|girl|bitch))\b', t):
        return 1
    return -1

def lf_not_sexist_supportive_lexicon(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girl|girls|female|she|her|lady|ladies|wife|mother|daughter)\b', t):
        return -1
    slurs = ['bitch','cunt','whore','slut','pussy','skank','thot','hoe','wench','hag','feminazi','femoid','roastie','bastard','dick','fuck','shit']
    if any(s in t for s in slurs):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging)\b', t):
        return -1
    pos = ['thank','thanks','great','good point','well said','agree','respect','support','equal right','womens rights','strong women','love this','best','news','article','report','true','exactly','appreciate','kudos','congrat','yes']
    pc = sum(1 for p in pos if p in t)
    if pc >= 2:
        return 0
    return -1

def lf_not_sexist_citation_context(text):
    import re
    t = text.lower()
    if not re.search(r'#citation|according to|study|research|survey|report|article|news', t):
        return -1
    if re.search(r'\b(bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|skank|thot|hoe|wench|hag|feminazi|femoid|bastard|dick|fuck|shit|nasty|dumbass|stupid|idiot)\b', t):
        return -1
    if re.search(r'\ball (women|females|girls)\b[^.!?\n]{0,30}\b(are|r)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female)\b[^.!?\n]{0,30}\b(mentally ill|children|inferior|irrational|crazy|stupid|emotional|objects?|property)\b', t):
        return -1
    if re.search(r'\b(stoned to death|should be (killed|stoned)|beat her)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_not_sexist_casual_advice(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return -1
    if not re.search(r'\b(?:she|her|hers|girl|woman|women|females?)\b', t):
        return -1
    if re.search(r'\b(?:bitch(?:ing|y|es)?|cunts?|sluts?|slutty|whores?|skanks?|twats?|femoids?|puss(?:y|ies)?|rape(?:d|s|ing)?|kill(?:ed|s|ing)?|murder(?:ed|s|ing)?|worthless|stupid|dumb|smash(?:ed|es|ing)?|virtuous|emptiness|insecure|revealing)\b', t):
        return -1
    if re.search(r'\b(?:women|girls|females)\s+(?:are|is)\s+(?:just|all|nothing but|so)\b', t):
        return -1
    if re.search(r'\b(?:woman|women|girl|female|she|her)\b[^\n]{0,80}\b(?:demon|monster|creature|animal|object|property|toy|meat|parasite|vermin)\b', t):
        return -1
    if re.search(r'\b(?:demon|monster|creature|animal|object|property|toy|meat|parasite|vermin)\b[^\n]{0,80}\b(?:woman|women|girl|female|she|her)\b', t):
        return -1
    if re.search(r'\b(?:kick|hit|slap|punch|beat|choke|shoot|stab|rape|kill|murder)\w*\s+(?:her|she|woman|women|girl|female)\b', t):
        return -1
    if re.search(r'\b(?:her|she|woman|women|girl|female)\b[^\n]{0,80}\b(?:kick|hit|slap|punch|beat|choke|shoot|stab|rape|kill|murder)\w*\b', t):
        return -1
    if re.search(r'\b(?:ask her|talk to her|good luck|don.?t worry|i think|i say|maybe|honestly|imo|lol|yeah)\b', t):
        return 0
    return -1

def lf_sexist_women_generalization(text):
    import re
    t = text.lower()
    neg = r"(?:shallow|creepy|stupid|dumb|worthless|greedy|manipulative|inferior|useless|liars?|hypocrit(?:e|es|ical)|emotional|irrational|hysterical|disgusting|nasty|evil|awful|trash|garbage|objects?|property|meat|toys?|tools?|cat food|cattle|slaves?|things)"
    fill = r"(?:all\s+|just\s+|so\s+|too\s+|also\s+|only\s+|nothing\s+but\s+|really\s+|very\s+|as\s+)*"
    if re.search(r"\b(?:all\s+|every\s+|most\s+|these\s+|those\s+|the\s+)?(?:women|girls|females|femoids)\s+(?:are|is|r)\s+" + fill + neg + r"\b", t):
        return 1
    if re.search(r"\b(?:all\s+|every\s+|most\s+)?(?:women|girls|females)\s+(?:only|just)\s+(?:want|need|care about|exist for|are good for)\b", t):
        return 1
    if re.search(r"\bwomen\b[^.!?]{0,30}\b(?:don't|do not|never)\s+know\b", t):
        return 1
    return -1

def lf_sexist_violent_target_female(text):
    import re
    t = text.lower()
    female = r'\b(?:she|her|hers|woman|women|girl|girls|female|females|bitch(?:es)?|cunt|slut|whore)\b'
    if not re.search(female, t):
        return -1
    if re.search(r'\b(?:polic(?:e|ing)|cops?|arrest(?:ed|ing)?|charged|sentenced|convicted|court|trial|prosecut\w+|news|reported|reporting|journalist|lawyer|judge|authorities|investigat\w+|suspect|alleged|accused|victim|died|dies|death|fatal|accident|injur\w+|hospital|story|media)\b', t):
        return -1
    if t.rstrip().endswith('?') and re.match(r'^\s*(?:do|does|did|are|is|can|could|would|should|why|how|who|what|when|where)\b', t):
        return -1
    if re.search(r'\b(?:if|would|could|might|maybe|probably|hypothetical(?:ly)?)\b[^\n]{0,50}\b(?:rape|kill|murder|beat|punch|stab|shoot|choke|burn)\b', t):
        return -1
    if re.search(r'\b(?:thought|felt|feared|worried|scared|afraid|dream(?:ed|t)?)\b[^\n]{0,50}\b(?:rape|kill|murder|beat|die|death)\b', t):
        return -1
    if re.search(r'\b(?:not|never|no|without|isn.?t|aren.?t|wasn.?t|weren.?t|don.?t|doesn.?t|didn.?t|won.?t|wouldn.?t|can.?t|couldn.?t)\b[^\n]{0,50}\b(?:rape|kill|murder|beat|punch|stab|shoot|choke|burn)\b', t):
        return -1
    if re.search(r'\b(?:murder|rape|killing|death|assault)\s+of\s+(?:a|an|the)?\s*(?:woman|women|girl|girls|female|females)\b', t):
        return -1
    if re.search(r'\b(?:rape|kill|murder|beat|punch|stab|shoot|choke|burn|strangle|slap|hit|kick)\w*\s+(?:the|a|an|this|that|these|those|all)?\s*(?:she|her|woman|women|girl|girls|female|females|bitch(?:es)?|cunt|slut|whore)\b', t):
        return 1
    if re.search(r'\b(?:she|her|woman|women|girl|girls|female|females|bitch(?:es)?|cunt|slut|whore)\b[^\n]{0,40}\b(?:should|deserves?|needs?|must|ought)\b[^\n]{0,20}\b(?:rape|kill|murder|beat|punch|stab|shoot|choke|burn)\b', t):
        return 1
    if re.search(r'\b(?:rape|kill|murder|beat|punch|stab|shoot|choke|burn)\w*\s+(?:her|she|woman|women|girl|female)\b', t):
        return 1
    return -1



def lf_not_sexist_profanity_no_female_target(text):
    import re
    t = text.lower()
    female = r'\b(?:women|woman|girls?|she|her|hers|female|females|lady|ladies|mother|mom|wife|daughter|sister|bitch(?:es)?|cunt(?:s)?|whore(?:s)?|slut(?:s)?|pussy|thot(?:s)?|skank(?:s)?|hoe(?:s)?|hag(?:s)?|wench(?:es)?|d(?:y|i)ke(?:s)?|feminazi(?:s)?|femoid(?:s)?|landwhale(?:s)?|bimbo(?:s)?|feminine|chick(?:s)?)\b'
    if re.search(female, t):
        return -1
    prof = r'\b(?:fuck|fucking|fucked|shit|shitty|damn|dumb|idiot|moron|asshole|bastard|fool|piss|prick|suck)\b'
    if re.search(prof, t):
        return 0
    return -1

def lf_sexist_absolute_women_negative(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|females)\b', t):
        return -1
    neg = r'(whore|slut|bitch|cunt|escort|prostitut|gold\s*dig|liar|lying|inferior|stupid|dumb|worthless|useless|entitled|materialistic|shallow|hypergamous|incapable|incompetent|object|property|meat|holes?|incubator|dishwasher|breeding|livestock|cattle|trash|garbage|disgusting|pathetic)'
    if re.search(r'\b(not|never)\b[^.!?]{0,35}\b(all|every)\s+(women|woman)\b', t):
        return -1
    if re.search(r'\b(all|every|most|any)\s+(women|woman|girls|females)\b[^.!?]{0,80}\b' + neg, t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|is)\s+(all\s+)?(just\s+)?' + neg, t):
        return 1
    if re.search(r'\b(every|any)\s+(woman|girl)\s+(wants|is|are|will|only)\b[^.!?]{0,60}\b(money|rich|chad|attention|status|free\s+stuff)\b', t):
        return 1
    return -1

def lf_not_sexist_gender_symmetric_discussion(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|female)\b', t) or not re.search(r'\b(men|man|males?)\b', t):
        return -1
    bad = r'\b(whore|slut|bitch|cunt|inferior|superior|stupid|dumb|worthless|property|object|meat|incubator|dishwasher|gold\s*dig|subhuman|trash|garbage|serve|obey|submit|belong\s+to)\b'
    if re.search(bad, t):
        return -1
    if re.search(r'\b(just\s+like|same\s+as|both|either|equally|similar(ly)?|likewise|as\s+well\s+as)\b', t):
        return 0
    return -1



def lf_not_sexist_family_personal_reference(text):
    import re
    t = text.lower()
    bad = r"\b(?:bitch|cunt|whore|slut|skank|thot|femoid|roastie|stupid|inferior|worthless|useless|object|property|servant|slave|obey|serve|kitchen|good for nothing)\b"
    if re.search(bad, t):
        return -1
    pats = [
        r"\b(?:my|our)\s+(?:wife|daughter|mother|mom|sister|girlfriend|fianc[ée]e?|aunt|grandmother|grandma|niece)\b",
        r"\b(?:as a|i am a|i'?m a)\s+(?:woman|mother|girl|female|wife|daughter)\b",
        r"\bmy\s+(?:girl|girls)\b",
        r"\b(?:women|girls)\s+i\s+know\b",
        r"\bmy\s+female\s+(?:friend|colleague|coworker|boss|doctor)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_not_sexist_meta_accusation(text):
    import re
    t = text.lower()
    slurs = r"\b(?:bitch|cunt|whore|slut|skank|thot|femoid|roastie|faggot|retard)\b"
    if re.search(slurs, t):
        return -1
    if re.search(r"\b(?:women|females)\s+(?:are|is)\s+(?:stupid|inferior|worthless|objects?|property|whores?|sluts?)\b", t):
        return -1
    pats = [
        r"\bthat'?s\s+(?:so\s+)?sexist\b",
        r"\byou'?re\s+(?:so\s+)?sexist\b",
        r"\byou\s+are\s+(?:so\s+)?sexist\b",
        r"\bthis\s+is\s+(?:so\s+)?sexist\b",
        r"\b(?:so|how)\s+sexist\b",
        r"\bsexist\s+much\b",
        r"\bshows\s+how\s+much\s+(?:you|they|he|she)\s+hate[s]?\s+women\b",
        r"\byou\s+hate\s+women\b",
        r"\bi\s+don'?t\s+hate\s+(?:you|women|females)\b",
        r"\bstop\s+being\s+sexist\b",
        r"\bcasual\s+sexism\b",
        r"\binternali[sz]ed\s+misogyny\b",
        r"\bmisogyn(?:y|istic|ist)\b",
        r"\bsexism\s+is\b",
        r"\bsexist\s+to\s+say\b",
        r"\b(?:not|isn'?t|aren'?t)\s+sexist\b",
        r"\bwomen\s+are\s+not\s+(?:objects?|property|inferior|sex\s+objects?)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_sexist_women_stereotype_templates(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not all|not every|some|many|most|a few)\s+(?:women|girls|females)\b", t):
        return -1
    patterns = [
        r"\b(?:all|every) (?:women|girls|females) (?:are|r) (?:bitches|sluts|whores|stupid|dumb|crazy|emotional|irrational|inferior|the same|like that|good for)\b",
        r"\b(?:all|every) (?:women|girls|females) (?:only|just)? (?:want|need) (?:sex|money|attention|a man|men|to serve|to please|to be dominated)\b",
        r"\bwomen (?:are|r) (?:too )?(?:emotional|irrational|crazy|stupid|dumb|inferior|objects|property|possessions|good for nothing|only good for|for sex|for men|baby machines|breeding machines)\b",
        r"\bwomen (?:want|need|owe|exist to|belong)\b.{0,30}\b(?:sex|attention|a man|men|kitchen|serve|please|obey|chores|babies|to be dominated|to be controlled)\b",
        r"\b(?:classic|typical|stereotypical) (?:female|woman|women|girl)\b",
        r"\b(?:female|woman|women) (?:logic|moment|driver|brain)\b",
        r"\b(?:female|woman|women) (?:can't|cannot|don't|do not|don't know how to) (?:drive|think|reason|read|understand|do math|be rational|lead|fight)\b",
        r"\bget (?:back )?in(?:to)? the kitchen\b|\bmake (?:me )?a sandwich\b|\bwomen belong (?:in|at|to)\b",
        r"\b(?:women|she) (?:was|is|are|were) asking for it\b",
        r"\bwomen want what (?:other )?women have\b",
        r"\b(?:everything|anything) (?:women|girls) (?:do|say|want) (?:is|are)\b",
        r"\bwomen (?:should|must|need to) (?:know their place|stay home|serve|submit|obey|be quiet|be submissive)\b",
        r"\b(?:real|good) women (?:should|must|need to|are supposed to)\b",
        r"\bcrocodile tears\b",
    ]
    for p in patterns:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_demeaning_she_copula(text):
    import re
    t = text.lower()
    subj = r"(?:she|this (?:woman|girl|chick|female)|that (?:woman|girl|chick|female)|the (?:woman|girl|chick|female)|your (?:woman|girl|wife|girlfriend)|his (?:woman|girl|wife|girlfriend))"
    cop = r"(?:is|was|are|were|'s|looks|seems|acts|sounds)"
    adj = r"(?:a |an |such a |so |really |fucking |total |complete |absolute )*(?:stupid|dumb|fat|ugly|worthless|pathetic|crazy|psycho|hysterical|irrational|emotional|nagging|annoying|disgusting|gross|trash|garbage|bitch|cunt|whore|slut|skank|thot|gold digger|moron|idiot|retard)"
    if re.search(subj + r"\s+" + cop + r"\s+(?:" + adj + r")\b", t):
        return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_not_sexist_casual_advice, lf_sexist_women_generalization, lf_sexist_violent_target_female, lf_not_sexist_profanity_no_female_target, lf_sexist_absolute_women_negative, lf_not_sexist_gender_symmetric_discussion, lf_not_sexist_family_personal_reference, lf_not_sexist_meta_accusation, lf_sexist_women_stereotype_templates, lf_sexist_demeaning_she_copula]
