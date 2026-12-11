"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    strong_world = re.search(r'\b(?:iraq|killed|nuclear|palestinian|military|iran|baghdad|killing|arafat|yasser|troops|militants|insurgents|violence|attack|hostage|hostages|ceasefire|security council|united nations)\b', t)
    political = re.findall(r'\b(?:president|prime minister|parliament|elections?|diplomats?|government|minister|coalition|foreign minister|political party|administration)\b', t)
    if strong_world:
        return 0
    if not political:
        return ABSTAIN
    biz = re.findall(r'\b(?:shares?|stocks?|investors?|earnings|revenue|profit|market|ceo|chief executive|company|budget|tax|trade agreement|dollar|euro|oil|percent|billion|merger|acquisition|sales|deal)\b', t)
    sports = re.findall(r'\b(?:coach|team|game|season|league|football|baseball|basketball|points|victory|win|general manager|operations|contract)\b', t)
    if biz or sports:
        return ABSTAIN
    worldctx = re.search(r'\b(?:foreign|international|united nations|security council|diplomat|parliament|election|government|minister|political|party|nation|country|border|treaty|sanctions?)\b', t)
    if len(political) >= 2 or worldctx:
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
    if re.search('\\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor)\\b', text):
        return 3
    return ABSTAIN


def lf_technology_science(text):
    import re
    text = text.lower()
    if re.search('\\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells)\\b', text):
        return 3
    return ABSTAIN




def lf_sports_match_report(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:holiday|christmas|shopping|shoppers?|retail|consumer|buyers?|gifts?)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:video game|video games|computer game|computer games)\b', t) and not re.search(r'\b(?:coach|league|match|victory|playoff|tournament|wickets?|innings?|scored|goals?)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:hurricane|storm|weather|typhoon|forecasters?)\b', t) and not re.search(r'\b(?:coach|team|league|match|playoff|touchdown|wickets?|innings?|goals?)\b', t):
        return ABSTAIN
    cues = re.findall(r'\b(?:coach|team|teams|player|players|season|league|match|game|games|victory|wins?|won|lost|defeated|beat|scored|points|goals?|touchdown|runs?|wickets?|innings?|tournament|cup|playoff|playoffs|franchise|roster|injury|contract)\b', t)
    if not cues:
        return ABSTAIN
    if len(cues) >= 2:
        if re.search(r'\b(?:stocks?|shares?|investors?|earnings|revenue|profit|dollar|euro|oil|killed|troops|military|parliament|election)\b', t) and not re.search(r'\b(?:coach|team|league|season|match|victory|scored|points|cup|playoff|touchdown|wickets?|innings?|goals?|defeated|beat)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:coach|league|season|match|victory|scored|points|cup|playoff|touchdown|wickets?|innings?|goals?|defeated|beat)\b', t):
            return 1
    return ABSTAIN

def lf_business_company_deal(text):
    import re
    t = text.lower()
    corp = re.findall(r'\b(?:company|companies|corp|corporation|inc|ltd|firm|business|enterprise|group|manufacturer|retailer|dealer|maker|bank|airline|carrier)\b', t)
    strongdeal = re.search(r'\b(?:buy|buys|bought|buying|purchase|purchased|purchasing|sell|sells|sold|selling|stake|shares|stock|earnings|revenue|profits?|loss|dividend|bankruptcy|quarterly|fiscal|forecast|sales|prices?|billion|million|percent)\b', t)
    if not (corp and strongdeal):
        return -1
    if re.search(r'\b(?:president|minister|election|parliament|government|administration|diplomatic|summit|talks|party|war|conflict|terror|terrorist|militant)\b', t) and not re.search(r'\b(?:earnings|revenue|profits?|loss|dividend|bankruptcy|shares|stock|stake|billion|million|percent|quarterly|fiscal)\b', t):
        return -1
    tech = re.search(r'\b(?:processor|chip|semiconductor|console|dvd|browser|download|wireless|broadband|gadget|device|video game|operating system|mp3|plasma|high-definition)\b', t)
    if tech and not re.search(r'\b(?:buy|buys|bought|purchase|purchased|sell|sells|sold|stake|shares|stock|earnings|revenue|profits?|loss|dividend|bankruptcy|quarterly|fiscal|billion|million|percent)\b', t):
        return -1
    sports = re.search(r'\b(?:coach|team|player|league|match|game|season|victory|scored|wickets?|innings?)\b', t)
    if sports and not re.search(r'\b(?:shares|stock|earnings|revenue|profits?|loss|dividend|bankruptcy|buy|bought|purchase|purchased|sold|stake|billion|million)\b', t):
        return -1
    return 2

