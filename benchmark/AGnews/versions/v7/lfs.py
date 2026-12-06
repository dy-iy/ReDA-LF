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
    import re
    t = text.lower()
    fin = r'\b(?:earnings|revenue|revenues|profit|profits|dividend|dividends|quarterly|analyst|analysts|chief executive|board of directors|ipo)\b'
    mna = r'\b(?:acquisition|merger|buyout|takeover|stake)\b'
    generic = r'\b(?:shares|stock|stocks|sales|company|firm|bid|deal|investors|market|markets|nasdaq|nyse)\b'
    if re.search(r'\b(?:game|coach|team|season|quarterback|touchdown|innings|wicket|offensive|defensive|snap)\b', t) and not re.search(fin, t) and not re.search(mna, t):
        return -1
    tech = r'\b(?:software|computer|computers|internet|semiconductor|microchip|chip|operating system|search engine|digital music|video game|console)\b'
    if re.search(tech, t) and re.search(mna, t) and not re.search(r'\b(?:earnings|revenue|revenues|profit|profits|dividend|dividends|quarterly|analyst|analysts)\b', t):
        return -1
    if re.search(fin, t):
        return 2
    m = re.findall(mna, t)
    g = re.findall(generic, t)
    if m and (len(g) >= 1 or re.search(r'\b(?:nasdaq|nyse)\b', t)):
        return 2
    if len(g) >= 3 and re.search(r'\b(?:shares|stock|stocks|sales|market|markets|investors)\b', t):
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



def lf_sports_roster_moves(text):
    t = text.lower()
    import re
    pats = [r'\bcoach\b', r'\bmanager\b', r'\bcontract\b', r'\bsigned (?:a|with|by)\b', r'\btraded\b', r'\binjur', r'\broster\b', r'\bfree agent\b', r'\bdraft pick\b', r'\bgeneral manager\b', r'\bfranchise\b', r'\bseason-ending\b', r'\bdisabled list\b', r'\bstarting lineup\b']
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 3:
        return 1
    if re.search(r'\b(?:coach|manager|traded|free agent|disabled list|roster)\b', t) and re.search(r'\b(?:team|club|league|season|game)\b', t):
        return 1
    return -1

def lf_tech_consumer_gadgets(text):
    t = text.lower()
    import re
    strong = [r'\bdvd\b', r'\bmp3\b', r'\bgadget', r'\bconsole\b', r'\bplasma\b', r'\bhigh-?definition\b', r'\bbluetooth\b', r'\bhandheld\b', r'\bpda\b', r'\bdigital camera', r'\bmemory card', r'\bflat[- ]panel', r'\bset-top box']
    hits = 0
    for p in strong:
        if re.search(p, t):
            hits += 1
    context = bool(re.search(r'\b(?:device|gadget|player|screen|wireless|portable|digital|electronics|product)\b', t))
    if hits >= 1 and context:
        return 3
    if hits >= 2:
        return 3
    return -1

def lf_business_pharma_health(text):
    t = text.lower()
    import re
    strong = [r'\bfda\b', r'\bpharmaceutical', r'\bdrug ?maker', r'\bbiotech', r'\bclinical trial', r'\bprescription drug', r'\bgeneric drug', r'\bdrug company', r'\bpatent (?:lawsuit|dispute|expire)']
    hits = 0
    for p in strong:
        if re.search(p, t):
            hits += 1
    if hits >= 1 and re.search(r'\b(?:company|corp|inc|shares|sales|profit|revenue|merger|market|approval|lawsuit|patent)\b', t):
        return 2
    if hits >= 2:
        return 2
    return -1

def lf_business_equities_market(text):
    t = text.lower()
    import re
    pats = [r'\bshares (?:rose|fell|gained|dropped|climbed|slipped|surged|plunged)', r'\bstock (?:rose|fell|gained|dropped|climbed|slid)', r'\bdow jones\b', r'\bnasdaq\b', r'\bs&p\b', r'\bblue chips?\b', r'\b(?:index|stocks) (?:rose|fell|gained|dropped)', r'\bequity\b', r'\bmarket (?:rose|fell|gained|closed|ended)']
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 2
    if re.search(r'\b(?:dow jones|nasdaq|s&p)\b', t) and re.search(r'\b(?:points|percent|index)\b', t):
        return 2
    return -1



def lf_world_disaster_casualty(text):
    t = text.lower()
    strong = ['killed', 'killing', 'killings', 'dead', 'death toll', 'bodies', 'casualties', 'injured', 'wounded', 'missing', 'trapped', 'survivors', 'rescuers', 'evacuated', 'evacuation', 'displaced', 'homeless', 'devastated', 'flood', 'mudslide', 'landslide', 'typhoon', 'hurricane', 'earthquake', 'explosion', 'blast', 'collapsed', 'wreckage', 'debris', 'stranded', 'famine', 'drought', 'wildfire', 'volcano', 'tsunami', 'miners', 'coal mine', 'shipwreck', 'derail', 'derailed']
    ctx = ['officials said', 'reuters', 'afp', 'ap -', 'police', 'military', 'government', 'rescue workers', 'emergency', 'authorities', 'witnesses']
    hits = sum(1 for w in strong if w in t)
    c = sum(1 for w in ctx if w in t)
    if hits >= 3:
        return 0
    if hits >= 2 and c >= 1:
        return 0
    return -1

