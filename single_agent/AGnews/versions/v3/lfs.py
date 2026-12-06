"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|nfl|nba|mlb|nhl|pga|nascar|formula one|formula 1|uefa|fifa|champions league|world cup|olympic|olympics|coach|quarterback|pitcher|goalkeeper|striker|touchdown|home run|innings?|wickets?|birdies?|layup|match|game|team|club|player|tournament|championship)\b', t)
    business = re.search(r'\b(?:company|corp\.?|inc\.?|co\.?|firm|shareholders?|shares?|stock|profit|revenue|earnings|sales|merger|acquisition|takeover|bank|bankruptcy|investors?|analyst|ceo|chief executive|board of directors|retailer|airline|automaker|oil company|oil giant|trade deficit|tariffs?|duties|subsidies|g20|world bank|wto|econom(?:y|ic)|finance|financial|markets?|dollar|currency|exchange rates?|inflation|interest rates?)\b', t)
    tech = re.search(r'\b(?:software|computer|computers|internet|chip|semiconductor|browser|operating system|wireless|mobile phone|cell phone|gadget|hardware|network|server|storage|search engine|website|e-mail|email|virus|malware|cybersecurity|it systems?|information technology)\b', t)
    conflict = re.search(r'\b(?:war|warplanes?|troops|soldiers|insurgents?|militants?|rebels?|guerrillas?|ceasefire|peace talks|peace deal|suicide bomb|bombings?|gunmen|hostages?|refugees?|clashes|violence|unrest|military|security forces|floods?|landslides?|earthquakes?|hurricanes?|typhoons?|disaster|rescue officials|killed|wounded|attack|attacks)\b', t)
    if tech and not conflict:
        return ABSTAIN
    if sports and not conflict and not re.search(r'\b(?:elections?|parliament|senate|congress|united nations|security council|treaty|sanctions|prime minister|foreign minister|defence minister|defense minister|government|minister|ministerial)\b', t):
        return ABSTAIN
    if business and not conflict and not re.search(r'\b(?:elections?|parliament|senate|congress|united nations|security council|treaty|sanctions|war|troops|militants?|insurgents?)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:president|prime minister|minister|government|summit|world bank|wto|g20|central bank)\b', t) and re.search(r'\b(?:econom(?:y|ic)|finance|financial|markets?|stocks?|shares?|trade|tariffs?|duties|currency|exchange rates?|oil prices?|crude oil|inflation|interest rates?|royalt(?:y|ies))\b', t) and not conflict and not re.search(r'\b(?:elections?|parliament|senate|congress|united nations|security council|treaty|sanctions)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:united nations|u\.n\.|un|security council|european union|african union|parliament|senate|congress|lawmakers?|elections?|diplomats?|ambassadors?|treaty|summit|sanctions|prime minister|foreign minister|defence minister|defense minister|agriculture minister|chancellor|president|government|ministers?|authorities|political parties?|communist party|policy makers?|coalition|opposition|secretary-general)\b', t) or conflict:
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
    t = text.lower()
    if re.search(r'\b(?:uefa|fifa|ncaa|nfl|nba|mlb|nhl|pga|nascar|formula one|formula 1|grand prix|world cup|champions league|uefa cup|masters cup|fed cup|test series|tri nations|super bowl|world series|stanley cup|bcs|bowl championship|wimbledon|australian open|french open|us open|u\.s\. open)\b', t):
        return 1
    if re.search(r'\b(?:bode miller|hermann maier|tiger woods|phil mickelson|rod pampling|newcastle united|manchester united|real madrid|barcelona|arsenal|chelsea|liverpool|juventus|inter milan|ac milan|yankees|red sox|patriots|packers|cowboys|dolphins|knicks|lakers|pistons|pacers|ravens|seahawks|browns|jets|angels|cubs|mets|braves|giants|eagles|steelers|raiders|chargers|bruins|rangers|canadiens|maple leafs)\b', t):
        return 1
    if re.search(r'\b(?:skiing|downhill|slalom|golf|tennis|cricket|rugby|soccer|football|baseball|basketball|hockey|nascar|auto racing|figure skating|boxing|cycling|marathon|triathlon)\b', t):
        return 1
    if re.search(r'\b(?:win over|victory over|defeated|defeats|scored|shutout|shut out|routed|tied|draw|birdies?|eagles?|bogeys?|layup|layups|dunk|three-pointer|home run|touchdown|drop goals?|tries|try|conversion|wickets?|innings?|qualifying|pole position|pit stop|laps?|semifinal|quarterfinal|playoffs?|championship|tournament)\b', t) and re.search(r'\b(?:team|club|game|match|season|fans?|points?|league|final|semifinal|quarterfinal|course|track|race|driver|player|coach|stadium|field|court|round|series|champion|champions)\b', t):
        return 1
    return ABSTAIN


