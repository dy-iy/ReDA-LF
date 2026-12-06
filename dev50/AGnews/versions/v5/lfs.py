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
    sport = re.search(r'\b(?:soccer|baseball|basketball|tennis|football|hockey|golf|cricket|rugby|boxing|olympic|olympics|touchdown|quarterback|striker|home run|pitcher|goalkeeper|midfielder|referee|league|match|game|tournament|championship|season)\b', text)
    if not sport:
        return ABSTAIN
    result = re.search(r'\b(?:won|wins|beat|beats|defeated|defeats|score|scores|scored|scoring|goal|goals|victory|victories|loss|losses|lose|lost|tie|tied|draw|drew|champion|champions|match|game|tournament|league|season|coach|referee|cup|final|semifinal|playoff|playoffs|medal|medals)\b', text)
    if result:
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
    if re.search('\\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor)\\b', text):
        return 3
    return ABSTAIN


def lf_technology_science(text):
    import re
    text = text.lower()
    if re.search('\\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells)\\b', text):
        return 3
    return ABSTAIN




def lf_sports_league_role(text):
    import re
    t = text.lower()
    league = r'\b(nfl|nba|mlb|nhl|ncaa|pga|nascar|fifa|uefa)\b'
    team = r'\b(mets|yankees|steelers|dolphins|jaguars|titans|patriots|cowboys|packers|raiders|bears|lakers|celtics|red sox|cubs|dodgers|braves|rangers|knicks|heat|spurs|bulls)\b'
    strong = r'\b(touchdown|quarterback|running back|wide receiver|innings|home run|playoffs|pitcher|batter|goalkeeper|midfielder|rebounds|free agent)\b'
    role = r'\b(coach|roster|season|game|team|player|players|victory|match|tournament|championship|score|scored|points|assists|defender|forward|catcher)\b'
    league_hit = re.search(league, t) is not None
    team_hit = re.search(team, t) is not None
    strong_hits = len(re.findall(strong, t))
    role_hits = len(re.findall(role, t))
    if strong_hits >= 1:
        return 1
    if league_hit and role_hits >= 1:
        return 1
    if team_hit and role_hits >= 2:
        return 1
    return -1

def lf_business_market_lexicon(text):
    import re
    t = text.lower()
    biz = ["company","companies","sales","profit","profits","earnings","revenue","shares","stock","stocks","market","markets","economy","economic","retail","retailer","cost","costs","jobs","work force","workforce","merger","acquisition","acquired","investor","investors","ceo","quarterly","fiscal","billion","million","percent","prices","price","tariff","inflation","deal","buy","sell","consumer","consumers","bank","banks","fund","funding","investment","bond","bonds","dollar","dollars","airline","airlines"]
    other = ["game","games","team","teams","season","coach","player","players","quarterback","touchdown","victory","match","playoffs","tournament","championship","sports","researchers","study","scientists","technology","software","computer","internet","online","digital","device","science","satellite","nasa","robot","gene","dna","virus","brain","laboratory","government","minister","president","election","nuclear","troops"]
    b = 0
    o = 0
    for w in biz:
        b += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    for w in other:
        o += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    bt = 0
    for w in biz:
        bt += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    if b >= 3 and b > o and b + bt >= 4:
        return 2
    return -1

def lf_sci_research_lexicon(text):
    import re
    t = text.lower()
    sci = ["researchers","research","scientists","scientist","study","studies","experiment","experiments","laboratory","university","professor","discovery","discovered","technology","software","computer","computers","internet","online","digital","device","devices","network","networks","data","satellite","space","nasa","robot","robots","chip","chips","semiconductor","gene","genes","dna","brain","cells","virus","cancer","biology","physics","chemistry","engineering","artificial intelligence","wireless","broadband","web","website","email","e-mail"]
    biz = ["company","companies","shares","stock","profit","earnings","sales","revenue","investor","ceo","merger","acquisition","percent","billion","million","market","retail","tariff","inflation","bank","airline","jobs","deal"]
    sport = ["game","team","season","coach","player","match","touchdown","playoffs","nfl","nba","mlb","nhl","tournament","championship"]
    s = 0
    b = 0
    p = 0
    for w in sci:
        s += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    for w in biz:
        b += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    for w in sport:
        p += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    st = 0
    for w in sci:
        st += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    if s >= 2 and s > b and s > p and s + st >= 3:
        return 3
    return -1

