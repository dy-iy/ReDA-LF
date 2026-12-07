"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:basketball|baseball|football|coach|player|team|contract|operations|season|game)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:company|corp|inc|ceo|chief executive|shares|stock|stocks|earnings|revenue|profit|investors?|market|budget|tax|welfare|deficit|merger|acquisition|trade agreement|free trade|sales)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:parliament|elections?|diplomats?|united nations|prime minister|foreign minister|senate|congress|summit|treaty|sanctions|embassy)\b', t):
        return 0
    if re.search(r'\bpresident\b', t) and re.search(r'\b(?:government|minister|election|diplomat|policy|nation|country|party|campaign|white house|kremlin|military|war|troops)\b', t):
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




def lf_sports_score_context(text):
    import re
    t = text.lower()
    strong = ['coach', 'scored', 'victory', 'league', 'cup', 'football', 'match', 'goal', 'touchdown', 'innings', 'cricket', 'wicket', 'batsman', 'bowler', 'pitcher', 'quarterback', 'tournament', 'playoff', 'semifinal', 'shutout', 'rebound', 'goalkeeper', 'penalty', 'kick', 'race', 'lap', 'scoring', 'defeated', 'beat']
    medium = ['team', 'points', 'win', 'won', 'game', 'season', 'title', 'final', 'test', 'play', 'player', 'players', 'sport', 'sports']
    s = 0
    m = 0
    for term in strong:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            s += 1
    for term in medium:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            m += 1
    if re.search(r'\b\d{1,3}\s*[-–]\s*\d{1,3}\b', t) and re.search(r'\b(win|won|beat|loss|lost|defeat|victory|score|scored|points)\b', t):
        return 1
    if s >= 2:
        return 1
    if s >= 1 and m >= 2:
        return 1
    if re.search(r'\b(first|second|third|fourth|fifth) test\b', t) and re.search(r'\b(india|australia|england|pakistan|sri lanka|south africa|new zealand|west indies)\b', t):
        return 1
    return -1

def lf_business_market_lexicon(text):
    import re
    t = text.lower()
    strong = ['stocks', 'stock market', 'shares', 'shareholder', 'shareholders', 'investor', 'investors', 'dollar', 'euro', 'yen', 'currency', 'oil', 'crude oil', 'commodity', 'commodities', 'bond', 'bonds', 'treasury', 'inflation', 'economic growth', 'economy', 'market', 'markets', 'wall street', 'nasdaq', 'dow jones', 'interest rate', 'central bank', 'trade deficit', 'budget deficit', 'unemployment', 'retail sales', 'quarterly profit', 'earnings', 'revenue', 'takeover', 'acquisition', 'stake', 'dividend']
    weak = ['percent', 'million', 'billion', 'company', 'firm', 'sales', 'price', 'prices', 'bank', 'economic']
    s = 0
    w = 0
    for term in strong:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            s += 1
    for term in weak:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            w += 1
    if s >= 2:
        return 2
    if s == 1 and w >= 2:
        return 2
    return -1

def lf_tech_consumer_hardware(text):
    import re
    t = text.lower()
    strong = r'\b(nintendo|playstation|xbox|gamecube|game boy|handheld|console|psp|ipod|mp3 player|semiconductor|microprocessor|microchip|router|broadband|wireless network|flat panel|lcd|plasma|digital camera|cell phone|mobile phone|smartphone|pda|bluetooth|wi-fi)\b'
    if re.search(strong, t):
        return 3
    if re.search(r'\b(video game|gaming|game maker|game console|chip maker|device maker)\b', t) and re.search(r'\b(new|launch|launched|sales|sold|device|model|version|maker|company)\b', t):
        return 3
    return -1

def lf_business_corporate_action(text):
    import re
    t = text.lower()
    action = r'\b(acquire|acquires|acquired|acquisition|takeover|buyout|bought|purchase|purchased|purchasing|stake|shareholder|shareholders|subsidiary|joint venture|dividend|ipo|share repurchase|agreed to buy|agreed to sell|sold its|to buy)\b'
    context = r'\b(inc|corp|corporation|ltd|plc|company|firm|shares|cash|million|billion|investors?|shareholders?|business)\b'
    if re.search(action, t) and re.search(context, t):
        return 2
    return -1



def lf_tech_web_security(text):
    import re
    t = text.lower()
    pat = r"\b(?:spam|e-?mail|web ?sites?|phishing|malware|spyware|virus(?:es)?|worm|firewall|hackers?|security (?:flaw|hole|breach)|vulnerabilit(?:y|ies)|patch(?:es)?|browser|domain names?|screensaver|encryption)\b"
    if re.search(pat, t):
        return 3
    return -1

def lf_world_casualty_incident(text):
    import re
    t = text.lower()
    harm = r"\b(?:killed|dead|death toll|died|wounded|injured|casualties)\b"
    incident = r"\b(?:explosion|blast|bomb(?:ing)?|attack|militants?|insurgents?|troops?|soldiers?|police|mine|miners?|collapse|crash|storm|flood|earthquake|fire|shooting|hostage|rescuers?)\b"
    if re.search(harm, t) and re.search(incident, t):
        return 0
    return -1

def lf_business_executive_appointment(text):
    import re
    t = text.lower()
    pat = r"\b(?:chief executive(?: officer)?|chairman of the board|board of directors|corporate (?:president|executive)|executive vice president|appointed (?:as )?(?:chief|president|ceo)|named (?:chief|president|ceo)|resigned as (?:chief|president|ceo)|stepped down as (?:chief|president|ceo))\b"
    if re.search(pat, t):
        return 2
    return -1

def lf_business_bankruptcy_layoffs(text):
    import re
    t = text.lower()
    pat = r"\b(?:bankruptcy|chapter 11|layoffs?|job cuts?|restructuring|profit warning|closing (?:stores|plants)|plant closings?|workforce reduction|downsiz(?:e|ing)|eliminat(?:e|ing) \d+ jobs)\b"
    if re.search(pat, t):
        return 2
    return -1

def lf_business_retail_spending(text):
    import re
    t = text.lower()
    pat = r"\b(?:holiday (?:shoppers?|spending|sales)|retail (?:sales|spending|stores?|sector)|consumer (?:spending|confidence|demand)|same-store sales|shoppers? (?:spent|spend|flock)|sales forecast|discount retailer|chain stores?|merchandise sales)\b"
    if re.search(pat, t):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_score_context, lf_business_market_lexicon, lf_tech_consumer_hardware, lf_business_corporate_action, lf_tech_web_security, lf_world_casualty_incident, lf_business_executive_appointment, lf_business_bankruptcy_layoffs, lf_business_retail_spending]