def lf_business_earnings(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|nfl|nba|mlb|nhl|pga|nascar|formula one|uefa|fifa|champions league|world cup|coach|quarterback|pitcher|goalkeeper|striker|touchdown|home run|innings?|wickets?|birdies?|layup|match|game|team|club|player|tournament|championship)\b', t)
    tech_product = re.search(r'\b(?:software|computer|computers|internet|chip|chips|semiconductor|browser|operating system|wireless|mobile phone|cell phone|gadget|hardware|network|server|storage|search engine|website|web site|e-mail|email|virus|malware|cybersecurity|ipod|imac|gmail|sms)\b', t)
    if sports and not re.search(r'\b(?:company|corp\.?|inc\.?|co\.?|firm|shareholders?|shares?|stock|profit|revenue|earnings|sales|merger|acquisition|takeover|bank|bankruptcy|sponsorship|contract|deal|broadcast|television|network|bid|offer|stake|auction)\b', t):
        return ABSTAIN
    if tech_product and re.search(r'\b(?:product|device|service|software|computer|internet|mobile|wireless|chip|semiconductor|network|browser|download|online|website|web site|search)\b', t) and not re.search(r'\b(?:quarterly (?:profit|earnings|revenue|sales)|net (?:profit|income|loss)|profit|revenue|earnings|shares?|stock|merger|acquisition|takeover|bankruptcy|layoffs?|sales)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:quarterly (?:profit|earnings|revenue|sales)|net (?:profit|income|loss)|profit|revenue|earnings|same-store sales|retail sales|consumer spending|share price|stock|shares?|shareholders?|wall street|nasdaq|nyse|takeover|merger|acquisition|buyout|bankruptcy|joint venture|trade deficit|trade talks|exporters?|import quotas?|interest rates?|federal reserve|inflation|unemployment|oil price|opec|crude oil|retailers?|sales at|energy prices|oil company|oil giant|econom(?:y|ic)|financial|markets?|dollar|currency|exchange rates?|tariffs?|duties|anti-dumping|subsidies|budget|tax|pension|layoffs?|restructuring|interim results|quarterly results|annual results|bid|offer|stake|auction|wto|world trade organization|g20|world bank)\b', t):
        return 2
    if re.search(r'\b(?:company|corp\.?|inc\.?|co\.?|firm|group|retailer|airline|automaker|bank|miner|drugmaker|steelmaker|manufacturer)\b', t) and re.search(r'\b(?:buy|bought|acquire|acquisition|takeover|take over|takes over|merger|sold|contract|deal|bid|offer|stake|results|loss|profit|revenue|sales|layoffs?|restructuring|bankruptcy)\b', t):
        return 2
    if re.search(r'\b(?:ceo|chief executive|board of directors)\b', t):
        return 2
    if re.search(r'\b(?:appointed|named|promoted|elected|resigned|stepping down)\b', t) and re.search(r'\b(?:company|corp\.?|inc\.?|co\.?|firm|network|group|executive|board|ceo|chief executive)\b', t):
        return 2
    return ABSTAIN


def lf_business_economy(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|nfl|nba|mlb|nhl|pga|nascar|uefa|fifa|coach|quarterback|pitcher|goalkeeper|striker|touchdown|home run|innings?|wickets?|birdies?|match|game|team|club|player|tournament|championship)\b', t) and not re.search(r'\b(?:company|corp\.?|inc\.?|co\.?|firm|bank|shares?|stock|profit|revenue|earnings|merger|acquisition|deal|contract|bid|offer|stake)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:agriculture|farmers?|farming|food|sugar|health|education|culture)\b', t) and re.search(r'\b(?:ministers?|government|parliament|european union|eu|united nations|senate|congress)\b', t) and not re.search(r'\b(?:company|shares?|stock|profit|revenue|merger|acquisition|tariffs?|duties|anti-dumping)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:interest rates?|federal reserve|central bank|inflation|unemployment|trade deficit|trade surplus|trade talks|world trade organization|wto|crude oil|oil prices?|opec|merger|acquisition|takeover|stocks?|shares?|dollar|currency|exchange rates?|tariffs?|duties|anti-dumping|subsidies|budget|tax|pension|layoffs?|economic growth|econom(?:y|ic)|financial markets?|profit|loss|revenue|earnings|sales|investors?|consumer spending|retail sales|budget deficit|g20|world bank|import quotas?|exporters?|royalt(?:y|ies)|commodit(?:y|ies))\b', t):
        return 2
    return ABSTAIN


