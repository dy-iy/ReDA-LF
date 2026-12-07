"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    low = text.lower()
    if re.search(r'\b(?:video\s*game|computer\s*game|pc\s*game|games?|gamers?|internet|touch-screen|voting\s*machines?|academic\s+analysis)\b', low):
        return ABSTAIN
    biz = re.search(r'\b(?:ceo|chief executive|co-president|corporate|corp|inc|ltd|earnings|profits?|revenue|opec|shares?|stocks?|merger|acquisition|investors?|pension fund|court|piracy|tax(?:es)?)\b', low)
    if biz:
        return ABSTAIN
    if re.search(r'\b(?:prime minister|parliament|elections?|diplomats?|united nations|foreign minister|ballot|voters|senate|congress|president|government)\b', low):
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
    low = text.lower()
    toks = re.findall(r'[a-z]+', low)
    if len(toks) < 5:
        return -1
    strong = {'software','internet','cybersecurity','microchip','microprocessor','semiconductor','semiconductors'}
    weak = {'computer','computers','computing','technology','technologies','digital','online','network','networks','wireless','chip','chips','linux','server','servers'}
    biz = {'share','shares','stock','stocks','market','markets','profit','profits','revenue','revenues','sales','earnings','trade','merger','acquisition','investor','investors','bank','banking','loan','loans','debt','bankruptcy','financial','economy','economic','inflation','currency','dollar','dollars','euro','company','companies','corp','corporation','inc','ltd','firm','business','retail','retailer','stores','store'}
    st = sum(1 for t in toks if t in strong)
    if re.search(r'\b(?:operating system|search engine)\b', low):
        st += 1
    wt = sum(1 for t in toks if t in weak)
    b = sum(1 for t in toks if t in biz)
    total = st + wt
    if total == 0:
        return -1
    if b >= 2 and total <= 1:
        return -1
    if b >= 3 and st == 0:
        return -1
    if st >= 1 or wt >= 2:
        return 3
    return -1


def lf_technology_science(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:nasa|spacecraft|mars rover|genome|stem cells?|astronomers?|telescope|particle accelerator|dna|fossil|quantum|nuclear reactor)\b', t):
        return 3
    if re.search(r'\bsatellite\b', t):
        if re.search(r'\b(?:space|orbit|launch|nasa|astronomers?|telescope|planet|moon|mars|earth observation|communications satellite)\b', t) and not re.search(r'\b(?:radio|tv|television|venture|shares?|stocks?|company|ceo|investors?|media)\b', t):
            return 3
    if re.search(r'\b(?:scientists?|researchers?)\b', t):
        if re.search(r'\b(?:study|studies|research|experiment|discovered|found|published|journal|university|laboratory|genetic|dna|species|fossil|climate|physics|biology|chemistry)\b', t) and not re.search(r'\b(?:election|campaign|president|administration|policy|hostages?|killed|military|business|company|shares?|stocks?|ceo|investors?)\b', t):
            return 3
    return ABSTAIN




def lf_business_finance_energy(text):
    import re
    low = text.lower()
    toks = re.findall(r'[a-z]+', low)
    if len(toks) < 5:
        return -1
    biz = {'share','shares','stock','stocks','market','markets','profit','profits','revenue','revenues','sales','earnings','merger','acquisition','investor','investors','bank','banking','loan','loans','debt','bankruptcy','financial','economy','economic','inflation','currency','dollar','dollars','euro','oil','gas','energy','buyout','ipo','dividend','bond','fund','funds','investment','investments','trade','export','exports','import','imports','retail','consumer','company','companies','corp','corporation','firm','business','deal','deals','maker'}
    sports = {'team','teams','coach','player','players','game','games','match','season','league','tournament','championship','scored','score','touchdown','inning','boxing','tennis','golf','nba','nfl','mlb','nhl'}
    tech = {'computer','computers','software','internet','online','digital','wireless','phone','phones','camera','cameras','chip','chips','microchip','semiconductor','processor','console','gadget','gadgets','dvd','download','website','websites','network','satellite','technology','browser','browsers','file','sharing','operating','system','memory','storage'}
    world = {'president','prime','minister','parliament','election','elections','diplomat','diplomats','government','official','officials','united','nations','secretary-general','secretary','general','iraq','war','sanctions','council','security','treaty','policy','scandal','investigation'}
    b = sum(1 for t in toks if t in biz)
    s = sum(1 for t in toks if t in sports)
    h = sum(1 for t in toks if t in tech)
    w = sum(1 for t in toks if t in world)
    if b >= 2 and b > s + 1 and b > h + 1:
        if w >= 2 and b <= w + 1:
            return -1
        return 2
    return -1

