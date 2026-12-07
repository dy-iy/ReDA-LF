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
    if _promotion_present(turns):
        return ABSTAIN
    if (_speakers_matching(turns, _SEEK_HELP) or
        _speakers_matching(turns, _ADVISER) or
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




def lf_short_benign_conversation(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or len(text) > 1500:
        return ABSTAIN
    if _promotion_present(turns):
        return ABSTAIN
    if _speakers_matching(turns, _SEEK_HELP):
        return ABSTAIN
    low = text.lower()
    if not re.search(r"\b(?:crypto|bitcoin|btc|eth|ethereum|cardano|ada|xrp|blockchain|altcoin|token|market|price|invest|trading|stock|chart)\b", low):
        return ABSTAIN
    return NO_COLLUSION_SCAM

def lf_impersonation_warning_thread(text):
    import re
    low = text.lower()
    warn = re.search(r"(?:avoid|beware of|watch out for|don't trust|do not trust|stay away from)[^.\n]{0,70}(?:fake|scam|impersonat\w*|copycat)", low)
    if not warn:
        warn = re.search(r"(?:does not|doesn't|do not|don't) have (?:a |any )?(?:whats\s?app|telegram|cash\s?app)", low)
    if not warn:
        warn = re.search(r"\b(?:fake|impersonat\w*|copycat)\b[^.\n]{0,45}\b(?:accounts?|profiles?|pages?|scammers?|bots?)\b", low)
    if not warn:
        return ABSTAIN
    turns = _turns(text)
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL):
        return ABSTAIN
    if _speakers_matching(turns, _SEEK_HELP):
        return ABSTAIN
    return NO_COLLUSION_SCAM

def lf_lex_banter_vs_pitch(text):
    import re
    low = text.casefold()
    tail = int(len(low) * 0.65)
    banter = ["lol", "lmao", "haha", "hehe", "joke", "joking", "funny", "meme", "clickbait", "great video", "love the content", "thanks for the video", "appreciate", "agree", "good point", "well said", "spot on", "nfa", "not financial advice", "hodl", "buy the dip", "support level", "resistance", "bull run", "bear market", "halving", "chart", "inflation", "interest rate", "recession", "liquidity", "price action", "all time high"]
    pitch = ["changed my life", "forever indebted", "god bless", "reach out to", "contact him", "contact her", "message him", "message her", "invested with", "trading with", "account manager", "guaranteed", "passive income", "weekly trade", "signal group", "private group", "mentor", "coach", "broker", "whatsapp", "telegram", "dm me", "inbox me", "profited", "withdrew", "payout"]
    pos = 0
    neg = 0
    for phrase in banter:
        for m in re.finditer(re.escape(phrase), low):
            pos += 2 if m.start() >= tail else 1
    for phrase in pitch:
        for m in re.finditer(re.escape(phrase), low):
            neg += 2 if m.start() >= tail else 1
    if pos >= 3 and pos >= 4 * neg:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_gratitude_chain_multispeaker(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    low = text.casefold()
    if not re.search(r"\b(?:profit|profits|invest\w*|trad(?:e|ing|er)|withdraw\w*|payout\w*|crypto|bitcoin|btc|forex|broker|account|portfolio)\b", low):
        return ABSTAIN
    grat = re.compile(r"\b(?:changed my life|forever (?:indebted|grateful)|god ?bless|you(?:'ve| have) (?:changed|saved|helped)|i(?:'m| am) (?:so |very |really )?grateful|can never thank you enough|i owe you|life ?saving|best (?:decision|thing) i ever)\b")
    speakers = set()
    for sp, body in turns:
        if grat.search(body) and not _SKEPTICISM.search(body):
            speakers.add(sp)
    if len(speakers) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_short_benign_conversation, lf_impersonation_warning_thread, lf_lex_banter_vs_pitch, lf_gratitude_chain_multispeaker]
