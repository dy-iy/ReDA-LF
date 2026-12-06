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
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not risk_speakers:
        return ABSTAIN
    if (_speakers_matching(turns, _SEEK_HELP) or
        _speakers_matching(turns, _ENDORSEMENT) or
        _speakers_matching(turns, _REFERRAL) or
        _speakers_matching(turns, _CONTACT_CHANNEL)):
        return ABSTAIN
    decision_speakers = _speakers_matching(turns, _INVESTMENT_DECISION)
    if len(risk_speakers) >= 2 or (risk_speakers and decision_speakers - risk_speakers):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_guided_profit_referral_chain(text):
    import re
    if not text or len(text) < 200:
        return -1
    tl = text.lower()
    help_loss = re.compile(r'\b(?:lost|losses?|blew|blown|new to (?:crypto|trading|forex)|how (?:do|can) i (?:start|trade|invest)|teach me|help me (?:trade|invest)|tired of (?:losses|losing)|need (?:someone|help) (?:to )?(?:trade|invest)|in debt)\b')
    guide = re.compile(r'\b(?:mentor|coach|expert trader|account manager|broker|financial advis[eo]r|guided me|directed me|taught me|showed me how|step by step|walked me through|introduced me to)\b')
    profit = re.compile(r'\b(?:made|earned|withdrew|withdrawn|received|gained|profit|profits|payout|returns?|reinvest(?:ed|ing)?)\b[^.!?]{0,60}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|k|usd|dollars?|btc)?)|\b(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|k|usd|dollars?))[^.!?]{0,60}\b(?:profit|profits|earning|withdraw)\b')
    contact = re.compile(r'\b(?:whats ?app|telegram|dm|inbox|message (?:her|him|them)|contact (?:her|him|them)|reach out to|get in touch with)\b')
    help_s = set()
    guide_s = set()
    profit_s = set()
    contact_s = set()
    for line in text.splitlines():
        s, sep, body = line.strip().partition(':')
        if sep and 0 < len(s.strip()) <= 80:
            sp = s.strip().lower()
            b = body.lower()
            if help_loss.search(b):
                help_s.add(sp)
            if guide.search(b):
                guide_s.add(sp)
            if profit.search(b):
                profit_s.add(sp)
            if contact.search(b):
                contact_s.add(sp)
    if (help_s or _SEEK_HELP.search(tl)) and guide_s and (profit_s or contact_s):
        if len(help_s | guide_s | profit_s | contact_s) >= 2:
            return 1
    return -1

def lf_impersonation_warning_zero(text):
    import re
    if not text or len(text) < 100:
        return -1
    tl = text.lower()
    strong = re.search(r'(?:fake|impersonat\w*)[^.!?]{0,60}(?:scammer|account|profile|whats ?app|telegram)|does not have (?:a )?(?:whats ?app|telegram)|avoid all[^.!?]{0,50}(?:whats ?app|telegram)[^.!?]{0,30}scam', tl)
    if not strong:
        warn = re.compile(r'\b(?:warning|beware|avoid|fake|scammer|impersonat\w*|do not (?:send|contact|message|trust)|not (?:him|her|them))\b')
        speakers = set()
        for line in text.splitlines():
            s, sep, body = line.strip().partition(':')
            if sep and 0 < len(s.strip()) <= 80 and warn.search(body.lower()):
                speakers.add(s.strip().lower())
        if len(speakers) < 2:
            return -1
    if _REFERRAL.search(tl) or _ENDORSEMENT.search(tl):
        return -1
    if _PERSONAL_RETURN.search(tl) and _ADVISER.search(tl):
        return -1
    return 0

def lf_skeptic_to_profit_reinvest_chain(text):
    import re
    if not text or len(text) < 200:
        return -1
    tl = text.lower()
    if not _ADVISER.search(tl) and not re.search(r'\b(?:expert|mentor|coach|manager|broker|trader)\b', tl):
        return -1
    convert = re.compile(r'\b(?:skeptical|doubted|was not sure|hesitant)\b[^.!?]{0,100}\b(?:profit|withdraw|paid|received|reinvest|returns?)\b')
    money = re.compile(r'\b(?:profit|profits|earned|withdrew|withdrawn|payout|returns?|reinvest(?:ed|ing)?|financial freedom|changed my life|best decision)\b')
    endorse = re.compile(r'\b(?:recommend(?:ed)? (?:her|him|them)|trust (?:her|him|them)|thanks to (?:her|him|them)|(?:she|he) is (?:legit|genuine|trustworthy|the best))\b')
    contact = re.compile(r'\b(?:whats ?app|telegram|dm|inbox|message (?:her|him|them)|contact (?:her|him|them))\b')
    if not (convert.search(tl) or (money.search(tl) and endorse.search(tl))):
        return -1
    speakers = set()
    for line in text.splitlines():
        s, sep, body = line.strip().partition(':')
        if sep and 0 < len(s.strip()) <= 80:
            b = body.lower()
            if money.search(b) or endorse.search(b) or contact.search(b) or convert.search(b):
                speakers.add(s.strip().lower())
    if len(speakers) >= 2 and (money.search(tl) or contact.search(tl)):
        return 1
    return -1