def lf_technology_computing(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:stock|share price|shareholders?|profit|revenue|earnings|takeover|merger|acquisition|analyst|investors?|ceo|chief executive|board of directors|quarterly (?:profit|revenue)|net income)\b', t):
        if not re.search(r'\b(?:browser|operating system|software program|computer virus|cybersecurity|file-sharing|download|new software|product|device|chip|semiconductor|internet security)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:tax|taxation|taxing|ban|bill|congress|senate|lawmakers|government)\b', t):
        if not re.search(r'\b(?:software|computer virus|cybersecurity|browser|operating system|download|chip|semiconductor|internet security)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor|browser|website|web site|file-sharing|download|mp3|digital music|e-mail|email|computer virus|malware|spyware|network security|smartphone|wireless|hardware|gadget|chipmaker|software maker)\b', t):
        return 3
    return ABSTAIN


def lf_technology_science(text):
    import re
    t = text.lower()
    hard_tech = re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor|browser|website|web site|file-sharing|download|mp3|digital music|e-mail|email|computer virus|malware|spyware|network security|smartphone|wireless|hardware|gadget|chipmaker|software maker|ipod|imac|gmail|sms|mobile phone|cell phone|broadband|server|storage|desktop|application|network|online|web|digital|technology|electronics|robot|robots|it systems?|information technology)\b', t)
    brand = re.search(r'\b(?:google|microsoft|apple|oracle|peoplesoft|yahoo|intel|ibm|hewlett-packard|hp|dell|sun microsystems|linux|windows|cisco|motorola|nokia|samsung|sony|nintendo)\b', t)
    science = re.search(r'\b(?:nasa|spacecraft|satellites?|astronomers?|astronomy|genome|genetic|dna|mars rover|stem cells?|space station|space telescope|telescope|physics|nuclear fusion|particles?|fossils?|fossilized|species|dinosaurs?|pterosaur|apes?|evolution|climate|environment|wind energy|fuel cells?|hydrogen|renewable|solar|moon|planets?|saturn|jupiter|mars|space|universe|galaxy|scientific|biology|chemistry|geology|earthquakes?|volcanos?|volcanoes?|mount st\. helens)\b', t)
    research = re.search(r'\b(?:researchers?|scientists?|study|studies|discovery|experts?|evidence)\b', t)
    science_context = re.search(r'\b(?:university|medical|medicine|health|disease|brain|gene|genes?|cell|cells|protein|bacteria|virus|fossil|species|space|planet|climate|environment|energy|physics|chemistry|biology|geology)\b', t)
    finance_business = re.search(r'\b(?:profit|loss|revenue|earnings|sales|shares?|stock|shareholders?|merger|acquisition|takeover|buyout|acquire|acquires|acquiring|bought|buy|bankruptcy|layoffs?|quarterly results|interim results|ceo|chief executive|board of directors|bid|offer|stake|investors?|analyst|wall street|nasdaq|nyse|dollar|bank|tariffs?|duties|subsidies|pension)\b', t)
    tech_context = re.search(r'\b(?:software|computer|computers|internet|mobile|wireless|chip|semiconductor|network|browser|download|online|web|website|web site|search|technology|digital|device|product|service|gadget|hardware|server|storage|desktop|application|electronics|robot)\b', t)
    if finance_business and not science:
        return ABSTAIN
    if hard_tech:
        return 3
    if brand and tech_context:
        return 3
    if science:
        return 3
    if research and science_context:
        return 3
    return ABSTAIN


LFS = [
    lf_world_politics,
    lf_world_conflict,
    lf_sports_competition,
    lf_sports_results,
    lf_business_earnings,
    lf_business_economy,
    lf_technology_computing,
    lf_technology_science,
]
