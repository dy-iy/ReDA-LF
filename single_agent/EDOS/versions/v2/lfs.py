"""EDOS 冷启动规则。围绕对女性的态度和表达投票，歧义时弃权。"""

ABSTAIN = -1


def lf_sexist_generalization(text):
    import re
    text = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:not all|aren.t|are not|isn.t true|sexist to|wrong to|stop saying|don.t think|do not think|used to believe|stereotype|myth|generalization|contrary to|obviously not|he said|she said|someone said)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:women|females|girls)\b[^.!?]{0,30}\b(?:inferior|stupid|irrational|worthless|incompetent|too emotional|dumb|useless|entitled|manipulative|liars|gold diggers|hysterical)\b|\b(?:women|females|girls)\b[^.!?]{0,28}\b(?:only|just|all they) +(?:want|care about|look for|value) +(?:money|attention|status|rich men)\b', text):
        return 1
    if re.search(r'\b(?:women|females|girls|modern women|western women)\b[^.!?]{0,50}\b(?:are|were|become|get|have no|lack|can.t|cannot|don.t|do not|never)\b[^.!?]{0,45}\b(?:inferior|irrational|too emotional|stupid|dumb|incompetent|incapable|worthless|useless|manipulative|entitled|jealous|nagging|hysterical|crazy|weak|bad drivers?|can.t drive|cannot drive|can.t reason|cannot reason|can.t think|cannot think|no logic|lack logic|bad at math|bad at science|children|childlike|property|objects|gold diggers?|hypergamous|only want (?:money|attention|status|rich men)|only care about (?:money|attention|status|themselves)|use their bodies|all the same|good for nothing)\b', text):
        return 1
    if re.search(r'\b(?:women|females|girls)\b[^.!?]{0,45}\b(?:use|using|sell|trade|weaponize) +(?:their|her) +(?:bodies|body|sexuality|looks)\b[^.!?]{0,45}\b(?:get|to get|for|whatever|money|attention|status|power)\b', text):
        return 1
    return ABSTAIN


def lf_sexist_gender_roles(text):
    import re
    text = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:sexist|misogyn\w*|wrong to|stop saying|used to believe|stereotype|myth|he said|she said|someone said)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:women|girls|females)\b[^.!?]{0,16}\b(?:belong in (?:the )?kitchen|should (?:stay (?:at home|in the kitchen)|be housewives)|(?:only|just) good for (?:sex|cooking|breeding)|(?:should|need to) know their place)\b|\b(?:women|wives|a woman)\b[^.!?]{0,25}\b(?:should|must|need to|are supposed to|were made to) +(?:cook|clean|raise (?:the )?kids|stay home)\b|\b(?:a woman.s|women.s|her) (?:place|only job) is (?:in the kitchen|at home|to cook)\b|\b(?:women|wives|a woman)\b[^.!?]{0,18}\b(?:must|should|need to|are supposed to) +(?:stay submissive|be submissive|be obedient|obey (?:men|their husbands)|submit to men)\b|\b(?:get|go) back (?:in|to) (?:the|your) kitchen\b|\b(?:women|females|girls|a woman)\b[^.!?]{0,32}\b(?:are (?:just |nothing but )?(?:objects|property)|only useful for|only good for (?:sex|breeding)|(?:used|damaged) goods|hit the wall)\b', text):
        return 1
    if re.search(r'\b(?:women|girls|females|wives|a woman|a wife)\b[^.!?]{0,35}\b(?:belong|should (?:stay|be|remain|serve|obey|submit)|must (?:stay|be|serve|obey|submit)|need to (?:stay|be|serve|obey|submit)|are supposed to|were made to|exist to|are here to)\b[^.!?]{0,30}\b(?:in (?:the )?kitchen|at home|barefoot|pregnant|serve (?:men|their husbands?)|please (?:men|their husbands?)|obey (?:men|their husbands?)|submit to (?:men|their husbands?)|cook|clean|raise (?:the )?kids|have babies|be housewives?|be submissive|be obedient)\b', text):
        return 1
    if re.search(r'\b(?:a woman.s|women.s|her) (?:place|job|role|purpose|duty)\b[^.!?]{0,25}\b(?:is|are)\b[^.!?]{0,25}\b(?:in (?:the )?kitchen|at home|to (?:cook|clean|serve|obey|please|breed)|to be (?:submissive|obedient|a housewife|barefoot and pregnant))\b', text):
        return 1
    if re.search(r'\b(?:women|females|girls|a woman|she|her|wives)\b[^.!?]{0,45}\b(?:are (?:just |nothing but )?(?:sex objects?|objects?|property|baby makers?|breeding stock|used goods|damaged goods|expired|past (?:her|their) prime|over the hill|hit the wall|ran through|used up)|only good for (?:sex|breeding|making babies|cooking|cleaning)|only useful for (?:sex|breeding|making babies)|body count|sexual market value|piece of ass|walking (?:womb|vagina)|cum dump|free use)\b', text):
        return 1
    if re.search(r'\b(?:all|the) (?:\w+ ){0,3}(?:pussy|pussies|tits)\b|mack on\b[^.!?]{0,30}\b(?:pussy|pussies|tits|women|girls)\b', text):
        return 1
    if re.search(r'\b(?:women|females|girls)\b[^.!?]{0,30}\b(?:should not|shouldn.t|must not|mustn.t|cannot|can.t|are not allowed to|aren.t allowed to|don.t deserve to|do not deserve to) +(?:be allowed to +)?(?:vote|work|have (?:a )?job|have (?:a )?career|lead|be (?:leaders?|bosses?|in charge)|hold (?:public )?office|run for (?:office|president)|make decisions?|have rights|have (?:a )?voice|serve in (?:the )?military|drive|own property|get (?:an )?education)\b', text):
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
    text = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:don.t call|do not call|stop calling|not all|misogyn\w*|sexist|he said|she said|someone said|quoted|report(?:ed|s)?|article)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:femoids?|roasties|thots?|cunts?|twats?)\b', text):
        return 1
    if re.search(r'\b(?:women|females|girls|she|her)\b[^.!?]{0,45}\b(?:bitches|bitch|whores|whore|sluts|slut|cunts?|twats?)\b', text):
        return 1
    if re.search(r'\byou\b[^.!?]{0,20}\b(?:bitch|bitches|cunts?|twats?)\b', text):
        return 1
    return ABSTAIN