def lf_tech_web_portal_services(text):
    t = text.lower()
    if '&lt;strong&gt;' in t or '&lt;b&gt;' in t or '&lt;/' in t:
        return 3
    strong = ['search engine', 'web site', 'website', 'portal', 'browser', 'beta', 'msn', 'yahoo', 'google', 'aol', 'email', 'e-mail', 'blog', 'download', 'streaming', 'multimedia', 'server', 'domain', 'hosting', 'e-commerce', 'instant messaging', 'social network', 'broadband', 'wireless', 'cellphone', 'handset', 'gadget', 'digital camera', 'video game', 'online service', 'web service', 'rss', 'podcast', 'peer-to-peer', 'user-generated']
    weak = ['online', 'web', 'digital', 'technology', 'network', 'content', 'media', 'device']
    sh = sum(1 for w in strong if w in t)
    wh = sum(1 for w in weak if w in t)
    if sh >= 2:
        return 3
    if sh >= 1 and wh >= 1:
        return 3
    return -1

def lf_business_corporate_legal(text):
    t = text.lower()
    strong = ['settlement', 'settled', 'lawsuit', 'allegations', 'accounting', 'fraud', 'regulators', 'securities', 'pension fund', 'tender', 'insurer', 'insurance', 'probe', 'investigation', 'fined', 'penalty', 'bankruptcy', 'creditors', 'debt', 'merger', 'acquisition', 'buyout', 'takeover', 'investor', 'shares', 'auditors', 'damages', 'complaint']
    weak = ['company', 'corp', 'inc', 'ltd', 'firm', 'business', 'bank', 'financial', 'executive']
    sh = sum(1 for w in strong if w in t)
    wh = sum(1 for w in weak if w in t)
    if sh >= 2:
        return 2
    if sh >= 1 and wh >= 1:
        return 2
    return -1

def lf_tech_security_malware(text):
    t = text.lower()
    strong = ['spam', 'malware', 'spyware', 'phishing', 'antivirus', 'firewall', 'hacker', 'hackers', 'virus', 'viruses', 'worm', 'denial of service', 'security flaw', 'security hole', 'vulnerability', 'encryption', 'intrusion', 'infected', 'malicious', 'data breach', 'identity theft', 'password', 'authentication']
    weak = ['security', 'network', 'online', 'email', 'web', 'server', 'patch', 'bug', 'exploit', 'cyber']
    sh = sum(1 for w in strong if w in t)
    wh = sum(1 for w in weak if w in t)
    if sh >= 2:
        return 3
    if sh >= 1 and wh >= 1:
        return 3
    return -1

def lf_business_macro_labor(text):
    t = text.lower()
    strong = ['unemployment', 'jobless', 'payrolls', 'layoffs', 'inflation', 'central bank', 'gross domestic product', 'gdp', 'recession', 'trade deficit', 'budget deficit', 'tariffs', 'consumer prices', 'producer prices', 'interest rates', 'manufacturing', 'factory', 'workers', 'wages', 'hiring']
    weak = ['economy', 'economic', 'jobs', 'exports', 'imports', 'retail sales', 'output', 'productivity', 'growth']
    sh = sum(1 for w in strong if w in t)
    wh = sum(1 for w in weak if w in t)
    if sh >= 2:
        return 2
    if sh >= 1 and wh >= 1:
        return 2
    return -1



def lf_tech_gaming_console(text):
    import re
    t = text.lower()
    strong = ['video game','video-game','game console','playstation','xbox','nintendo','gamecube','first-person shooter','first person shooter','multiplayer','gameplay','gamer','joystick','arcade','game developer','gaming','console maker']
    hits = sum(1 for w in strong if w in t)
    if hits >= 1:
        return 3
    return ABSTAIN

def lf_sports_scoreline_recap(text):
    import re
    t = text.lower()
    score = re.search(r'\b\d{1,3}\s*-\s*\d{1,3}\b', t)
    pts = re.search(r'\b(scored|had|added|finished with)\s+\d{1,3}\s+(points|rebounds|assists)\b', t)
    lead = re.search(r'\b(points? to lead|to lead the|win over|beat|defeated|routed)\b', t)
    recap = re.search(r'\b(recap|first round|second round|season high|career high|double-double)\b', t)
    hits = sum(bool(x) for x in (score, pts, lead, recap))
    if pts and (score or lead):
        return 1
    if hits >= 3:
        return 1
    return ABSTAIN

def lf_sports_league_context(text):
    import re
    t = text.lower()
    terms = ['opening day','regular season','postseason','playoff','franchise','roster','lineup','innings','touchdown','quarterback','pitcher','goaltender','free agent','draft pick','batting','goalkeeper','midfielder','penalty kick','power play','three-pointer','rebound','assist','at-bat','pitching','coaching staff']
    hits = [w for w in terms if w in t]
    if len(hits) >= 2:
        return 1
    if len(hits) == 1 and re.search(r'\b(season|game|team|coach|player)\b', t):
        return 1
    return ABSTAIN

