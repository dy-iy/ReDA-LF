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



def lf_tech_device_format(text):
    t = text.lower()
    strong = ["blu-ray", "hd dvd", "semiconductor", "chipmaker", "microprocessor", "mp3 player", "digital camera", "flat-panel", "plasma tv", "lcd tv", "high-definition", "optical disc", "gadget", "handset", "mobile phone", "cell phone", "broadband", "wireless network", "video game console"]
    weak = ["dvd", "format", "device", "player", "pixel", "console", "processor", "chip", "camera", "phone"]
    s = sum(1 for w in strong if w in t)
    k = sum(1 for w in weak if w in t)
    if s >= 2 or (s >= 1 and k >= 1):
        return 3
    return -1

def lf_world_asia_trade_disaster(text):
    t = text.lower()
    asia = ["china", "chinese", "beijing", "shanghai", "taiwan", "hong kong", "asia"]
    incidents = ["coal mine", "gas explosion", "mine explosion", "mine blast", "mine disaster", "trapped underground", "free trade", "tariff", "trade agreement", "trade talks", "trade deficit", "trade surplus", "wto", "trade sanctions", "export ban", "import quota"]
    if any(a in t for a in asia) and any(i in t for i in incidents):
        return 0
    return -1

def lf_business_holiday_retail(text):
    t = text.lower()
    retail = ["holiday shopping", "shopping season", "retail sales", "retailers", "shoppers", "consumer spending", "consumer confidence", "thanksgiving", "black friday", "merchandise", "markdown", "price cuts", "same-store", "store sales", "big-box"]
    hits = sum(1 for w in retail if w in t)
    if hits >= 2:
        if not any(w in t for w in ["touchdown", "quarterback", "inning", "home run", "blu-ray", "semiconductor"]):
            return 2
    return -1

def lf_world_diplomacy_org(text):
    t = text.lower()
    strong = ["united nations", "security council", "foreign minister", "foreign ministry", "diplomat", "diplomatic", "embassy", "consulate", "treaty", "peace talks", "peacekeeping", "envoy", "bilateral talks", "state visit", "general assembly"]
    weak = ["sanctions", "international community"]
    business = ["acquisition", "merger", "buyout", "earnings", "dividend", "anti-dumping", "duties", "tariffs", "subsidies", "trade sanctions", "trade body", "world trade organization", "wto", "export", "import", "profit", "company"]
    sports = ["team", "player", "players", "league", "coach", "game", "match", "season", "salary cap", "touchdown", "penalty"]
    if any(w in t for w in strong):
        return 0
    if any(w in t for w in weak):
        if any(w in t for w in business) or any(w in t for w in sports):
            return -1
        return 0
    return -1

def lf_business_deal_finance(text):
    t = text.lower()
    deal = ["acquisition", "merger", "takeover", "buyout", "tender offer", "initial public offering", "share repurchase", "buyback", "joint venture", "spinoff", "spin-off", "leveraged buyout", "private equity", "dividend", "stake in", "controlling interest", "bid for"]
    ctx = ["company", "companies", "corp", "shares", "stock", "investors", "billion", "million", "firm", "shareholders", "board of directors"]
    if any(w in t for w in deal) and any(w in t for w in ctx):
        if not any(w in t for w in ["touchdown", "quarterback", "inning", "goalkeeper", "home run"]):
            return 2
    return -1



def lf_world_nuclear_proliferation(text):
    t = ' ' + text.lower().replace(',', ' ').replace('.', ' ').replace(';', ' ') + ' '
    if ' nuclear ' not in t:
        return -1
    geo = [' iran ', ' north korea ', ' north korean ', ' uranium ', ' iaea ', ' enrichment ', ' warhead ', ' disarmament ', ' nonproliferation ', ' atomic energy ', ' centrifuge ', ' plutonium ', ' inspectors ', ' weapons ']
    if any(w in t for w in geo):
        return 0
    return -1

def lf_business_energy_commodity(text):
    t = ' ' + text.lower().replace(',', ' ').replace('.', ' ').replace(';', ' ') + ' '
    strong = [' crude oil ', ' oil prices ', ' oil price ', ' opec ', ' barrel ', ' refinery ', ' gasoline ', ' natural gas ', ' heating oil ', ' petroleum ', ' energy prices ']
    move = [' price ', ' prices ', ' rose ', ' fell ', ' climbed ', ' dropped ', ' surged ', ' declined ', ' percent ', ' inventory ', ' output ', ' production ', ' demand ']
    if any(w in t for w in strong) and any(w in t for w in move):
        return 2
    if ' oil ' in t and any(w in t for w in [' price ', ' prices ', ' barrel ', ' opec ', ' crude ', ' inventory ', ' production ']):
        return 2
    return -1

def lf_tech_gaming_entertainment(text):
    t = ' ' + text.lower().replace(',', ' ').replace('.', ' ').replace(';', ' ') + ' '
    strong = [' video game ', ' video games ', ' video-game ', ' videogame ', ' gaming ', ' game console ', ' playstation ', ' xbox ', ' game developer ', ' game publisher ', ' multiplayer ', ' online game ', ' arcade game ', ' virtual reality ', ' handheld ']
    if any(w in t for w in strong):
        return 3
    has_game = (' game ' in t or ' games ' in t)
    has_player = (' player ' in t or ' players ' in t)
    has_tech = any(w in t for w in [' developer ', ' publisher ', ' console ', ' playstation ', ' xbox ', ' online '])
    if has_game and has_player and has_tech:
        return 3
    return -1

def lf_business_ma_consideration(text):
    t = ' ' + text.lower().replace(',', ' ').replace('.', ' ').replace(';', ' ') + ' '
    money = ('$' in t and ('million' in t or 'billion' in t or 'mln' in t or 'bn' in t))
    action = any(w in t for w in [' acquire ', ' acquires ', ' acquired ', ' acquisition ', ' buy ', ' buys ', ' bought ', ' sell ', ' sells ', ' sold ', ' merger ', ' merge ', ' merges ', ' stake ', ' proceeds ', ' transaction ', ' takeover ', ' divest ', ' divestiture '])
    corp = any(w in t for w in [' company ', ' corp ', ' corporation ', ' group ', ' firm ', ' holdings ', ' shareholders ', ' unit ', ' business ', ' enterprise '])
    if money and action and corp:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_score_context, lf_business_market_lexicon, lf_tech_consumer_hardware, lf_business_corporate_action, lf_tech_web_security, lf_world_casualty_incident, lf_business_executive_appointment, lf_business_bankruptcy_layoffs, lf_business_retail_spending, lf_tech_device_format, lf_world_asia_trade_disaster, lf_business_holiday_retail, lf_world_diplomacy_org, lf_business_deal_finance, lf_world_nuclear_proliferation, lf_business_energy_commodity, lf_tech_gaming_entertainment, lf_business_ma_consideration]
