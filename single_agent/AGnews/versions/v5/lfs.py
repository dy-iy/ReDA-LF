"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|olympics?|coach|quarterback|pitcher|goalkeeper|striker|wickets?|innings|stumps|test match|test series|one-day international|twenty20|champions league|premier league|world cup|super bowl|world series|stanley cup|nascar|formula one|grand prix|playoffs?|championship|tournament|match|game|team|club|player)\b', t)
    business = re.search(r'\b(?:profit|revenue|earnings|sales|shares?|stock|shareholders?|merger|acquisition|takeover|bankruptcy|insolven(?:ce|t)|investors?|analyst|wall street|nasdaq|nyse|quarterly|fiscal|ceo|chief executive|board of directors|company|corp|corporation|inc|ltd|firm|retailer|airline|bank|debt|mortgage|crude oil|gasoline|pump prices?|trade deficit|trade surplus|tariffs?|econom(?:y|ic)|gdp|inflation|interest rates?|job cuts?|layoffs?|labor dispute|union|contract|deal|stake|bid|offer|lawsuit|scandal|fraud|visas?)\b', t)
    tech = re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor|browser|website|web site|file-sharing|download|mp3|digital music|e-mail|email|computer virus|malware|spyware|smartphone|wireless|hardware|gadget|chipmaker|software maker|video game|handheld|console|processor|database|spacecraft|satellites?|nasa|astronomy|telescope|genome|dna|stem cells?|physics|particles?|species|dinosaurs?|climate|renewable|solar|space|planet|weblogs?|blogs?|word-processing|graphical computing)\b', t)
    science = re.search(r'\b(?:nasa|spacecraft|satellites?|space camera|european space agency|astronomers?|astronomy|genome|genetic|dna|mars rover|stem cells?|space station|space telescope|telescope|physics|particles?|fossils?|species|dinosaurs?|evolution|climate|environment|renewable|solar|moon|planets?|saturn|jupiter|mars|space|universe|galaxy|scientific|researchers?|scientists?|study|studies|discovery|eclipse|code-breakers?)\b', t)
    conflict = re.search(r'\b(?:war|warplanes?|troops|soldiers|insurgents?|militants?|rebels?|guerrillas?|ceasefire|peace talks|peace deal|peace process|suicide bomb|bombings?|bomb attack|gunmen|hostages?|refugees?|clashes|violence|unrest|military|marines?|pentagon|defence ministry|defense ministry|security forces|airstrikes?|killed|wounded|casualties|assailants?|al-qaeda|al qaeda|coup|kidnapping|kidnappers?|abducted|car bomb|terrorist|terrorism)\b', t)
    disaster = re.search(r'\b(?:earthquakes?|landslides?|hurricanes?|typhoons?|floods?|tsunami|disaster|rescue officials|rescue workers|evacuat(?:e|ed|ion)|injured|killed|dead|death toll|quarantined|mad cow|disease outbreak|epidemic)\b', t)
    gov = re.search(r'\b(?:president|prime minister|premier|chancellor|minister|government|parliament|senate|congress|lawmakers?|election|diplomat|ambassador|united nations|security council|treaty|summit|white house|state department|foreign ministry|defence ministry|defense ministry|home secretary|foreign secretary|defence secretary|defense secretary|royal|king|queen|prince|princess)\b', t)
    political = re.search(r'\b(?:president|prime minister|premier|chancellor|minister|government|parliament|senate|congress|lawmakers?|elections?|vote|votes|ballot|coalition|opposition|political parties?|communist party|policy makers?|authorities|diplomats?|ambassadors?|envoy|secretary of state|state department|foreign ministry|foreign minister|defence minister|defense minister|united nations|security council|nato|african union|treaty|summit|pope|vatican|archbishop|orthodox|patriarch|religious leader|coup|royal|king|queen|prince|princess|dissident|prisoners?|protest(?:s|ers?)?|human rights|asylum|uranium|nuclear|atomic|enrichment|sharon|arafat|putin|blair|bush|kerry|fujimori|chavez|martin|lasham)\b', t)
    corporate = re.search(r'\b(?:board of directors|shareholders?|ceo|chief executive|merger|acquisition|takeover|profit|revenue|earnings|stock|shares?|company|corp|corporation|inc|ltd|firm|businessman|executive|director)\b', t)
    crime = re.search(r'\b(?:murdered|kidnapped|abducted|hostage|bombing|shooting|gunmen|drug gangsters?|trafficking|prosecutor|killed)\b', t)
    if business and not (conflict or disaster or gov):
        return ABSTAIN
    if corporate and not (conflict or disaster or gov):
        return ABSTAIN
    if sports and not (conflict or gov):
        return ABSTAIN
    if (science or tech) and not (conflict or disaster or gov):
        return ABSTAIN
    if conflict or disaster:
        return 0
    if political and (gov or re.search(r'\b(?:pope|vatican|archbishop|orthodox|patriarch|sharon|arafat|putin|blair|bush|kerry|fujimori|chavez|martin|lasham|coup|treaty|summit|united nations|security council|nato)\b', t)):
        return 0
    if crime and not (sports or business or tech):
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
    event = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|nascar|formula one|formula 1|grand prix|nextel cup|world cup|champions league|super bowl|world series|stanley cup|wimbledon|australian open|french open|us open|ryder cup|premier league|la liga|serie a|bundesliga|test match|test series|one-day international|twenty20|hopman cup|masters cup|olympics?|playoffs?|semifinals?|quarterfinals?|championship|tournament|league|fixture|bowl game|top 25|rankings?)\b', t)
    teams = re.search(r'\b(?:lakers|celtics|bucks|cavaliers|cavs|bulls|knicks|heat|pistons|pacers|raptors|sixers|76ers|nuggets|mavericks|mavs|rockets|spurs|suns|kings|clippers|warriors|grizzlies|hornets|jazz|timberwolves|trail blazers|blazers|thunder|magic|wizards|hawks|nets|yankees|red sox|mets|braves|phillies|marlins|nationals|cubs|cardinals|astros|brewers|reds|pirates|dodgers|giants|padres|rockies|diamondbacks|angels|mariners|rangers|athletics|indians|tigers|royals|twins|white sox|orioles|rays|blue jays|patriots|packers|cowboys|dolphins|ravens|seahawks|browns|jets|eagles|steelers|raiders|chargers|colts|jaguars|titans|broncos|chiefs|bills|bengals|rams|saints|buccaneers|bucs|vikings|lions|redskins|bears|49ers|falcons|panthers|texans|manchester united|man utd|arsenal|chelsea|liverpool|newcastle|tottenham|everton|aston villa|real madrid|barcelona|ac milan|inter milan|juventus|roma|lazio|bayern munich|ajax|porto|benfica|celtic|longhorns|aggies|trojans|wolverines|buckeyes|sooners|seminoles|utes|notre dame|south carolina)\b', t)
    person = re.search(r'\b(?:coach|manager|captain|quarterback|running back|cornerback|linebacker|pitcher|catcher|goalkeeper|striker|midfielder|defender|guard|forward|player|athlete|team|club|franchise|batter|bowler|wicketkeeper|outfielder|infielder|driver|cyclist|boxer|golfer|tennis player)\b', t)
    sport = re.search(r'\b(?:soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|skiing|slalom|downhill|boxing|cycling|auto racing|figure skating|athletics|swimming|equestrian|show jumping)\b', t)
    action = re.search(r'\b(?:scored|scoring|score|points|rebounds|assists|steals|blocks|touchdown|touchdowns|field goal|home run|rbi|runs|wicket|wickets|innings|stumps|catch|caught|bowled|goals?|penalty|free kick|offside|birdie|birdies|eagle|bogey|par|hole|round|course|laps?|pit stop|pole position|qualifying|race|rally|marathon|triathlon|medal|yards|attempts?|shots?|saves?|record|beat|beats|beating|defeated|defeats|win|wins|winning|won|victory|loss|lose|lost|tied|draw|rallied|rout|shutout|shut out|trails?|leads?|ahead|overtime|advanced|eliminated|qualif(?:y|ied)|clinched?|signed|traded|drafted|suspended)\b', t)
    sports_org = re.search(r'\b(?:nbc sports|sports network|sports chairman|sports executive|sports team|sports club|sports league|sports arena|sports facility)\b', t)
    business = re.search(r'\b(?:profit|revenue|earnings|shares?|stock|shareholders?|merger|acquisition|takeover|bankruptcy|investors?|analyst|company|corp|inc|ltd|firm|ceo|chief executive|board of directors|job cuts?|layoffs?|workers)\b', t)
    politics = re.search(r'\b(?:president|prime minister|election|parliament|congress|senate|united nations|security council|treaty|sanctions|troops|military|militants?|insurgents?|war|ceasefire|refugees?)\b', t)
    if event and (person or action or teams or sport):
        if business and not (person or action or sport or teams):
            return ABSTAIN
        return 1
    if teams and (person or action or sport or event):
        return 1
    if person and action:
        if business and not (sport or event or teams):
            return ABSTAIN
        return 1
    if event and re.search(r'\b(?:cup|open|title|final|championship|defen[cs]e|defending|winning|start|match|game|tour|race)\b', t):
        return 1
    if sport and re.search(r'\b(?:game|match|play|played|plays|season|team|club|coach|player|league|cup|tournament|championship|final|semifinal|quarterfinal|arena|stadium|court|field|sideline|victory|win|won|loss|score|title)\b', t):
        return 1
    if re.search(r'\b(?:coach|quarterback|player|team|club)\b', t) and re.search(r'\b(?:season|game|match|play|plays|football|basketball|baseball|soccer|sports?|league|team|coach|field|arena|court|sideline)\b', t):
        return 1
    if sports_org and re.search(r'\b(?:sports?|network|chairman|executive|team|club|league|coach|player|game|match)\b', t):
        return 1
    if re.search(r'\b(?:wickets?|innings|stumps|test|one-day international|cricket)\b', t) and re.search(r'\b(?:beat|beats|won|win|victory|lead|trail|day|session|against)\b', t):
        return 1
    if sport and not (business or politics) and not re.search(r'\b(?:company|corp|inc|ltd|firm|bank|profit|revenue|earnings|stock|shares?|merger|acquisition|takeover|ceo|board|technology|software|computer|internet|space|science)\b', t):
        return 1
    return ABSTAIN


