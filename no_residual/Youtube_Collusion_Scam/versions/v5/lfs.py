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
    speakers = {speaker for speaker, _body in turns}
    if len(turns) > 6 or len(speakers) > 4:
        return ABSTAIN
    if _promotion_present(turns) or _speakers_matching(turns, _SEEK_HELP):
        return ABSTAIN
    market_speakers = _speakers_matching(turns, _MARKET_TOPIC)
    decision_speakers = _speakers_matching(turns, _INVESTMENT_DECISION)
    if market_speakers and (len(market_speakers) >= 2 or decision_speakers - market_speakers):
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
    stealth = re.compile(
        r"\b(?:changed my life|change(?:d)? (?:my|our) life|significant impact|"
        r"preach about (?:your|her|his) name|never thought (?:this|it) was real until i met|"
        r"in[- ]?debt(?:ed)?|in[- ]?dept(?:ed)?|testif(?:y|ied)|"
        r"(?:send|dm|direct message|message me|inbox me)[^.!?\n]{0,55}"
        r"(?:invest|trading|crypto|guide|mentor|signal|profit|return))\b|"
        r"\b(?:whats\s*app|telegram|instagram|signal)\b"
    )
    for speaker, body in turns:
        if stealth.search(speaker + " " + body):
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



def lf_lex_profit_praise_vs_skeptic(text):
    import re
    turns = _turns(text)
    if not turns:
        turns = [("_", text.casefold())]
    pos = re.compile(
        r"\b(?:profits?|profitab\w+|payouts?|withdrew|withdrawn|earned|huge|amazing|"
        r"wonderful|legit|trustworthy|genuine|reliable|expert|professional|god\s*bless|"
        r"grateful|thank(?:s|ful)?|testimon\w*|recommend\w*|top\s*notch|good\s+skills|"
        r"changed\s+my\s+life|financial\s+freedom|best\s+decision|made\s+\$|"
        r"successful\s+withdrawal)\b")
    neg = re.compile(
        r"\b(?:scams?|scammers?|bots?|fake|fraud|beware|warning|ponzi|shill\w*|stole|"
        r"stolen|liar|avoid|do\s+not\s+send|don't\s+send|red\s+flag|"
        r"too\s+good\s+to\s+be\s+true|gambling|lost|losing)\b")
    n = len(turns)
    pos_score = 0.0
    neg_score = 0.0
    pos_speakers = set()
    for i, (sp, body) in enumerate(turns):
        weight = 2.0 if i >= 0.65 * n else 1.0
        p = len(pos.findall(body))
        q = len(neg.findall(body))
        pos_score += weight * p
        neg_score += weight * q
        if p >= 2 and p > q:
            pos_speakers.add(sp)
    money = re.search(r"[$\u20ac\u00a3]\s?\d|\b\d{2,}k\b|\bprofit", text, re.I)
    person = re.search(
        r"\b(?:mentor|broker|trader|expert|advis[eo]r|account\s+manager|mrs?\.?\s+[a-z]+|mr\.?\s+[a-z]+)\b",
        text, re.I)
    if pos_score >= 5 and pos_score > 2 * neg_score and len(pos_speakers) >= 2 and money and person:
        return 1
    return -1