def lf_business_trade_policy(text):
    import re
    t = text.lower()
    terms = ['free trade','trade agreement','trade talks','trade pact','tariff','import duty','export','customs','wto','world trade','trade barrier','quota','doha round','trade deal','subsidy','trade mission']
    hits = sum(1 for w in terms if w in t)
    money = re.search(r'\b(billion|million|percent|dollars?)\b', t)
    if hits >= 2:
        return 2
    if hits >= 1 and money:
        return 2
    return ABSTAIN

def lf_business_company_results(text):
    import re
    t = text.lower()
    terms = ['quarterly','profit','revenue','earnings per share','net income','operating income','same-store','fiscal year','shareholders','market share','sales rose','sales fell','margin','balance sheet','bankruptcy','restructuring']
    hits = [w for w in terms if w in t]
    money = re.search(r'\b\d+(\.\d+)?\s*(billion|million|percent)\b', t)
    if len(hits) >= 2:
        return 2
    if len(hits) == 1 and money:
        return 2
    return ABSTAIN



def lf_sports_match_context(text):
    import re
    t = text.lower()
    sports = ['game','team','coach','player','season','league','points','victory','win','beat','defeated','loss','playoff','semifinal','quarterfinal','conference','division','franchise','roster','injured','touchdown','inning','goal','basket','home run','stadium','arena','series']
    score = re.findall(r'\b\d{1,3}\s*-\s*\d{1,3}\b', t)
    s = sum(1 for w in sports if w in t)
    if score and s >= 2:
        return 1
    if s >= 3 and any(w in t for w in ['game','team','coach','player','season','league']):
        return 1
    return -1

def lf_world_lethal_conflict_report(text):
    import re
    t = text.lower()
    casualty = re.findall(r'\b(?:killed|killing|kills|dead|deaths?|died|wounded|injured|casualties|toll|slain|massacre|bombing|bomb|gunmen|militants|insurgents|rebels|troops|soldiers|marines)\b', t)
    place = re.findall(r'\b(?:iraq|baghdad|fallujah|sudan|darfur|afghanistan|kabul|gaza|israel|palestinian|military|army|forces|police|security)\b', t)
    strong = re.search(r'\b(?:killed|dead|deaths?|died|wounded|casualties|slain|massacre)\b', t) is not None
    if len(casualty) >= 2 and len(place) >= 1:
        return 0
    if strong and len(place) >= 2:
        return 0
    return -1

def lf_business_financial_metrics(text):
    import re
    t = text.lower()
    money = re.findall(r'\b\d+(?:\.\d+)?\s*(?:percent|%|billion|million|dollars?|euros?|yuan|pounds?)', t)
    biz = ['profit','revenue','sales','earnings','income','loss','shares','stock','quarter','fiscal','forecast','outlook','margin','dividend','market','investors','analysts','company','corp','inc']
    b = sum(1 for w in biz if w in t)
    if len(money) >= 1 and b >= 2:
        return 2
    if len(money) >= 2 and b >= 1:
        return 2
    return -1

def lf_business_labor_consumer_macro(text):
    t = text.lower()
    labor = ['jobs','layoffs','workers','employees','union','strike','wages','payrolls','unemployment','hiring','labor','factory','plant']
    consumer = ['consumer','consumers','shoppers','spending','holiday shopping','retail','sales','store','chain','discount','prices','inflation','housing','mortgage','economic','economy']
    l = sum(1 for w in labor if w in t)
    c = sum(1 for w in consumer if w in t)
    if l >= 2 and c >= 1:
        return 2
    if c >= 3:
        return 2
    if l >= 3:
        return 2
    return -1

def lf_world_diplomatic_junta(text):
    t = text.lower()
    diplo = ['foreign minister','foreign affairs','prime minister','parliament','cabinet','opposition leader','house arrest','junta','ruling military','military government','condemn','condemned','condemns','sanctions','diplomatic','envoy','summit','treaty','negotiations','security council']
    score = sum(1 for p in diplo if p in t)
    strong = any(p in t for p in ['house arrest','junta','foreign minister','foreign affairs','opposition leader','military government','ruling military'])
    if strong and score >= 2:
        return 0
    if score >= 3:
        return 0
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_team_play, lf_technology_digital_media, lf_business_deal_distress, lf_business_retail_consumer, lf_business_energy_oil, lf_sports_roster_moves, lf_tech_consumer_gadgets, lf_business_pharma_health, lf_business_equities_market, lf_world_disaster_casualty, lf_tech_web_portal_services, lf_business_corporate_legal, lf_tech_security_malware, lf_business_macro_labor, lf_tech_gaming_console, lf_sports_scoreline_recap, lf_sports_league_context, lf_business_trade_policy, lf_business_company_results, lf_sports_match_context, lf_world_lethal_conflict_report, lf_business_financial_metrics, lf_business_labor_consumer_macro, lf_world_diplomatic_junta]