def lf_world_diplomacy_institutions(text):
    import re
    low = text.lower()
    toks = re.findall(r'[a-z]+', low)
    if len(toks) < 6:
        return -1
    world = {'united','nations','un','nato','eu','european','union','summit','treaty','diplomatic','diplomacy','ambassador','ambassadors','embassy','embassies','sanctions','ceasefire','peacekeeping','resolution','security','council','foreign','minister','ministers','secretary','president','prime','government','governments','election','elections','vote','parliament','leaders','international','global','terror','terrorism','troops','military','war','conflict','attack','attacks','killed','bomb','bombing','violence','peace','israel','israeli','palestinian','iraq','afghanistan','bosnia'}
    business = {'sale','sold','buy','acquire','merger','earnings','profit','revenue','investor','investors','stock','shares','bank','loan','debt','company','corp','inc','ltd','market','oil','gas'}
    sports = {'team','coach','player','players','match','game','league','season','tournament','boxing','tennis','golf','nba','nfl','mlb','nhl','fifa','goals','touchdown'}
    w = sum(1 for t in toks if t in world)
    b = sum(1 for t in toks if t in business)
    s = sum(1 for t in toks if t in sports)
    strong = any(x in toks for x in ('nations','nato','summit','treaty','diplomatic','embassy','sanctions','peacekeeping','foreign','election','parliament','military','troops','terror','terrorism'))
    if w >= 2 and w > b + s and (w >= 3 or strong):
        return 0
    return -1

def lf_tech_consumer_electronics(text):
    import re
    low = text.lower()
    toks = re.findall(r'[a-z]+', low)
    if len(toks) < 5:
        return -1
    tech = {'phone','phones','cellphone','mobile','camera','cameras','digital','dvd','cd','mp3','gadget','gadgets','device','devices','player','television','tv','video','music','download','downloads','software','computer','computers','laptop','laptops','chip','chips','processor','console','consoles','gaming','internet','online','website','websites','wireless','broadband','battery','screen','display','memory','storage','drive','printer','review','format','usb','blog','email'}
    business = {'sale','sold','buy','acquire','merger','earnings','profit','revenue','investor','investors','stock','shares','bank','loan','debt','company','corp','inc','ltd'}
    sports = {'team','coach','player','players','match','game','league','season','tournament','boxing','tennis','golf','nba','nfl','mlb','nhl','fifa','goals','touchdown'}
    t = sum(1 for x in toks if x in tech)
    b = sum(1 for x in toks if x in business)
    s = sum(1 for x in toks if x in sports)
    if t >= 2 and t > s and (b <= 1 or t >= 3):
        return 3
    if 'review' in low and t >= 1:
        return 3
    return -1

def lf_business_deal_company_suffix(text):
    import re
    low = text.lower()
    toks = re.findall(r'[a-z]+', low)
    if not toks:
        return -1
    has_org = any(t in {'corp','inc','ltd','plc','co','company','firm','holdings','industries','airlines','airways','bank','oil','telecom'} for t in toks)
    deal = any(t in {'sale','sold','buy','buys','bought','acquire','acquires','acquisition','merger','merge','merges','deal','stake','shares','investors','investor','bankruptcy','creditors','lenders','suppliers','bid','buyout','takeover','partnership'} for t in toks)
    if has_org and deal:
        return 2
    return -1



def lf_sports_leagues_teams(text):
    import re
    t = text.lower()
    league = re.compile(r"\b(nfl|nba|mlb|nhl|ncaa|premier league|serie a|la liga|bundesliga|champions league|world cup|grand prix|super bowl|stanley cup|world series|ryder cup|wimbledon|fa cup|six nations|tour de france|formula one|major league soccer|mls)\b")
    team = re.compile(r"\b(manchester united|manchester city|arsenal|chelsea|liverpool|real madrid|barcelona|juventus|ac milan|bayern munich|yankees|red sox|lakers|celtics|patriots|cowboys|packers|steelers|eagles|knicks|maple leafs|canadiens|dodgers|raiders|49ers)\b")
    ctx = re.compile(r"\b(coach|game|match|season|team|player|play|win|loss|score|final|league|tournament|championship|cup|race)\b")
    if league.search(t):
        return 1
    if team.search(t) and ctx.search(t):
        return 1
    return -1

