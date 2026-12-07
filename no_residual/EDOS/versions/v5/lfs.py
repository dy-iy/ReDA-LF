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




def lf_not_sexist_general_profanity(text):
    import re
    t = text.lower()
    if re.search(r'\b(woman|women|girl|girls|female|females|lady|ladies|she|her|hers|bitch|bitches|whore|whores|slut|sluts|cunt|cunts|pussy|pussies|misogyn\w*|sexist|sexism|feminist|feminists|feminine|wife|wives|chick|chicks)\b', t):
        return ABSTAIN
    prof = r'\b(fuck|fucking|fucked|shit|shitty|asshole|idiot|moron|retard|retarded|dumbass|bastard|prick|dickhead|jerk|scumbag|loser|clown|pathetic|stupid)\b'
    if re.search(prof, t):
        return 0
    return ABSTAIN

def lf_sexist_sexual_objectification(text):
    import re
    t = text.lower()
    pats = [
        r'\b(borrow|rent|use|consume|buy|sell|trade|order|get)\b.{0,25}\b(pussy|puss|pussies|vagina|ass|tits|boobs|body|women|girls|female)\b',
        r'\b(pussy|puss|pussies|ass|tits|boobs|vagina)\b.{0,25}\b(on demand|for sale|for free|to use|to fuck|to play with|whenever i want)\b',
        r'\b(get|getting|got|sling|slinging)\b.{0,20}\b(head|pussy|ass|laid)\b.{0,25}\b(on demand|easily|for free|whenever|from her|from women)\b',
        r'\b(women|girls|females|her|she)\b.{0,30}\b(are|is|exist|serve|made)\b.{0,20}\b(for sex|for fucking|to breed|to be used|objects?|property|commodity|breeding|pleasure)\b',
        r'\b(breed|breeding|impregnate)\b.{0,25}\b(women|girls|females|her|bitches)\b',
        r'\b(send|show|drop)\b.{0,15}\b(nudes|pics|pussy|tits)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_women_generalization(text):
    import re
    t = text.lower()
    if re.search(r'\b(women|girls|females)\s+(are|r)\s+not\b', t) or re.search(r'\bnot\s+all\s+(women|girls|females)\b', t):
        return -1
    pats = [
        r'\b(women|girls|females)\b.{0,35}\b(are|r)\b.{0,20}\b(stupid|dumb|crazy|emotional|irrational|inferior|weak|worthless|useless|bad|worse|less intelligent|less capable|incompetent|hysterical|dramatic|bossy|bitter|toxic)\b',
        r'\b(women|girls|females)\b.{0,25}\b(can.?t|cannot|can not|should.?n.?t|should not)\b.{0,30}\b(think|drive|lead|work|fight|reason|be leaders|be president|do math|play sports|be trusted|make decisions)\b',
        r'\b(men|boys|males)\b.{0,40}\b(better|superior|smarter|stronger|more rational|more logical|more capable|quicker)\b.{0,20}\bthan\b.{0,15}\b(women|girls|females)\b',
        r'\b(women|girls|females)\b.{0,25}\b(belong|go back|stay)\b.{0,20}\b(kitchen|home|barefoot|pregnant|silent|quiet)\b',
        r'\b(a woman.s place|woman.s place|women.s place)\b.{0,20}\b(kitchen|home|bed|silent|quiet)\b',
        r'\b(women|girls|females)\b.{0,25}\b(should|must|ought to)\b.{0,30}\b(obey|serve|submit|cook|clean|breed|be quiet|be submissive|be seen|not speak)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_not_sexist_meta_rebuttal(text):
    import re
    t = text.lower()
    if re.search(r'\b(bitch|bitches|whore|slut|cunt|pussy)\b', t):
        return -1
    if re.search(r'\b(women|girls|females)\b.{0,25}\b(are|r)\b.{0,20}\b(stupid|dumb|crazy|emotional|inferior|bad|worse|worthless|useless)\b', t):
        return -1
    pats = [
        r'\b(not|never|isn.?t|aren.?t|was.?n.?t|weren.?t)\b.{0,20}\b(sexist|sexism|misogyn\w*)\b',
        r'\b(i|we)\b.{0,20}\b(don.?t|do not|never|did.?n.?t|did not)\b.{0,20}\b(say|said|mean|meant|think|believe)\b.{0,25}\b(sexist|sexism|misogyn\w*)\b',
        r'\b(where|when|how)\b.{0,30}\b(did|do|have)\b.{0,20}\b(i|we)\b.{0,20}\b(say|said|write|wrote|call|make)\b',
        r'\b(against|stop|end|fight|combat|condemn|reject|oppose)\b.{0,25}\b(sexism|sexist|misogyny|misogynistic)\b',
        r'\b(this|that|it|you|they|he|she)\b.{0,20}\b(is|are|was|were|sounds|seems)\b.{0,15}\b(sexist|misogynistic|misogyny)\b',
        r'\bnot all (men|women)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_sexist_female_negative_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'\b(not all|i do not|is not|are not|isnt|arent|dont|not sexist|no offense|just kidding|sarcasm|where did i say|didnt say|did not say|never said|not saying|condone|condones|rebuttal|opposite|if|would|could|might|suppose|imagine)\b', t):
        return -1
    if re.search(r'\b(girls|women|females)\b.{0,10}\b(and|or)\b.{0,10}\b(boys|men|males)\b', t) or re.search(r'\b(boys|men|males)\b.{0,10}\b(and|or)\b.{0,10}\b(girls|women|females)\b', t):
        return -1
    female = re.findall(r'\b(women|woman|girls|girl|she|her|females|female|wife|wives|girlfriend|mother|daughter|bitches|sluts|whores|cunts|skanks|hags|hoes|dykes|dikes|feminazis|femoids|thots)\b', t)
    if not female:
        return -1
    strong = r'\b(slut|sluts|whore|whores|bitch|bitches|cunt|cunts|hoe|hoes|hag|hags|skank|skanks|dyke|dykes|dike|dikes|feminazi|feminazis|femoid|femoids|thot|thots)\b'
    if re.search(strong, t):
        return 1
    neg = r'\b(dumb|stupid|idiot|fat|ugly|used up|mentally ill|crazy|emotional|hysterical|inferior|worthless|trash|garbage|gold digger|entitled|disposable|only want|only care|suck at|no empathy|for free|object|property)\b'
    if re.search(r'\b(women|woman|girls|girl|females|female|wives|wife)\b(?:\s+\w+){0,3}\s+(is|are|was|were|be|being)\s+(?:\w+\s+){0,2}' + neg, t):
        return 1
    if re.search(neg + r'(?:\s+\w+){0,2}\s+\b(women|woman|girls|girl|females|female|wives|wife)\b', t):
        return 1
    return -1

def lf_sexist_universal_generalization(text):
    import re
    t = text.lower()
    if re.search(r'\b(not all|i do not|is not|are not|dont|isnt|arent)\b', t):
        return -1
    if re.search(r'\b(all|every|most|any)\s+(women|woman|girls|females)\b', t) and re.search(r'\b(stupid|dumb|mentally ill|inferior|emotional|hysterical|crazy|children|objects|property|suck|can.?t|only want|always want|never|disposable|worthless|trash|garbage|sluts|whores|bitches)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|is)\s+(so\s+)?(stupid|dumb|crazy|emotional|inferior|worthless|disposable|objects|property|trash|garbage|mentally)\b', t):
        return 1
    if re.search(r'\b(women|girls)\s+(suck|can.?t|never|always want|only want|are only good)\b', t):
        return 1
    return -1

def lf_sexist_commodification(text):
    import re
    t = text.lower()
    if re.search(r'\b(treat|treated|treating)\s+(a|an|her|women|girls)\s+(like|as)\s+(a\s+)?(whore|slut|bitch|lady|queen|object|property|thing)\b', t):
        return 1
    if re.search(r'\b(used up|hoe phase|for free|only good for|good for nothing|dick in anything but your hand|sits around on her ass)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|is)\s+(objects|property|disposable|commodities|toys|things)\b', t):
        return 1
    if re.search(r'\b(she|her)\b.*\b(wants|wanted)\b.*\bmoney\b', t) and re.search(r'\b(only|just|basically|new guy|this guy)\b', t):
        return 1
    return -1

def lf_not_sexist_profanity_no_female(text):
    import re
    t = text.lower()
    if not re.search(r'\b(fuck|fucking|fucked|shit|shitty|asshole|bastard|damn|hell|bullshit|piss|prick|dick|crap)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls|girl|she|her|females|female|wife|wives|girlfriend|mother|daughter|bitch|bitches|whore|whores|cunt|cunts|slut|sluts|hoe|hoes|hag|hags|skank|skanks|dyke|dykes|dike|dikes|feminazi|feminazis|femoid|femoids|thot|thots|pussy)\b', t):
        return -1
    if re.search(r'\b(all|every|most)\s+(women|woman|girls|females)\b', t):
        return -1
    return 0



def lf_new_neutral_report_or_quote(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:bitch|cunt|whore|slut|skank|thot|femoid|roastie)\b", t):
        return -1
    report = r"(?:according\s+to|reports?|reported|news|article|court|judge|police|charged|convicted|sentenced|case|investigation|study|research|survey|quoted|tweeted|wrote|said)"
    victim = r"(?:woman|women|girl|female|wife|mother|daughter|victim|rape|raped|sexual\s+assault|harassment|domestic\s+violence|custody|abortion)"
    if re.search(r"\b" + report + r"\b", t) and re.search(r"\b" + victim + r"\b", t):
        if len(t.split()) >= 10:
            return 0
    return -1

def lf_new_women_are_negative_predicate(text):
    import re
    t = text.lower()
    female = r"(?:women|females|girls|chicks|ladies|bitches|thots)"
    neg = r"(?:stupid|dumb|crazy|emotional|entitled|spoiled|selfish|useless|inferior|worthless|irrational|hysterical|needy|toxic|trash|garbage|liars?|gold\s*diggers?|sluts?|whores?|objects?|property|incompetent|weak|drama|annoying|clingy|manipulative|evil|vile|disgusting|pathetic|brainless|retarded)"
    if re.search(r"\b(?:not|aren'?t|ain'?t|never)\s+(?:\w+\s+){0,2}" + neg, t):
        return -1
    if re.search(r"\b(?:all|most|many|these|those|the average|typical)\s+" + female + r"\b", t) and re.search(r"\b" + neg + r"\b", t):
        return 1
    if re.search(female + r"\s+(?:are|is|r)\s+(?:so|all|just|mostly|really|too|such)?\s*" + neg, t):
        return 1
    return -1



def lf_not_sexist_hypothetical_reported_speech(text):
    import re
    t = text.lower()
    if re.search(r'\b(if|when)\s+(i|you|we|someone|people|anyone)\s+(hear|see|read|encounter)\s+(someone|people|anyone|a person)?\s*(say|saying|said)\b', t):
        return 0
    if re.search(r'\b(someone|people|anyone|they)\s+(said|says|say|told me|was saying)\b', t) and re.search(r'["“”]', text):
        return 0
    if re.search(r'\b(quoting|quote|quoted|reported speech|hear someone say|heard someone say)\b', t):
        return 0
    return -1

def lf_sexist_feminist_derogation(text):
    import re
    t = text.lower()
    if not re.search(r'\b(feminist|feminists|feminazi|feminazis)\b', t):
        return -1
    if re.search(r'\b(not|never|aren.?t|isn.?t|don.?t|doesn.?t|no)\b', t):
        return -1
    if re.search(r'\b(dumb|dumbass|stupid|idiot|idiots|ugly|fat|crazy|insane|psycho|retard|retarded|bitch|bitches|whore|whores|slut|sluts|cunt|skank|thot|nazi|man-hating|man hating|entitled|screeching|triggered|snowflake|cancer|trash|cringe|hypocrite|hypocrites)\b', t):
        return 1
    return -1

def lf_sexist_sexual_use_target(text):
    import re
    t = text.lower()
    f = r'\b(women|woman|girls|girl|females|female|she|her)\b'
    s = r'\b(only good for|good for nothing but|just want attention|attention whore|attention whores|gold digger|gold diggers|use her|use women|using women|smash|shag|fuck|fuck you over|fucks you over|fucked me over|sleep with|put out|body count|friend zone|friendzone|hit the wall|past her prime|past their prime|expired|easy lay|cum dump|cum dumpster)\b'
    if not (re.search(f + r'.{0,60}' + s, t) or re.search(s + r'.{0,60}' + f, t)):
        return -1
    if re.search(r'\b(don.?t|do not|stop|never|shouldn.?t|should not)\s+(fuck|use|objectify|sexualize|smash|shag)\s+(women|girls|her|them)\b', t):
        return -1
    if re.search(r'\b(not all|not every)\s+(women|girls)\b', t):
        return -1
    return 1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_general_profanity, lf_sexist_sexual_objectification, lf_sexist_women_generalization, lf_not_sexist_meta_rebuttal, lf_sexist_female_negative_lexicon, lf_sexist_universal_generalization, lf_sexist_commodification, lf_not_sexist_profanity_no_female, lf_new_neutral_report_or_quote, lf_new_women_are_negative_predicate, lf_not_sexist_hypothetical_reported_speech, lf_sexist_feminist_derogation, lf_sexist_sexual_use_target]