def lf_multi_speaker_profit_claims(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    claim = re.compile(
        r"\b(?:made|earned|withdrew|withdrawn|gained|profited|got\s+paid)\b"
        r"[^.!?\n]{0,45}(?:[$\u20ac\u00a3]\s?\d|\d[\d,.]*\s*(?:k\b|usd|dollars|grand|btc))")
    speakers = set()
    for sp, body in turns:
        if _SKEPTICISM.search(body):
            continue
        if claim.search(body) or _PERSONAL_RETURN.search(body):
            speakers.add(sp)
    money = len(re.findall(r"[$\u20ac\u00a3]\s?\d[\d,.]*|\b\d{2,}(?:\.\d+)?k\b", text))
    if len(speakers) >= 2 and money >= 2:
        return 1
    return -1

def lf_lex_devotion_vs_warning(text):
    import re
    turns = _turns(text)
    if not turns:
        turns = [("_", text.casefold())]
    devo = re.compile(
        r"\b(?:testif(?:y|ied)|vouch(?:ed)?|never\s+fail\w*|keeps?\s+me\s+(?:happy|safe|profitable)|"
        r"amazing\s+(?:woman|man|lady|person|trader)|good\s+skills|top\s*notch|"
        r"the\s+(?:best|lady|woman|man)\s+(?:i|for|ever)|changed\s+my\s+life|"
        r"financial\s+freedom|god\s*bless\s+(?:her|him|you)|highly\s+recommend\w*|"
        r"(?:she|he)\s+(?:is|'s)\s+(?:so\s+)?(?:legit|genuine|trustworthy|reliable|real)|"
        r"payout\s+(?:was|is)\s+(?:successful|instant)|withdrawal\s+(?:was\s+)?successful)\b")
    warn = re.compile(
        r"\b(?:scams?|scammers?|bots?|fake|fraud|beware|warning|ponzi|shill\w*|stole|"
        r"stolen|avoid|red\s+flag|too\s+good\s+to\s+be\s+true|do\s+not\s+(?:send|pay|trust)|"
        r"don't\s+(?:send|pay|trust))\b")
    n = len(turns)
    d_score = 0.0
    w_score = 0.0
    sp_hits = 0
    for i, (sp, body) in enumerate(turns):
        weight = 2.0 if i >= 0.65 * n else 1.0
        a = len(devo.findall(body))
        b = len(warn.findall(body))
        d_score += weight * a
        w_score += weight * b
        if a >= 1 and a > b:
            sp_hits += 1
    if sp_hits >= 2 and d_score >= 3 and d_score > 2 * w_score:
        return 1
    return -1



def lf_lex_broker_trust_consensus(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    praise = re.compile(r"\b(?:legit|trustworthy|genuine|reliable|honest|real deal|god[- ]sent|blessing|angel|the best|amazing|professional|expert|kind|patient|humble|down[- ]to[- ]earth|knows (?:her|his) stuff|highly recommend)\b", re.I)
    accuse = re.compile(r"\b(?:scam|scammer|fake|fraud|bot|shill|paid actor|liar|thief|stole|stolen|ponzi|scheme|beware|warning|don'?t trust)\b", re.I)
    context = re.compile(r"\b(?:mrs?|ms|dr)\.?\s+[a-z][a-z'-]{2,}\b|\b(?:her|him|them|broker|trader|mentor|coach|advis[eo]r)\b", re.I)
    commercial = re.compile(r"\b(?:invest(?:ed|ing)? with|trad(?:e|ed|ing) with|beneficiary|contact (?:her|him|them)|message (?:her|him|them)|reach out to (?:her|him|them)|whatsapp|telegram|dm (?:her|him|them))\b", re.I)
    if not any(commercial.search(body) for _, body in turns):
        return -1
    praise_speakers = set()
    praise_n = 0
    accuse_n = 0
    for speaker, body in turns:
        p = len(praise.findall(body))
        a = len(accuse.findall(body))
        if p and context.search(body) and not accuse.search(body):
            praise_speakers.add(speaker)
            praise_n += p
        accuse_n += a
    if len(praise_speakers) >= 2 and praise_n >= 3 and accuse_n <= 1:
        return 1
    return -1

def lf_seeker_to_named_broker_chain(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    seek = re.compile(r"\b(?:can (?:anyone|someone|somebody)|does anyone know|who (?:is|knows)|how (?:can|do|do i) (?:i )?(?:contact|reach|find|get in touch|start)|(?:any|some) (?:recommendation|recommendations|advice) (?:on|for)|looking for (?:a |an )?(?:mentor|coach|broker|trader|adviser|advisor)|need (?:a |an )?(?:mentor|coach|broker|trader|adviser|advisor))\b", re.I)
    endorse = re.compile(r"\b(?:she|he|they)(?:'s| is| are)? (?:really |so |very )?(?:legit|trustworthy|genuine|reliable|honest|the best|a pro|professional|god[- ]sent|a blessing)\b|\b(?:legit|trustworthy|genuine|reliable|honest) (?:and|&) (?:kind|patient|professional|reliable)\b", re.I)
    named = re.compile(r"\b(?:mrs?|ms|dr)\.?\s+[a-z][a-z'-]{2,}\b|\b(?:her|him|them)\b", re.I)
    seek_sp = {s for s, b in turns if seek.search(b)}
    endorse_sp = {s for s, b in turns if endorse.search(b) and (named.search(b) or _ADVISER.search(b))}
    contact_sp = {s for s, b in turns if _REFERRAL.search(b) or _CONTACT_CHANNEL.search(b) or re.search(r"\b(?:dm|inbox|text|message|whatsapp|telegram)\b", b, re.I)}
    other = endorse_sp | contact_sp
    if seek_sp and other and len(other - seek_sp) >= 1:
        return 1
    return -1

def lf_lex_skeptic_majority_thread(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    skeptic = re.compile(r"\b(?:scam|scammer|bots?|fake|shill|paid (?:actor|commenter|shill)|fraud|liar|lying|ponzi|scheme|bullshit|nonsense|cult|clown|idiot|moron|delusional|beware|warning|don'?t fall for|too good to be true|get a real job|reported|blocked)\b", re.I)
    promo = re.compile(r"\b(?:contact|message|text|reach out|whatsapp|telegram|dm me|inbox me|invested with|made (?:a lot|so much|profit)|withdrew|financial freedom|legit|trustworthy|god sent|changed my life)\b", re.I)
    sk_sp = set()
    promo_sp = set()
    sk_n = 0
    for speaker, body in turns:
        s = len(skeptic.findall(body))
        p = len(promo.findall(body))
        if s > p:
            sk_sp.add(speaker)
            sk_n += s
        if p > s:
            promo_sp.add(speaker)
    if len(sk_sp) < 2 or sk_n < 3:
        return -1
    if promo_sp or _promotion_present(turns):
        return -1
    return 0

def lf_price_banter_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    ticker = re.compile(r"\b(?:btc|bitcoin|eth|ethereum|ada|cardano|sol|solana|xrp|doge|shib|matic|polkadot|dot|bnb|ltc|link|avax)\b", re.I)
    price = re.compile(r"(?:[$€£]\s?\d[\d,.]*(?:\s?k)?|\b\d[\d,.]*\s?(?:%|x|dollars?|usd|cents?)\b|\b(?:ath|all[- ]time high|support|resistance|price target|bull run|bear market|market cap|halving|altseason|cycle)\b)", re.I)
    pitch = re.compile(r"\b(?:contact|message|text|reach out|whatsapp|telegram|dm|inbox|mentor|coach|broker|adviser|advisor|invested with|withdrew|financial freedom|legit|trustworthy|god sent|changed my life|recommend(?:ed)? (?:him|her|them))\b", re.I)
    ticker_sp = set()
    price_n = 0
    for speaker, body in turns:
        if ticker.search(body) or price.search(body):
            ticker_sp.add(speaker)
            price_n += len(price.findall(body))
    if len(ticker_sp) >= 2 and price_n >= 3 and not any(pitch.search(body) for _, body in turns):
        return 0
    return -1



def lf_multiple_seekers_same_mentor(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    contact = re.compile(r"\b(?:contact|reach|message|text|connect|link|dm|whats\s*app|telegram|number|email|add)\b")
    person = re.compile(r"\b(?:her|him|them|she|he|mentor|coach|expert|advis[eo]r|trader|manager|mrs|miss)\b")
    ask_help = re.compile(r"\b(?:help me|teach me|guide me|mentor me|i need (?:a |some )?(?:mentor|expert|help|assistance|someone|guidance)|can someone (?:help|teach|guide|recommend|tell)|please (?:help|tell|can)|anyone (?:know|with|have|here)|how (?:can|do|would) i (?:start|begin|invest|trade|get|reach|contact|join))\b")
    seekers = set()
    experts = set()
    skeptics = set()
    for speaker, body in turns:
        if (contact.search(body) and person.search(body)) or ask_help.search(body):
            seekers.add(speaker)
        if person.search(body):
            experts.add(speaker)
        if _SKEPTICISM.search(body):
            skeptics.add(speaker)
    if len(seekers) < 2:
        return -1
    if not (experts - seekers):
        return -1
    if len(skeptics) >= len(seekers):
        return -1
    return 1

def lf_mrs_named_mentor_thread(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    honorific = re.compile(r"\b(?:mrs|miss|ms|mama|momma)\.?\s+[a-z][a-z'\-]{2,}")
    praise = re.compile(r"\b(?:legit|genuine|trustworthy|god\s*bless|grateful|indebted|helped|her (?:strategies|guidance|signals|mentorship|help|trades)|payouts?|profits?|withdrew)\b")
    mentors = {}
    praise_speakers = set()
    skeptic_speakers = set()
    for speaker, body in turns:
        names = set(m.group(0) for m in honorific.finditer(body))
        if names and praise.search(body):
            for n in names:
                mentors.setdefault(n, set()).add(speaker)
        if praise.search(body):
            praise_speakers.add(speaker)
        if _SKEPTICISM.search(body):
            skeptic_speakers.add(speaker)
    if not mentors:
        return -1
    if max(len(v) for v in mentors.values()) < 2:
        return -1
    if len(skeptic_speakers) >= len(praise_speakers):
        return -1
    return 1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_short_benign_conversation, lf_impersonation_warning_thread, lf_lex_banter_vs_pitch, lf_gratitude_chain_multispeaker, lf_lex_profit_praise_vs_skeptic, lf_multi_speaker_profit_claims, lf_lex_devotion_vs_warning, lf_lex_broker_trust_consensus, lf_seeker_to_named_broker_chain, lf_lex_skeptic_majority_thread, lf_price_banter_no_pitch, lf_multiple_seekers_same_mentor, lf_mrs_named_mentor_thread]
