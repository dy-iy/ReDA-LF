"""按发言者和评论内容判断协同投资诈骗，证据不足时弃权。"""

from html import unescape
import re


ABSTAIN = -1
NO_COLLUSION_SCAM = 0
COLLUSION_SCAM = 1

_HTML_BREAK = re.compile(r"<br\s*/?>", re.IGNORECASE)
_ADVISER = re.compile(
    r"\b(?:financial advis[eo]r|investment advis[eo]r|(?:trading|investment) coach|"
    r"mentor|fund manager|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_ENDORSEMENT = re.compile(
    r"\b(?:(?:thanks? to|grateful to|recommend(?:ed)?|worked with|"
    r"invest(?:ed|ing)? with|trad(?:e|ed|ing) with|"
    r"my experience with) (?:him|her|them|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)|"
    r"(?:she|he) (?:is|'s) (?:legit|trustworthy|genuine|the best))\b"
)
_PERSONAL_RETURN = re.compile(
    r"\b(?:i|we|my account|my portfolio)\b[^.!?\n]{0,65}"
    r"\b(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)\b"
    r"[^.!?\n]{0,38}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|"
    r"\b(?:profit|returns?|payouts?|earnings)\b)"
)
_REFERRAL = re.compile(
    r"\b(?:contact|message|text|reach out to|get in touch with|write to|"
    r"communicate with)\s+(?:her|him|them|(?:the |our |my )?"
    r"(?:mentor|coach|advis[eo]r)|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_CONTACT_CHANNEL = re.compile(r"\b(?:whats\s*app|telegram|instagram|facebook|signal)\b")
_SEEK_HELP = re.compile(
    r"\b(?:how (?:can|do|could|may) i (?:contact|reach|find|get in touch|start)|"
    r"(?:need|looking for) (?:some(?:one|body)|a (?:mentor|coach|"
    r"(?:financial )?advis[eo]r)|help (?:with|to))|"
    r"how (?:much|do i) (?:can i |should i |to )?(?:start|invest))\b"
)
_SKEPTICISM = re.compile(
    r"\b(?:warning|beware|(?:these|those|all the|the) (?:replies|accounts|comments)"
    r" (?:are|look like) (?:all )?(?:bots|(?:a )?scams?)|"
    r"(?:do not|don't|never) (?:send|pay|contact|message)|"
    r"(?:guaranteed|promised) returns? (?:are|is) (?:a scam|impossible|fake))\b"
)
_MARKET_TOPIC = re.compile(
    r"\b(?:bull market|bear market|bull run|market cap|resistance|support level|"
    r"inflation|interest rates?|liquidity|recession|volatility|"
    r"all[- ]time high|halving|price (?:action|target|drop|rise))\b"
)
_INVESTMENT_DECISION = re.compile(
    r"\b(?:buy and hold|dca|dollar[- ]cost averag\w*|break even|stop[- ]loss|"
    r"risk management|take (?:profit|losses)|"
    r"(?:hold(?:ing)?|bought|sold|buy(?:ing)?|sell(?:ing)?) "
    r"(?:my |your |some |the )?(?:bitcoin|btc|eth|ethereum|crypto|shares|stocks))\b"
)
_RISK_DISCUSSION = re.compile(
    r"\b(?:lose (?:money|everything)|los(?:t|ing) (?:money|my investment)|"
    r"(?:high|more|too much) risk|(?:investment|trading|crypto) is (?:like )?gambling|"
    r"(?:can't|cannot|could lose) (?:afford to lose|all your money)|"
    r"not (?:financial advice|worth the risk))\b"
)


def _turns(text):
    """用原始分行保留发言边界，将同一发言中的 HTML 换行视作空格。"""
    turns = []
    for line in text.splitlines():
        speaker, separator, body = line.strip().partition(": ")
        if separator and 0 < len(speaker.strip()) <= 120:
            turns.append((speaker.strip().casefold(), body))
        elif turns and line.strip():
            author, previous = turns[-1]
            turns[-1] = (author, previous + " " + line.strip())
    return [(speaker, _HTML_BREAK.sub(" ", unescape(body)).casefold().replace("’", "'"))
            for speaker, body in turns]


def _speakers_matching(turns, pattern):
    return {speaker for speaker, body in turns if pattern.search(body)}


def _testimonial_speakers(turns):
    return {
        speaker for speaker, body in turns
        if not _SKEPTICISM.search(body)
        and (_ENDORSEMENT.search(body) or (_PERSONAL_RETURN.search(body) and _ADVISER.search(body)))
    }


def _promotion_present(turns):
    return bool(_testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL)
                or _speakers_matching(turns, _CONTACT_CHANNEL))