def lf_business_earnings(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|olympics?|coach|quarterback|pitcher|goalkeeper|striker|wickets?|innings|stumps|test match|test series|one-day international|twenty20|champions league|premier league|world cup|super bowl|world series|stanley cup|nascar|formula one|grand prix|playoffs?|championship|tournament|match|game|team|club|player|ground|stadium)\b', t)
    political = re.search(r'\b(?:president|prime minister|election|parliament|congress|senate|united nations|security council|treaty|sanctions|troops|military|militants?|insurgents?|war|ceasefire|refugees?|earthquake|hurricane|flood|disaster|killed|wounded)\b', t)
    finance = re.search(r'\b(?:profit|loss|revenue|earnings|sales|same-store sales|fiscal|quarter|quarterly|annual|interim|net income|net profit|operating income|shareholders?|shares?|stock|stock price|market share|merger|acquisition|takeover|buyout|joint venture|partnership|deal|contract|bid|offer|stake|auction|bankruptcy|insolven(?:ce|t)|liquidation|restructuring|layoffs?|job cuts?|dividend|investors?|analyst|wall street|nasdaq|nyse|ceo|chief executive|board of directors|buy|buys|bought|buying|acquire|acquires|acquired|acquiring|owns|ownership|sold|sell|sells|selling|appointed|named|resigned|resigning|stepping down|probe|lawsuit|scandal|fraud|debt|bond|mortgage|visas?)\b', t)
    company = re.search(r'\b(?:company|companies|corp|corporation|inc|ltd|co|firm|group|retailer|airline|automaker|bank|brokerage|insurer|drugmaker|oil company|oil giant|manufacturer|maker|producer|supplier|carrier|network|studio|publisher|software maker|chipmaker|electronics?|technology giant|media group|investment firm|private equity|private sector company|business|businessman|defence giant|defense giant)\b', t)
    retail = re.search(r'\b(?:retailer|retail|shopping|shoppers|stores?|mall|catalog|holiday season|consumer spending|consumer confidence)\b', t)
    labor = re.search(r'\b(?:layoffs?|job cuts?|workers|union|labor dispute|strike|toll collectors|employees|workforce)\b', t)
    market = re.search(r'\b(?:market|trading|futures|crude|oil|gasoline|pump prices?|dollar|euro|currency|interest rates?|inflation|federal reserve|central bank|deficit|tariff|trade|exports?|imports?|mortgage rates?|freddie mac|gdp|economy|economic)\b', t)
    tech_product = re.search(r'\b(?:software|computer|internet|chip|semiconductor|browser|operating system|video game|game console|console|handheld|smartphone|mobile phone|cell phone|wireless|hardware|server|database|online service|website|web site|portable gaming)\b', t)
    if sports and re.search(r'\b(?:game|match|ground|stadium|league|club|team|player|coach|football|soccer|cricket|basketball|baseball|tennis|golf|hockey)\b', t) and not re.search(r'\b(?:profit|revenue|earnings|stock|shareholders?|merger|acquisition|takeover|bankruptcy|ceo|quarterly|fiscal|layoffs?|job cuts?|company|corp|inc|ltd)\b', t):
        return ABSTAIN
    if political and not (finance or company or retail or labor):
        return ABSTAIN
    if re.search(r'\b(?:board of directors|nominate|candidates for election|annual meeting|shareholders? meeting)\b', t) and not re.search(r'\b(?:president|parliament|congress|senate|prime minister|election campaign)\b', t):
        return 2
    if re.search(r'\b(?:ceo|chief executive|chief|chairman|president|director)\b', t) and re.search(r'\b(?:resigned|resigning|stepping down|succeeded|appointed|named|hiring|firing|board)\b', t) and not political:
        return 2
    if finance and (company or re.search(r'\b(?:board of directors|shareholders?|ceo|chief executive|bank|airline|retailer|maker|group|director|businessman)\b', t)):
        return 2
    if finance and re.search(r'\b(?:million|billion|pounds?|dollars?)\b', t) and re.search(r'\b(?:stake|buy|acquire|merger|takeover|deal|contract|bid|offer|spending|invest)\b', t):
        return 2
    if company and re.search(r'\b(?:buy|buys|bought|buying|acquire|acquires|acquired|takeover|merger|sold|sell|sells|deal|contract|bid|offer|stake|results|loss|profit|revenue|sales|layoffs?|job cuts?|restructuring|bankruptcy|insolvency|liquidation|dividend|investors?|shares?|stock|ceo|chief executive|board of directors|owns|ownership|appoint|named|resign|scandal|probe|lawsuit|fraud)\b', t):
        return 2
    if retail and re.search(r'\b(?:sales|shoppers|shopping|stores?|retailer|consumer|holiday season|market|spending|catalog)\b', t):
        return 2
    if labor and re.search(r'\b(?:company|firm|airline|manufacturer|maker|bank|employer|workers|jobs|union|plant|factory|turnpike|commission)\b', t):
        return 2
    if market and re.search(r'\b(?:crude|oil|gasoline|pump prices?|dollar|euro|interest rates?|inflation|federal reserve|central bank|deficit|tariff|trade|mortgage|futures|trading|econom(?:y|ic)|gdp|freddie mac)\b', t):
        return 2
    if re.search(r'\b(?:fda|food and drug administration)\b', t) and re.search(r'\b(?:approved|approval|drug|pharmaceutical)\b', t) and not re.search(r'\b(?:researchers?|scientists?|study|medical journal)\b', t):
        return 2
    if tech_product and re.search(r'\b(?:sales|revenue|profit|earnings|merger|acquisition|takeover|shareholders?|stock|ceo|quarterly|fiscal)\b', t) and re.search(r'\b(?:company|corp|inc|ltd|firm|maker|giant|nintendo|sony|microsoft|intel|apple)\b', t):
        return 2
    return ABSTAIN


