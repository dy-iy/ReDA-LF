"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1





def lf_world_conflict(text):
    import re
    text = text.lower()
    if re.search('\\b(?:troops|insurgents|ceasefire|peace talks|suicide bomb|militants|hostages)\\b', text):
        return 0
    return ABSTAIN


def lf_sports_competition(text):
    import re
    text = text.lower()
    if re.search('\\b(?:olympic|olympics|grand slam|world cup|championship|tournament|playoffs)\\b', text):
        return 1
    return ABSTAIN


def lf_sports_results(text):
    import re
    text = text.lower()
    if re.search('\\b(?:soccer|baseball|basketball|tennis|touchdown|quarterback|striker|home run)\\b', text):
        return 1
    return ABSTAIN





def lf_business_economy(text):
    import re
    text = text.lower()
    if re.search('\\b(?:interest rates?|federal reserve|inflation|trade deficit|crude oil|unemployment|merger|acquisition)\\b', text):
        return 2
    return ABSTAIN


def lf_technology_computing(text):
    import re
    text = text.lower()
    if re.search(r'\b(?:cybersecurity|operating system|microchip|semiconductor|computer virus|computer network|computer system|software (?:bug|code|program|platform|development)|internet protocol|cloud computing)\b', text):
        return 3
    if not re.search(r'\b(?:software|computer|computers|internet|search engine)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:stock|shares?|ipo|earnings|revenue|profit|market|investors?|deal|acquisition|merger|sanctions?|appeal|lawsuit|antitrust|campaign|election|president|minister|hostage|militants?|war|attack|policy|debate|workers|employees|benefits?|compensation|pay|pays|hiring|layoffs?)\b', text):
        return ABSTAIN
    return 3







def lf_sports_match_lexicon(text):
    import re
    t = text.lower()
    strong = r'\b(league|match|matches|goal|goals|coach|coaches|player|players|season|championship|championships|tournament|victory|defeated|defeat|stadium|football|basketball|baseball|tennis|cricket|rugby|hockey|soccer|nba|nfl|mlb|olympic|olympics|cup|wicket|wickets|innings|playoff|playoffs|semifinal|semifinals|quarterfinal|quarterfinals)\b'
    weak = r'\b(team|teams|score|scored|scores|fans|game|games|points|final|finals)\b'
    biz = r'\b(profit|profits|sales|revenue|revenues|earnings|shares?|stocks?|market|markets|percent|company|companies|bank|banks|economy|economic|investor|investors)\b'
    political = r'\b(election|elections|president|prime minister|parliament|government|minister|ruling party|vote|votes|senate|congress)\b'
    weather = r'\b(hurricane|tropical storm|storm|storms|forecast|forecaster|forecasters|weather)\b'
    security = r'\b(bomb|security|airline|airlines|plane|attack|terror|terrorist)\b'
    techgame = r'\b(video game|video games|game developer|game developers|develop games|software|computer|computers|chip|chips|console|internet)\b'
    culture = r'\b(musician|musicians|singer|singers|band|movie|film|actor|actress)\b'
    score = 2 * len(re.findall(strong, t)) + len(re.findall(weak, t)) - 2 * len(re.findall(biz, t))
    penalty = 0
    if re.search(political, t):
        penalty += 2
    if re.search(weather, t):
        penalty += 2
    if re.search(security, t):
        penalty += 2
    if re.search(techgame, t):
        penalty += 2
    if re.search(culture, t):
        penalty += 2
    if score - penalty >= 2:
        return 1
    return -1

def lf_business_finance_lexicon(text):
    import re
    t = text.lower()
    strong = r'(?:\bprofits?\b|\bsales\b|\brevenues?\b|\bearnings\b|\bmerger\b|\bacquisition\b|\bshareholders?\b|\binvestors?\b|\bretailers?\b|\bretail\b|\binflation\b|\bdividend\b|\bipo\b|\bfiscal\b|\bstake\b|\bbuyout\b|\bbankruptcy\b)'
    weak = r'(?:\bshares?\b|\bstocks?\b|\bmarkets?\b|\bbanks?\b|\bdeals?\b|\bpercent\b|\bcurrency\b|\bdollar\b|\beuro\b|\bquarter\b|\beconomy\b|\beconomic\b|\bspending\b|\bconsumers?\b|\bdebt\b|\bloans?\b|\bcosts?\b|\bprices?\b|\btrading\b|\bexports?\b|\bimports?\b|\btariffs?\b|\bunemployment\b|\bbudget\b|\btax(?:es)?\b|\bgrowth\b|\blosses?\b|\bfunding\b|\bfunds?\b)'
    sports = r'(?:\bgoal\b|\bgoals\b|\bmatch\b|\bleague\b|\bteam\b|\bcoach\b|\bplayer\b|\bpoints\b|\bseason\b|\bvictory\b|\bdefeat\b|\bstadium\b|\btournament\b|\bchampionship\b|\bcup\b)'
    tech = r'(?:\bchips?\b|\bsemiconductors?\b|\bsoftware\b|\bprocessors?\b|\bhardware\b|\boperating system\b|\bdevices?\b|\bcomputers?\b|\bdigital\b|\bwireless\b|\binternet\b)'
    s = len(re.findall(strong, t))
    score = 2 * s + len(re.findall(weak, t)) - 2 * len(re.findall(sports, t))
    if re.search(tech, t) and s < 2:
        return ABSTAIN
    if score >= 3:
        return 2
    return ABSTAIN

