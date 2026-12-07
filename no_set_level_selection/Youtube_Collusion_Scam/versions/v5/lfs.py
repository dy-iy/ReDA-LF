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





def lf_independent_risk_discussion(text):
    turns = _turns(text)
    if _speakers_matching(turns, _SEEK_HELP) or _speakers_matching(turns, _SKEPTICISM):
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




def lf_testimonial_lexicon_balance(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    pos = re.compile(r'\b(?:thanks? to|forever (?:indebted|in[- ]?depted|grateful)|changed my (?:whole )?life|god sent|legit|trustworthy|reliable|accurate|professional|expert|best (?:trader|broker|mentor|coach)|generous|kind|honest|genuine|recommend(?:ed)? (?:him|her|them)|made (?:me )?\$|withdrew|payout|financial freedom)\b')
    neg = re.compile(r"\b(?:scam(?:s|mer)?|fake|bot(?:s)?|warning|beware|don'?t trust|liar|ponzi|fraud|steal(?:ing)?|lost money|misleading|clickbait)\b")
    n = len(turns)
    score = 0
    pos_count = 0
    neg_count = 0
    for i, (speaker, body) in enumerate(turns):
        p = len(pos.findall(body))
        q = len(neg.findall(body))
        pos_count += p
        neg_count += q
        weight = 2 if i >= int(n * 0.65) else 1
        score += weight * (p - q)
    if pos_count >= 3 and score >= 3 and pos_count > neg_count:
        return 1
    return -1

def lf_antiscam_warning_block(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    if _testimonial_speakers(turns):
        return -1
    if _speakers_matching(turns, _REFERRAL):
        return -1
    warn = re.compile(r'\b(?:warning|beware|avoid|alert|scam(?:s|mers)?|fraud(?:sters)?)\b')
    fake = re.compile(r'\b(?:fake|impost(?:er|or)|pretend(?:ing)?|clone[sd]?)\b[^.\n]{0,45}\b(?:scammers?|accounts?|profiles?|people|channels?)\b')
    nochan = re.compile(r"\b(?:does not|doesn't|do not|don't|never)\s+(?:have|use|own|operate|run)\b[^.\n]{0,35}\b(?:whats\s*app|telegram|tg(?:ram)?|instagram|signal|facebook)\b")
    avoidchan = re.compile(r'\bavoid\b[^.\n]{0,55}\b(?:whats\s*app|telegram|tg(?:ram)?|scams?|scammers?|fake)\b')
    for speaker, body in turns:
        if warn.search(body) and (fake.search(body) or nochan.search(body) or avoidchan.search(body)):
            return 0
    return -1

def lf_asset_technical_debate(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 3:
        return -1
    if _testimonial_speakers(turns):
        return -1
    if _speakers_matching(turns, _REFERRAL):
        return -1
    solicitation = re.compile(
        r'(?:\b(?:contact|message|text|dm|inbox|reach out|get in touch|write to|communicate with|join|introduce)\b'
        r'[^.!?\n]{0,70}\b(?:telegram|whats\s*app|signal|instagram|facebook|private|dm|inbox|'
        r'asset management|investment (?:platform|service|group|manager)|trading (?:platform|group|coach))\b)'
        r'|(?:\b(?:telegram|whats\s*app|signal|instagram|facebook)\b[^.!?\n]{0,70}'
        r'\b(?:contact|message|dm|inbox|reach|join|details)\b)',
        re.I,
    )
    if any(_CONTACT_CHANNEL.search(body) or solicitation.search(body) for _, body in turns):
        return -1
    coins = re.compile(r'\b(?:ada|cardano|eth|ethereum|btc|bitcoin|solana|xrp|doge(?:coin)?|bnb)\b')
    tech = re.compile(r'\b(?:support|resistance|halving|market cap|bull run|bear market|accumulation|price prediction|all[- ]time high|dumping|correction|chart(?:s)?|fundamentals|institutional|volatility|liquidity|cycle)\b')
    coin_speakers = {s for s, b in turns if coins.search(b)}
    tech_speakers = {s for s, b in turns if tech.search(b)}
    if len(coin_speakers) >= 2 and len(tech_speakers) >= 2 and len(coin_speakers | tech_speakers) >= 3:
        return 0
    return -1

def lf_struggle_helper_testimony(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return -1
    struggle = re.compile(r"\b(?:in debt|debt|broke|financial(?:ly)? (?:struggle|struggling|freedom)|blow(?:n)? (?:my |our )?(?:account|savings)|tired of (?:trading|losing)|single (?:father|mother|mom|dad)|losing money|can't pay|struggling (?:financially|to pay))\b")
    helper = re.compile(r'\b(?:how can i get (?:her|his|their|your) (?:assistance|help)|can (?:u|you) (?:teach|show) me|help me (?:trade|invest)|teach me how|put me through|need (?:someone|somebody) to (?:help|teach|trade|invest)|looking for (?:a )?(?:mentor|coach|broker|trader))\b')
    testimony = re.compile(r"\b(?:forever (?:indebted|in[- ]?depted|grateful)|changed my (?:whole )?life|preach about|god sent|made (?:me )?\$|profit(?:s)? of|initial (?:startup )?capital|withdrew|financial freedom|life savings)\b")
    money = re.compile(r'[$€£]\s*\d|\b\d[\d,.]*\s*(?:k|btc|usd|dollars?)\b|\b(?:profit|payout|earnings|capital)\b')
    struggle_sps = {s for s, b in turns if struggle.search(b)}
    helper_sps = {s for s, b in turns if helper.search(b)}
    testi_sps = {s for s, b in turns if testimony.search(b) and (money.search(b) or helper.search(b) or re.search(r'\b(?:her|him|she|he|broker|trader|mentor)\b', b))}
    if len(struggle_sps | helper_sps) >= 1 and len(testi_sps) >= 1 and len(struggle_sps | helper_sps | testi_sps) >= 2:
        return 1
    return -1

def lf_title_thumbnail_critique(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL):
        return -1
    target = r'(?:title|headline|thumbnail|video)'
    critique = r'(?:clickbait|misleading|fud|omitt(?:ed|ing)|exaggerat(?:ed|ing)|sensational|low[- ]rent|cheap|agenda|attention)'
    pair1 = re.compile(r'\b' + target + r'\b[^.\n]{0,80}\b' + critique + r'\b')
    pair2 = re.compile(r'\b' + critique + r'\b[^.\n]{0,80}\b' + target + r'\b')
    for speaker, body in turns:
        if pair1.search(body) or pair2.search(body):
            return 0
    return -1



def lf_organic_crypto_valuation_debate(text):
    import re
    low = text.lower()
    if _ADVISER.search(low) or _REFERRAL.search(low) or _CONTACT_CHANNEL.search(low) or _ENDORSEMENT.search(low):
        return -1
    assets = len(re.findall(r'\b(?:ada|cardano|eth|ethereum|btc|bitcoin|crypto|altcoin|altcoins|doge|shiba|coin|token)\b', low))
    hedge = len(re.findall(r'\b(?:i think|imo|in my opinion|maybe|probably|perhaps|likely|unlikely|realistic|plausible|just|like|pretty|actually|honestly|to be honest|kind of|sort of|not sure|who knows|fair enough|good point)\b', low))
    valuation = len(re.findall(r'\b(?:price target|market cap|marketcap|cycle|bull|bear|support|resistance|prediction|projection|valuation|dollar|all[- ]time high|ath|break even|target|trillion|billion|million)\b', low))
    convo = len(re.findall(r'(?:@\w+|\b(?:you are|youre|i agree|i disagree|agreed|true|fair enough|no question|good point|well said)\b)', low))
    if assets >= 1 and (hedge + valuation + convo) >= 6 and (valuation >= 2 or convo >= 3):
        return 0
    return -1

def lf_prediction_mockery_organic(text):
    import re
    low = text.lower()
    if _ADVISER.search(low) or _REFERRAL.search(low) or _CONTACT_CHANNEL.search(low) or _ENDORSEMENT.search(low):
        return -1
    mock = re.search(r'(?:😂|🤣|😆|😅|lol|lmao|smh|funny how|joke|clown|delusional)', low)
    hype = re.search(r'\b(?:100x|1000x|\$?\d{3,}\s*(?:k|dollars?)?|to the moon|moon|price prediction|predictions?|clickbait|views|hype|pump)\b', low)
    asset = re.search(r'\b(?:ada|cardano|btc|bitcoin|eth|ethereum|crypto|coin|token|market cap)\b', low)
    if mock and hype and asset:
        return 0
    return -1

def lf_market_cycle_realism_debate(text):
    import re
    low = text.lower()
    if _ADVISER.search(low) or _REFERRAL.search(low) or _CONTACT_CHANNEL.search(low) or _ENDORSEMENT.search(low):
        return -1
    cycle = re.search(r'\b(?:this|next|previous|market)\s+(?:bull\s+|bear\s+)?cycle\b|\bmarket cycle\b|\bbull run\b|\bbear market\b', low)
    realism = re.search(r'\b(?:realistic|unrealistic|plausible|unlikely|hard to reach|not going to|can not go to|cannot go to|would be hard|no way|probably not|maybe not|let alone|on the table|price target|prediction|projection)\b', low)
    price = re.search(r'(?:\$\s*\d+(?:[.,]\d+)?(?:\s*(?:k|m|b|trillion|billion|million))?|\b\d+(?:[.,]\d+)?\s*(?:x|%)\b|\b(?:market ?cap|marketcap|trillion|billion|million)\b)', low)
    speakers = len(set(re.findall(r'(?m)^\s*([^:\n]{1,60}):\s', text)))
    if cycle and (realism or price) and speakers >= 2:
        return 0
    return -1

def lf_third_party_benefit_echo(text):
    import re
    low = text.lower()
    if _SKEPTICISM.search(low):
        return -1
    echo = re.search(r'\b(?:not just me|many (?:already )?(?:benefited|benefit)|glad to know|never thought this was real|until i met|made (?:everything|it|things) easy for me|made a good name|benefited from (?:him|her|them)|changed my life|helped me get back|helped me recover|i can testify|i recommend (?:him|her|them))\b', low)
    helper = re.search(r'\b(?:mentor|coach|adviser|advisor|expert|trader|him|her|them)\b', low)
    benefit = re.search(r'\b(?:benefited|profit|profits|payout|withdrew|recovered|helped|made|earned|successful|blessed|grateful)\b', low)
    if echo and helper and benefit:
        return 1
    return -1



def lf_investor_holding_loss_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:mentor|coach|financial advisor|investment advisor|broker|whatsapp|telegram|signal|contact (?:him|her|them)|message (?:him|her|them)|guaranteed profit|testimonial|thanks to|invest with (?:him|her|them)|trade with (?:him|her|them)|account manager|fund manager)\b", t):
        return -1
    organic = ["my portfolio", "portfolio is down", "i'm down", "i am down", "still holding", "hold", "holding", "long term", "long-term", "dca", "dollar cost", "average down", "buy the dip", "bear market", "market cycle", "correction", "accumulate", "staking", "stake", "not selling", "never selling", "bagholder", "bags", "bought at", "entry price", "support level", "resistance", "market cap", "fundamentals", "tokenomics", "adoption", "halving", "supply"]
    rescue = ["recover", "recovery", "help me", "i lost over $", "lost over $", "live trade", "demo trade", "mentor", "coach", "adviser", "broker", "contact", "message", "whatsapp", "telegram", "guaranteed", "profit", "payout", "withdrew", "made $", "signals", "professional", "account manager", "fund manager", "invest with", "trade with", "dm", "inbox"]
    o = sum(t.count(w) for w in organic)
    r = sum(t.count(w) for w in rescue)
    tail = t[-max(1, int(len(t) * 0.35)):]
    o_tail = sum(tail.count(w) for w in organic)
    if o >= 3 and (o + o_tail) - r >= 2:
        return 0
    return -1

def lf_content_meta_discussion(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:mentor|coach|financial advisor|investment advisor|broker|whatsapp|telegram|signal|contact (?:him|her|them)|message (?:him|her|them)|guaranteed profit|testimonial|thanks to|invest with (?:him|her|them)|trade with (?:him|her|them)|account manager|fund manager)\b", t):
        return -1
    if re.search(r"\b(?:subscribe|subscribing) to (?:your|his|her) (?:youtube )?channel\b", t):
        return -1
    markers = re.findall(r"\b(?:this video|the video|your video|the channel|your channel|content creator|content creators|youtuber|youtubers|vlogger|vloggers|episode|podcast|interview|timestamp|timestamps|at \d{1,2}:\d{2}|you mentioned|mentioned in|the list|watch(?:ed|ing)? (?:this|the video)|algorithm|notifications?|guest|upload)\b", t)
    if len(markers) >= 2:
        return 0
    return -1

def lf_crypto_bearish_debate_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:mentor|coach|financial advisor|investment advisor|broker|whatsapp|telegram|contact (?:him|her|them)|message (?:him|her|them)|guaranteed profit|testimonial|thanks to|invest with (?:him|her|them)|trade with (?:him|her|them))\b", t):
        return -1
    bear_terms = ["ponzi", "pyramid scheme", "imaginary value", "intrinsic value", "no utility", "worthless", "greater fool", "money laundering", "fraud", "bubble", "bagholder", "exit liquidity", "not backed", "exchange collapse", "ftx", "celsius", "sec lawsuit", "regulation", "volatile", "gambling", "high risk", "lose your money", "lose money", "no fundamentals", "cult"]
    promo_terms = ["profit", "guaranteed", "payout", "withdrew", "made $", "passive income", "financial freedom", "signals", "pump", "moon", "100x", "mentor", "coach", "adviser", "broker", "contact", "whatsapp", "telegram", "invest with", "trade with", "account manager"]
    b = sum(t.count(w) for w in bear_terms)
    p = sum(t.count(w) for w in promo_terms)
    tail = t[-max(1, int(len(t) * 0.35)):]
    b_tail = sum(tail.count(w) for w in bear_terms)
    if b >= 3 and (b + b_tail) - p >= 2:
        return 0
    return -1



def lf_altcoin_organic_chat_balance(text):
    import re
    t = text.lower().replace("’", "'")
    coins = set(re.findall(r"\b(?:ada|cardano|ethereum|eth|solana|sol|xrp|ripple|doge|dogecoin|shiba|polkadot|avax|matic|polygon|litecoin|ltc|btc|bitcoin|xlm|vet)\b", t))
    if len(coins) < 2:
        return -1
    organic = len(re.findall(r"\b(?:i think|imo|honestly|probably|maybe|holding|hold|staking|stake|gas fees?|market cap|bull|bear|dip|pump|dump|all[- ]time high|ath|price action|bags?|hodl|portfolio|chart|support|resistance)\b", t))
    promo = len(re.findall(r"\b(?:whats\s*app|telegram|dm me|inbox me|mentor|coach|advis[eo]r|guaranteed|payouts?|withdrawals?|signal group|contact (?:him|her|them)|invest with|trade with|profit)\b", t))
    if promo > 1:
        return -1
    if organic >= 3 and organic - 2 * promo >= 3:
        return 0
    return -1

def lf_fiat_inflation_debate_balance(text):
    import re
    t = text.lower()
    macro = len(re.findall(r'\b(?:inflation|fiat|debasement|purchasing power|money printing|printing money|federal reserve|the fed|interest rates?|recession|hyperinflation|gold|silver|store of value|hedge against|dollar|currency|treasury|bonds?|stagflation|savings)\b', t))
    if macro < 3:
        return -1
    promo = re.findall(r'\b(?:whats\s*app|telegram|mentor|coach|guaranteed|dm me|inbox me|payout|signal group|contact (?:him|her|them)|invest with|trade with|profitable|need (?:someone|somebody) to (?:help\s+(?:me\s+)?)?(?:trade|invest|manage)|help me (?:trade|invest|manage|recover)|tired of trading|blown (?:my|the) account|(?:good )?profit (?:in|from|with) (?:digital currency|crypto|forex|trading)|thanks? (?:for|to).{0,40}(?:tip|recommend|mentor|website)|recommend(?:ed|ation)? (?:him|her|them|this|the)|how (?:would|do|can) (?:you|i|we) (?:recommend|start|enter|invest|trade|contact))\b', t)
    if promo:
        return -1
    personal = len(re.findall(r'\b(?:i|we|my|our)\b', t))
    if macro >= 4 and personal >= 2:
        return 0
    return -1

def lf_private_channel_solicitation(text):
    import re
    t = text.lower().replace("’", "'")
    chan = re.findall(r"\b(?:whats\s*app|telegram|dm me|dms? (?:are |is )?(?:open|available)|inbox me|send me a (?:dm|message|text)|message me (?:on|at|privately)|text me (?:on|at|privately)|private message|check your (?:dm|inbox)|signal app)\b", t)
    if not chan:
        return -1
    if re.search(r"\b(?:scam\w*|beware|fake|report|do not|don't|warning|scambot)\b", t):
        return -1
    trade = len(re.findall(r"\b(?:trad\w*|invest\w*|profit\w*|crypto|bitcoin|signals?|mentor|coach|account manager|broker|forex|binary options?|earnings?|payouts?)\b", t))
    if trade >= 2:
        return 1
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_testimonial_lexicon_balance, lf_antiscam_warning_block, lf_asset_technical_debate, lf_struggle_helper_testimony, lf_title_thumbnail_critique, lf_organic_crypto_valuation_debate, lf_prediction_mockery_organic, lf_market_cycle_realism_debate, lf_third_party_benefit_echo, lf_investor_holding_loss_lexicon, lf_content_meta_discussion, lf_crypto_bearish_debate_lexicon, lf_altcoin_organic_chat_balance, lf_fiat_inflation_debate_balance, lf_private_channel_solicitation]
