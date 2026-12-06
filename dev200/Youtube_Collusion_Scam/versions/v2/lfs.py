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

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_guided_profit_referral_chain, lf_impersonation_warning_zero, lf_skeptic_to_profit_reinvest_chain, lf_technical_market_debate_zero]
