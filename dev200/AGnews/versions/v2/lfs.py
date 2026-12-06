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
    if re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor)\b', text):
        if re.search(r'\b(?:profit|profits|earnings|revenue|layoffs?|shares?|quarterly|chief executive|acquisition|buyout|workforce|workers|employees|net profit|appeal|sanctions|investors?|stake)\b', text):
            return ABSTAIN
        return 3
    return ABSTAIN


def lf_technology_science(text):
    import re
    text = text.lower()
    if re.search('\\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells)\\b', text):
        return 3
    return ABSTAIN




def lf_sports_team_lexicon(text):
    t = text.lower()
    strong = ['team', 'teams', 'player', 'players', 'coach', 'coaches', 'league', 'cup', 'tournament', 'championship', 'playoff', 'playoffs', 'cricket', 'football', 'basketball', 'baseball', 'soccer', 'tennis', 'golf', 'hockey', 'olympics', 'stadium', 'referee', 'quarterback', 'pitcher', 'batter', 'wicket', 'innings', 'touchdown', 'world series', 'super bowl', 'stanley cup', 'world cup', 'test match', 'afp']
    weak = ['match', 'matches', 'season', 'game', 'games', 'win', 'wins', 'lost', 'score', 'scores', 'scored', 'points', 'goal', 'goals', 'victory', 'defeat', 'penalty', 'free throw', 'three-pointer', 'opening day']
    s = 0
    for w in strong:
        if w in t:
            s += 1
    wc = 0
    for w in weak:
        if w in t:
            wc += 1
    if s >= 2 or (s >= 1 and wc >= 2):
        return 1
    return -1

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

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_team_lexicon, lf_business_finance_lexicon, lf_scitech_tech_lexicon, lf_business_macro_lexicon]