def lf_business_currency_commodities(text):
    import re
    t = text.lower()
    money = re.findall(r'\b(?:dollar|euro|yen|pound|currency|currencies|oil|crude|gold|silver|commodities?|prices?)\b', t)
    if not money:
        return ABSTAIN
    market = re.search(r'\b(?:rose|fell|gained|dropped|climbed|slid|surged|plunged|record|low|high|against|market|markets|traders?|investors?|futures|opec|barrel|exchange rate|central bank|interest rate)\b', t)
    if not market:
        return ABSTAIN
    if re.search(r'\b(?:coach|team|game|season|league|football|basketball|killed|troops|military|war|conflict|election)\b', t) and not re.search(r'\b(?:dollar|euro|yen|currency|oil|crude|gold|silver|commodities?)\b', t):
        return ABSTAIN
    return 2

def lf_technology_product_gadgets(text):
    import re
    t = text.lower()
    product = re.findall(r'\b(?:wireless|broadband|mobile|phones?|handheld|console|video game|gadget|device|devices|digital|chip|chips|semiconductor|operating system|web|online|users?|technology|version|platform|application|applications|app|apps|network|networking|server|servers|database)\b', t)
    if not product:
        return ABSTAIN
    techctx = re.search(r'\b(?:launch|launched|release|released|unveil|unveiled|develop|developed|developing|feature|features|upgrade|upgraded|download|downloaded|install|installed|browse|browser|access|accessed|connect|connected|wireless|broadband|digital|chip|semiconductor|operating system|platform|application|app|network|server|database)\b', t)
    biz = re.search(r'\b(?:shares?|stocks?|investors?|earnings|revenue|profit|loss|market|ceo|chief executive|company|acquisition|buyout|dollar|billion)\b', t)
    sports = re.search(r'\b(?:coach|team|game|season|league|football|baseball|basketball|points|victory|win)\b', t)
    politics = re.search(r'\b(?:president|campaign|election|administration|government|minister|parliament)\b', t)
    if len(product) >= 2 or techctx:
        if biz and not re.search(r'\b(?:launch|launched|release|released|unveil|unveiled|upgrade|upgraded|download|install|browse|browser|connect|wireless|broadband|digital|chip|semiconductor|operating system|platform|application|app|network|server|database)\b', t):
            return ABSTAIN
        if sports and not re.search(r'\b(?:wireless|broadband|mobile|phones?|handheld|console|video game|gadget|device|devices|digital|chip|chips|semiconductor|operating system|platform|application|app|network|server|database)\b', t):
            return ABSTAIN
        if politics and not re.search(r'\b(?:wireless|broadband|mobile|phones?|handheld|console|video game|gadget|device|devices|digital|chip|chips|semiconductor|operating system|platform|application|app|network|server|database)\b', t):
            return ABSTAIN
        return 3
    return ABSTAIN



def lf_business_market_metrics(text):
    import re
    t = text.lower()
    fin = re.findall(r'\b(?:stocks?|shares?|investors?|earnings|revenue|profits?|loss(?:es)?|dividends?|sales|prices?|percent|billion|million|bankruptcy|bank|banking|inflation|interest rate|quarterly|fiscal|market|economy|economic|forecast)\b', t)
    if len(fin) < 2:
        return -1
    strong = re.search(r'\b(?:bankruptcy|investors?|stocks?|shares?|earnings|revenue|profits?|loss(?:es)?|dividends?|inflation|interest rate|quarterly|fiscal)\b', t)
    market = re.search(r'\b(?:stocks?|shares?|market|investors?|prices?|percent|billion|million|sales|economy|economic)\b', t)
    if not (strong and market):
        return -1
    sports = re.search(r'\b(?:coach|team|player|league|match|game|season|victory|scored|wickets?|innings?)\b', t)
    if sports and not re.search(r'\b(?:stocks?|shares?|investors?|earnings|revenue|profits?|dividends?|bankruptcy|percent|billion)\b', t):
        return -1
    return 2

