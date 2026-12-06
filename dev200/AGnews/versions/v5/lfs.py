"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\b', t):
        return ABSTAIN
    clear = re.search(r'\b(?:prime minister|parliament|elections?|diplomats?|government|congress|senate|white house|foreign minister|minister of)\b', t)
    sports = re.search(r'\b(?:football|soccer|basketball|baseball|tennis|golf|hockey|cup|league|match|game|player|players|coach|team|teams|tournament|championship|stadium|referee|olympics|supporters)\b', t)
    if re.search(r'\bpresident\b', t) and sports and not clear:
        return ABSTAIN
    ambig = re.search(r'\b(?:executive vice president|vice president|company|firm|business|biotech|technology|software|internet|computer|research|scientist|environment|global warming|conservation|climate|marine)\b', t)
    if re.search(r'\bpresident\b', t) and ambig and not clear:
        return ABSTAIN
    if re.search(r'\b(?:cabinet member|resign|turnover)\b', t) and re.search(r'\b(?:election|white house|president)\b', t) and not re.search(r'\b(?:war|conflict|diplomat|prime minister|parliament|sanctions)\b', t):
        return ABSTAIN
    if re.search(r'\bunited nations\b', t) and re.search(r'\b(?:economy|economic|poverty|donors|growth|business|trade)\b', t) and not re.search(r'\b(?:war|conflict|sanctions|security council|peacekeeping|diplomat|election)\b', t):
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
    if re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor)\b', text):
        if re.search(r'\b(?:profit|profits|earnings|revenue|layoffs?|shares?|quarterly|chief executive|acquisition|buyout|workforce|workers|employees|net profit|appeal|sanctions|investors?|stake)\b', text):
            return ABSTAIN
        return 3
    return ABSTAIN







def lf_sports_team_lexicon(text):
    import re
    t = text.lower()
    event = r'\b(?:match|matches|tournament|league|cup|championship|playoff|playoffs|season|score|scores|scored|win|wins|lost|victory|defeat|penalty|stadium|referee|world series|super bowl|stanley cup|world cup|test match|touchdown|wicket|innings)\b'
    if re.search(r'\b(?:musicians|actors|artists|soldiers|students|workers|doctors?)\b', t) and not re.search(event, t):
        return ABSTAIN
    if re.search(r'\b(?:court|convicted|trial|judge|banned drugs|doping)\b', t) and not re.search(event, t):
        return ABSTAIN
    if re.search(r'\b(?:video|computer|online|mobile|role-playing)\s+games?\b|\bdevelop(?:ing|er|ment)?\s+games?\b|\bgame\s+(?:industry|developer|publisher)\b|\bsoftware\b|\bconsole\b', t) and not re.search(event, t):
        return ABSTAIN
    strong = r'\b(?:team|teams|player|players|coach|coaches|league|cup|tournament|championship|playoff|playoffs|cricket|football|basketball|baseball|soccer|tennis|golf|hockey|olympics|stadium|referee|quarterback|pitcher|batter|wicket|innings|touchdown|world series|super bowl|stanley cup|world cup|test match|afp)\b'
    weak = r'\b(?:match|matches|season|game|games|win|wins|lost|score|scores|scored|points|goal|goals|victory|defeat|penalty|free throw|three-pointer|opening day)\b'
    s = len(set(re.findall(strong, t)))
    wc = len(set(re.findall(weak, t)))
    if s >= 2 or (s >= 1 and wc >= 2):
        return 1
    return ABSTAIN

def lf_business_finance_lexicon(text):
    t = text.lower()
    strong = ['percent', 'profit', 'profits', 'revenue', 'revenues', 'earnings', 'shares', 'stock', 'stocks', 'sales', 'retailer', 'retailers', 'forecast', 'quarterly', 'dividend', 'dividends', 'merger', 'acquisition', 'buyback', 'inflation', 'unemployment', 'interest rate', 'interest rates', 'central bank', 'gdp', 'deficit', 'bankruptcy', 'ipo', 'initial public offering', 'nasdaq', 'dow jones', 'wall street', 'investors', 'investment', 'market share', 'profit margin']
    weak = ['company', 'companies', 'corp', 'inc', 'ltd', 'ceo', 'market', 'markets', 'price', 'prices', 'economy', 'economic', 'bank', 'budget', 'trade', 'exports', 'imports', 'currency', 'dollar', 'dollars', 'euro', 'yen', 'tax', 'costs', 'jobs', 'work force', 'consumer', 'consumers', 'current account']
    s = 0
    for w in strong:
        if w in t:
            s += 1
    wc = 0
    for w in weak:
        if w in t:
            wc += 1
    if s >= 3 or (s >= 1 and wc >= 3):
        return 2
    return -1

