"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    text = text.lower()
    if not re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:budget|tax(?:es)?|trade agreement|free trade|deficit|welfare|shares?|stocks?|earnings|revenue|profits?|company|corp|inc\.|ceo|chief executive|contract|acquir(?:ed|es|ing|sition)|merger|investors?|coach|basketball|baseball|football)\b', text):
        if not re.search(r'\b(?:election|diplomat|united nations|war|conflict|military|sanctions|treaty|summit)\b', text):
            return ABSTAIN
    return 0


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




def lf_business_fx_commodities(text):
    t = text.lower()
    strong = ['dollar', 'euro', 'yen', 'oil prices', 'crude oil', 'crude', 'stocks', 'bonds', 'currency', 'exchange rate', 'treasury']
    weak = ['percent', 'rose', 'fell', 'gain', 'loss', 'market', 'trading', 'investor']
    s = 0
    for w in strong:
        if w in t:
            s += 1
    wc = 0
    for w in weak:
        if w in t:
            wc += 1
    if s >= 2 or (s >= 1 and wc >= 2):
        return 2
    return -1

def lf_world_mideast_nuclear(text):
    t = text.lower()
    mideast = ['iran', 'tehran', 'iaea', 'uranium', 'enrichment', 'palestinian', 'arafat', 'yasser', 'israel', 'gaza', 'west bank', 'hamas', 'hezbollah', 'lebanon']
    nuclear = ['nuclear', 'atomic', 'warhead', 'reactor', 'weapon']
    m = 0
    n = 0
    for w in mideast:
        if w in t:
            m += 1
    for w in nuclear:
        if w in t:
            n += 1
    if m >= 2 or (m >= 1 and n >= 1):
        return 0
    return -1

def lf_sports_cricket_terms(text):
    t = text.lower()
    import re
    if 'cricket' in t:
        if re.search(r'\b(innings|wicket|batsman|bowler|spinner|test|series|one-day|odi|south africa|india|australia|england|pakistan|sri lanka|west indies|new zealand)\b', t):
            return 1
    if re.search(r'\b(test match|test series|first test|second test|third test)\b', t) and re.search(r'\b(india|south africa|australia|england|pakistan|sri lanka|west indies|new zealand)\b', t):
        return 1
    return -1

def lf_business_corporate_action(text):
    t = text.lower()
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'acquisition', 'merger', 'buyout', 'stake', 'quarterly', 'dividend', 'analyst', 'nasdaq', 'nyse', 'ipo', 'chief executive', 'board of directors', 'takeover']
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'stake', 'dividend', 'nasdaq', 'nyse', 'ipo', 'quarterly']
    n = 0
    s = 0
    for w in terms:
        if w in t:
            n += 1
    for w in strong:
        if w in t:
            s += 1
    if s >= 1 or n >= 3:
        return 2
    return -1



def lf_sports_team_play(text):
    t = text.lower()
    if "video game" in t or "video games" in t:
        return -1
    sports = ["coach", "team", "season", "players", "fans", "stadium", "scored", "victory", "league", "cup", "football", "overtime", "touchdown", "pitcher", "goalkeeper", "tournament", "match", "inning", "quarterback", "basketball", "baseball", "hockey", "tennis", "golf"]
    strong = ["coach", "team", "scored", "victory", "league", "cup", "football", "overtime", "touchdown", "pitcher", "goalkeeper", "tournament", "match", "inning", "quarterback", "basketball", "baseball", "hockey", "tennis", "golf"]
    cnt = sum(1 for w in sports if w in t)
    sc = sum(1 for w in strong if w in t)
    if sc >= 2:
        return 1
    if sc >= 1 and cnt >= 3:
        return 1
    return -1

def lf_technology_digital_media(text):
    t = text.lower()
    terms = ["microsoft", "web", "space", "users", "video", "mobile", "phones", "version", "windows", "music", "digital", "wireless", "broadband", "console", "handheld", "browser", "search engine", "download", "online", "gadget", "device", "chip", "processor", "operating system", "application"]
    strong = ["microsoft", "web", "users", "mobile", "phones", "version", "windows", "digital", "wireless", "broadband", "console", "handheld", "browser", "search engine", "download", "online", "gadget", "device", "chip", "processor", "operating system"]
    cnt = sum(1 for w in terms if w in t)
    sc = sum(1 for w in strong if w in t)
    if sc >= 2:
        return 3
    if sc >= 1 and cnt >= 3:
        return 3
    return -1

def lf_business_deal_distress(text):
    t = text.lower()
    phrases = ["bankruptcy", "liquidation", "chapter 11", "up for sale", "agreed to sell", "sell its", "sold its", "acquisition", "merger", "buyout", "bid for", "joint venture", "shareholders"]
    if any(p in t for p in phrases):
        return 2
    return -1

def lf_business_retail_consumer(text):
    t = text.lower()
    phrases = ["retail sales", "retail indices", "consumer confidence", "consumer spending", "holiday shopping", "shoppers", "same-store sales", "chain stores", "department store", "merchants", "shopping season", "back-to-school", "thanksgiving weekend", "christmas shopping", "discount retailer", "sales rose", "sales fell", "profit rose", "profit fell"]
    if any(p in t for p in phrases):
        return 2
    return -1

def lf_business_energy_oil(text):
    t = text.lower()
    energy = ["oil", "crude", "opec", "refinery", "pipeline", "barrel", "petroleum", "natural gas", "energy company", "power plant", "utility"]
    biz = ["shares", "stock", "profit", "revenue", "investors", "percent", "billion", "market", "company", "sales", "price", "prices", "chief executive", "merger", "output"]
    e = sum(1 for w in energy if w in t)
    b = sum(1 for w in biz if w in t)
    if e >= 1 and b >= 2:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_team_play, lf_technology_digital_media, lf_business_deal_distress, lf_business_retail_consumer, lf_business_energy_oil]