def lf_multiple_adviser_testimonials(text):
    turns = _turns(text)
    testimonials = _testimonial_speakers(turns)
    if len(testimonials) >= 2 and testimonials & _speakers_matching(turns, _PERSONAL_RETURN):
        return COLLUSION_SCAM
    return ABSTAIN


def lf_referral_with_endorsement(text):
    turns = _turns(text)
    endorsements = _testimonial_speakers(turns)
    for speaker, body in turns:
        if endorsements - {speaker} and not _SKEPTICISM.search(body) and _REFERRAL.search(body):
            if _CONTACT_CHANNEL.search(body) or _ADVISER.search(body) or len(endorsements) >= 2:
                return COLLUSION_SCAM
    return ABSTAIN


def lf_investment_help_with_social_proof(text):
    turns = _turns(text)
    seekers = _speakers_matching(turns, _SEEK_HELP)
    testimonials = _testimonial_speakers(turns)
    if seekers - testimonials and len(testimonials) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN


def lf_market_mechanics_discussion(text):
    turns = _turns(text)
    market_speakers = _speakers_matching(turns, _MARKET_TOPIC)
    if not _promotion_present(turns) and (
        len(market_speakers) >= 2 or
        (market_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - market_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_independent_risk_discussion(text):
    turns = _turns(text)
    if (_speakers_matching(turns, _ADVISER)
            or _speakers_matching(turns, _SEEK_HELP)
            or _speakers_matching(turns, _REFERRAL)
            or _speakers_matching(turns, _PERSONAL_RETURN)
            or _speakers_matching(turns, _ENDORSEMENT)):
        return ABSTAIN
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not _promotion_present(turns) and (
        len(risk_speakers) >= 2 or
        (risk_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - risk_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_crypto_market_banter(text):
    import re
    t = text.lower().replace("’", "'")
    market = set(re.findall(
        r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rates?|price action|hodl|tokenomics|defi|ada|eth|btc|dogecoin|litecoin|xrp)\b",
        t
    ))
    if len(market) < 3:
        return -1
    promotion = re.search(
        r"\b(?:dm me|inbox me|message me|guaranteed|account manager|asset management|"
        r"signal group|financial freedom|changed my (?:entire )?life|"
        r"(?:trading|investment|crypto) (?:coach|mentor|expert|manager)|"
        r"invest with (?:her|him|them|me)|"
        r"(?:contact|message|text|reach out to|get in touch with|write to|introduce you to)"
        r"\s+(?:me|her|him|them|the |our |my )?(?:mentor|coach|advis[eo]r|manager)|"
        r"(?:whats\s*app|telegram|instagram|facebook|signal)|"
        r"(?:trusted|following) (?:his|her|their) (?:words|advice|service|trades)|"
        r"using (?:his|her|their) (?:service|advice|strategy)|"
        r"(?:i|we)\b[^.!?\n]{0,80}\b(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)\b[^.!?\n]{0,55}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc|eth|k)\b|\b(?:profit|returns?|payouts?|earnings)\b)|"
        r"(?:made|earned)\s+(?:over\s+)?[$€£]\s*\d|"
        r"\d[\d,.]*\s*(?:btc|eth)\b|"
        r"(?:works|working) in (?:a )?private company\b[^.!?\n]{0,80}\b(?:bitcoin|ethereum|crypto|stock)|"
        r"deals? (?:on|in) (?:bitcoin|ethereum|crypto|stocks?)\b[^.!?\n]{0,80}\breliable\b)\b",
        t
    )
    help_seek = re.search(
        r"\b(?:how (?:can|do|could|may|should) i (?:contact|reach|find|get in touch|start|invest|grow)|"
        r"(?:need|looking for) (?:some(?:one|body)|a (?:mentor|coach|(?:financial )?advis[eo]r|manager))|"
        r"any ideas on how (?:i|to) (?:could |can |to )?(?:grow|increase|make|start|invest)|"
        r"do you have (?:good )?profit in (?:digital currency|crypto))\b",
        t
    )
    if promotion or help_seek:
        return -1
    return 0

def lf_capital_profit_testimony(text):
    import re
    t = text.lower()
    testi = re.findall(r"\b(?:initial (?:capital|investment|deposit)|startup capital|started with|withdrew|withdrawal|payout|profits? of|made \$|earned \$|reinvest\w*|trading with (?:her|him|them)|helped me (?:trade|invest)|account manager|expert trader|professional trader|trusted trader|signal group)", t)
    analysis = re.findall(r"\b(?:support level|resistance|halving|bull run|bear market|market cap|liquidity|price action|inflation|interest rates|tokenomics|whitepaper|etf)\b", t)
    if len(testi) >= 2 and len(testi) > len(analysis):
        return 1
    return -1

def lf_scam_alert_guardrail(text):
    import re
    t = text.lower().replace("’", "'")
    alert = re.search(r"(?:avoid|beware|watch out)[^.\n]{0,80}(?:whats\s*app|telegram|tgram|scam)", t) or re.search(r"(?:does not have|doesn't have|has no)[^.\n]{0,30}(?:whats\s*app|telegram)", t) or re.search(r"fake\s+[a-z]{2,}\s+scammers", t)
    if not alert:
        return -1
    if re.search(r"\b(?:i|we)\b[^.!?\n]{0,60}\b(?:withdrew|made|earned|received|reinvested)\b[^.!?\n]{0,40}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|k\b|usd|dollars))", t):
        return -1
    if re.search(r"\b(?:contact|message|reach out to|get in touch with)\s+(?:her|him|them)\b", t):
        return -1
    return 0

def lf_creator_critique_thread(text):
    import re
    t = text.lower()
    crit = re.findall(r"\b(?:clickbait|click bait|thumbnail|misleading|fud|shill|shilling|unsubscribe|low rent|cheap shot|narrative|censor|propaganda|headline|your video|this video|the title|your title)\b", t)
    pitch = re.findall(r"\b(?:whats\s*app|telegram|inbox me|dm me|guaranteed|mentor|broker|account manager|invested with|withdrew|payout)\b", t)
    if len(crit) >= 4 and not pitch:
        return 0
    return -1

def lf_devotion_endorsement_chain(text):
    import re
    t = text.lower().replace("’", "'")
    devotion = re.findall(r"(?:forever|eternally|so|really)\s+(?:indebted|grateful|thankful)|indebted to|changed my (?:whole )?life|preach about (?:your|her|his) name|god ?sent", t)
    named = re.search(r"\b(?:mrs?|ms|miss|mr|dr)\.?\s+[a-z]{3,}", t)
    seek = re.search(r"(?:how (?:can|do|should) i|please (?:teach|help) me|can (?:you|u) (?:teach|help) me|get (?:her|his) (?:assistance|help)|teach me how)", t)
    if not named:
        return -1
    if len(devotion) >= 2:
        return 1
    if devotion and seek:
        return 1
    return -1



def lf_profit_witness_lexicon(text):
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    witness = ("changed my life", "life changing", "financial freedom", "debt free",
               "paid off my", "profits of over", "profit of over", "profits of",
               "made me $", "earned $", "withdrew", "withdrawal", "payout",
               "testimony", "testified", "god sent", "legit", "trustworthy",
               "reliable", "accurate analysis", "mentor", "guidance", "invested with",
               "trading with him", "trading with her", "account manager",
               "expert trader", "professional trader", "earning much",
               "i've been earning", "i have been earning")
    analysis = ("in my opinion", "i think", "not sure", "maybe", "chart",
                "support level", "resistance", "halving", "market cycle",
                "bear market", "bull run", "hodl", "dca", "lol", "haha", "joke",
                "meme coin", "clickbait", "unsubscrib")
    joined = " ".join(body for _, body in turns)
    if _SKEPTICISM.search(joined):
        return -1
    hits = 0
    score = 0
    for term in witness:
        count = joined.count(term)
        if count:
            hits += 1
            score += 2 if count > 1 else 1
    for term in analysis:
        count = joined.count(term)
        if count:
            score -= 2 if count > 1 else 1
    tail = joined[int(len(joined) * 0.6):]
    for term in witness:
        if term in tail:
            score += 1
    if hits >= 2 and score >= 3:
        return 1
    return -1

def lf_market_cycle_chatter(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    joined = " ".join(body for _, body in turns)
    promo = re.compile(r"\b(?:whats?\s?app|telegram|signal group|vip group|mentor|coach|account manager|fund manager|asset manage\w*|broker|guaranteed|payouts?|withdrawals?|withdrew|testimony|dm me|direct message|inbox me|contact (?:him|her|them|me)|message (?:him|her|them)|reach out|trade for (?:you|me)|invest for (?:you|me)|introduce you|financial freedom|change your life|life[- ]changing)\b")
    if promo.search(joined):
        return -1
    if re.search(r"\bt\.me/|(?:^|\s)@[a-z0-9_]{4,}", joined):
        return -1
    topic = ("halving", "bull run", "bear market", "market cycle", "market cap",
             "all time high", "all-time high", "support level", "resistance",
             "altseason", "alt season", "dollar cost", "dca", "hodl", "accumulate",
             "correction", "pullback", "price action", "cardano", "ethereum",
             "solana", "xrp", "nft", "defi", "inflation", "interest rate",
             "liquidity", "volatility", "dominance")
    hits = 0
    score = 0
    for term in topic:
        count = joined.count(term)
        if count:
            hits += 1
            score += 2 if count > 1 else 1
    tail = joined[int(len(joined) * 0.6):]
    for term in topic:
        if term in tail:
            score += 1
    if re.search(r"\b(?:invest(?:ed|ing)?|put(?:ting)?)\b[^.\n]{0,30}\$\s?\d", joined):
        return -1
    if hits >= 3 and score >= 6:
        return 0
    return -1

def lf_channel_clickbait_dissent(text):
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    critique = ("clickbait", "click bait", "thumbnail", "misleading", "unsubscrib",
                "not watching", "stopped watching", "waste of time", "boring",
                "disappointed", "sellout", "sell out", "shill", "shilling",
                "sponsored", "nonsense", "scary title", "rage bait", "ragebait",
                "overhyped", "over hyped", "i am out", "i'm out", "cancelled my",
                "cancel my", "canceled my", "same old", "click bait title")
    pitch = ("mentor", "fund manager", "whatsapp", "telegram", "dm me", "invest with",
             "trade for me", "payout", "withdrew", "testimony", "profits of",
             "guaranteed")
    joined = " ".join(body for _, body in turns)
    hits = 0
    score = 0
    for term in critique:
        count = joined.count(term)
        if count:
            hits += 1
            score += 2 if count > 1 else 1
    for term in pitch:
        if term in joined:
            score -= 4
    tail = joined[int(len(joined) * 0.6):]
    for term in critique:
        if term in tail:
            score += 1
    if hits >= 2 and score >= 3:
        return 0
    return -1

def lf_generic_trading_profit_claims(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    claim = re.compile(r"\b(?:forex|trading|trade|crypto|bitcoin|investing|investment)\b[^.!?\n]{0,70}\b(?:profitable|lucrative|best way|good way|nice way|wise|guaranteed|reliable|safest)\b|\b(?:profitable|lucrative)\b[^.!?\n]{0,40}\b(?:forex|trading|investing|crypto)\b")
    backers = set()
    for speaker, body in turns:
        if claim.search(body) and not _SKEPTICISM.search(body):
            backers.add(speaker)
    if len(backers) >= 2:
        return 1
    return -1



def lf_market_vs_solicitation_net(text):
    import re
    t = text.casefold()
    market = re.compile(r"\b(?:price|prices|chart|charts|market|markets|cycle|cycles|support|resistance|bull|bear|correction|dip|rally|halving|liquidity|volume|trend|candles|drawdown|adoption|inflation|fiat|bitcoin|ethereum|btc|eth|cardano|ada|solana|crypto|token|blockchain|portfolio|hodl|holding|accumulate)\b")
    pitch = re.compile(r"\b(?:whats\s?app|telegram|signal group|vip group|mentor|coach|account manager|broker|guaranteed|payout|payouts|withdrawals?|daily profit|financial freedom|recovery|dm me|direct message|inbox me|contact (?:him|her|them)|message (?:him|her|them)|trade for (?:you|me)|invest for (?:you|me)|life changing)\b")
    mc = len(market.findall(t))
    pc = len(pitch.findall(t))
    tail = t[int(len(t) * 0.65):]
    mc += len(market.findall(tail))
    pc += len(pitch.findall(tail))
    if pc >= 2:
        return -1
    if pc >= 1 and pc * 2 >= mc:
        return -1
    if mc >= 5 and pc == 0:
        solicitation = re.compile(
            r"\b(?:(?:how|where) (?:can|do|could|should) i|looking for|need (?:some(?:one|body)|help|a mentor)|"
            r"recommend(?:ed)?|professional (?:trader|investor)|fund manager|expert|mentor|coach|platform|"
            r"i (?:made|earned|withdrew|got|received|grew)|my (?:profits?|earnings?|payouts?)|with (?:her|him|them)|"
            r"thank(?:s)? (?:to )?(?:him|her|them)|(?:replies|comments|accounts) (?:are|look)|bots?|"
            r"(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
        )
        if not solicitation.search(t):
            return 0
    return -1

def lf_pronoun_mentor_chain(text):
    import re
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        speaker, sep, body = s.partition(": ")
        if sep and 0 < len(speaker) <= 120:
            turns.append((speaker.strip().casefold(), body.casefold()))
        elif turns:
            a, b = turns[-1]
            turns[-1] = (a, b + " " + s.casefold())
    if len(turns) < 2:
        return -1
    endorse = re.compile(r"\b(?:with (?:her|him|them)|(?:she|he|they) (?:helped|guided|taught|made|changed|is|was)|(?:her|his|their) (?:guidance|help|mentorship|trading|signals|lessons|strategy)|thanks to (?:her|him|them)|trusting (?:her|him|them)|recommend(?:ed)? (?:her|him|them))\b")
    domain = re.compile(r"\b(?:trad|invest|forex|crypto|bitcoin|btc|account|fund|portfolio|market)")
    money = re.compile(r"\b(?:profit|profits|earn|earned|earning|withdrew|withdrawal|withdrawals|payout|payouts|dollars)\b|\$\s?\d")
    skept = re.compile(r"\b(?:scam|beware|warning|bots?|fake|do not|don't)\b")
    endorsers = set()
    for a, b in turns:
        if skept.search(b):
            continue
        if endorse.search(b) and domain.search(b):
            endorsers.add(a)
    if len(endorsers) >= 2 and money.search(" ".join(b for _, b in turns)):
        return 1
    return -1

def lf_dm_channel_promo_with_testimony(text):
    import re
    handle = False
    bodies = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        speaker, sep, body = s.partition(": ")
        if sep and 0 < len(speaker) <= 120:
            name = speaker.casefold()
            digits = re.sub(r"\D", "", name)
            if len(digits) >= 5:
                handle = True
            if re.search(r"\b(?:on|via|through|at)\s+tele(?:gram)?\b", name):
                handle = True
            bodies.append(body.casefold())
        else:
            bodies.append(s.casefold())
    t = " ".join(bodies)
    offer = re.compile(r"(?:send|slide|drop)\s+(?:me\s+)?a?\s*direct message|direct message (?:for|to)|dm (?:me )?(?:for|to)|text via|message me for|whats\s?app me|reach (?:me|out) (?:via|on)")
    testi = re.compile(r"\b(?:never thought (?:this|it) was real|made (?:everything|it) (?:easy|possible)|helped me (?:get back|recover)|changed my life|life[- ]changing|forever grateful|so grateful|god bless|i never believed)\b")
    promo = re.compile(r"\b(?:investment (?:guides?|tips?)|more (?:investment|trading) (?:guides?|tips?)|trading (?:guides?|tips?))\b")
    if testi.search(t) and (handle or offer.search(t) or promo.search(t)):
        return 1
    if handle and offer.search(t):
        return 1
    return -1

def lf_channel_meta_critique(text):
    import re
    t = text.casefold()
    meta = re.compile(r"\b(?:thumbnail|thumbnails|title|titles|channel|channels|video|videos|content|creator|upload|uploads|algorithm|subscribed|subscription|livestream|editing|intro|narrative|headline|headlines|views)\b")
    pitch = re.compile(r"\b(?:whats\s?app|telegram|dm me|direct message|mentor|coach|account manager|broker|signal group|vip group|guaranteed profit|payout|withdrawal|invest with|trade with|contact him|contact her|message him|message her)\b")
    if pitch.search(t):
        return -1
    hits = meta.findall(t)
    if len(hits) < 4:
        return -1
    if len(set(hits)) < 3:
        return -1
    return 0



def lf_praised_third_party_trader(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    praise = re.compile(r"\b(?:good (?:mentor|trader|trading|guidance|analyst)|great (?:mentor|trader|analyst)|professional (?:trader|trading|mentor)|expert (?:trader|trading)|trusted (?:trader|mentor)|with the help of (?:a |my |her |his )?(?:good|great|professional|expert|reliable)|guidance (?:from|of)|comes from (?:a )?(?:good|professional|great) mentor|best (?:trader|mentor) i(?:'ve| have)|amazing (?:trader|mentor)|his (?:trades|signals)|her (?:trades|signals))\b")
    person = re.compile(r"\b(?:mentor|trader|advisor|adviser|analyst|manager|expert|broker|signals?)\b")
    invest = re.compile(r"\b(?:trad(?:e|es|ing)|invest(?:s|ed|ing|ment)?|profit|crypto|bitcoin|fx|forex|account|portfolio|market)\b")
    hits = 0
    for _speaker, body in turns:
        if praise.search(body) and person.search(body) and invest.search(body):
            hits += 1
    if hits >= 1:
        return 1
    return -1

def lf_banter_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    if _promotion_present(turns) or _speakers_matching(turns, _SEEK_HELP):
        return -1
    solicit = re.compile(r"\b(?:whats\s*app|telegram|inbox me|dm me|message me on|private group|signal group|guaranteed|account manager|fund manager|trade for me)\b")
    banter = re.compile(r"\b(?:lol|lmao|lmfao|haha|hehe|joke|joking|funny|hilarious|agree|agreed|well said|good point|fair enough|appreciate|legend|kudos|respect|spot on|no worries|good luck|cheers|love this|love your|great video|patience|waiting for|relax|chill|all good|hope|wish)\b")
    casual = 0
    for _speaker, body in turns:
        if solicit.search(body):
            return -1
        if banter.search(body):
            casual += 1
        casual += body.count("😂") + body.count("🤣")
    if casual >= 3:
        return 0
    return -1



def lf_multispeaker_qa_no_solicit(text):
    import re
    turns = []
    speakers = set()
    for line in text.splitlines():
        speaker, sep, body = line.strip().partition(": ")
        if sep and 0 < len(speaker.strip()) <= 120:
            speakers.add(speaker.strip().casefold())
            turns.append(body)
        elif turns and line.strip():
            turns[-1] = turns[-1] + " " + line.strip()
    if len(turns) < 5 or len(speakers) < 4:
        return -1
    body_all = " ".join(turns).casefold()
    if re.search(r"\b(?:contact|message|reach out|get in touch|whats\s*app|telegram|signal|dm|mentor|coach|advis[eo]r|fund manager|invest with|trade with|guaranteed|payout|referral|broker)\b", body_all):
        return -1
    if re.search(
        r"\b(?:thanks? to|grateful to|recommend(?:ed)?|worked with|invest(?:ed|ing)? with|trad(?:e|ed|ing) with|my experience with|"
        r"changed my life|preach about|legit|trustworthy|"
        r"(?:mr|mrs|ms|dr)\.?\s+[a-z]+|scam alert|scammed|beware|warning|"
        r"good profit|made (?:over )?[$€£]?\s*\d|withdrew|withdrawn|payouts?|earnings)\b",
        body_all,
    ):
        return -1
    if re.search(r"\b(?:i|we|my|our|mi|mis)\b[^.!?\n]{0,60}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:usd|btc|eth|k)\b)", body_all):
        return -1
    if body_all.count("?") >= 2:
        return 0
    return -1

def lf_patience_hold_no_pitch(text):
    import re
    t = text.casefold().replace("’", "'")
    patience = re.findall(r"\b(?:hodl|hold|holding|held|don't sell|do not sell|not selling|just wait|wait and see|waiting|stay the course|zoom out|buy the dip|accumulate|accumulating|patience|long[- ]term|paper hands|panic sell(?:ing)?|chill|relax|be patient|give it time)\b", t)
    pitch = re.findall(r"\b(?:contact|message|reach out|get in touch|whats\s*app|telegram|signal|instagram|dm me|mentor|coach|advis[eo]r|fund manager|invest with|trade with|guaranteed|payout|profit|withdraw|earned|made \$|referral|broker)\b", t)
    if len(patience) >= 2 and len(pitch) == 0:
        return 0
    return -1



def lf_hype_skeptic_net(text):
    import re
    turns = _turns(text)
    body = " ".join(b for _, b in turns) if turns else text.lower()
    if _testimonial_speakers(turns):
        return -1
    if _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    skep = re.compile(r"\b(?:pump and dump|rug ?pull|overhyped|hyped up|hype|shill\w*|bag ?holder\w*|exit liquidity|ponzi|nothing behind|worthless|just a (?:prediction|guess)|nobody knows|no one knows|pure speculation|too volatile|will go down|market crash)\b")
    promo = re.compile(r"\b(?:dm|inbox|whats\s*app|telegram|mentor|coach|advis[eo]r|referred|reached out|linked (?:him|her)|introduced me|invested with)\b")
    sk = len(skep.findall(body))
    pr = len(promo.findall(body))
    if sk >= 2 and sk >= pr + 2:
        return 0
    return -1

def lf_referral_pointer_chain(text):
    import re
    low = text.lower()
    pointer = re.compile(r"(?:tell|inform|let)\s+(?:her|him|them)\s+(?:that\s+)?i\s+(?:referred|sent|directed)\s+you|mention\s+my\s+name|say\s+i\s+(?:referred|sent)\s+you|i\s+(?:referred|directed|sent)\s+you\s+to|you\s+(?:can|could)\s+(?:tell|mention\s+to)\s+(?:her|him|them)\s+(?:that\s+)?i\s+(?:referred|sent)|told\s+(?:her|him|them)\s+(?:that\s+)?(?:you|about you)")
    if not pointer.search(low):
        return -1
    context = re.compile(r"\b(?:trad(?:e|er|ers|ing)|invest\w*|profit\w*|broker|mentor|coach|accounts?|signals?|crypto|bitcoin|forex|payouts?)\b")
    if context.search(low):
        return 1
    return -1

def lf_usage_fee_complaint(text):
    import re
    turns = _turns(text)
    body = " ".join(b for _, b in turns) if turns else text.lower()
    if _testimonial_speakers(turns):
        return -1
    if _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    if not re.search(r"\b(?:crypto\w*|bitcoin|btc|eth|ethereum|xrp|xlm|cardano|ada|coins?|tokens?|blockchain|stablecoins?)\b", body):
        return -1
    usage = re.compile(r"\b(?:gas fees?|transaction fees?|fees?|everyday currency|medium of exchange|buy (?:a )?(?:coffee|beer|lunch)|spend (?:it|them|my)|merchants?|store of value|micropayments?|point of sale|payments?|costs? me|cheap(?:er)?)\b")
    strong = re.compile(r"\b(?:gas fees?|transaction fees?|everyday currency|medium of exchange|micropayments?|point of sale|store of value|buy (?:a )?(?:coffee|beer|lunch))\b")
    hits = set(m.group(0).lower() for m in usage.finditer(body))
    if len(hits) >= 3 and strong.search(body):
        return 0
    return -1

def lf_technical_mechanics_debate(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _testimonial_speakers(turns):
        return -1
    if _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    mech = re.compile(r"\b(?:proof[- ]of[- ](?:stake|work)|decentrali[sz]\w*|energy[- ]intensive|transaction fees?|blockchain|layer[- ]?1|smart contracts?|consensus|supply cap|halving|store of value|medium of exchange|volatility|mining|validators?)\b")
    speakers = _speakers_matching(turns, mech)
    if len(speakers) < 2:
        return -1
    total = 0
    for _, body in turns:
        total += len(mech.findall(body))
    if total >= 3:
        return 0
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_profit_witness_lexicon, lf_market_cycle_chatter, lf_channel_clickbait_dissent, lf_generic_trading_profit_claims, lf_market_vs_solicitation_net, lf_pronoun_mentor_chain, lf_dm_channel_promo_with_testimony, lf_channel_meta_critique, lf_praised_third_party_trader, lf_banter_no_pitch, lf_multispeaker_qa_no_solicit, lf_patience_hold_no_pitch, lf_hype_skeptic_net, lf_referral_pointer_chain, lf_usage_fee_complaint, lf_technical_mechanics_debate]