def lf_scitech_tech_lexicon(text):
    t = text.lower()
    tech = ['software', 'hardware', 'chip', 'chips', 'semiconductor', 'microprocessor', 'internet', 'online', 'website', 'web site', 'computer', 'computers', 'pc', 'laptop', 'server', 'database', 'wireless', 'mobile phone', 'cell phone', 'smartphone', 'broadband', 'digital', 'virus', 'hacker', 'hackers', 'operating system', 'application', 'applications', 'gadget', 'device', 'devices', 'email', 'e-mail', 'search engine', 'google', 'microsoft', 'ibm', 'intel', 'oracle', 'linux', 'sun microsystems', 'cisco', 'dell', 'hewlett-packard', 'samsung', 'nokia', 'motorola', 'sony', 'video game', 'console', 'playstation', 'xbox', 'ipod', 'mp3', 'camera', 'printer', 'router', 'wi-fi', 'bluetooth', 'security flaw', 'spam', 'malware', 'spyware', 'open source', 'cloud computing']
    hits = 0
    for w in tech:
        if w in t:
            hits += 1
    if hits >= 2:
        return 3
    return -1

def lf_business_macro_lexicon(text):
    t = text.lower()
    terms = ['inflation', 'unemployment', 'interest rate', 'interest rates', 'central bank', 'federal reserve', 'gdp', 'gross domestic product', 'recession', 'economic growth', 'economy', 'budget deficit', 'trade deficit', 'current account', 'exports', 'imports', 'currency', 'dollar', 'euro', 'yen', 'treasurer', 'finance minister', 'tax cut', 'taxes', 'fiscal', 'monetary', 'deflation', 'consumer prices', 'producer prices', 'jobless', 'payrolls', 'retail sales', 'housing market', 'stock market', 'trade talks', 'world trade']
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    return -1



def lf_world_nuclear_diplomacy(text):
    t = text.lower()
    core = ['iran', 'tehran', 'iaea', 'atomic energy agency', 'uranium enrichment', 'nuclear watchdog', 'security council']
    context = ['nuclear', 'uranium', 'enrichment', 'resolution', 'sanctions', 'diplomat', 'european', 'board of governors', 'weapons']
    c = 0
    x = 0
    for w in core:
        if w in t:
            c += 1
    for w in context:
        if w in t:
            x += 1
    if c >= 1 and x >= 1:
        return 0
    return -1

def lf_business_market_lexicon_balance(text):
    t = text.lower()
    cues = ['sales', 'revenue', 'profit', 'earnings', 'shares', 'stock', 'market', 'investors', 'company', 'companies', 'retail', 'consumer', 'spending', 'prices', 'percent', 'billion', 'million', 'financial', 'bank', 'merger', 'acquisition', 'executives', 'economy', 'inflation', 'rates']
    anti = ['game', 'team', 'coach', 'player', 'season', 'match', 'tournament', 'nuclear', 'uranium', 'diplomat', 'election', 'software', 'internet', 'researchers', 'space']
    score = 0
    for w in cues:
        if w in t:
            score += 1
    for w in anti:
        if w in t:
            score -= 1
    tail = t[int(len(t) * 0.65):]
    for w in cues:
        if w in tail:
            score += 1
    if score >= 3:
        return 2
    return -1

def lf_business_corporate_legal(text):
    t = text.lower()
    corp = ['company', 'companies', 'corp', 'corporation', 'executive', 'executives', 'employee', 'employees', 'supplier', 'insurer', 'firm', 'retailer', 'shares', 'stock', 'board of directors']
    legal = ['securities and exchange commission', 'fraud', 'lawsuit', 'antitrust', 'accounting', 'regulator', 'investigation', 'civil charges', 'filed', 'court', 'judge', 'settlement', 'misconduct', 'probe']
    c = 0
    l = 0
    for w in corp:
        if w in t:
            c += 1
    for w in legal:
        if w in t:
            l += 1
    if l >= 1 and c >= 1 and (l + c) >= 2:
        return 2
    return -1

def lf_scitech_research_discovery(text):
    t = text.lower()
    research = ['researchers', 'scientists', 'experiment', 'discovered', 'discovery', 'findings', 'new study', 'study finds', 'research team']
    science = ['nasa', 'space agency', 'spacecraft', 'telescope', 'moon', 'mars', 'planet', 'climate', 'environment', 'species', 'dna', 'genetic', 'virus', 'cells', 'quantum', 'plague']
    r = 0
    s = 0
    for w in research:
        if w in t:
            r += 1
    for w in science:
        if w in t:
            s += 1
    if (r >= 1 and s >= 1) or s >= 2:
        return 3
    return -1