def lf_sports_roster_transaction(text):
    import re
    t = text.lower()
    cues = re.findall(r'\b(?:coach|coaches|team|teams|player|players|roster|franchise|league|season|contract|signed|waived|injured list|injury|head coach|general manager|activated|traded)\b', t)
    if len(cues) < 2:
        return -1
    entity = re.search(r'\b(?:coach|coaches|team|teams|player|players|roster|franchise|league|injured list|head coach|general manager|activated|traded|waived)\b', t)
    if not entity:
        return -1
    tech = re.search(r'\b(?:processor|chip|semiconductor|console|dvd|browser|download|wireless|broadband|gadget|device|video game|operating system|mp3|plasma|high-definition)\b', t)
    if tech and not re.search(r'\b(?:coach|team|league|roster|franchise|injured list|head coach|general manager|traded|waived)\b', t):
        return -1
    biz = re.search(r'\b(?:stocks?|shares?|investors?|earnings|revenue|profits?|dividend|bankruptcy|percent|billion|market)\b', t)
    if biz and not re.search(r'\b(?:coach|team|league|roster|franchise|injured list|head coach|general manager|traded|waived)\b', t):
        return -1
    world = re.search(r'\b(?:president|minister|election|parliament|government|administration|diplomatic|summit|talks|party)\b', t)
    if world and not re.search(r'\b(?:coach|team|league|roster|franchise|injured list|head coach|general manager|traded|waived)\b', t):
        return -1
    return 1

def lf_business_retail_consumer(text):
    import re
    t = text.lower()
    retail = re.findall(r'\b(?:retailer|retailers|retail|shoppers?|shopping|consumer spending|holiday shopping|store sales|same-store sales|merchandise|discount|chain|brand|brands|sales forecast|sales|prices?|consumers?|spending)\b', t)
    if len(retail) < 2:
        return -1
    core = re.search(r'\b(?:retailer|retailers|retail chain|shoppers?|shopping|consumer spending|holiday shopping|merchandise|same-store sales|store sales|discount)\b', t)
    if not core:
        return -1
    tech = re.search(r'\b(?:processor|chip|semiconductor|console|dvd|browser|download|wireless|broadband|gadget|device|video game|operating system|mp3|plasma|high-definition)\b', t)
    if tech and not re.search(r'\b(?:shoppers?|shopping|holiday shopping|consumer spending|same-store sales|store sales|merchandise|discount retailer|retail chain)\b', t):
        return -1
    sports = re.search(r'\b(?:coach|team|player|league|match|game|season|victory|scored|wickets?|innings?)\b', t)
    if sports and not re.search(r'\b(?:shoppers?|shopping|retailer|retail chain|holiday shopping|consumer spending|merchandise|sales forecast|same-store sales)\b', t):
        return -1
    return 2

def lf_scitech_space_earth(text):
    import re
    t = text.lower()
    space = re.findall(r'\b(?:space|nasa|satellite|satellites|orbit|orbiting|mars|moon|telescope|astronomers?|astronomy|cosmos|universe|spacecraft|probe|planet|planets|asteroid)\b', t)
    earth = re.findall(r'\b(?:earthquake|volcano|volcanic|crater|seismic|magnitude|geologists?|fossil|fossils|species|genome|dna|researchers?|study|studies|discovery|physics|chemistry|biology)\b', t)
    if len(space) + len(earth) < 2:
        return -1
    if not (space or re.search(r'\b(?:earthquake|volcano|volcanic|crater|seismic|genome|dna|fossil|species|researchers?|study|discovery)\b', t)):
        return -1
    biz = re.search(r'\b(?:stocks?|shares?|investors?|earnings|revenue|profits?|sales|market|prices?|percent|billion|company|corp)\b', t)
    if biz and not re.search(r'\b(?:nasa|satellite|spacecraft|telescope|earthquake|volcano|crater|seismic|genome|dna|researchers?|study)\b', t):
        return -1
    sports = re.search(r'\b(?:coach|team|player|league|match|game|season|victory|scored|wickets?|innings?)\b', t)
    if sports and not re.search(r'\b(?:nasa|satellite|spacecraft|telescope|earthquake|volcano|crater|seismic|genome|dna|researchers?)\b', t):
        return -1
    return 3



