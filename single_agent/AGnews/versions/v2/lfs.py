"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:ceo|chief executive|executive vice president|board of directors|shareholders?|share price|stock|profit|revenue|earnings|takeover|merger|acquisition|company|corp\.?|inc\.?|firm|pension fund|corporate governance|oil price|opec|monetary policy|dollar|euro|retail sales|consumer spending|exporters?|import quotas?|trade talks)\b', t):
        if not re.search(r'\b(?:war|troops|insurgents|ceasefire|parliament|elections?|diplomats?|united nations|ambassador|treaty|summit|military|security council)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:appointed|named|promoted|resigned|stepping down)\b', t) and re.search(r'\b(?:company|corp\.?|inc\.?|firm|network|group|executive|ceo|chief executive|board)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations|senate|congress|government|minister|ambassador|treaty|summit|political parties?|communist party|security council|authorities|policy makers?)\b', t):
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
    if re.search(r'\b(?:soccer|baseball|basketball|football|tennis|cricket|golf|hockey|nfl|nba|mlb|nhl|pga|quarterback|touchdown|striker|pitcher|goalkeeper|home run|innings?|wickets?|coach|playoffs?|championship|tournament|grand slam|world series|super bowl|stanley cup|serie a|premier league|la liga|ncaa|olympic|olympics|fed cup)\b', t):
        return 1
    if re.search(r'\b(?:milan|juventus|internazionale|celtic|barcelona|real madrid|manchester united|arsenal|chelsea|liverpool|yankees|red sox|patriots|packers|cowboys|dolphins|knicks|lakers|pistons|pacers|ravens|seahawks|browns|jets|angels|cubs|mets|braves|giants|eagles|steelers|raiders|chargers|bruins|rangers|canadiens|maple leafs)\b', t):
        return 1
    if re.search(r'\b(?:win over|victory over|defeated|defeats|scored|shutout|shut out|routed|tied|draw)\b', t) and re.search(r'\b(?:team|club|game|match|season|fans?|points?|league|final|semifinal|quarterfinal)\b', t):
        return 1
    return ABSTAIN


def lf_business_earnings(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:quarterly (?:profit|earnings|revenue|sales)|net (?:profit|income|loss)|profit|revenue|earnings|same-store sales|retail sales|consumer spending|share price|stock|shareholders?|wall street|nasdaq|nyse|takeover|merger|acquisition|buyout|bankruptcy|joint venture|trade deficit|trade talks|exporters?|import quotas?|interest rates?|federal reserve|inflation|unemployment|oil price|opec|crude oil|retailers?|sales at|energy prices|oil company|oil giant)\b', t):
        return 2
    if re.search(r'\b(?:company|corp\.?|inc\.?|firm|group|retailer|airline|bank)\b', t) and re.search(r'\b(?:buy|bought|acquire|acquisition|takeover|take over|takes over|merger|sold|contract|deal)\b', t):
        return 2
    if re.search(r'\b(?:ceo|chief executive|board of directors)\b', t):
        return 2
    if re.search(r'\b(?:appointed|named|promoted|elected)\b', t) and re.search(r'\b(?:company|corp\.?|inc\.?|firm|network|group|executive|board|ceo|chief executive)\b', t):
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
    if re.search(r'\b(?:satellite radio|satellite operator|satellite television|satellite tv|satellite network|share price|shareholders?|stock|profit|revenue|earnings|takeover|merger|acquisition|sold|buy|investors?|analyst|contractor|million|billion)\b', t):
        if not re.search(r'\b(?:nasa|spacecraft|astronomers|space telescope|mars rover|genome|stem cells|scientists|research|study|physics|nuclear fusion|particle|fossil|species|space station)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells|space station|space telescope|telescope|physics|nuclear fusion|particle|fossil|species|research|study)\b', t):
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
