"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|coach|quarterback|pitcher|goalkeeper|striker|touchdown|home run|wicket|innings|birdie|bogey|playoffs?|championship|tournament|match|game|team|club|player)\b', t)
    econ = re.search(r'\b(?:profit|loss|revenue|earnings|sales|shares?|stock|shareholders?|merger|acquisition|takeover|bankruptcy|investors?|analyst|wall street|nasdaq|nyse|quarterly|fiscal|interest rates?|inflation|unemployment|trade deficit|trade surplus|euro zone|deficit|gdp|currency|exchange rates?|oil prices?|crude oil|opec|factory orders|industrial production|retail sales|exports?|imports?|tariffs?|duties|sanctions?)\b', t)
    tech = re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor|browser|website|web site|file-sharing|download|mp3|digital music|e-mail|email|computer virus|malware|spyware|smartphone|wireless|hardware|gadget|chipmaker|software maker|video game|handheld|console|camera phone|rfid|radio frequency identification|processor|database)\b', t)
    conflict = re.search(r'\b(?:war|warplanes?|troops|soldiers|insurgents?|militants?|rebels?|guerrillas?|ceasefire|peace talks|peace deal|peace process|suicide bomb|bombings?|bomb attack|gunmen|hostages?|refugees?|clashes|violence|unrest|military|marines?|marine corps|pentagon|defence ministry|defense ministry|security forces|airstrikes?|killed|wounded|casualties|assailants?|al-qaeda|al qaeda)\b', t)
    disaster = re.search(r'\b(?:earthquakes?|landslides?|hurricanes?|typhoons?|floods?|tsunami|disaster|rescue officials|rescue workers|evacuat(?:e|ed|ion)|injured|killed|dead|death toll)\b', t)
    politics = re.search(r'\b(?:president|prime minister|premier|chancellor|minister|government|parliament|senate|congress|lawmakers?|elections?|vote|votes|ballot|coalition|opposition|political parties?|communist party|policy makers?|authorities|diplomats?|ambassadors?|envoy|secretary of state|state department|foreign ministry|foreign minister|defence minister|defense minister|united nations|u\.n\.|security council|nato|african union|treaty|summit|peace process|middle east|palestinian|israeli|iraq|iran|north korea|south korea|afghanistan|pakistan|india|china|russia|ukraine|georgia|chechnya|sudan|darfur|burma|myanmar|zimbabwe|haiti|venezuela|colombia|peru|bolivia|mexico|honduras|guatemala|cuba|saudi arabia|jordan|syria|lebanon|egypt|libya|algeria|morocco|nigeria|kenya|somalia|rwanda|congo|uganda|south africa|royal|king|queen|prince|princess|dissident|prisoners?|protest(?:s|ers?)?|human rights|asylum|uranium|nuclear|atomic|enrichment)\b', t)
    casualties = re.search(r'\b(?:killed|wounded|hostages?|troops|soldiers|militants?|insurgents?|gunmen|bombers?|bombings?|suicide bomb|ceasefire|peace talks|peace process|election|elections|parliament|president|prime minister|minister|diplomat|ambassador|summit|treaty)\b', t)
    if econ and not casualties:
        return ABSTAIN
    if sports and not (conflict or politics):
        return ABSTAIN
    if tech and not (conflict or disaster):
        return ABSTAIN
    if conflict or disaster:
        return 0
    if politics:
        return 0
    if re.search(r'\b(?:murdered|kidnapped|abducted|hostage|bombing|shooting|gunmen|drug gangsters?|execution-style|trafficking)\b', t) and not (sports or econ):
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
    business = re.search(r'\b(?:company|corp\.?|inc\.?|ltd\.?|firm|shares?|stock|shareholders?|profit|revenue|earnings|sales|merger|acquisition|takeover|bankruptcy|investors?|wall street|nasdaq|nyse|ceo|chief executive|board of directors|quarterly|fiscal|bid|offer|stake|auction)\b', t)
    politics = re.search(r'\b(?:president|prime minister|election|parliament|congress|senate|united nations|security council|treaty|sanctions|troops|military|militants?|insurgents?|war|ceasefire|refugees?|earthquake|hurricane|flood|disaster|killed|wounded)\b', t)
    strong = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|nascar|formula one|formula 1|grand prix|world cup|champions league|super bowl|world series|stanley cup|wimbledon|australian open|french open|us open|ryder cup|premier league|la liga|serie a|bundesliga|test match|test series|one-day international|twenty20|playoffs?|semifinals?|quarterfinals?|championship|tournament|league|fixture|derby|bowl game|top 25|rankings?)\b', t)
    teams = re.search(r'\b(?:lakers|celtics|bucks|cavaliers|cavs|bobcats|bulls|knicks|heat|pistons|pacers|raptors|sixers|76ers|nuggets|mavericks|mavs|rockets|spurs|suns|kings|clippers|warriors|grizzlies|hornets|jazz|timberwolves|trail blazers|blazers|sonics|thunder|magic|wizards|hawks|nets|yankees|red sox|mets|braves|phillies|marlins|nationals|cubs|cardinals|astros|brewers|reds|pirates|dodgers|giants|padres|rockies|diamondbacks|angels|mariners|rangers|athletics|indians|tigers|royals|twins|white sox|orioles|devil rays|rays|blue jays|patriots|packers|cowboys|dolphins|ravens|seahawks|browns|jets|eagles|steelers|raiders|chargers|colts|jaguars|titans|broncos|chiefs|bills|bengals|rams|saints|buccaneers|bucs|vikings|lions|redskins|bears|49ers|falcons|panthers|texans|manchester united|man utd|arsenal|chelsea|liverpool|newcastle|tottenham|everton|aston villa|real madrid|barcelona|ac milan|inter milan|juventus|roma|lazio|bayern munich|ajax|porto|benfica|celtic|longhorns|aggies|trojans|wolverines|buckeyes|sooners|seminoles)\b', t)
    sports_terms = re.search(r'\b(?:coach|manager|captain|vice-captain|quarterback|running back|cornerback|linebacker|pitcher|catcher|goalkeeper|striker|midfielder|defender|guard|forward|player|athlete|team|club|franchise|scored|scoring|score|points|rebounds|assists|steals|blocks|touchdown|touchdowns|field goal|home run|rbi|runs|wicket|wickets|innings|catch|bowled|goals?|penalty|free kick|offside|birdie|birdies|eagle|bogey|par|hole|round|course|laps?|pit stop|pole position|qualifying|race|rally|marathon|triathlon|medal|yards|attempts?|shots?|saves?|record)\b', t)
    result = re.search(r'\b(?:beat|beats|defeated|defeats|win|wins|won|victory|loss|lose|lost|tied|draw|rallied|rout|shutout|shut out|scored|score|trails?|leads?|ahead|overtime|injury|injured|sidelined|out for|missed the cut|missed cut|advanced|eliminated|qualif(?:y|ied)|clinch(?:ed)?|signed|traded|drafted|suspended)\b', t)
    if strong or teams:
        if business and not re.search(r'\b(?:game|match|play|score|scored|coach|player|injury|injured|season|league|cup|tournament|championship|playoff)\b', t):
            return ABSTAIN
        if politics and not re.search(r'\b(?:game|match|play|score|scored|coach|player|injury|injured|season|league|cup|tournament|championship|playoff)\b', t):
            return ABSTAIN
        return 1
    if sports_terms and result:
        if business and not re.search(r'\b(?:game|match|score|scored|coach|player|injury|injured|season|league|cup|tournament|championship|playoff)\b', t):
            return ABSTAIN
        return 1
    if re.search(r'\b(?:latest win|good start this season|third consecutive victory|consecutive victory|world champion|world champions)\b', t) and re.search(r'\b(?:season|win|victory|champion|cup|open|tour)\b', t):
        return 1
    if re.search(r'\b(?:soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|skiing|slalom|downhill|boxing|cycling|auto racing|figure skating|athletics|swimming)\b', t) and re.search(r'\b(?:world cup|championship|tournament|match|game|season|player|team|coach|win|won|loss|score|scored|final|semifinal|quarterfinal|open|cup|league)\b', t):
        return 1
    return ABSTAIN