def lf_tech_consumer_digital(text):
    import re
    t = text.lower()
    gadgets = r'\b(mobile|phones?|smartphone|wireless|broadband|internet|online|digital|gadget|gadgets|device|devices|apps?|application|software|hardware|download|downloads|website|websites|web|email|browser|browsers|search engine|social network|video game|video games|console|consoles|chip|chips|semiconductor|processor|computer|computers|network|networks|server|servers|database|databases)\b'
    context = r'\b(consumer|consumers|users?|technology|tech|researchers?|scientists?|develop|develops|developed|launch|launches|unveil|unveils|release|releases|update|updates|version|features?|digital|electronic)\b'
    strong_biz = r'\b(profit|profits|sales|revenue|revenues|earnings|merger|acquisition|shares?|stocks?|dividend|retailer|inflation|unemployment|tariffs?)\b'
    hits_g = len(re.findall(gadgets, t))
    hits_c = len(re.findall(context, t))
    if hits_g >= 2 and hits_c >= 1:
        return 3
    if re.search(r'\b(ibm|microsoft|oracle|peoplesoft|intel|amd|dell|hewlett|packard|sun microsystems|google|yahoo|apple|sony|nokia|motorola|samsung|cisco|aol|amazon)\b', t) and hits_g >= 1:
        return 3
    if hits_g >= 3 and len(re.findall(strong_biz, t)) == 0:
        return 3
    return -1

def lf_world_security_diplomacy(text):
    import re
    t = text.lower()
    security = r'\b(nuclear|weapons?|missiles?|troops?|army|navy|military|defen[cs]e|security|terroris[mt]?|insurgents?|militants?|bombing|bomb|attack|attacks|war|conflict|ceasefire|sanctions?|treaty|summit|diplomat|diplomacy|embassy|border|borders|resolution)\b'
    gov = r'\b(officials?|minister|ministers|president|prime minister|government|leaders?|parliament|election|elections|talks|negotiations|united nations|nato|european union|u\.n\.)\b'
    countries = r'\b(iran|iraq|pakistan|israel|palestine|afghanistan|korea|china|russia|france|germany|britain|india|indonesia|philippines|thailand|turkey|egypt|saudi|syria|lebanon|sudan|somalia|haiti|venezuela|colombia)\b'
    sports = r'\b(match|league|team|coach|player|points|season|victory|defeat|stadium|tournament|championship|cup|goal)\b'
    score = len(re.findall(security, t)) + len(re.findall(gov, t)) + len(re.findall(countries, t)) - len(re.findall(sports, t))
    if score >= 2 and (re.search(security, t) or re.search(gov, t)):
        return 0
    return -1



def lf_tech_research_science(text):
    t = text.lower()
    strong = ["researcher","researchers","scientist","scientists","physicist","physicists","laboratory","experiment","experiments","quantum","gene","genes","brain","universe","particles","discovery","discovered","findings"]
    support = ["study","studies","research","university","professor","scientific","science","probe","understand","chronic","capacity","disease","treatment"]
    s = sum(1 for w in strong if w in t)
    u = sum(1 for w in support if w in t)
    if s >= 2:
        return 3
    if s >= 1 and u >= 1:
        if not any(w in t for w in ["company","corp","inc.","plc","shareholders","revenue","profit"]):
            return 3
    return -1

def lf_world_official_international(text):
    t = text.lower()
    official = ["police","officials","government","ministry","minister","authorities","court","investigation","charges","summit","delegation","diplomat","treaty","united nations","nato","apec","sanctions","bilateral","security council"]
    foreign = ["russia","india","china","chile","israel","palestinian","iraq","afghanistan","iran","european union","united states","britain","france","germany","japan","asia","africa"]
    o = sum(1 for w in official if w in t)
    f = sum(1 for w in foreign if w in t)
    if o >= 2 and f >= 1:
        return 0
    if "summit" in t and ("apec" in t or "leaders" in t or "talks" in t):
        return 0
    return -1