def lf_business_economy(text):
    import re
    t = text.lower()
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|olympics?|coach|quarterback|pitcher|goalkeeper|striker|wickets?|innings|stumps|test match|test series|one-day international|twenty20|champions league|premier league|world cup|super bowl|world series|stanley cup|nascar|formula one|grand prix|playoffs?|championship|tournament|match|game|team|club|player|ground|stadium)\b', t)
    political = re.search(r'\b(?:president|prime minister|premier|election|parliament|congress|senate|united nations|security council|treaty|summit|sanctions|troops|military|militants?|insurgents?|war|ceasefire|refugees?|leader|minister|asean)\b', t)
    tech_context = re.search(r'\b(?:software|computer|internet|chip|microchips?|semiconductor|browser|operating system|video game|game console|console|handheld|smartphone|mobile phone|wireless|hardware|server|database|online service|website|web site|portable gaming|nintendo|playstation|xbox|electronics?|pc world|personal computer|pc)\b', t)
    finance_action = re.search(r'\b(?:profit|loss|revenue|earnings|sales|shares?|stock|shareholders?|merger|acquisition|takeover|buyout|joint venture|partnership|deal|contract|bid|offer|stake|auction|bankruptcy|insolven(?:ce|t)|liquidation|restructuring|layoffs?|job cuts?|dividend|investors?|analyst|wall street|nasdaq|nyse|ceo|chief executive|board of directors|buy|buys|bought|buying|acquire|acquires|acquired|acquiring|owns|ownership|sold|sell|sells|selling|appointed|named|resigned|resigning|stepping down|probe|lawsuit|scandal|fraud|debt|bond|mortgage)\b', t)
    company = re.search(r'\b(?:company|companies|corp|corporation|inc|ltd|co|firm|group|retailer|airline|automaker|bank|brokerage|insurer|drugmaker|oil company|oil giant|manufacturer|maker|producer|supplier|carrier|network|studio|publisher|software maker|chipmaker|electronics?|technology giant|media group|investment firm|private equity|private sector company|business|businessman|defence giant|defense giant)\b', t)
    macro = re.search(r'\b(?:interest rates?|federal reserve|central bank|inflation|unemployment|trade deficit|trade surplus|trade talks|world trade organization|wto|crude futures|crude oil|oil prices?|gasoline|pump prices?|opec|gold|dollar|euro|currency|exchange rates?|tariffs?|duties|anti-dumping|subsidies|budget deficit|deficit figures?|euro zone|gross domestic product|gdp|economic growth|econom(?:y|ic)|financial markets?|stock market|shares?|stocks?|profit|loss|revenue|earnings|sales|investors?|consumer spending|retail sales|industrial production|factory orders|durable goods|jobless|employment|layoffs?|pension|budget|tax|commodit(?:y|ies)|merger|acquisition|takeover|bankruptcy|liquidation|joint venture|brokerage|mortgage rates?|freddie mac|futures contract|trading day|barrel|debt|visas?)\b', t)
    retail = re.search(r'\b(?:retailer|retail|shopping|shoppers|stores?|mall|catalog|holiday season|consumer spending|consumer confidence)\b', t)
    trade = re.search(r'\b(?:multifiber agreement|free-trade|free trade|trade agreement|trade talks|world trade organization|wto|tariffs?|duties|exports?|imports?|trade deficit|trade surplus|economic community|asia-pacific|apec)\b', t)
    labor = re.search(r'\b(?:layoffs?|job cuts?|workers|union|labor dispute|strike|toll collectors|employees|workforce)\b', t)
    if sports and re.search(r'\b(?:game|match|ground|stadium|league|club|team|player|coach|football|soccer|cricket|basketball|baseball|tennis|golf|hockey)\b', t) and not re.search(r'\b(?:profit|revenue|earnings|stock|shareholders?|merger|acquisition|takeover|bankruptcy|ceo|quarterly|fiscal|layoffs?|job cuts?|company|corp|inc|ltd|deal|contract)\b', t):
        return ABSTAIN
    if political and not (company or finance_action or macro or retail or labor or trade):
        return ABSTAIN
    if tech_context and not re.search(r'\b(?:profit|revenue|earnings|stock|shares?|shareholders?|merger|acquisition|takeover|ceo|quarterly|fiscal|job cuts?|layoffs?|company|corp|inc|ltd)\b', t):
        return ABSTAIN
    if macro and re.search(r'\b(?:interest rates?|federal reserve|central bank|inflation|unemployment|trade deficit|trade surplus|trade talks|world trade organization|wto|crude futures|crude oil|oil prices?|gasoline|pump prices?|opec|dollar|euro|currency|exchange rates?|tariffs?|duties|deficit|euro zone|gdp|economic growth|econom(?:y|ic)|stock market|shares?|stocks?|profit|loss|revenue|earnings|sales|investors?|consumer spending|retail sales|industrial production|factory orders|durable goods|jobless|employment|layoffs?|pension|budget|tax|commodit(?:y|ies)|merger|acquisition|takeover|bankruptcy|liquidation|joint venture|brokerage|mortgage rates?|freddie mac|futures contract|trading day|barrel|debt|visas?)\b', t):
        return 2
    if company and finance_action:
        return 2
    if company and re.search(r'\b(?:buy|buys|bought|buying|acquire|acquires|acquired|takeover|merger|sold|sell|sells|deal|contract|bid|offer|stake|results|loss|profit|revenue|sales|layoffs?|job cuts?|restructuring|bankruptcy|insolvency|liquidation|dividend|investors?|shares?|stock|ceo|chief executive|board of directors|owns|ownership|appoint|named|resign|scandal|probe|lawsuit|fraud)\b', t):
        return 2
    if retail and re.search(r'\b(?:sales|shoppers|shopping|stores?|retailer|consumer|holiday season|market|spending|catalog)\b', t):
        return 2
    if trade and re.search(r'\b(?:agreement|talks|exports?|imports?|tariffs?|duties|deficit|surplus|organization|wto|multifiber|community|apec)\b', t):
        return 2
    if labor and re.search(r'\b(?:company|firm|airline|manufacturer|maker|bank|employer|workers|jobs|union|plant|factory|turnpike|commission)\b', t):
        return 2
    if re.search(r'\b(?:deficit|debt|loan|loans|credit|banking|mortgage|fund|funds|investment|investments|insurance|premium|premiums|rates?)\b', t) and re.search(r'\b(?:government|country|countries|economy|economic|market|bank|company|companies|euro|dollar|currency|trade|exports?|imports?|debt|nations?|officials?)\b', t):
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
    business = re.search(r'\b(?:profit|loss|revenue|earnings|sales|shares?|stock|shareholders?|merger|acquisition|takeover|buyout|bid|offer|stake|bankruptcy|insolven(?:ce|t)|layoffs?|job cuts?|quarterly|fiscal|interim results|annual results|ceo|chief executive|board of directors|investors?|analyst|wall street|nasdaq|nyse|market share|deal|contract|joint venture|director|resigned|appointed|visas?)\b', t)
    sports = re.search(r'\b(?:nfl|nba|mlb|nhl|pga|ncaa|uefa|fifa|soccer|football|baseball|basketball|tennis|cricket|golf|hockey|rugby|olympics?|coach|quarterback|pitcher|goalkeeper|striker|wickets?|innings|stumps|test match|test series|one-day international|twenty20|champions league|premier league|world cup|super bowl|world series|stanley cup|nascar|formula one|grand prix|playoffs?|championship|tournament|match|game|team|club|player)\b', t)
    politics = re.search(r'\b(?:president|prime minister|election|parliament|congress|senate|united nations|security council|treaty|summit|sanctions|troops|military|war|ceasefire|refugees?|minister|secretary|government)\b', t)
    tech_strong = re.search(r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchips?|semiconductor|semiconductors|browser|website|web site|file-sharing|peer-to-peer|download|mp3|digital music|e-mail|email|computer virus|malware|spyware|firewall|network security|smartphone|wireless|hardware|gadget|chipmaker|software maker|ipod|imac|gmail|sms|mobile phone|cell phone|camera phone|broadband|server|storage|desktop|laptop|application software|online service|web service|instant messaging|voice conferencing|rfid|radio frequency identification|video game|game player|handheld|games console|portable gaming|nintendo ds|playstation|xbox|bluetooth|wi-fi|wifi|router|modem|processor|microprocessor|database|open source|linux|windows|firefox|internet explorer|aol|weblogs?|blogs?|word-processing|graphical computing|enterprise directories|erp|enterprise resource planning|pc world|personal computer|pc|id cards?|id theft|biometric|surveillance)\b', t)
    science = re.search(r'\b(?:nasa|spacecraft|satellites?|space camera|european space agency|astronomers?|astronomy|genome|genetic|dna|mars rover|stem cells?|space station|space telescope|telescope|physics|particles?|fossils?|fossilized|species|dinosaurs?|pterosaur|apes?|evolution|climate|environment|wind energy|fuel cells?|hydrogen|renewable|solar|moon|planets?|saturn|jupiter|mars|space|universe|galaxy|scientific|biology|chemistry|geology|researchers?|scientists?|discovery|eclipse|code-breakers?|enigmatic message)\b', t)
    health = re.search(r'\b(?:doctors?|physicians?|medical|medicine|health|disease|disorder|syndrome|patients?|hospital|brain|gene|genes?|cell|cells?|protein|bacteria|virus|vaccine|drug|treatment|symptoms?|diagnosis|eating disorder|cancer|diabetes|heart disease|obesity)\b', t)
    tech_context = re.search(r'\b(?:software|computer|internet|mobile|wireless|chip|semiconductor|network|browser|download|online|web|website|web site|search|technology|digital|device|product|service|gadget|hardware|server|storage|desktop|application|electronics|robot|phone|game|console|music|video|blog|store|retail)\b', t)
    brand = re.search(r'\b(?:google|microsoft|apple|oracle|peoplesoft|yahoo|intel|ibm|hewlett-packard|hp|dell|sun microsystems|linux|windows|cisco|motorola|nokia|samsung|sony|nintendo|toshiba|amd|aol|verizon|sprint|at&t|comcast|ebay|amazon)\b', t)
    if sports and not (tech_strong or science):
        return ABSTAIN
    if politics and not (tech_strong or science) and not re.search(r'\b(?:id cards?|id theft|visa application|surveillance|database)\b', t):
        return ABSTAIN
    if business and not (tech_strong or science or (brand and tech_context) or re.search(r'\b(?:software|computer|internet|chip|semiconductor|browser|operating system|video game|game console|handheld|smartphone|device|product|service|technology|digital|online|web|blog|pc world|personal computer)\b', t)):
        return ABSTAIN
    if tech_strong:
        if business and not re.search(r'\b(?:software|computer|internet|chip|semiconductor|browser|operating system|video game|game player|handheld|console|portable gaming|smartphone|mobile phone|device|product|service|technology|digital|online|web|blog|word-processing|graphical computing|erp|enterprise resource planning|pc world|personal computer|nintendo|playstation|xbox|id cards?|id theft|surveillance)\b', t):
            return ABSTAIN
        return 3
    if brand and tech_context:
        if business and not re.search(r'\b(?:software|computer|internet|chip|browser|operating system|device|game|phone|network|product|technology|online|web|blog|retail store|store)\b', t):
            return ABSTAIN
        return 3
    if science:
        if business and not re.search(r'\b(?:nasa|space|satellite|telescope|research|scientists?|study|health|medical|disease|patients?|doctors?|climate|environment|energy|genome|dna|eclipse|space camera)\b', t):
            return ABSTAIN
        return 3
    if health:
        if re.search(r'\b(?:researchers?|scientists?|study|studies|medical journal|clinical trial|vaccine|gene|brain|stem cells?)\b', t) and not re.search(r'\b(?:profit|revenue|earnings|shares?|stock|ceo|chief executive|board|company|merger|acquisition|takeover|bankruptcy|epidemic)\b', t):
            return 3
        return ABSTAIN
    if re.search(r'\b(?:researchers?|scientists?|study|studies|discovery|experts?|evidence)\b', t) and re.search(r'\b(?:university|space|planet|species|fossil|climate|environment|energy|physics|chemistry|biology|geology|health|medical|disease|brain|genome|dna)\b', t):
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