def lf_business_earnings(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|coach|quarterback|pitcher|goalkeeper|striker|touchdown|home run|wicket|innings|birdie|bogey|playoffs?|championship|tournament|match|game|team|club|player)\b', t)
    political = re.search(r'\b(?:president|prime minister|election|parliament|congress|senate|united nations|security council|treaty|sanctions|troops|military|militants|insurgents|war|ceasefire|refugees|earthquake|hurricane|flood|disaster|killed|wounded)\b', t)
    finance = re.search(r'\b(?:profit|loss|revenue|earnings|sales|same-store sales|fiscal|quarter|quarterly|annual|interim|net income|net profit|operating income|shareholders?|shares?|stock|stock price|market share|merger|acquisition|takeover|buyout|joint venture|partnership|deal|contract|bid|offer|stake|auction|bankruptcy|liquidation|restructuring|layoffs?|dividend|investors?|analyst|wall street|nasdaq|nyse|ceo|chief executive|board of directors|buy|buys|bought|buying|acquire|acquires|acquired|acquiring|owns|ownership|sold|sell|sells|selling|appointed|named|resigned|stepping down)\b', t)
    company = re.search(r'\b(?:company|corp\.?|corporation|inc\.?|ltd\.?|co\.?|firm|group|retailer|airline|automaker|bank|brokerage|insurer|drugmaker|oil company|oil giant|manufacturer|maker|producer|supplier|carrier|network|studio|publisher|software maker|chipmaker|electronics?|technology giant|media group|investment firm|private equity|private sector company)\b', t)
    macro = re.search(r'\b(?:econom(?:y|ic)|inflation|interest rates?|federal reserve|central bank|unemployment|trade deficit|trade surplus|trade talks|tariffs?|duties|subsidies|budget deficit|deficit figures?|euro zone|gross domestic product|gdp|consumer spending|retail sales|industrial production|factory orders|durable goods|oil prices?|crude oil|opec|gold|dollar|euro|currency|exchange rates?|world trade organization|wto|g20|world bank|imf)\b', t)
    tech_product = re.search(r'\b(?:video game|game player|handheld|games console|console|digital camera|camera phone|mobile phone|cell phone|smartphone|computer chip|microchip|semiconductor|software|operating system|browser|internet service|online service|file-sharing|peer-to-peer|instant messaging|voice conferencing|wireless service|text messaging|sms|ipod|imac|gmail|rfid)\b', t)
    if sports and not finance:
        return ABSTAIN
    if political and not finance:
        return ABSTAIN
    if tech_product and not re.search(r'\b(?:profit|revenue|earnings|shares?|stock|shareholders?|merger|acquisition|takeover|bid|offer|stake|bankruptcy|ceo|quarterly|fiscal|investors?|analyst|market share)\b', t):
        return ABSTAIN
    if finance and company:
        return 2
    if finance and re.search(r'\b(?:shares?|stock|market|profit|revenue|earnings|sales|merger|acquisition|takeover|bankruptcy|layoffs?|interest rates?|inflation|tariffs?|dollar|currency|oil prices?|opec|deficit|euro zone|gdp)\b', t):
        return 2
    if company and re.search(r'\b(?:buy|buys|bought|buying|acquire|acquires|acquired|takeover|merger|sold|sell|sells|deal|contract|bid|offer|stake|results|loss|profit|revenue|sales|layoffs?|restructuring|bankruptcy|liquidation|ceo|chief executive|board of directors|owns|ownership)\b', t):
        return 2
    if macro:
        return 2
    if re.search(r'\b(?:ceo|chief executive|board of directors)\b', t) and company:
        return 2
    return ABSTAIN


