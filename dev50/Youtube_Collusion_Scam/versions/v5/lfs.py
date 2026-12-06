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




def lf_testimonial_net_lexicon(text):
    import re
    low = text.lower().replace("’", "'")
    pos = ["made profit", "earned", "withdrew", "payout", "thanks to", "grateful", "god sent", "god bless", "recommend", "legit", "trustworthy", "genuine", "changed my life", "financial freedom", "mentor", "my coach", "my broker", "account manager", "expert trader", "guided me", "step by step", "i have been trading", "i started with", "profits"]
    neg = ["scam", "scammer", "fake", "beware", "avoid", "bot", "shill", "ponzi", "lost my money", "lost money", "don't trust", "do not trust", "not financial advice", "lies", "stole", "fraud", "no such thing", "never send"]
    cut = int(len(low) * 0.65)
    p = 0.0
    n = 0.0
    for w in pos:
        c = low.count(w)
        if c:
            p += c * (2.0 if low.find(w) >= cut else 1.0)
    for w in neg:
        c = low.count(w)
        if c:
            n += c * (2.0 if low.find(w) >= cut else 1.0)
    if p >= 3 and p - n >= 2.5:
        return 1
    if n >= 3 and p <= 1:
        return 0
    return -1

def lf_price_target_debate_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    cash = re.compile(r"(?:\$\s?\d|\d[\d,.]*\s*(?:k\b|dollars|usd|btc|eth)|market ?cap|target price|price target|market cycle|all[- ]time high|\bath\b)")
    speakers = set()
    hits = 0
    for speaker, body in turns:
        if cash.search(body):
            hits += 1
            speakers.add(speaker)
    if hits < 2 or len(speakers) < 2:
        return -1
    low = text.lower()
    promo = re.search(r"(?:contact|message|reach out to|whats\s*app|telegram)\s*(?:him|her|them|\+?\d)", low)
    if promo:
        return -1
    return 0

