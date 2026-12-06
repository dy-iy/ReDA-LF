"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    text = text.lower()
    if re.search('\\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\\b', text):
        return 0
    return ABSTAIN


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


def lf_business_earnings(text):
    import re
    text = text.lower()
    if re.search('\\b(?:quarterly (?:profit|earnings|revenue)|net (?:profit|income)|stock market|share price|wall street)\\b', text):
        return 2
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


def lf_technology_science(text):
    import re
    text = text.lower()
    if re.search('\\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells)\\b', text):
        return 3
    return ABSTAIN




def lf_sports_match_lexicon(text):
    import re
    t = text.lower()
    strong = r'\b(league|match|matches|goal|goals|coach|coaches|player|players|season|championship|championships|tournament|victory|defeated|defeat|stadium|football|basketball|baseball|tennis|cricket|rugby|hockey|soccer|nba|nfl|mlb|olympic|olympics|cup|wicket|wickets|innings|playoff|playoffs|semifinal|semifinals|quarterfinal|quarterfinals)\b'
    weak = r'\b(team|teams|score|scored|scores|fans|game|games|points|final|finals)\b'
    biz = r'\b(profit|profits|sales|revenue|revenues|earnings|shares?|stocks?|market|markets|percent|company|companies|bank|banks|economy|economic|investor|investors)\b'
    score = 2 * len(re.findall(strong, t)) + len(re.findall(weak, t)) - 2 * len(re.findall(biz, t))
    if score >= 2:
        return 1
    return -1

def lf_business_finance_lexicon(text):
    import re
    t = text.lower()
    strong = r'\b(profits?|sales|revenues?|earnings|merger|acquisition|shareholders?|investors?|retailers?|retail|inflation|dividend|ipo|fiscal|stake|buyout|bankruptcy)\b'
    weak = r'\b(shares?|stocks?|markets?|banks?|deals?|percent|currency|dollar|euro|quarter|economy|economic|spending|consumers?|debt|loans?|costs?|prices?|trading|exports?|imports?|tariffs?|unemployment|budget|tax(?:es)?|growth|losses?|funding|funds?)\b'
    sports = r'\b(goal|goals|match|league|team|coach|player|points|season|victory|defeat|stadium|tournament|championship|cup)\b'
    score = 2 * len(re.findall(strong, t)) + len(re.findall(weak, t)) - 2 * len(re.findall(sports, t))
    if score >= 3:
        return 2
    return -1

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

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_match_lexicon, lf_business_finance_lexicon, lf_tech_consumer_digital, lf_world_security_diplomacy]