def lf_business_economy(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|coach|quarterback|pitcher|goalkeeper|striker|touchdown|home run|wicket|innings|birdie|bogey|playoffs?|championship|tournament|match|game|team|club|player)\b', t)
    if sports and not re.search(r'\b(?:company|corp\.?|inc\.?|ltd\.?|firm|shares?|stock|profit|revenue|earnings|sales|merger|acquisition|takeover|bank|bankruptcy|sponsorship|contract|deal|broadcast|television|network|bid|offer|stake|auction|market)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:interest rates?|federal reserve|central bank|inflation|unemployment|trade deficit|trade surplus|trade talks|world trade organization|wto|crude oil|oil prices?|opec|gold|dollar|euro|currency|exchange rates?|tariffs?|duties|anti-dumping|subsidies|budget deficit|deficit figures?|euro zone|gross domestic product|gdp|economic growth|econom(?:y|ic)|financial markets?|stock market|shares?|stocks?|profit|loss|revenue|earnings|sales|investors?|consumer spending|retail sales|industrial production|factory orders|durable goods|jobless|employment|layoffs?|pension|budget|tax|commodit(?:y|ies)|merger|acquisition|takeover|bankruptcy|liquidation|joint venture|brokerage|private sector company)\b', t):
        return 2
    if re.search(r'\b(?:company|corp\.?|inc\.?|ltd\.?|co\.?|firm|group|retailer|airline|automaker|bank|brokerage|insurer|drugmaker|oil company|oil giant|manufacturer|maker|producer|supplier|carrier|private sector company)\b', t) and re.search(r'\b(?:buy|buys|bought|buying|acquire|acquires|acquired|takeover|merger|sold|sell|sells|deal|contract|bid|offer|stake|results|loss|profit|revenue|sales|layoffs?|restructuring|bankruptcy|liquidation|dividend|investors?|shares?|stock|ceo|chief executive|board of directors|owns|ownership)\b', t):
        return 2
    if re.search(r'\b(?:deficit|debt|loan|loans|credit|banking|mortgage|fund|funds|investment|investments|insurance|premium|premiums|rates?)\b', t) and re.search(r'\b(?:government|country|countries|economy|economic|market|bank|company|companies|euro|dollar|currency|trade|exports?|imports?)\b', t):
        return 2
    if re.search(r'\b(?:advertising|marketing|promotion|campaign|brand|client|customer|tourism)\b', t) and re.search(r'\b(?:company|agency|firm|business|client|market|sales|campaign|brand)\b', t):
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
    finance = re.search(r'\b(?:profit|loss|revenue|earnings|sales|shares?|stock|shareholders?|merger|acquisition|takeover|buyout|bid|offer|stake|bankruptcy|layoffs?|quarterly|fiscal|interim results|annual results|ceo|chief executive|board of directors|investors?|analyst|wall street|nasdaq|nyse|market share)\b', t)
    strong_tech = re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor|semiconductors|browser|website|web site|file-sharing|peer-to-peer|download|mp3|digital music|e-mail|email|computer virus|malware|spyware|firewall|network security|smartphone|wireless|hardware|gadget|chipmaker|software maker|ipod|imac|gmail|sms|mobile phone|cell phone|camera phone|broadband|server|storage|desktop|application|online service|web service|instant messaging|voice conferencing|rfid|radio frequency identification|video game|game player|handheld|games console|nintendo ds|playstation|xbox|bluetooth|wi-fi|wifi|router|modem|processor|microprocessor|database|open source|linux|windows|firefox|internet explorer|aol)\b', t)
    science = re.search(r'\b(?:nasa|spacecraft|satellites?|astronomers?|astronomy|genome|genetic|dna|mars rover|stem cells?|space station|space telescope|telescope|physics|particles?|fossils?|fossilized|species|dinosaurs?|pterosaur|apes?|evolution|climate|environment|wind energy|fuel cells?|hydrogen|renewable|solar|moon|planets?|saturn|jupiter|mars|space|universe|galaxy|scientific|biology|chemistry|geology|researchers?|scientists?|study|studies|discovery|experts?|evidence)\b', t)
    health = re.search(r'\b(?:doctors?|physicians?|medical|medicine|health|disease|disorder|syndrome|patients?|hospital|brain|gene|genes?|cell|cells?|protein|bacteria|virus|vaccine|drug|treatment|symptoms?|diagnosis|eating disorder|ednos|cancer|diabetes|heart disease|obesity)\b', t)
    science_context = re.search(r'\b(?:university|medical|medicine|health|disease|brain|gene|genes?|cell|cells?|protein|bacteria|virus|fossil|species|space|planet|climate|environment|energy|physics|chemistry|biology|geology|researchers?|scientists?|study|studies|discovery|evidence)\b', t)
    tech_context = re.search(r'\b(?:software|computer|computers|internet|mobile|wireless|chip|semiconductor|network|browser|download|online|web|website|web site|search|technology|digital|device|product|service|gadget|hardware|server|storage|desktop|application|electronics|robot|phone|game|console|music|video)\b', t)
    brand = re.search(r'\b(?:google|microsoft|apple|oracle|peoplesoft|yahoo|intel|ibm|hewlett-packard|hp|dell|sun microsystems|linux|windows|cisco|motorola|nokia|samsung|sony|nintendo|toshiba|amd|aol|verizon|sprint|at&t|comcast|ebay|amazon)\b', t)
    business_only = re.search(r'\b(?:profit|loss|revenue|earnings|shares?|stock|shareholders?|merger|acquisition|takeover|buyout|bid|offer|stake|bankruptcy|layoffs?|ceo|chief executive|board of directors|quarterly results|interim results|annual results|investors?|analyst)\b', t)
    if strong_tech:
        if business_only and not re.search(r'\b(?:browser|operating system|software program|computer virus|cybersecurity|file-sharing|download|new software|product|device|chip|semiconductor|internet security|video game|game player|handheld|console|browser|internet explorer|firefox)\b', t):
            return ABSTAIN
        return 3
    if brand and tech_context:
        if business_only and not re.search(r'\b(?:software|computer|internet|chip|browser|operating system|device|game|phone|network|product|technology)\b', t):
            return ABSTAIN
        return 3
    if science or health:
        if business_only and not re.search(r'\b(?:nasa|space|satellite|telescope|research|scientists?|study|health|medical|disease|patients?|doctors?|climate|environment|energy|genome|dna)\b', t):
            return ABSTAIN
        return 3
    if re.search(r'\b(?:researchers?|scientists?|study|studies|discovery|experts?|evidence)\b', t) and science_context:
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