def lf_business_ceo_corporate(text):
    import re
    t = text.lower()
    exec_cue = re.search(r'\b(?:chief executive|ceo|chief operating officer|chief financial officer|cfo|chairman|chairwoman|board of directors|corporate|corporation)\b', t)
    if not exec_cue:
        return ABSTAIN
    if not re.search(r'\b(?:company|companies|corp|corporation|inc|ltd|firm|business|enterprise|board|shareholders?|stakeholders?|executives?)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:coach|team|league|match|playoff|touchdown|wickets?|goalkeeper|quarterback)\b', t) and not re.search(r'\b(?:earnings|revenue|shareholders?|stock|shares|billion|million)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:war|troops|military|killed|terror|militant|diplomatic)\b', t) and not re.search(r'\b(?:earnings|revenue|shareholders?|stock|shares|billion|million|company)\b', t):
        return ABSTAIN
    return 2

def lf_scitech_web_software(text):
    import re
    t = text.lower()
    if re.search(r'\bsports network\b', t):
        return ABSTAIN
    tech = re.findall(r'\b(?:microsoft|linux|windows|web|website|websites|spam|online|video|videos|users?|technology|technologies|browser|browsers|platform|platforms|apps?|wireless|broadband|gadget|gadgets|devices?|chips?)\b', t)
    strong = re.search(r'\b(?:microsoft|linux|windows|web|website|spam|browser|platform|users?|wireless|broadband|gadget)\b', t)
    if len(tech) >= 2 and strong:
        if re.search(r'\b(?:coach|league|match|playoff|touchdown|wickets?|innings?)\b', t) and not re.search(r'\b(?:microsoft|linux|windows|web|spam|online|browser|platform)\b', t):
            return ABSTAIN
        return 3
    return ABSTAIN

def lf_business_finance_market(text):
    import re
    t = text.lower()
    biz = re.findall(r'\b(?:stocks?|shares?|shareholders?|investors?|securities|markets?|trading|exchange|earnings|revenue|profits?|dividends?|fund|funds|economy|economic|acquisition|merger|buyout|billion|million|percent|dollars?|euros?|oil|commodit(?:y|ies))\b', t)
    pol = re.findall(r'\b(?:president|minister|election|parliament|government|troops|military|killed|terror|militant|diplomatic|summit)\b', t)
    spo = re.findall(r'\b(?:coach|team|league|match|playoff|touchdown|wickets?|innings?|tournament)\b', t)
    score = len(biz) - 2 * len(pol) - 2 * len(spo)
    if len(biz) >= 2 and score >= 2:
        return 2
    return ABSTAIN

def lf_sports_team_report_generic(text):
    import re
    t = text.lower()
    strong = re.search(r'\b(?:coach|roster|franchise|playoffs?|tournament|qualifier|wickets?|innings?|touchdown|goalkeeper|quarterback|pitcher|rebound|assists?|batting)\b', t)
    teamcue = re.findall(r'\b(?:team|teams|club|league|season|match|game|victory|wins?|won|defeated|beat|scored|points)\b', t)
    score = re.search(r'\b\d{1,3}\s?[-\u2013]\s?\d{1,3}\b', t)
    if re.search(r'\b(?:holiday|christmas|shopping|shoppers?|retail|buyers?)\b', t) and not strong:
        return ABSTAIN
    if re.search(r'\bvideo games?\b', t) and not strong:
        return ABSTAIN
    if strong and (len(teamcue) >= 1 or score):
        return 1
    if len(teamcue) >= 2 and score:
        return 1
    return ABSTAIN

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_match_report, lf_business_company_deal, lf_business_currency_commodities, lf_technology_product_gadgets, lf_business_market_metrics, lf_sports_roster_transaction, lf_business_retail_consumer, lf_scitech_space_earth, lf_business_ceo_corporate, lf_scitech_web_software, lf_business_finance_market, lf_sports_team_report_generic]