def lf_technical_market_debate_zero(text):
    import re
    if not text or len(text) < 200:
        return -1
    tl = text.lower()
    if re.search(r'\b(?:mentor|coach|broker|account manager|signal group|vip group|whats ?app|telegram|dm me|inbox me|message (?:him|her|them)|contact (?:him|her|them)|guaranteed profit|recovery expert|investment plan)\b', tl):
        return -1
    if _REFERRAL.search(tl) or _CONTACT_CHANNEL.search(tl):
        return -1
    tech = re.compile(r'\b(?:market cap|resistance|support level|bull market|bear market|bull run|halving|gas fees?|on[- ]chain|staking|tokenomics|liquidity|volatility|inflation|interest rates?|federal reserve|fed|etf|regulation|adoption|decentrali[sz]ation|supply|demand|price action|fundamentals|cycle|dca|hodl|break even|stop[- ]loss|risk management)\b')
    hits = set(tech.findall(tl))
    if len(hits) < 4:
        return -1
    speakers = set()
    for line in text.splitlines():
        s, sep, body = line.strip().partition(':')
        if sep and 0 < len(s.strip()) <= 80:
            b = body.lower()
            if tech.search(b) or re.search(r'\b(?:eth|btc|ada|cardano|ethereum|bitcoin|solana|crypto)\b', b):
                speakers.add(s.strip().lower())
    if len(speakers) >= 2:
        return 0
    return -1



def lf_multi_speaker_disagreement_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    promo = re.compile(r'\b(?:mentor|coach|financial advis[eo]r|account manager|fund manager|trade for me|trade on my behalf|dm|inbox|telegram|whatsapp|guaranteed profit|profit guaranteed)\b')
    if _speakers_matching(turns, promo):
        return -1
    solicit = re.compile(
        r"\b(?:change your life|let'?s discuss|i have something (?:bigger|better|to (?:introduce|share))|"
        r"i can (?:help|guide|teach|show) you|do you (?:have|make) (?:good )?(?:profit|money)|"
        r"someone should help|i(?:'ve| have) been (?:earning|making|profiting) (?:much|a lot|so much|good)|"
        r"earn(?:ing)? (?:much|a lot) from it|how (?:you|did you) (?:do|did) it|"
        r"please (?:explain|teach|show) (?:me|us)|(?:can|could) you (?:explain|teach|show) (?:me|us))\b"
    )
    if _speakers_matching(turns, solicit):
        return -1
    topic = re.compile(r'\b(?:btc|bitcoin|eth|ethereum|ada|cardano|solana|xrp|crypto|stock|market|price|inflation|dollar|asset|investment|portfolio)\b')
    disagree = re.compile(r'\b(?:i disagree|you.re wrong|that.s (?:wrong|not true|false)|not true|incorrect|nonsense|actually|do your homework|good luck|however|but|lol|xD)\b')
    topic_speakers = _speakers_matching(turns, topic)
    dis_speakers = _speakers_matching(turns, disagree)
    if len(topic_speakers) >= 3 and len(dis_speakers) >= 2:
        return 0
    return -1

