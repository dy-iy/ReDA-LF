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

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_testimonial_lexicon_balance, lf_antiscam_warning_block, lf_asset_technical_debate, lf_struggle_helper_testimony, lf_title_thumbnail_critique]