def lf_tech_chip_hardware(text):
    t = text.lower()
    hardware = ["chip","chips","chipmaker","chipmakers","semiconductor","semiconductors","processor","processors","microchip","microchips","hardware"]
    context = ["intel","ibm","amd","device","devices","consumer","launch","roll out","operating system","windows","computer","computers","server","servers","memory","digital"]
    h = sum(1 for w in hardware if w in t)
    c = sum(1 for w in context if w in t)
    if h >= 1 and c >= 1:
        return 3
    if h >= 2:
        return 3
    return -1



def lf_biz_ownership_sale(text):
    import re
    t = text.lower()
    if re.search(r"\b(oracle|peoplesoft|microsoft|ibm|software|computer|internet|online|chip|server|database|platform|version)\b", t):
        return -1
    deal = ["acquisition", "acquire", "merger", "takeover", "buyout", "stake", "ownership", "shareholder", "sale of the company", "sell the company", "strategic options", "financial adviser", "divest", "to be sold", "bidding for"]
    hits = 0
    for w in deal:
        if w in t:
            hits += 1
    biz = bool(re.search(r"\b(company|corp|inc|firm|publisher|business|group|energy|motor)\b", t))
    if hits >= 1 and biz:
        return 2
    return -1

def lf_world_law_enforcement(text):
    t = text.lower()
    strong = ["federal police", "police agents", "police said", "police arrested", "slain", "wounded", "gunmen", "prosecutors", "drug-related", "security forces", "militants", "insurgents", "hostage", "bombing", "murder", "homicide", "kidnapping"]
    context = ["police", "wounded", "killed", "attack", "violence", "crime", "investigation", "arrested", "troops", "soldiers", "court", "authorities"]
    h = 0
    for w in strong:
        if w in t:
            h += 1
    c = 0
    for w in context:
        if w in t:
            c += 1
    if h >= 1 and c >= 1:
        return 0
    if c >= 3:
        return 0
    return -1

def lf_tech_space_science(text):
    t = text.lower()
    space = ["nasa", "space agency", "spacecraft", "space shuttle", "orbit", "satellite", "astronaut", "astronomy", "telescope", "moon", "mars", "planet", "rocket", "launch pad", "mission to", "solar", "cosmic", "universe", "space station"]
    science = ["researchers", "scientists", "study finds", "scientific", "laboratory", "genome", "dna", "physics", "biology", "experiment"]
    hits = 0
    for w in space:
        if w in t:
            hits += 1
    sci = 0
    for w in science:
        if w in t:
            sci += 1
    if hits >= 2:
        return 3
    if hits >= 1 and sci >= 1:
        return 3
    if sci >= 2 and "university" in t:
        return 3
    return -1

def lf_biz_manufacturing_ops(text):
    t = text.lower()
    clues = ["halt operations", "operations at", "plants", "factory", "factories", "production", "manufactur", "assembly line", "steel sheet", "shortage", "workforce", "lay off", "layoff", "job cuts", "capacity", "shipment", "inventory", "raw material"]
    hits = 0
    for w in clues:
        if w in t:
            hits += 1
    if hits >= 2 or "halt operations" in t:
        return 2
    if "operations" in t and hits >= 1:
        return 2
    return -1



def lf_biz_jobs_corporate(text):
    import re
    t = text.lower()
    core = ["\\bcut jobs?\\b", "\\bjob cuts?\\b", "\\bwork force\\b", "\\bworkforce\\b", "\\blay ?offs?\\b", "\\blaid off\\b", "\\bcut costs?\\b", "\\bcost-cutting\\b", "\\bjobless\\b"]
    strong = ["\\bjobs?\\b", "\\bemployees?\\b", "\\bhiring\\b", "\\bwages?\\b", "\\bsalar(y|ies)\\b", "\\brestructuring\\b", "\\boutsourc(e|ing)\\b", "\\bfactory\\b", "\\bmanufacturing\\b", "\\bwork(ers|er)\\b", "\\blabor union\\b"]
    for p in core:
        if re.search(p, t):
            return 2
    c = 0
    for p in strong:
        if re.search(p, t):
            c += 1
    if c >= 2:
        return 2
    return -1

LFS = [lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_economy, lf_technology_computing, lf_sports_match_lexicon, lf_business_finance_lexicon, lf_tech_consumer_digital, lf_world_security_diplomacy, lf_tech_research_science, lf_world_official_international, lf_tech_chip_hardware, lf_biz_ownership_sale, lf_world_law_enforcement, lf_tech_space_science, lf_biz_manufacturing_ops, lf_biz_jobs_corporate]
