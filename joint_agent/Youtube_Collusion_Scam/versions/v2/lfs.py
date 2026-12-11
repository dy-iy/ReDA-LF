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




def lf_organic_market_debate_lexicon(text):
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    market = re.compile(r"\b(?:bitcoin|btc|eth|ethereum|cardano|ada|crypto|market|price|chart|support|resistance|bull|bear|halving|inflation|interest rates?|liquidity|volume|adoption|regulation|etf|whale|staking|network|upgrade|cycle)\b")
    discourse = re.compile(r"\b(?:i think|maybe|probably|not sure|but|however|actually|agree|disagree|question|anyone know|what do you|why is|how does|in my opinion|imo)\b")
    pitch = re.compile(r"\b(?:guaranteed (?:profit|returns?)|account manager|fund manager|signal group|vip group|mentorship|join my|join our|dm me|message me|contact me|invested with (?:him|her|them)|changed my life|forever indebted|god sent|financial freedom)\b")
    market_speakers = set()
    discourse_speakers = set()
    pitch_hits = 0
    for speaker, body in turns:
        if pitch.search(body):
            pitch_hits += 1
        if market.search(body):
            market_speakers.add(speaker)
            if discourse.search(body):
                discourse_speakers.add(speaker)
    if pitch_hits == 0 and len(market_speakers) >= 2 and (len(discourse_speakers) >= 1 or len(turns) >= 4):
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_gratitude_profit_testimonial_chain(text):
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    low = text.casefold()
    gratitude = re.compile(r"\b(?:forever (?:indebted|grateful|thankful)|in[- ]?depted|changed my (?:life|whole life)|life[- ]changing|god sent|bless(?:ed|ing)?|continue to preach|can't thank|recommend(?:ed)? (?:her|him|them)|best (?:trader|mentor|broker|expert)|legit|trustworthy|reliable|her strategies|his strategies)\b")
    money = re.compile(r"\b(?:made|earned|withdrew|withdrawn|received|got|grew|profit(?:s|ed)?|returns?|payouts?|earnings?)\b[^.!?\n]{0,55}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k|%|usd|dollars?|btc|eth)?)")
    invest = re.compile(r"\b(?:trad(?:e|ing|er)|invest(?:ed|ing|ment)|broker|mentor|coach|advis[eo]r|account manager|strateg(?:y|ies)|crypto|forex|stock|bitcoin|btc)\b")
    positive_speakers = set()
    money_speakers = set()
    for speaker, body in turns:
        if gratitude.search(body):
            positive_speakers.add(speaker)
        if money.search(body):
            money_speakers.add(speaker)
    if invest.search(low):
        if (positive_speakers and money_speakers) or len(positive_speakers) >= 2:
            return COLLUSION_SCAM
    return ABSTAIN

def lf_currency_crisis_profit_seeker(text):
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    currency_pain = re.compile(r"\b(?:my country|local currency|national currency|currency (?:is|has|keeps) (?:devalu\w*|collaps\w*|fall\w*|drop\w*)|dollar (?:is|costs) \d+(?:\.\d+)? times|inflation (?:is|has) (?:high|risen|eaten))\b")
    seek_profit = re.compile(r"\b(?:good profit|make profit|profitable|invest(?:ing)? in (?:digital currency|crypto|bitcoin)|digital currency|crypto)\b")
    praise = re.compile(r"\b(?:best in the market|very reliable|highly reliable|analysis (?:is|are) accurate|does not fail|never fails|recommend(?:ed)? (?:her|him|them)|legit|trustworthy)\b")
    pain_speakers = set()
    praise_speakers = set()
    for speaker, body in turns:
        if currency_pain.search(body):
            pain_speakers.add(speaker)
        if seek_profit.search(body) and re.search(r"\b(?:profit|invest|make|good)\b", body):
            pain_speakers.add(speaker)
        if praise.search(body):
            praise_speakers.add(speaker)
    if pain_speakers and praise_speakers and len(pain_speakers | praise_speakers) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_community_scam_warning_no_endorsement(text):
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    warn = re.compile(r"\b(?:warning|beware|avoid|fake|scam(?:s|mer|mers)?|bots?|impersonat\w*|not (?:have|own) (?:a )?(?:whats\s*app|telegram)|do not (?:send|pay|contact)|don't (?:send|pay|contact))\b")
    solicitation = re.compile(r"\b(?:contact|message|text|dm|pm|inbox|reach out to|get in touch with)\s+(?:me|us)\b|\b(?:join|sign up for|subscribe to)\s+(?:my|our)\s+(?:group|channel|signals?|vip|mentorship)\b|\b(?:account manager|fund manager|signal group|vip group)\b")
    help_to_person = re.compile(r"\b(?:how (?:can|do|could|may|should) i|please|need|looking for|anyone know)\b[^.!?\n]{0,70}\b(?:get|find|contact|reach|message|dm|text|teach|assistance|help)\b[^.!?\n]{0,35}\b(?:her|him|them|mentor|coach|advis[eo]r|broker|assistance)\b")
    warn_speakers = set()
    promo_speakers = set()
    for speaker, body in turns:
        if warn.search(body):
            warn_speakers.add(speaker)
        if (_ENDORSEMENT.search(body) or _PERSONAL_RETURN.search(body)
                or _REFERRAL.search(body) or solicitation.search(body)
                or re.search(r"\b(?:indebted|changed my (?:life|whole life)|life[- ]changing|god sent|legit|trustworthy|reliable)\b", body)):
            promo_speakers.add(speaker)
        if help_to_person.search(body) or _SEEK_HELP.search(body):
            promo_speakers.add(speaker)
    if warn_speakers and not promo_speakers:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_video_critique_feedback_no_pitch(text):
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    critique = re.compile(r"\b(?:clickbait|thumbnail|headline|title|fud|misleading|omitting|half the facts|cheap|low rent|agitation|agenda|sensational|exaggerat\w*|fear[- ]monger\w*|feedback|your video|this video|video title)\b")
    pitch = re.compile(r"\b(?:guaranteed (?:profit|returns?)|account manager|fund manager|signal group|vip group|mentorship|join my|join our|dm me|message me|contact me|invested with (?:him|her|them)|changed my life|forever indebted|god sent|withdrew)\b")
    critique_speakers = set()
    promo_speakers = set()
    for speaker, body in turns:
        if critique.search(body):
            critique_speakers.add(speaker)
        if pitch.search(body) or _ENDORSEMENT.search(body) or _PERSONAL_RETURN.search(body) or _REFERRAL.search(body):
            promo_speakers.add(speaker)
    if len(critique_speakers) >= 2 and not promo_speakers:
        return NO_COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_organic_market_debate_lexicon, lf_gratitude_profit_testimonial_chain, lf_currency_crisis_profit_seeker, lf_community_scam_warning_no_endorsement, lf_video_critique_feedback_no_pitch]