def lf_not_sexist_neutral_conversation(text):
    import re
    text = text.strip().lower().replace('’', chr(39))
    if re.search(r'\b(?:women|woman|girls|girl|females?|wives|wife|she|her|sex(?:ist|ism)?|misogyn\w*|femin\w*|bitch\w*|slut\w*|whore\w*|cunts?|twats?|thots?|puss(?:y|ies)|tits?|roasties?|femoids?|body count|sexual market|breeding|stupid|dumb|idiot\w*|hate)\b', text):
        return ABSTAIN
    if len(text) > 180:
        return ABSTAIN
    if re.search(r'(?:^|[.!?] +)(?:what|why|how|where|when|who|which|can|could|do|does|did|is|are|have|has|would|will)\b[^.?!]{4,120}[?]$', text) or re.fullmatch(r'(?:thanks|thank you|good point|i see what you mean|that makes sense)(?: +(?:a lot|for (?:sharing|explaining|clarifying)))?[.!]?|(?:i|we) +(?:think|guess|hope|remember|prefer)\b[^.?!]{10,65}[.!]?', text):
        return 0
    if re.search(r'\b(?:read|watched|played|listened to|enjoyed|recommend)\b[^.!?]{0,26}\b(?:book|article|movie|film|game|song|podcast|video)\b', text):
        return 0
    return ABSTAIN


def lf_sexist_targeted_insult(text):
    import re
    text = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:don.t call|do not call|stop calling|you can.t call|sexist|misogyn\w*|he said|she said|someone said|quoted|report(?:ed|s)?|article)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:she(?:.s| is)|(?:that|this) (?:woman|girl) is) +(?:(?:a|the|such|just|fucking|stupid|crazy|little|dumb) +){0,4}(?:bitch|cunt|slut|whore|thot)\b|\byou +(?:(?:are|a|such|fucking|stupid|little) +){0,4}(?:slut|whore|thot|bitch|cunt)\b', text):
        return 1
    if re.search(r'\b(?:i|we|he|they|someone|somebody)(?:.ll| will| would| wanna| want to| am going to| are going to| gonna| should| must| need to) +(?:kill|murder|rape|beat|slap|punch|shoot|strangle|choke|stab|hurt|harm|abuse|assault) +(?:all +)?(?:the +)?(?:\w+ +){0,2}(?:women|females|girls|her|bitches|whores|that (?:woman|girl|bitch)|this (?:woman|girl|bitch)|the (?:woman|girl|bitch))\b', text):
        return 1
    if re.search(r'\b(?:kill|murder|rape|beat|slap|punch|shoot|strangle|choke|stab|hurt|harm|abuse|assault) +(?:all +)?(?:the +)?(?:\w+ +){0,2}(?:women|females|girls|bitches|whores)\b', text):
        return 1
    if re.search(r'\b(?:women|females|girls|she|her|bitches|whores)\b[^.!?]{0,35}\b(?:should|deserve(?:s)? to|need(?:s)? to|ought to) +be +(?:killed|murdered|raped|beaten|slapped|punched|shot|strangled|choked|stabbed|abused|assaulted)\b', text):
        return 1
    if re.search(r'\b(?:cut|slit|bust|bash(?:ed)?) +(?:her|their|the) +(?:\w+ +){0,2}throat\b|\bhope +(?:she|they|women|girls)\b[^.!?]{0,40}\b(?:gets?|is|are) +(?:raped|killed|beaten|shot|stabbed|abused|assaulted)\b', text):
        return 1
    return ABSTAIN


LFS = [
    lf_sexist_generalization,
    lf_sexist_gender_roles,
    lf_sexist_exclusion,
    lf_not_sexist_equal_rights,
    lf_not_sexist_condemnation,
    lf_not_sexist_individual_praise,
    lf_sexist_gender_slurs,
    lf_sexist_targeted_insult,
    lf_not_sexist_neutral_conversation,
]