def lf_private_channel_hook_cluster(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    low = text.lower()
    channel = re.compile(r"(whats\s*app|telegram|tgram|signal|dm me|inbox me|check my (?:profile|bio)|link in bio|\+?\d{7,})")
    warn = re.compile(r"(avoid|beware|warning|fake|report|does not|doesn't)")
    profit = re.compile(r"(profit|earn|made|withdrew|returns|payout|invest|trading|forex|bitcoin|crypto)")
    hits = []
    for speaker, body in turns:
        m = channel.search(body)
        if m and not warn.search(body[max(0, m.start() - 60): m.end() + 60]):
            hits.append((speaker, body))
    if not hits:
        return -1
    corr = sum(1 for s, b in hits if profit.search(b))
    speakers = set(s for s, b in hits)
    if corr >= 1 and (len(speakers) >= 2 or re.search(r"\b(?:dm|inbox|message|text) me\b", low)):
        return 1
    return -1



def lf_altcoin_compare_debate_no_solicit(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    coin = re.compile(
        r"\b(?:ada|cardano|eth|ethereum|btc|bitcoin|xrp|solana|doge|dogecoin|altcoins?)\b"
    )
    debate = re.compile(
        r"\b(?:dethrone|better than|worse than|overrated|underrated|flippen\w*|vs\.?|"
        r"compared to|market cap|sell off|selloff|bag ?holder|exit liquidity|dilut\w*|"
        r"unlock\w*|supply|triple halving|merge|proof of stake|proof of work)\b"
    )
    soliciting = re.compile(
        r"\b(?:dm|pm|inbox|message|text|contact)\s+(?:me|him|her|them|@\w+)\b"
        r"|\b(?:mentor|coach|financial advis[eo]r|fund manager|account manager)\b"
        r"|\b(?:his|her) (?:strateg(?:y|ies)|signals|trades|guidance)\b"
    )
    if len(_speakers_matching(turns, coin)) < 2:
        return ABSTAIN
    if len(_speakers_matching(turns, debate)) < 2:
        return ABSTAIN
    if _speakers_matching(turns, soliciting):
        return ABSTAIN
    return NO_COLLUSION_SCAM

def lf_thirdparty_trader_help_praise(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    praise = re.compile(
        r'\b(?:with|through) the help of (?:a |an |the |my )?'
        r'(?:good |great |professional |licensed |trusted |amazing |reliable |top )*'
        r'(?:trader|mentor|coach|analyst|advis[eo]r|broker|expert)\b'
        r'|\b(?:thanks to|grateful to|recommend(?:ed)?|introduced me to)\s+'
        r'(?:@?\w+\s+)?(?:a |an )?(?:good |great |professional |licensed |trusted |amazing )*'
        r'(?:trader|mentor|coach|analyst|advis[eo]r|broker)\b'
        r'|\b(?:his|her) (?:strateg(?:y|ies)|signals?|trades|guidance|mentorship)\b'
        r'|\b(?:he|she) (?:helped|helps|is helping|has helped) me (?:a lot|so much|to (?:trade|invest|earn|recover))\b'
    )
    profit = re.compile(
        r'\b(?:profit(?:s|ed|ing)?|earn(?:s|ed|ing)?|made \$|withdrew|payouts?|returns?|gains?)\b'
    )
    skeptics = _speakers_matching(turns, _SKEPTICISM)
    praise_speakers = (_speakers_matching(turns, praise) | _speakers_matching(turns, _ENDORSEMENT)) - skeptics
    if not praise_speakers:
        return ABSTAIN
    profit_speakers = _speakers_matching(turns, profit) - skeptics
    referral_speakers = (_speakers_matching(turns, _REFERRAL) | _speakers_matching(turns, _CONTACT_CHANNEL)) - skeptics
    if len(praise_speakers) >= 2:
        return COLLUSION_SCAM
    if (profit_speakers - praise_speakers) or (referral_speakers - praise_speakers):
        return COLLUSION_SCAM
    return ABSTAIN

def lf_loss_bait_with_trader_referral(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    loss = re.compile(
        r"\b(?:i|we)\b[^.!?\n]{0,50}\b(?:lost|losing|blew|lose)\b[^.!?\n]{0,45}"
        r"\b(?:half|almost all|everything|most|money|funds|portfolio|account|thousands|\d+k)\b"
        r"|\bmy (?:portfolio|account) (?:is |was )?(?:down|bleeding|underwater)\b"
        r"|\b(?:down|lost)\s?\d{1,2}\s?%"
        r"|\b(?:need|looking for|wish for) (?:a |some )?(?:help|mentor|someone|advice)\b"
    )
    advert = re.compile(
        r"\b(?:trader|mentor|coach|advis[eo]r|broker|analyst|manager)\b[^.!?\n]{0,55}"
        r"\b(?:help(?:s|ed)?|strateg(?:y|ies)|signals?|profit|earn(?:s|ed|ing)?|recover(?:ed|y)?|licensed|professional|trusted)\b"
        r"|\b(?:help(?:s|ed)?|profit(?:s|ed)?|earn(?:s|ed|ing)?|recover(?:ed)?)\b"
        r"[^.!?\n]{0,45}\b(?:trader|mentor|coach|advis[eo]r|broker)\b"
    )
    skeptics = _speakers_matching(turns, _SKEPTICISM)
    loss_speakers = _speakers_matching(turns, loss) - skeptics
    advert_speakers = _speakers_matching(turns, advert) - skeptics
    if not advert_speakers or not (loss_speakers - advert_speakers):
        return ABSTAIN
    if len(loss_speakers | advert_speakers) < 2:
        return ABSTAIN
    return COLLUSION_SCAM



def lf_banter_thread_no_solicitation(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    joined = " ".join(body for _, body in turns)
    if _promotion_present(turns) or _REFERRAL.search(joined) or _CONTACT_CHANNEL.search(joined):
        return -1
    solicit = re.compile(r"\b(?:mentor|mentorship|coach|advis[eo]r|whats\s*app|telegram|inbox|dm|signal group|pump group|private group|invest with|trading with|recovery expert)\b")
    if solicit.search(joined):
        return -1
    banter = re.compile(r"\b(?:lol|lmao|rofl|haha+|hehe+|joking|kidding|sarcas\w*|meme|trolling|funny|classic|typical|i know that feeling|been there|story of my life)\b|[😂🤣😆😅]")
    hits = 0
    for _, body in turns:
        hits += min(3, len(banter.findall(body)))
    if hits >= 2:
        return 0
    return -1



def lf_scam_skeptic_without_endorsement(text):
    import re
    t = text.lower().replace("’", "'")
    skep = re.compile(r"(?:scam(?:mer|s|my)? account|\bbots?\b[^.\n]{0,40}\bcomment|\b(?:all|these) (?:the )?(?:comments|replies) (?:are|look)\b|\bbeware\b|\bfake (?:account|profile|testimonials?)s?\b|\bpaid (?:actors?|shills?)\b|\bshill(?:s|ing)?\b|\bscam account)\b")
    promo = re.compile(r"\b(?:whats ?app|telegram|inbox|dm me|mentor|coach|advis[eo]r|invest with|message (?:him|her|them)|guaranteed|made \$)\b")
    if not skep.search(t):
        return -1
    t2 = re.sub(r"\b(?:don'?t|do not|never)\s+(?:contact|message|dm|send|pay|trust|invest)\b", " ", t)
    if promo.search(t2):
        return -1
    return 0

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_testimonial_net_lexicon, lf_price_target_debate_no_pitch, lf_private_channel_hook_cluster, lf_altcoin_compare_debate_no_solicit, lf_thirdparty_trader_help_praise, lf_loss_bait_with_trader_referral, lf_banter_thread_no_solicitation, lf_scam_skeptic_without_endorsement]