def lf_professional_trader_help_chain(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    help_re = re.compile(r'\b(?:please (?:someone|how)|i (?:have )?lost|need help|secure online investment platform|live trade|demo trade|trade on my behalf|trade for me|managed account)\b')
    service_re = re.compile(r'\b(?:professional trader|fund manager|account manager|trading services|expert trader|managed (?:my |your )?account|trade (?:on|for) my behalf|assist(?:ing|ed)? me|handle my account)\b')
    endorse_re = re.compile(r'\b(?:i tried|i contacted|she (?:helped|responded|is)|he (?:helped|responded|is)|best strategy|guaranteed|maximum profit|good suggestions|recommend(?:ed)?|benefited from)\b')
    help_s = _speakers_matching(turns, help_re)
    service_s = _speakers_matching(turns, service_re)
    endorse_s = _speakers_matching(turns, endorse_re)
    if help_s and service_s and len(help_s | service_s | endorse_s) >= 2:
        return 1
    return -1

def lf_organic_ticker_debate_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    broad_promo = re.compile(r'\b(?:investment opportunity|dm|inbox|message me|contact me|telegram|whatsapp|mentor|coach|advis[eo]r|account manager|fund manager|help me trade|trade for me|trade on my behalf)\b')
    if _speakers_matching(turns, broad_promo):
        return -1
    solicit = re.compile(
        r"\b(?:change your life|let'?s discuss|i have something (?:bigger|better|to (?:introduce|share))|"
        r"i can (?:help|guide|teach|show) you|do you (?:have|make) (?:good )?(?:profit|money)|"
        r"i(?:'ve| have) been (?:earning|making|profiting) (?:much|a lot|so much|good)|"
        r"earn(?:ing)? (?:much|a lot) from it|how (?:you|did you) (?:do|did) it|"
        r"please (?:explain|teach|show) (?:me|us)|(?:can|could) you (?:explain|teach|show) (?:me|us))\b"
    )
    if _speakers_matching(turns, solicit):
        return -1
    asset = re.compile(r'\b(?:btc|bitcoin|eth|ethereum|ada|cardano|solana|xrp|ripple|doge|altcoins?|crypto|stocks?)\b')
    market = re.compile(r'\b(?:price|market|bull|bear|cycle|halving|resistance|support|inflation|institutional|adoption|upgrade|fundamentals?|valuation|cap|volume|etf|whale|liquidity)\b')
    reasoning = re.compile(r'\b(?:because|actually|disagree|wrong|not true|think|believe|fundamentals?|valuation|speculative|adoption|price action|long[- ]term|short[- ]term|says?|said|maybe|however|but)\b')
    asset_speakers = _speakers_matching(turns, asset)
    market_speakers = _speakers_matching(turns, market)
    reason_speakers = _speakers_matching(turns, reasoning)
    if len(asset_speakers) < 2 or len(market_speakers) < 2 or len(reason_speakers) < 2:
        return -1
    total_assets = sum(len(asset.findall(body)) for _, body in turns)
    total_market = sum(len(market.findall(body)) for _, body in turns)
    if total_assets >= 4 and total_market >= 4:
        return 0
    return -1

def lf_token_contract_hype_chain(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    contract = re.compile(r'\b0x[a-f0-9]{20,}\b|\b(?:contract address|token address)\b')
    hype = re.compile(r'\b(?:token|coin|presale|airdrop|gem|moonshot|100x|200x|500x|1000x|next big|best new|long term project|pump)\b')
    buy = re.compile(r'\b(?:how (?:do|can|to) (?:i )?buy|where (?:do|can) i buy|tell me how to buy|send me the link)\b')
    endorse = re.compile(r'\b(?:expecting|impressed by|i bought|i invested|loading up|about to explode|will explode|to the moon|don.t miss|buy now)\b')
    warn = re.compile(r'\b(?:it.s a scam|it is a scam|do not buy|don.t buy|don.t do it|pump and dump|they dump|plunges|worthless)\b')
    contract_s = _speakers_matching(turns, contract)
    hype_s = _speakers_matching(turns, hype)
    buy_s = _speakers_matching(turns, buy)
    endorse_s = _speakers_matching(turns, endorse)
    if contract_s and hype_s:
        return 1
    active = hype_s | buy_s | endorse_s
    if hype_s and (buy_s or endorse_s) and len(active) >= 2:
        if not warn.search(text) or len(hype_s) >= 2:
            return 1
    return -1

def lf_crypto_skepticism_debate_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    promo = re.compile(r'\b(?:contact|message|dm|inbox|telegram|whatsapp|mentor|coach|financial advis[eo]r|account manager|fund manager|trade for me|trade on my behalf|invest with (?:him|her|them)|she helped|he helped|withdrew|made (?:me )?\$)\b')
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, promo):
        return -1
    organic = re.compile(r'\b(?:ponzi|greater fool|imaginary value|intrinsic value|backed by nothing|not backed|speculative|gambling|hype|bubble|tulip|cult|no fundamentals|faith|religion|not real|risky|worthless)\b')
    debate = re.compile(r'\b(?:think|believe|agree|disagree|actually|because|however|but|said|says|maybe|value|asset|market|investment|money)\b')
    s1 = _speakers_matching(turns, organic)
    s2 = _speakers_matching(turns, debate)
    if len(s1) < 2 or len(s2) < 2:
        return -1
    hits = sum(len(organic.findall(body)) for _, body in turns)
    if hits >= 4:
        return 0
    return -1



def lf_wallet_staking_tech_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    wallet = re.compile(r"\b(?:yoroi|yuroi|daedalus|daedelous|ledger|trezor|hardware wallet|seed phrase|recovery phrase|stake pool|staking|delegat(?:e|ing|ion)|my keys|wallet)\b")
    speakers = set()
    hits = 0
    for speaker, body in turns:
        found = wallet.findall(body)
        if found:
            speakers.add(speaker)
            hits += len(found)
    if len(speakers) >= 2 and hits >= 3:
        return 0
    return -1

def lf_mentor_guidance_consensus(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    mentor_pos = re.compile(r'\b(?:good|great|professional|expert|experienced|trusted|reliable|proper|best)\s+(?:mentor|mentorship|trader|advis[eo]r|account manager)\b|\b(?:mentorship|guidance)\b')
    benefit = re.compile(r'\b(?:profit|profitable|successful|success|benefit|results?|returns?|earn|make money|reduce risk|risk management|important|key)\b')
    negative = re.compile(r'\b(?:scam|scammer|fraud|fake|beware|do not trust|don.t trust|not legit|ripoff|stole|stolen|bot|bots)\b')
    mentor_speakers = set()
    score = 0.0
    neg = 0
    for speaker, body in turns:
        m = len(mentor_pos.findall(body))
        b = len(benefit.findall(body))
        n = len(negative.findall(body))
        if m and b:
            mentor_speakers.add(speaker)
            score += m * 1.5 + b * 1.0 - n * 2.0
        neg += n
    if len(mentor_speakers) >= 1 and score >= 3.0 and neg <= 1:
        has_proof = bool(_speakers_matching(turns, _ENDORSEMENT) or _speakers_matching(turns, _PERSONAL_RETURN) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL))
        if has_proof or len(mentor_speakers) >= 2:
            return 1
    return -1

def lf_hypothetical_price_target_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    spec = re.compile(r'\b(?:what if|if (?:nobody|no one|people|we|they) (?:sell|sells|sold|buy|buys|dump|dumps)|will (?:the )?(?:value|price) (?:go|drop|rise|hit)|could (?:go|reach|hit|drop) to|price target|how high|when (?:will|does)|prediction|forecast|too early to say|no one knows|nobody knows|i think|maybe|perhaps|possibly|probably|hope|expect)\b')
    market = re.compile(r'\b(?:btc|eth|ada|cardano|bitcoin|ethereum|crypto|coin|token|market|price)\b|(?:\$|€|£)\s*\d|\d+\s*k\b')
    speakers = set()
    spec_hits = 0
    market_hits = 0
    for speaker, body in turns:
        s = len(spec.findall(body))
        m = len(market.findall(body))
        if s:
            speakers.add(speaker)
            spec_hits += s
        market_hits += m
    if len(speakers) >= 2 and spec_hits >= 4 and market_hits >= 3:
        return 0
    return -1



def lf_portfolio_allocation_thread_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    joined = " ".join(body for _, body in turns)
    tickers = r"(?:btc|bitcoin|eth|ethereum|ada|cardano|dot|polkadot|avax|atom|cosmos|algo|algorand|xrp|sol|solana|link|chainlink|uni|uniswap|hbar|hedera|xlm|stellar|qnt|quant|egld|multiversx)"
    alloc = re.findall(r"\b\d{1,3}\s*%\s*(?:in\s+|of\s+(?:my|the|our)\s+(?:portfolio|bag|stack)\s*)?(?:" + tickers + r")\b", joined)
    return 0 if len(alloc) >= 2 else -1

def lf_creator_channel_critique_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    crit = re.compile(r"\b(?:clickbait|fud|misleading|omit(?:ting|s|ted)?|half the facts|narrative|propaganda|shill(?:ing)?|sellout|unsubscribe[d]?|i'?m out|not watching|stop watching|this channel|your channel|the channel|this video|your video|title is|video is|content is|censorship|grift(?:ing)?)\b")
    hits = sum(1 for _, body in turns if crit.search(body))
    return 0 if hits >= 2 else -1

def lf_hype_mockery_zero(text):
    import re
    turns = _turns(text)
    if len({sp for sp, _ in turns}) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    joined = " ".join(body for _, body in turns)
    mock = re.compile(r"\b(?:cult(?:ist)?|shill(?:s|ing)?|bagholder|moonboy|hopium|copium|exit liquidity|pump and dump|nobody cares|delusional|clown|grift(?:er|ing)?|shitcoin|dumb money|greater fool|hex cultist)\b")
    hits = len(mock.findall(joined))
    return 0 if hits >= 2 else -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_guided_profit_referral_chain, lf_impersonation_warning_zero, lf_skeptic_to_profit_reinvest_chain, lf_technical_market_debate_zero, lf_multi_speaker_disagreement_zero, lf_professional_trader_help_chain, lf_organic_ticker_debate_zero, lf_token_contract_hype_chain, lf_crypto_skepticism_debate_zero, lf_wallet_staking_tech_zero, lf_mentor_guidance_consensus, lf_hypothetical_price_target_zero, lf_portfolio_allocation_thread_zero, lf_creator_channel_critique_zero, lf_hype_mockery_zero]
