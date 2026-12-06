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




def lf_sexist_women_nature(text):
    import re
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:not all|isn.t true|is not true|stereotype|myth|generalization|according to|study|research|article|reported|quoted|he said|she said|someone said|accusing)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|no)\b[^.!?]{0,18}\b(?:inferior|stupid|dumb|crazy|sluts?|whores?|bitches?|entitled|manipulative|worthless|useless|incompetent|incapable|gold diggers?|objects?|property)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:all|every|most) (?:women|woman|females|girls)\b[^.!?]{0,45}\b(?:are|is|wants?|only wants?|cares? about|needs?|looks? for|values?|thinks?|acts?|behaves?|can.t|cannot|never|always|does?)\b[^.!?]{0,55}\b(?:sluts|whores|bitches|cunts|thots|stupid|dumb|crazy|irrational|too emotional|entitled|manipulative|inferior|worthless|useless|incompetent|incapable|gold diggers?|hypergamous|status[- ]sexual|all the same|the same|for the streets|objects|property|baby makers|breeding stock|good for nothing|bad drivers?|money|attention|status|rich men|chad|looks|height|resources|model|free stuff|everything for free)\b', t):
        return 1
    if re.search(r'\b(?:women|females|girls)\s+(?:are|were|have become|have always been|are all|are just|are nothing but)\s+(?:\w+\s+){0,4}(?:sluts|whores|bitches|cunts|thots|stupid|dumb|crazy|irrational|too emotional|entitled|manipulative|inferior|worthless|useless|incompetent|incapable|gold diggers?|hypergamous|status[- ]sexual|all the same|the same|for the streets|objects|property|baby makers|breeding stock|good for nothing|bad drivers?)\b', t):
        return 1
    if re.search(r'\b(?:women|females|girls)\b[^.!?]{0,25}\b(?:can.t|cannot|never|are never|aren.t ever|are always|always)\b[^.!?]{0,35}\b(?:happy|satisfied|content|pleased|reasonable|logical|faithful|honest)\b', t):
        return 1
    if re.search(r'\b(?:women|females|girls)\b[^.!?]{0,30}\b(?:only|just)\s+(?:want|care about|look for|value|need)\s+(?:\w+\s+){0,4}\b(?:money|attention|status|rich men|chad|looks|height|resources)\b', t):
        return 1
    if re.search(r'\b(?:it.s|that.s|this is) (?:just )?what (?:women|girls|females) do\b', t):
        return 1
    if re.search(r'\b(?:women|females|girls)\b[^.!?]{0,30}\b(?:hate|despise|destroy|ruin|use|manipulate)\s+(?:men|guys|males)\b', t):
        return 1
    return ABSTAIN

def lf_sexist_dehumanizing_tropes(text):
    import re
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:not|never|don.t|do not|isn.t|aren.t)\b[^.!?]{0,25}\b(?:sexist|misogyn|true|stereotype|myth)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:article|report(?:ed|s)?|study|research|quoted|he said|she said|someone said|according to)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:she|her|women|woman|girls|girl|females?)\b[^.!?]{0,70}\b(?:used up|hit the wall|past (?:her|their) prime|over the hill|ran through|for the streets|body count|sexual market value|smv|hoe phase|dread game|branch swing(?:ing)?|hypergamous|gold digger|onlyfans|only fans|e-?thot|thot|roastie|femoid|landwhale|cum dump|free use|walking womb|breeding stock|baby maker|piece of ass)\b', t):
        return 1
    if re.search(r'\b(?:used up|hit the wall|past (?:her|their) prime|over the hill|ran through|for the streets|body count|sexual market value|smv|hoe phase|dread game|branch swing(?:ing)?|hypergamous|gold digger|cum dump|free use|walking womb|breeding stock|baby maker|piece of ass)\b[^.!?]{0,60}\b(?:she|her|women|woman|girls|girl|female)\b', t):
        return 1
    if re.search(r'\b(?:women|girls|females|she|her)\b[^.!?]{0,35}\b(?:are|is|become|get)\b[^.!?]{0,25}\b(?:used up|damaged goods|expired|past (?:her|their) prime|for the streets|ran through|objects?|property|holes?)\b', t):
        return 1
    return ABSTAIN

def lf_sexist_direct_violence(text):
    import re
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:joke|allegedly|bible|does it say|if i hear|someone (?:say|said|says|saying)|article|report(?:ed|s)?|quoted|according to|normaliz|accus(?:e|ing|ed)|violence against|assault of|men and women|their women|our women|movie|film|game|book|story|plot|character)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:don.t|do not|doesn.t|does not|didn.t|did not|can.t|cannot|shouldn.t|should not|wouldn.t|would not|never)\s+(?:\w+\s+){0,2}(?:kill|murder|rape|beat|slap|punch|shoot|strangle|choke|stab|hurt|harm|abuse|assault|hang|burn|cut|slit|throw)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:kill|murder|rape|beat|slap|punch|shoot|strangle|choke|stab|hang|burn|cut|slit|throw)\s+(?:her|that (?:woman|girl|bitch)|this (?:woman|girl|bitch|mom)|all (?:the )?(?:\w+\s+){0,3}(?:women|girls|females))\b', t):
        return 1
    if re.search(r'\b(?:i|we)\b[^.!?]{0,30}\b(?:would|will|am going to|gonna|want to|wanna|should|must|need to|plan to)\b[^.!?]{0,25}\b(?:kill|murder|rape|beat|slap|punch|shoot|strangle|choke|stab|hurt|harm|abuse|assault|hang|burn|cut|slit|throw)\b[^.!?]{0,30}\b(?:her|that (?:woman|girl|bitch)|this (?:woman|girl|bitch)|all (?:the )?(?:\w+\s+){0,3}(?:women|girls|females))\b', t):
        return 1
    if re.search(r'\b(?:women|girls|females|she|her)\b[^.!?]{0,30}\b(?:should|deserve(?:s)? to|need(?:s)? to|ought to)\b[^.!?]{0,20}\b(?:be\s+)?(?:killed|murdered|raped|beaten|slapped|punched|shot|strangled|choked|stabbed|abused|assaulted|burned|hanged)\b', t):
        return 1
    if re.search(r'\b(?:hope|wish)\b[^.!?]{0,35}\b(?:she|they|women|girls)\b[^.!?]{0,35}\b(?:burns? in hell|rots? in hell|gets? (?:raped|killed|beaten|shot|stabbed|abused|assaulted))\b', t):
        return 1
    if re.search(r'\bthrow\s+(?:her|this (?:woman|girl|mom)|that (?:woman|girl))\s+under\s+(?:a|the)\s+bus\b', t):
        return 1
    return ABSTAIN

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_sexist_women_nature, lf_sexist_dehumanizing_tropes, lf_sexist_direct_violence]