def lf_scitech_discovery_lexicon(text):
    import re
    t = text.lower()
    who = re.findall(r"\b(?:researchers?|scientists?|astronomers?|biologists?|physicists?|geneticists?|archaeologists?|study authors?)\b", t)
    method = re.findall(r"\b(?:study|studies|research|experiment|clinical trial|findings|hypothesis|discover(?:y|ed|ies)?|breakthrough|analysis|survey)\b", t)
    domain = re.findall(r"\b(?:genes?|dna|cells?|brains?|neurons?|species|evolution|diseases?|cancer|virus|bacteria|proteins?|molecules?|atoms?|planets?|galaxy|telescope|nasa|spacecraft|satellites?|fossils?|climate|obesity|sleep|memory)\b", t)
    biz = re.search(r"\b(?:stock|shares|earnings|revenues?|profits?|sales|investors?|merger|acquisition|ceo|quarterly)\b", t)
    if biz and len(who) == 0:
        return -1
    score = 2 * len(who) + len(method) + len(domain)
    if len(who) >= 1 and (len(method) + len(domain)) >= 1 and score >= 3:
        return 3
    if (len(method) + len(domain)) >= 3 and not biz:
        return 3
    return -1

def lf_business_retail_labor(text):
    import re
    t = text.lower()
    retail = re.findall(r"\b(?:retailer|retailers|retail|stores?|chains?|outlets?|shoppers?|customers?|brands?|discount|supermarket|mall|franchise|inventory|sales)\b", t)
    labor = re.findall(r"\b(?:employees?|workers?|staff|layoffs?|jobs|hiring|workforce|union|wages?|salaries|payroll|outsourcing|executives?|ceo|cfo)\b", t)
    deal = re.findall(r"\b(?:merger|acquisition|takeover|buyout|stake|shareholders?|dividend|quarterly|earnings|revenues?|profits?|shares)\b", t)
    sport = re.search(r"\b(?:coach|touchdown|pitcher|rebounds?|championship|tournament|playoffs?|goalkeeper)\b", t)
    if sport:
        return -1
    if len(retail) >= 2 and (len(labor) + len(deal)) >= 1:
        return 2
    if len(labor) >= 2 and (len(retail) + len(deal)) >= 1:
        return 2
    if len(deal) >= 2 and (len(retail) + len(labor)) >= 1:
        return 2
    if len(deal) >= 3 and not sport:
        return 2
    return -1



def lf_scitech_web_online_service(text):
    import re
    t = text.lower()
    core = ['web search','search engine','search service','internet service','online service','web site','website','browser','software','log-on','logon','password','e-commerce','dot-com','broadband','server','download','msn','yahoo','google','aol','wireless']
    generic = ['web','online','internet']
    c = sum(1 for w in core if w in t)
    g = sum(1 for w in generic if re.search(r'\\b' + re.escape(w), t))
    if c >= 2:
        return 3
    if c >= 1 and g >= 1:
        return 3
    if c >= 1 and re.search(r'\\b(launch|access|users?|security|customers?|service)\\b', t):
        return 3
    return -1

def lf_business_corporate_ops(text):
    import re
    t = text.lower()
    strong = ['private equity','equity fund','joint venture','merger','acquisition','acquire','buyout','subsidiary','divest','restructur','halt operations','halt production','layoff','shortage','supplier','assembly plant','factory','manufacturing','logistics','shipping','asset sale','stake in','sell-off','spin-off','steel sheet','production line']
    generic = ['operations','plant','production','company','firm','group','unit','division','business','industry','profit','revenue','quarter','earnings','sale','deal','customer','store','retail']
    s = sum(1 for w in strong if w in t)
    g = sum(1 for w in generic if re.search(r'\\b' + re.escape(w) + r'\\b', t))
    if s >= 2:
        return 2
    if s >= 1 and g >= 2:
        return 2
    return -1

def lf_scitech_gaming_consumer(text):
    import re
    t = text.lower()
    strong = ['video game','video-game','videogame','gaming','game console','gameplay','multiplayer','action-packed game','game industry','games industry','game publishers','electronic arts','playstation','xbox','nintendo','gamers','computer game','pc game','virtual world','role-playing game']
    hits = sum(1 for w in strong if w in t)
    if hits >= 1:
        return 3
    if 'players' in t and re.search(r'\\b(wreak|villain|game shifts|rise through the ranks|gameplay|virtual|level up)\\b', t):
        return 3
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_sports_team_lexicon, lf_business_finance_lexicon, lf_scitech_tech_lexicon, lf_business_macro_lexicon, lf_world_nuclear_diplomacy, lf_business_market_lexicon_balance, lf_business_corporate_legal, lf_scitech_research_discovery, lf_scitech_discovery_lexicon, lf_business_retail_labor, lf_scitech_web_online_service, lf_business_corporate_ops, lf_scitech_gaming_consumer]