def lf_world_diplomacy_lexicon(text):
    import re
    t = text.lower()
    world = ["government","governments","minister","ministers","president","prime minister","official","officials","foreign","diplomat","diplomatic","summit","talks","negotiations","nuclear","sanctions","treaty","resolution","united nations","security council","election","elections","parliament","coalition","political","politics","iran","iraq","israel","palestinian","afghanistan","pakistan","lebanon","saudi","russia","china","france","germany","britain","troops","militants","military","war","peace","conflict","border","province","embassy"]
    biz = ["company","companies","shares","stock","profit","earnings","sales","revenue","investor","ceo","merger","acquisition","percent","billion","million","market","retail","tariff","inflation","bank","airline","jobs","deal"]
    sport = ["game","team","season","coach","player","match","touchdown","playoffs","nfl","nba","mlb","nhl","tournament","championship"]
    tech = ["software","computer","internet","online","researchers","scientists","technology","device","network","digital","satellite","robot","semiconductor"]
    w = 0
    b = 0
    s = 0
    c = 0
    for x in world:
        w += len(re.findall(r'\b' + re.escape(x) + r'\b', t))
    for x in biz:
        b += len(re.findall(r'\b' + re.escape(x) + r'\b', t))
    for x in sport:
        s += len(re.findall(r'\b' + re.escape(x) + r'\b', t))
    for x in tech:
        c += len(re.findall(r'\b' + re.escape(x) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    wt = 0
    for x in world:
        wt += len(re.findall(r'\b' + re.escape(x) + r'\b', tail))
    if w >= 2 and w > b and w > s and w > c and w + wt >= 3:
        return 0
    return -1



def lf_business_deals_regulation_lexicon(text):
    import re
    t = text.lower()
    tail = t[int(len(t)*0.65):]
    biz_pat = r"\b(acquisition|acquire|merger|merge|takeover|buyout|stake|shares|ipo|investor|shareholders|antitrust|bankruptcy|restructuring|debt|loan|credit|revenue|profit|earnings|quarterly|fiscal|sale|sold|deal|contract|equity|filing|lawsuit|settlement)\b"
    biz_phrases = ["private equity", "venture capital", "financial adviser", "strategic options", "securities and exchange", "sec filing", "sec investigation"]
    biz_hits = len(re.findall(biz_pat, t))
    for p in biz_phrases:
        if p in t:
            biz_hits += 1
    tail_hits = len(re.findall(biz_pat, tail))
    for p in biz_phrases:
        if p in tail:
            tail_hits += 1
    biz_score = biz_hits + tail_hits
    sports_pat = r"\b(coach|player|team|game|match|season|league|tournament|championship|playoffs|score|won|lost|beat)\b"
    sports_hits = len(re.findall(sports_pat, t))
    if biz_score >= 3 and biz_score > sports_hits + 1:
        return 2
    return -1

def lf_business_corporate_filing_structural(text):
    import re
    t = text.lower()
    company = re.search(r"\b(inc|corp|corporation|ltd|group|co)\b", t)
    if not company and "company" not in t and "firm" not in t:
        return -1
    biz_terms = ["securities", "acquisition", "merger", "bankruptcy", "earnings", "revenue", "profit", "quarterly", "fiscal", "shares", "investor", "shareholders", "ipo", "private equity", "lawsuit", "settlement", "fda", "drug", "pharmaceutical", "capital", "filing", "regulators", "antitrust", "sec filing", "sec investigation"]
    count = 0
    for w in biz_terms:
        if w in t:
            count += 1
    if count >= 2:
        return 2
    if company and "said" in t and ("on tuesday" in t or "on wednesday" in t or "on monday" in t) and count >= 1:
        return 2
    return -1

def lf_sports_offfield_transactions_structural(text):
    import re
    t = text.lower()
    role_pat = r"\b(coach|manager|player|team|league|union|commissioner|owner|franchise|roster|athlete|pitcher|quarterback|guard|forward)\b"
    off_pat = r"\b(contract|signed|sign|trade|draft|salary|suspension|suspend|injury|injured|negotiations|deal|free agent|waivers|disabled list|fined|punishment|labor talks)\b"
    role_hits = len(re.findall(role_pat, t))
    off_hits = len(re.findall(off_pat, t))
    if role_hits >= 2 and off_hits >= 1:
        return 1
    if role_hits >= 1 and off_hits >= 2:
        return 1
    return -1



def lf_business_macro_central_bank_lexicon(text):
    import re
    t = text.lower()
    high_conf = [
        r"\bcentral bank\b",
        r"\bfederal reserve\b",
        r"\bbank of england\b",
        r"\beuropean central bank\b",
        r"\binterest rates?\b",
        r"\bmonetary policy\b",
        r"\bfiscal policy\b",
        r"\bcapital adequacy\b",
        r"\bsecurities and exchange commission\b",
        r"\bsec filings?\b",
        r"\bsecurities regulator\b",
        r"\brate hike\b",
        r"\braise rates?\b",
        r"\bconsumer prices?\b",
        r"\bretail sales\b",
        r"\bunemployment rate\b",
        r"\btrade deficit\b",
        r"\bbudget deficit\b",
        r"\btreasury yields?\b",
        r"\bmanufacturing (?:index|activity|sector)\b",
        r"\bquarterly (?:earnings|profit|results|revenue)\b",
        r"\b(?:first|second|third|fourth)-quarter (?:earnings|profit|results|revenue)\b",
        r"\beconomic growth\b",
        r"\beconomy (?:grew|grows?|shrank|contracted|expanded)\b",
        r"\bpolicy makers? at the (?:fed|central bank)\b"
    ]
    if any(re.search(p, t) for p in high_conf):
        return 2
    moderate = [
        r"\binflation\b",
        r"\bgdp\b",
        r"\brecession\b",
        r"\bunemployment\b",
        r"\bdeficit\b",
        r"\bdebt\b",
        r"\bbudget\b",
        r"\bregulators?\b",
        r"\bcompliance\b",
        r"\bbrokers?\b",
        r"\bbrokerage\b",
        r"\beconomy\b",
        r"\bfiscal\b",
        r"\btreasury\b"
    ]
    hits = sum(1 for p in moderate if re.search(p, t))
    if hits >= 2:
        return 2
    if re.search(r"\beconomy\b", t) and re.search(r"\b(?:growth|grew|quarter|quarterly)\b", t):
        return 2
    return -1

def lf_sci_tech_space_aviation_structural(text):
    t = text.lower()
    space = ['spacecraft', 'satellite', 'orbit', 'nasa', 'rocket', 'launch', 'space station', 'astronaut']
    aviation = ['aviation', 'aircraft', 'flight', 'runway', 'airport', 'pilot', 'record attempt']
    n = sum(1 for w in space if w in t)
    a = sum(1 for w in aviation if w in t)
    if n >= 2:
        return 3
    if a >= 2:
        return 3
    if n >= 1 and ('space' in t or 'orbit' in t or 'test' in t):
        return 3
    if a >= 1 and ('weather' in t or 'location' in t or 'attempt' in t or 'record' in t):
        return 3
    return -1

def lf_sci_tech_biomed_research_lexicon(text):
    t = text.lower()
    bio = ['researchers', 'scientists', 'study', 'experiment', 'laboratory', 'brain', 'brains', 'cells', 'dna', 'gene', 'genes', 'species', 'virus', 'bacteria', 'disease', 'medical', 'alcoholics', 'mental capacity', 'clinical', 'patients', 'immune', 'protein', 'molecule', 'chronic drinking']
    verbs = ['discovered', 'found', 'shows', 'suggests', 'indicates', 'developed', 'tested', 'measured', 'observed', 'repair', 'understand', 'research', 'study']
    n = sum(1 for w in bio if w in t)
    v = sum(1 for w in verbs if w in t)
    if n >= 2:
        return 3
    if n >= 1 and v >= 1 and ('university' in t or 'institute' in t or 'researchers' in t or 'scientists' in t):
        return 3
    return -1



def lf_sci_tech_policy_digital_rights(text):
    t = text.lower()
    if 'copyright' in t and ('law' in t or 'digital' in t or 'internet' in t or 'online' in t or 'file' in t or 'entertainment' in t):
        return 3
    if 'intellectual property' in t and ('digital' in t or 'internet' in t or 'software' in t or 'online' in t):
        return 3
    terms = ['copyright', 'intellectual property', 'file-sharing', 'file sharing', 'peer-to-peer', 'peer to peer', 'digital rights', 'privacy', 'open source', 'open-source', 'spectrum', 'fcc', 'broadband', 'piracy', 'patent', 'encryption', 'surveillance', 'wiretap', 'net neutrality', 'domain name', 'consumer electronics', 'digital media', 'online service', 'internet service', 'spyware', 'adware', 'mp3']
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 3
    return -1

def lf_sci_historical_archaeology_research(text):
    t = text.lower()
    terms = ['archaeolog', 'excavation', 'fossil', 'dinosaur', 'ancient', 'manuscript', 'artifact', 'artefact', 'ruins', 'tomb', 'mummy', 'evolution', 'species', 'genome', 'dna', 'telescope', 'astronomer', 'astronomy', 'particle', 'quantum', 'physics', 'chemistry', 'biology', 'researchers', 'scientists', 'scientific', 'discovery', 'expedition', 'code-breakers', 'codebreakers', 'cipher', 'enigma', 'holy grail']
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 3
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_league_role, lf_business_market_lexicon, lf_sci_research_lexicon, lf_world_diplomacy_lexicon, lf_business_deals_regulation_lexicon, lf_business_corporate_filing_structural, lf_sports_offfield_transactions_structural, lf_business_macro_central_bank_lexicon, lf_sci_tech_space_aviation_structural, lf_sci_tech_biomed_research_lexicon, lf_sci_tech_policy_digital_rights, lf_sci_historical_archaeology_research]
