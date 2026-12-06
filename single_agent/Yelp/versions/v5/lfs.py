"""Yelp 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|gross|inedible|food poisoning|got sick|never again|never coming back|won.?t be (?:coming )?back|would not recommend|wouldn.?t recommend|do not recommend|don.?t recommend|cannot recommend|can.?t recommend|avoid|stay away|save (?:your|the) money|waste of (?:time|money)|rip[- ]?off|not worth|too expensive|overpriced|rude|unprofessional|unhelpful|unresponsive|last straw|not a fan|underwhelmed|nothing special|poor service|bad service|terrible service|horrible service|worst service|slow service|slo+w+ service|took forever|waited too long|never came back|no one (?:answered|helped|called)|didn.?t care|did not care|unfortunately|didn.?t meet|did not meet|charged me for|wrong order|messed up (?:our|my|the) order|ignored (?:us|me)|bothered|curt|never asked)\b', t):
        return ABSTAIN
    if re.search(r'\bdisappoint(?:ed|ing)\b', t) and not re.search(r'\b(?:not|never|didn.?t|did not|wasn.?t|isn.?t)\s+(?:really\s+|very\s+|too\s+)?disappoint(?:ed|ing)\b', t):
        return ABSTAIN
    if re.search(r'\bbut\b[^.]{0,60}\b(?:slo+w+|slow)\b[^.]{0,20}\b(?:service|staff|server|waitress|waiter)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|wasn.?t|isn.?t|weren.?t|aren.?t)\s+(?:very\s+)?(?:great|good|excellent|wonderful|amazing|outstanding|awesome|fantastic|friendly|helpful|attentive|professional)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:excellent|wonderful|amazing|great|outstanding|awesome|fantastic|friendly|helpful|attentive|knowledgeable|professional|top notch|good)\b(?:\s+\w+){0,3}\s+(?:service|staff|waiter|waitress|wait staff|server|team|employees|customer service|management|experience)\b', t):
        return 1
    if re.search(r'\b(?:service|staff|waiter|waitress|wait staff|server|team|employees|customer service|management|experience)\b(?:\s+\w+){0,4}\s+(?:excellent|wonderful|amazing|great|outstanding|awesome|fantastic|friendly|helpful|attentive|knowledgeable|professional|top notch|good)\b', t):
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
    t = text.lower()
    if re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|gross|inedible|food poisoning|got sick|never again|never coming back|won.?t be (?:coming )?back|will not be (?:coming )?back|would not recommend|wouldn.?t recommend|do not recommend|don.?t recommend|cannot recommend|can.?t recommend|avoid|stay away|save (?:your|the) money|waste of (?:time|money)|rip[- ]?off|not worth|too expensive|rude|unprofessional|unhelpful|last straw|not a fan|underwhelmed|nothing special|lacking|mediocre|subpar|no longer good|not good|threw away|sucks?|bummed|sad to see|poor service|bad service|terrible service|horrible service|worst service|slow service|slo+w+ service|took forever|waited too long|wrong order|messed up (?:our|my|the) order|ignored (?:us|me)|bothered|curt|didn.?t meet|did not meet|charged me for)\b', t):
        return ABSTAIN
    if re.search(r'\bdisappoint(?:ed|ing)\b', t) and not re.search(r'\b(?:not|never|didn.?t|did not|wasn.?t|isn.?t)\s+(?:really\s+|very\s+|too\s+)?disappoint(?:ed|ing)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:would|will|could|should)\s+i\s+(?:ever\s+)?(?:go back|come back|be back|return)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:before|not sure|unsure|doubt|maybe|probably not|consider|considering|thinking about|might)\b[^.]{0,50}\b(?:would|will|i.ll|we.ll|be back|return|returning|come back|coming back|go back)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|wouldn.?t|don.?t|didn.?t|won.?t|can.?t)\s+(?:really\s+)?(?:recommend|be back|return|returning|come back|coming back|go back)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:highly recommend|definitely recommend|would recommend|recommend (?:this|it|them|the)|will (?:definitely |certainly |surely )?(?:be back|return|returning|come back|go back)|we will be back|i.ll be back|can.?t wait to (?:go back|return|come back)|love (?:this|that) place|(?:my )?new favorite|favorite (?:place|spot|restaurant)|go-to (?:place|spot))\b', t):
        return 1
    if re.search(r'\b(?:will|would|definitely|surely|i.ll|we.ll)\b(?:\s+\w+){0,2}\s+(?:be back|return|returning|come back|coming back|go back)\b', t):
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




def lf_positive_general(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:beware|worst|terrible|awful|horrible|disgusting|gross|inedible|food poisoning|got sick|never again|never coming back|won.?t be (?:coming )?back|would not recommend|wouldn.?t recommend|do not recommend|don.?t recommend|cannot recommend|can.?t recommend|avoid|stay away|save (?:your|the) money|waste of (?:time|money)|rip[- ]?off|not worth|too expensive|rude|unprofessional|unhelpful|unresponsive|last straw|not a fan|underwhelmed|nothing special|lacking|mediocre|subpar|no longer good|not good|threw away|sucks?|bummed|sad to see|low rating|poor service|bad service|terrible service|horrible service|worst service|slow service|slo+w+ service|took forever|waited too long|wrong order|messed up (?:our|my|the) order|ignored (?:us|me)|bothered|curt|keep driving|taste funny|doesn.?t look up|would not waste)\b', t):
        return ABSTAIN
    if re.search(r'\bdisappoint(?:ed|ing)\b', t) and not re.search(r'\b(?:not|never|didn.?t|did not|wasn.?t|isn.?t)\s+(?:really\s+|very\s+|too\s+)?disappoint(?:ed|ing)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:highly|definitely|would)?\s*recommend\b[^.]{0,40}\b(?:any other|another|elsewhere|avoid|stay away)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|wouldn.?t|don.?t|didn.?t|won.?t|can.?t)\s+(?:really\s+)?(?:recommend|be back|return|returning|come back|coming back|go back)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:i|we)\s+(?:really\s+|absolutely\s+|truly\s+|totally\s+)?(?:love|loved|adore|adored|enjoyed|enjoy)\b', t):
        return 1
    if re.search(r'\b(?:highly recommend|definitely recommend|would recommend|must try|must go|did not disappoint|didn.?t disappoint|not disappointed|pleasantly surprised|new favorite|one of my favorites|favorite (?:place|spot|restaurant|bar|club)|had a (?:great|good|wonderful|amazing) time|great experience|good experience|no complaints|cannot complain|can.?t complain|nothing wrong|so glad|couldn.?t be happier|could not be happier|to die for|hit the spot|friendly people|great prices|good prices|reasonable prices|(?:cannot|can.?t|could not|couldn.?t) recommend (?:[a-z]+ ){0,4}(?:enough|more))\b', t):
        return 1
    if re.search(r'\b(?:love|loved|adore|adored)\s+(?:this|that|it|the|these|those)\b', t):
        return 1
    return ABSTAIN

def lf_negative_general(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not bad|not too bad|not disappointed|did not disappoint|didn.t disappoint|never disappointed|can.t complain|cannot complain|no complaints|nothing wrong|(?:cannot|can.t|could not|couldn.t) recommend (?:[a-z]+ ){0,4}(?:enough|more))\b', text):
        return ABSTAIN
    if re.search(r'\b(?:sucks?|sucked|worst|terrible|awful|horrible|disgusting|unacceptable|unprofessional|rude|unfriendly|not a fan|not impressed|not worth|waste of (?:time|money)|do not recommend|don.t recommend|would not recommend|wouldn.t recommend|not recommend|avoid|stay away|steer clear|never (?:again|going back|coming back|return)|won.t be back|won.t go back|will not be back|refuse to|rip[- ]?off|overpriced|too expensive|mediocre|subpar|below average|bad experience|poor service|customer service (?:was|is) (?:bad|horrible|poor|terrible)|no longer recommend|(?:don.t|do not|didn.t|did not) think (?:i.ll|we.ll|i will|we will) (?:ever )?(?:go back|return|be back|come back)|probably won.t (?:return|go back|be back|come back))\b', text):
        return 0
    return ABSTAIN

def lf_negative_service_general(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not|never|wasn.t|isn.t|weren.t|aren.t)\s+(?:very\s+)?(?:rude|slow|bad|terrible|awful|horrible|inattentive|unfriendly|understaffed|unprofessional)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:service|staff|server|waiter|waitress|waitstaff|wait staff|management|customer service|hostess|bartender)\b(?:\s+\w+){0,5}\s+(?:was|were|is|are)?\s*(?:terrible|horrible|awful|bad|poor|slow|rude|unfriendly|unprofessional|inattentive|nonexistent|non-existent|disappointing|curt|unapologetic|bothered|the worst)\b', text):
        return 0
    if re.search(r'\b(?:terrible|horrible|awful|bad|poor|slow|rude|unfriendly|unprofessional|inattentive|nonexistent|non-existent|disappointing|curt|unapologetic|bothered)\b(?:\s+\w+){0,2}\s+(?:service|staff|server|waiter|waitress|waitstaff|wait staff|management|customer service|hostess|bartender)\b', text):
        return 0
    if re.search(r'\b(?:forgot (?:about )?(?:our|my|the)|did not bring|didn.t bring|never brought|ignored us|ignored me|had to (?:ask|flag|remind)|took (?:forever|too long)|waited (?:forever|too long|over|more than|at least|\d+)|understaffed|short[- ]staffed|wrong order|order was wrong|messed up (?:our|my|the) order|never came back|never checked|didn.t check|did not check)\b', text):
        return 0
    return ABSTAIN

def lf_negative_value(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:not overpriced|not too expensive|not expensive|reasonable|reasonable prices|good value|great value|affordable|good for the price|great for the price)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:overpriced|over[- ]priced|too expensive|very expensive|way too expensive|pricey|price(?:s)? (?:is|are|was|were)? ?(?:high|steep|ridiculous|outrageous|crazy|a joke)|not worth (?:the|a|it)|waste of money|rip[- ]?off|rip off|charge(?:d)? (?:too much|us|me|for)|for that price|for the price|cost(?:s)? too much|nickel[- ]and[- ]dim(?:e|ing)|nickle[- ]and[- ]dim(?:e|ing)|high prices|price is a show-stopper)\b', text):
        return 0
    return ABSTAIN

def lf_negative_return_general(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:cannot|can.t|could not|couldn.t) recommend (?:[a-z]+ ){0,4}(?:enough|more)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:don.t|do not|didn.t|did not) think (?:i.ll|we.ll|i will|we will) (?:ever )?(?:go back|return|be back|come back)\b', text):
        return 0
    if re.search(r'\b(?:probably|likely|most likely)\s+(?:won.t|will not|will never)\s+(?:return|go back|be back|come back|be returning)\b', text):
        return 0
    if re.search(r'\b(?:won.t|will not|will never|never)\s+(?:ever\s+)?(?:return|go back|be back|come back|be returning|going back|coming back)\b', text):
        return 0
    if re.search(r'\b(?:not|never|no longer)\s+(?:going|coming|returning)\s+back\b', text):
        return 0
    if re.search(r'\b(?:never|not)\s+(?:ever\s+)?(?:going|coming|returning)\s+(?:here|there|to this|to that)\b', text):
        return 0
    if re.search(r'\b(?:would not|wouldn.t|do not|don.t|not)\s+recommend\s+(?:this|that|it|them|the|any|[a-z]+)\b', text):
        return 0
    if re.search(r'\b(?:do not go|don.t go|never go|avoid this|stay away|save yourself|go elsewhere|eat elsewhere|find somewhere else|look elsewhere|try somewhere else|not worth (?:a|the) (?:visit|trip)|wouldn.t go back|won.t go back)\b', text):
        return 0
    return ABSTAIN



def lf_positive_food_experience(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|gross|inedible|food poisoning|got sick|made (?:me|us) sick|never again|never coming back|won.?t be (?:coming )?back|will not be (?:coming )?back|would not recommend|wouldn.?t recommend|do not recommend|don.?t recommend|cannot recommend|can.?t recommend|avoid (?:this|that|the|them)|stay away|save (?:your|the) money|waste of (?:time|money)|rip[- ]?off|not worth (?:it|the|a)|too expensive|poor service|bad service|terrible service|horrible service|worst service|rude|unprofessional|unhelpful|unresponsive|last straw|not a fan|underwhelmed|nothing special|lacking|mediocre|subpar|wrong order|messed up (?:our|my|the) order|ignored (?:us|me)|bothered|curt|no longer good|not good|threw away|tough and chewy|no taste|sucks?|bummed|sad to see|low rating|find (?:a )?nicer|go elsewhere|use (?:pretty much )?any other)\b', t):
        return ABSTAIN
    if re.search(r'\bdisappoint(?:ed|ing)\b', t) and not re.search(r'\b(?:not|never|didn.?t|did not|wasn.?t|isn.?t)\s+(?:really\s+|very\s+|too\s+)?disappoint(?:ed|ing)\b', t):
        return ABSTAIN
    if re.search(r'\bbut\b[^.]{0,60}\b(?:slo+w+|slow)\b[^.]{0,20}\b(?:service|staff|server|waitress|waiter)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|wasn.?t|isn.?t|weren.?t|aren.?t)\s+(?:very\s+|too\s+|really\s+)?(?:good|great|delicious|tasty|fresh|amazing|excellent|perfect|friendly|helpful|attentive|wonderful|fantastic)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:delicious|yummy|tasty|flavorful|amazing|awesome|excellent|fantastic|wonderful|great|good|perfect|fresh|incredible|phenomenal|outstanding|stellar|divine|heavenly|addictive|mouth[- ]?watering|to die for|best|favorite)\b(?:\s+\w+){0,4}\s+(?:food|meal|dish|pizza|burger|sandwich|samiches?|smoothie|coffee|drink|dessert|cake|bread|pasta|sushi|tacos?|burrito|chicken|beef|pork|fish|fries|salad|soup|appetizer|menu|flavor|taste|breakfast|lunch|dinner|brunch|restaurant|place|spot|vibe|atmosphere|service|staff|experience|selection|options|prices?)\b', t):
        return 1
    if re.search(r'\b(?:food|meal|dish|pizza|burger|sandwich|samiches?|smoothie|coffee|drink|dessert|cake|bread|pasta|sushi|tacos?|burrito|chicken|beef|pork|fish|fries|salad|soup|appetizer|menu|flavor|taste|breakfast|lunch|dinner|brunch|restaurant|place|spot|vibe|atmosphere|service|staff|experience|selection|options|prices?)\b(?:\s+\w+){0,4}\s+(?:delicious|yummy|tasty|flavorful|amazing|awesome|excellent|fantastic|wonderful|great|good|perfect|fresh|incredible|phenomenal|outstanding|stellar|divine|heavenly|addictive|to die for|the best)\b', t):
        return 1
    return ABSTAIN

def lf_negative_food_experience(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:highly recommend|definitely recommend|would recommend|will definitely be back|will be back|can.t wait to (?:go back|return)|did not disappoint|didn.t disappoint|not disappointed|no complaints|cannot complain|can.t complain|nothing wrong|one of the best|new favorite|favorite place|couldn.t be happier|could not be happier)\b', t):
        if not re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|inedible|food poisoning|got sick|never again|would not recommend|do not recommend|avoid|stay away)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:not|never|wasn.t|isn.t|weren.t|aren.t|didn.t|don.t)\s+(?:very\s+|too\s+|really\s+)?(?:bad|terrible|awful|horrible|disappointing|disappointed|bland|dry|soggy|greasy|stale|cold|overcooked|undercooked|salty|rude|slow|overpriced|expensive)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not too|not very|not that|not really)\s+(?:bad|terrible|awful|horrible|disappointing|disappointed|bland|dry|soggy|greasy|stale|cold|overcooked|undercooked|salty|rude|slow|overpriced|expensive)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:no complaints|nothing wrong|cannot complain|can.t complain|not disappointed|did not disappoint|didn.t disappoint|worth (?:it|the price)|good value|great value|reasonable prices?|not overpriced)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|inedible|food poisoning|got sick|made (?:me|us) sick|never again|will not be back|won.t be back|would not recommend|wouldn.t recommend|do not recommend|don.t recommend|avoid (?:this|that|the)|stay away|save your money|waste of (?:time|money)|rip[- ]?off|refund|not worth (?:it|the|a))\b', t):
        return 0
    neg_count = len(re.findall(r'\b(?:bad|poor|disappointing|disappointed|bland|tasteless|dry|soggy|greasy|stale|cold|undercooked|overcooked|burnt|raw|salty|chewy|tough|rubbery|unseasoned|flavorless|mediocre|underwhelming|gross|nasty|dirty|filthy|rude|slow|unprofessional|inattentive|overpriced|expensive|complaint|messed up|wrong order|forgot|waited|not fresh|not good|not great|hate|hated|didn.t like|do not like|don.t like)\b', t))
    pos_count = len(re.findall(r'\b(?:good|great|delicious|tasty|amazing|awesome|excellent|fantastic|wonderful|best|favorite|love|loved|enjoyed|recommend|fresh|perfect|friendly|helpful)\b', t))
    if neg_count >= 2 and neg_count >= pos_count:
        return 0
    if re.search(r'\b(?:not fresh|wasn.t fresh|isn.t fresh|tasted? like (?:old|cardboard|grease|freezer)|freezerburn|nothing was fresh|old fryer grease|soggy|bland|tasteless|unseasoned|flavorless|rubbery|inedible|overcooked|undercooked|burnt|raw|cold|stale)\b', t):
        return 0
    if re.search(r'\b(?:food|meal|dish|pizza|burger|sandwich|coffee|drink|dessert|cake|bread|pasta|sushi|tacos?|burrito|chicken|beef|pork|fish|fries|salad|soup|appetizer|menu|flavor|taste|breakfast|lunch|dinner|brunch|restaurant|place|spot|service|staff|experience)\b(?:\s+\w+){0,4}\s+(?:bad|poor|disappointing|disappointed|bland|tasteless|dry|soggy|greasy|stale|cold|undercooked|overcooked|burnt|raw|salty|chewy|tough|rubbery|unseasoned|flavorless|mediocre|underwhelming|gross|nasty|dirty|filthy|rude|slow|unprofessional|inattentive|overpriced|expensive)\b', t):
        return 0
    return ABSTAIN

def lf_positive_value_and_recommendation(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|inedible|food poisoning|got sick|never again|will not be back|won.t be back|would not recommend|wouldn.t recommend|do not recommend|don.t recommend|avoid (?:this|that|the)|stay away|save your money|waste of (?:time|money)|rip[- ]?off|not worth)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|wasn.t|isn.t|weren.t|aren.t|wouldn.t|don.t|didn.t)\s+(?:very\s+|too\s+|really\s+)?(?:good|great|delicious|tasty|fresh|amazing|excellent|perfect|worth|reasonable|affordable|cheap|friendly|helpful)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not overpriced|not too expensive|not expensive|reasonable prices?|good value|great value|worth (?:the|every) (?:price|penny|money)|worth it|for the price|for what you get|affordable|cheap(?:er)? than|great deal|good deal|best deal|can.t beat the price|cannot beat the price|did not disappoint|didn.t disappoint|not disappointed|no complaints|nothing wrong|(?:cannot|can.t|could not|couldn.t) recommend (?:[a-z]+ ){0,6}(?:enough|more)|highly recommend|definitely recommend|would recommend|must try|must go|must stop|new favorite|one of (?:my|the) favorites?|can.t wait to (?:go back|return)|will (?:definitely |certainly |surely )?(?:be back|return|come back)|looking forward to (?:returning|coming back|going back))\b', t):
        return 1
    return ABSTAIN

def lf_negative_service_and_value(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:not|never|wasn.t|isn.t|weren.t|aren.t|didn.t|don.t|no)\s+(?:very\s+|too\s+|really\s+)?(?:bad|terrible|awful|horrible|rude|slow|unhelpful|unprofessional|overpriced|expensive|disappointing|disappointed)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:no call[/ ]?no show|did not call back|didn.t call back|never called back|refused to|refused (?:service|to help)|unhelpful|unresponsive|not helpful|not professional|unprofessional|disorganized|disrespectful|indifferent|uninterested|attitude|ignored (?:us|me|our)|didn.t care|did not care|no one (?:answered|helped|called)|lack of (?:service|professionalism|communication)|poor communication|bad communication|messed up|wrong order|order was wrong|charged (?:me|us|my card) (?:twice|wrong|for)|overcharged|hidden fees|no refund|would not refund|will not refund|wouldn.t refund|took (?:forever|too long)|waited (?:over|more than|at least|\d+)|understaffed|short[- ]staffed|slow service|bad service|poor service|terrible service|horrible service|worst service|customer service (?:was|is) (?:bad|horrible|poor|terrible|awful|nonexistent)|not worth (?:the|a|it)|waste of (?:time|money)|rip[- ]?off|overpriced|too expensive|price(?:s)? (?:is|are|was|were)? ?(?:high|steep|ridiculous|outrageous|crazy|a joke)|should have (?:been|gotten)|did not (?:get|receive)|didn.t (?:get|receive)|never received|no response|no apology|unapologetic)\b', t):
        return 0
    if re.search(r'\b(?:rude|slow|unhelpful|unprofessional|inattentive|unfriendly|disappointing|disappointed|frustrating|frustrated|annoying|upset|unacceptable|poor|bad|terrible|awful|horrible|worst)\b(?:\s+\w+){0,3}\s+(?:service|staff|server|waiter|waitress|management|customer service|hostess|bartender|experience|visit)\b', t):
        return 0
    return ABSTAIN

def lf_positive_atmosphere_and_convenience(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:worst|terrible|awful|horrible|disgusting|gross|inedible|never again|never coming back|won.?t be (?:coming )?back|would not recommend|wouldn.?t recommend|do not recommend|don.?t recommend|cannot recommend|can.?t recommend|avoid|stay away|save your money|waste of (?:time|money)|rip[- ]?off|not worth|too expensive|rude|unprofessional|unhelpful|unresponsive|last straw|not a fan|underwhelmed|nothing special|limited|hard to find|sadly|poor location|walk out|forced to walk out|unfortunately|keep driving|taste funny|doesn.?t look up|not a good fit|feel so bad|would not waste|poor service|bad service|terrible service|horrible service|worst service|slow service|slo+w+ service)\b', t):
        return ABSTAIN
    if re.search(r'\bdisappoint(?:ed|ing)\b', t) and not re.search(r'\b(?:not|never|didn.?t|did not|wasn.?t|isn.?t)\s+(?:really\s+|very\s+|too\s+)?disappoint(?:ed|ing)\b', t):
        return ABSTAIN
    if re.search(r'\bbut\b[^.]{0,60}\b(?:slo+w+|slow)\b[^.]{0,20}\b(?:service|staff|server|waitress|waiter)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:not|never|wasn.?t|isn.?t|weren.?t|aren.?t)\s+(?:very\s+|too\s+|really\s+)?(?:clean|nice|comfortable|convenient|friendly|helpful|great|good|beautiful|cool|cozy|easy)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:great|good|excellent|wonderful|amazing|fantastic|awesome|beautiful|gorgeous|clean|comfortable|cozy|convenient|cool|nice|lovely|relaxing|friendly|helpful|attentive|professional|accommodating|welcoming|easy|fast|quick|organized|spacious|secure|safe|well[- ]maintained|great location|good location|great selection|good selection|wide selection|reasonable prices?|good prices?|great prices?|affordable|worth it|good value|great value)\b(?:\s+\w+){0,4}\s+(?:place|spot|restaurant|hotel|store|shop|mall|salon|gym|studio|clinic|office|service|staff|location|atmosphere|ambiance|vibe|environment|room|selection|experience|visit|parking|area|neighborhood|setup|decor|facility|facilities|menu|options)\b', t):
        return 1
    if re.search(r'\b(?:place|spot|restaurant|hotel|store|shop|mall|salon|gym|studio|clinic|office|service|staff|location|atmosphere|ambiance|vibe|environment|room|selection|experience|visit|parking|area|neighborhood|setup|decor|facility|facilities|menu|options)\b(?:\s+\w+){0,4}\s+(?:great|good|excellent|wonderful|amazing|fantastic|awesome|beautiful|gorgeous|clean|comfortable|cozy|convenient|cool|nice|lovely|relaxing|friendly|helpful|attentive|professional|accommodating|welcoming|easy|fast|quick|organized|spacious|secure|safe|well[- ]maintained|reasonable|affordable|worth it)\b', t):
        return 1
    return ABSTAIN

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_positive_general, lf_negative_general, lf_negative_service_general, lf_negative_value, lf_negative_return_general, lf_positive_food_experience, lf_negative_food_experience, lf_positive_value_and_recommendation, lf_negative_service_and_value, lf_positive_atmosphere_and_convenience]