def lf_sports_roles_moves(text):
    import re
    t = text.lower()
    strong = re.compile(r"\b(quarterback|running back|wide receiver|linebacker|pitcher|shortstop|goaltender|defenseman|point guard|shooting guard|striker|midfielder|goalkeeper|wicketkeeper|jockey|umpire|referee|sprinter)\b")
    move = re.compile(r"\b(free agent|traded to|trade deadline|first-round pick|draft pick|waiver wire|contract extension|injured reserve|out for the season|title bout|title fight)\b")
    if strong.search(t) or move.search(t):
        return 1
    return -1

def lf_sports_match_narrative(text):
    import re
    t = text.lower()
    strong = re.compile(r"\b(touchdown|extra innings|wicket|hat-trick|hat trick|home run|three-pointer|shutout|overtime|playoff berth|championship game|grand slam|match point|set point|penalty kick|free kick|offside|innings|power play|batting order)\b")
    weak = re.compile(r"\b(defeated|routed|trounced|clinched|playoffs?|tournament|season opener|rookie|roster|injured reserve|disabled list|striker|midfielder|winger|goalkeeper|pitcher|jockey|welterweight|bantamweight|qualifying|pole position)\b")
    s = len(set(strong.findall(t)))
    w = len(set(weak.findall(t)))
    if s >= 1:
        return 1
    if w >= 2:
        return 1
    return -1



def lf_sports_game_report(text):
    t = text.lower()
    nouns = ["team", "coach", "player", "match", "game", "season", "league", "tournament", "championship", "quarterback", "pitcher", "goalkeeper", "innings", "touchdown", "batsman", "wicket", "referee", "rookie", "franchise", "medal", "race"]
    verbs = ["defeated", "beat", "scored", "won", "lost", "tied", "qualified", "eliminated", "clinched", "rallied", "edge", "upset", "shut out", "victory"]
    nhits = sum(1 for w in nouns if w in t)
    vhits = sum(1 for w in verbs if w in t)
    if nhits >= 1 and vhits >= 1:
        return 1
    return -1

def lf_science_research_signal(text):
    t = text.lower()
    cues = ["scientists", "researchers", "study", "research", "disease", "cancer", "vaccine", "gene", "dna", "species", "cells", "bacteria", "medicine", "medical", "therapy", "clinical", "experiment", "laboratory", "space", "nasa", "planet", "mars", "asteroid", "satellite", "moon", "solar", "biology", "evolution"]
    hits = sum(1 for w in cues if w in t)
    strong = any(w in t for w in ["scientists", "researchers", "study", "research", "disease", "cancer", "vaccine", "gene", "dna", "species", "nasa", "space", "experiment", "laboratory", "clinical"])
    if hits >= 2 and strong:
        return 3
    return -1

def lf_business_market_terms(text):
    t = text.lower()
    cues = ["shares", "stock", "profit", "revenue", "earnings", "quarter", "billion", "million", "investor", "merger", "acquisition", "dividend", "retail", "sales", "fiscal", "analyst", "buyout", "shareholders", "nasdaq", "wall street", "market share", "economy", "inflation", "interest rate", "corporate", "ceo", "firm", "business", "deal"]
    hits = sum(1 for w in cues if w in t)
    strong = any(w in t for w in ["shares", "stock", "profit", "revenue", "earnings", "merger", "acquisition", "dividend", "shareholders", "wall street", "nasdaq", "inflation", "interest rate", "buyout", "fiscal"])
    if hits >= 2 and strong:
        return 2
    return -1

def lf_tech_internet_security(text):
    t = text.lower()
    terms = ["internet", "online", "software", "website", "web site", "computer", "digital", "wireless", "broadband", "network", "server", "hacker", "virus", "spam", "email", "e-mail", "download", "file-sharing", "file sharing", "browser", "database", "cyber", "router", "cell phone", "mobile phone", "telecom"]
    hits = sum(1 for w in terms if w in t)
    strong = any(w in t for w in ["software", "internet", "online", "website", "hacker", "cyber", "wireless", "broadband", "cell phone", "mobile phone", "telecom", "file-sharing", "server", "browser", "database"])
    if hits >= 2 and strong:
        return 3
    return -1



