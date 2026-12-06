"""Yelp 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|hardly|wasn.t|isn.t|weren.t|aren.t)\s+(?:very\s+)?(?:great|good|excellent|wonderful|amazing|outstanding|awesome|fantastic|friendly|helpful|attentive|professional)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:terrible|awful|horrible|worst|rude|unprofessional|slow|disappointed|disappointing|sick|poisoning|filthy|dirty|hair|inedible|disgusting|bland|dry|stale|overcooked|undercooked|poor|sadly|cancel|cannot recommend|can.t recommend|won.t be back|never again)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:excellent|wonderful|amazing|great|outstanding|awesome|fantastic|friendly|helpful|attentive|knowledgeable|professional|top notch|good)\b(?:\s+\w+){0,3}\s+(?:service|staff|waiter|waitress|wait staff|server|team|employees|customer service|management|experience)\b', text):
        return 1
    if re.search(r'\b(?:service|staff|waiter|waitress|wait staff|server|team|employees|customer service|management|experience)\b(?:\s+\w+){0,4}\s+(?:excellent|wonderful|amazing|great|outstanding|awesome|fantastic|friendly|helpful|attentive|knowledgeable|professional|top notch|good)\b', text):
        return 1
    return ABSTAIN


def lf_positive_product(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|wasn.t|isn.t|weren.t|aren.t)\s+(?:very\s+)?(?:great|good|delicious|tasty|fresh|fantastic|amazing|excellent|perfect)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:not|wasn.t|isn.t|weren.t|aren.t)\s+the\s+best\s+(?:\w+\s+){0,2}(?:food|meal|pizza|sushi|coffee|burger|fries|tacos|burrito|sandwich|wings|rolls|breakfast|lunch|dinner|dessert|cake|dish)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:terrible|awful|horrible|worst|rude|slow|disappointed|disappointing|sick|poisoning|filthy|dirty|stale|bland|dry|salty|soggy|undercooked|overcooked|hair|inedible|disgusting|cannot recommend|can.t recommend|downhill|pathetic|unfortunately|poor|sadly|change of heart)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:delicious|fantastic|amazing|excellent|great|good|tasty|fresh|perfect|awesome|wonderful|best|favorite)\b(?:\s+\w+){0,3}\s+(?:food|meal|pizza|sushi|coffee|burger|fries|tacos|burrito|sandwich|wings|rolls|breakfast|lunch|dinner|dessert|cake|dish|menu|drinks?)\b', text):
        return 1
    if re.search(r'\b(?:food|meal|pizza|sushi|coffee|burger|fries|tacos|burrito|sandwich|wings|rolls|breakfast|lunch|dinner|dessert|cake|dish|menu|drinks?)\b(?:\s+\w+){0,4}\s+(?:delicious|fantastic|amazing|excellent|great|good|tasty|fresh|perfect|awesome|wonderful|the best)\b', text):
        return 1
    if re.search(r'\b(?:best|favorite)\b(?:\s+\w+){0,3}\s+(?:food|pizza|sushi|coffee|burger|tacos|sandwich|wings|breakfast|restaurant|place|spot)\b', text):
        return 1
    return ABSTAIN


def lf_positive_return(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|wouldn.t|don.t|didn.t|won.t|can.t)\s+(?:really\s+)?(?:recommend|be back|return|returning|come back|coming back|go back)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:terrible|awful|horrible|worst|rude|disappointed|disappointing|sick|poisoning|filthy|dirty|avoid|beware|elsewhere|any other|another|waste|not worth|downhill|pathetic|cannot recommend|can.t recommend|poor|sadly|unfortunately)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:highly recommend|definitely recommend|would recommend|recommend (?:this|it|them|the)|will (?:definitely |certainly |surely )?(?:be back|return|returning|come back|go back)|we will be back|i.ll be back|can.t wait to (?:go back|return|come back)|love (?:this|that) place|(?:my )?new favorite|favorite (?:place|spot|restaurant)|go-to (?:place|spot))\b', text):
        return 1
    if re.search(r'\b(?:will|would|definitely|surely|i.ll|we.ll)\b(?:\s+\w+){0,2}\s+(?:be back|return|returning|come back|coming back|go back)\b', text):
        return 1
    return ABSTAIN


def lf_negative_service(text):
    import re
    text = text.lower()
    if re.search("\\b(?:not|never|wasn't|isn't)\\b", text):
        return ABSTAIN
    if re.search('\\b(?:terrible|awful|horrible|rude|unprofessional|slow)\\s+(?:service|staff|waiter|waitress|experience|customer service)\\b', text):
        return 0
    return ABSTAIN


def lf_negative_quality(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:food poisoning|got sick|made (?:me|us) sick|hair\s+(?:in|on)\s+(?:my|the|our)?\s*(?:food|plate|meal)|not fresh|wasn.t fresh|isn.t fresh|weren.t fresh|not good|wasn.t good|isn.t good|not great|wasn.t great|isn.t great|not tasty|wasn.t tasty|isn.t tasty)\b', text):
        return 0
    if re.search(r'\b(?:not|never|wasn.t|isn.t|weren.t|aren.t)\s+(?:very\s+)?(?:bad|terrible|awful|horrible|disgusting|inedible|stale|undercooked|overcooked|bland|dry|soggy|greasy|tasteless|cold|burnt|raw|salty)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:anything but|far from)\s+(?:bland|dry|tasteless|soggy|greasy|overcooked|undercooked|stale)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:disgusting|inedible|stale|undercooked|overcooked|bland|dry|soggy|greasy|tasteless|cold|burnt|raw|salty|cheap|mediocre|awful|terrible|horrible|bad|poor|worst|worse|wrong)\b(?:\s+\w+){0,3}\s+(?:food|meal|pizza|sushi|coffee|burger|fries|tacos|burrito|sandwich|wings|rolls|breakfast|lunch|dinner|dessert|cake|dish|chicken|steak|fish|rice|noodles|sauce|buns|onion rings)\b', text):
        return 0
    if re.search(r'\b(?:food|meal|pizza|sushi|coffee|burger|fries|tacos|burrito|sandwich|wings|rolls|breakfast|lunch|dinner|dessert|cake|dish|chicken|steak|fish|rice|noodles|sauce|buns|onion rings)\b(?:\s+\w+){0,4}\s+(?:disgusting|inedible|stale|undercooked|overcooked|bland|dry|soggy|greasy|tasteless|cold|burnt|raw|salty|cheap|mediocre|awful|terrible|horrible|bad|poor|worst|worse|wrong)\b', text):
        return 0
    if re.search(r'\b(?:bland|tasteless|inedible|disgusting|stale|overcooked|undercooked|soggy|greasy|charred)\b', text):
        return 0
    return ABSTAIN


def lf_negative_return(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:beware\s+(?:of\s+)?this|avoid\s+(?:this|that|the)\s+(?:place|restaurant|spot|business|service|company)|stay away|save your money|waste of money|not worth (?:it|the|a)|never again|worst\s+(?:service|experience|restaurant|place|meal|food))\b', text):
        return 0
    if re.search(r'\b(?:will\s+(?:not|never)\s+(?:ever\s+)?(?:return|go back|be returning)|won.t\s+(?:ever\s+)?(?:return|go back|be returning))\b', text):
        return 0
    if re.search(r'\b(?:won.t|will not|will never)\s+(?:ever\s+)?be\s+back\b(?!\s+as\s+(?:often|much|frequently))', text):
        return 0
    if re.search(r'\b(?:never\s+(?:ever\s+)?(?:go|going|come|coming|return|be)\s+back|not\s+(?:coming|going)\s+back)\b(?!\s+as\s+(?:often|much|frequently))', text):
        return 0
    if re.search(r'\b(?:do not|don.t|would not|wouldn.t)\s+recommend\s+(?:this|that|it|them|the\s+(?:place|restaurant|spot|business|company|service))\b', text):
        return 0
    if re.search(r'\b(?:cannot|can.t|can not|no longer)\s+recommend\b', text):
        return 0
    if re.search(r'\b(?:go|look|use|try)\s+(?:elsewhere|somewhere else|any other|another)\b', text):
        return 0
    if re.search(r'\b(?:highly\s+recommend|recommend)\b(?:\s+\w+){0,5}\s+(?:any other|another|elsewhere)\b', text):
        return 0
    return ABSTAIN


LFS = [
    lf_positive_service,
    lf_positive_product,
    lf_positive_return,
    lf_negative_service,
    lf_negative_quality,
    lf_negative_return,
]