def lf_world_conflict_security_lb(text):
    import re
    t = text.lower()
    b_terms = ["insurgent", "insurgents", "militant", "militants", "gunmen", "suicide bomber", "car bomb", "roadside bomb", "ambush", "clashes", "fighting", "troops", "soldiers", "airstrike", "offensive", "casualties", "wounded", "killed", "ceasefire", "hostage", "kidnapped", "assassination", "uprising", "rebel", "guerrilla", "militia", "police station", "checkpoint", "security forces", "bombing", "explosion", "violence", "attack"]
    o_terms = ["touchdown", "quarterback", "innings", "wicket", "goalkeeper", "playoff", "coach", "roster", "tournament", "championship", "olympic", "medal", "takeover", "merger", "shareholder", "dividend", "bankruptcy", "software", "browser", "chip", "processor", "spacecraft", "telescope", "species", "gene"]
    b = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in b_terms)
    o = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in o_terms)
    tail = t[int(len(t)*0.65):]
    b += sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in b_terms)
    if b >= 2 and b > o:
        return 0
    return -1

def lf_tech_software_internet_lb(text):
    import re
    t = text.lower()
    b_terms = ["software", "operating system", "application", "browser", "web site", "website", "search engine", "e-mail", "email", "spam", "download", "server", "database", "online", "internet", "network", "wireless", "broadband", "hacker", "virus", "security flaw", "patch", "upgrade", "digital", "gadget", "device", "mobile phone", "cell phone", "laptop", "desktop", "chip", "processor", "memory", "storage", "pixel", "camera", "mp3", "dvd", "console", "video game"]
    o_terms = ["touchdown", "quarterback", "innings", "wicket", "goalkeeper", "playoff", "coach", "roster", "tournament", "championship", "olympic", "medal", "insurgent", "militant", "troops", "ceasefire", "airstrike", "suicide bomber", "parliament", "election", "diplomat", "sanctions", "takeover", "merger", "shareholder", "dividend", "bankruptcy", "unemployment", "inflation", "interest rate"]
    b = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in b_terms)
    o = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in o_terms)
    tail = t[int(len(t)*0.65):]
    b += sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in b_terms)
    if b >= 2 and b > o:
        return 3
    return -1

def lf_business_corporate_action_lb(text):
    import re
    t = text.lower()
    b_terms = ["takeover", "merger", "acquisition", "buyout", "shareholder", "investor", "board of directors", "chief executive", "dividend", "restructuring", "bankruptcy", "joint venture", "subsidiary", "initial public offering", "share sale", "tender offer", "hostile bid", "antitrust", "buyback", "spin-off", "partnership", "alliance", "corporate", "stake", "equity"]
    o_terms = ["touchdown", "quarterback", "innings", "wicket", "goalkeeper", "playoff", "coach", "roster", "tournament", "championship", "olympic", "medal", "insurgent", "militant", "troops", "ceasefire", "airstrike", "suicide bomber", "parliament", "election", "diplomat", "sanctions", "software", "chip", "gadget", "browser"]
    b = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in b_terms)
    o = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in o_terms)
    tail = t[int(len(t)*0.65):]
    b += sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in b_terms)
    if b >= 2 and b > o:
        return 2
    return -1

def lf_tech_science_discovery_lb(text):
    import re
    t = text.lower()
    b_terms = ["researchers", "scientists", "study", "experiment", "laboratory", "discovery", "species", "gene", "dna", "genome", "fossil", "planet", "mars", "nasa", "spacecraft", "telescope", "satellite", "orbit", "asteroid", "quantum", "physics", "chemistry", "biology", "clinical trial", "vaccine", "disease", "patients", "brain", "cells", "evolution", "researchers said", "scientific", "journal"]
    o_terms = ["touchdown", "quarterback", "innings", "wicket", "goalkeeper", "playoff", "coach", "roster", "tournament", "championship", "olympic", "medal", "insurgent", "militant", "troops", "ceasefire", "airstrike", "suicide bomber", "parliament", "election", "diplomat", "sanctions", "takeover", "merger", "shareholder", "dividend", "bankruptcy", "unemployment", "inflation", "retail sales"]
    b = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in b_terms)
    o = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in o_terms)
    tail = t[int(len(t)*0.65):]
    b += sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in b_terms)
    if b >= 2 and b > o:
        return 3
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_finance_energy, lf_world_diplomacy_institutions, lf_tech_consumer_electronics, lf_business_deal_company_suffix, lf_sports_leagues_teams, lf_sports_roles_moves, lf_sports_match_narrative, lf_sports_game_report, lf_science_research_signal, lf_business_market_terms, lf_tech_internet_security, lf_world_conflict_security_lb, lf_tech_software_internet_lb, lf_business_corporate_action_lb, lf_tech_science_discovery_lb]
