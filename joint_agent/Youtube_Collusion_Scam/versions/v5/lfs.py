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
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    if _promotion_present(turns) or _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    if any(_PERSONAL_RETURN.search(body) for speaker, body in turns):
        return ABSTAIN
    help_profit = re.compile(r'\b(?:what is the best way|how (?:can|do|could|should|would) i|how would you recommend|looking for|need)\b[^.!?\n]{0,90}\b(?:gain|profit|make money|invest|enter the (?:crypto|crypto market)|start)\b')
    cross_border = re.compile(r'\b(?:i am from|i live in)\b[^.!?\n]{0,60}\b(?:profit|dollar|currency|digital currency)\b')
    for speaker, body in turns:
        if help_profit.search(body) or cross_border.search(body):
            return ABSTAIN
    market = re.compile(r'\b(?:bitcoin|btc|eth|ethereum|cardano|ada|crypto|market|price|chart|support|resistance|bull|bear|halving|inflation|interest rates?|liquidity|volume|adoption|regulation|etf|whale|staking|network|upgrade|cycle)\b')
    discourse = re.compile(r'\b(?:i think|maybe|probably|not sure|but|however|actually|agree|disagree|question|anyone know|what do you|why is|how does|in my opinion|imo)\b')
    pitch = re.compile(r'\b(?:guaranteed (?:profit|returns?)|account manager|fund manager|signal group|vip group|mentorship|join my|join our|dm me|message me|contact me|invested with (?:him|her|them)|changed my life|forever indebted|god sent|financial freedom)\b')
    collusion_hint = re.compile(r'\b(?:thanks? for (?:sharing|the recommendation|this info|the tip)|recommend(?:ed|ation)?|get in (?:touch|contact|communication) with|contact(?:ed)? (?:him|her|them)|message (?:him|her|them)|(?:his|her) website|works? with (?:him|her|them)|tried (?:him|her|them)|copy trading|signal group|mentorship|professional trader|fund manager)\b')
    market_speakers = set()
    discourse_speakers = set()
    pitch_hits = 0
    for speaker, body in turns:
        if pitch.search(body) or collusion_hint.search(body):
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
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    warn = re.compile(r'\b(?:warning|beware|avoid|fake|scam(?:s|mer|mers)?|bots?|impersonat\w*|not (?:have|own) (?:a )?(?:whats\s*app|telegram)|do not (?:send|pay|contact))\b')
    solicitation = re.compile(r'\b(?:contact|message|text|dm|pm|inbox|reach out to|get in touch with)\s+(?:me|us)\b|\b(?:join|sign up for|subscribe to)\s+(?:my|our)\s+(?:group|channel|signals?|vip|mentorship)\b|\b(?:account manager|fund manager|signal group|vip group)\b')
    help_to_person = re.compile(r'\b(?:how (?:can|do|could|may|should) i|please|need|looking for|anyone know)\b[^.!?]{0,70}\b(?:get|find|contact|reach|message|dm|text|teach|assistance|help)\b[^.!?]{0,35}\b(?:her|him|them|mentor|coach|advis[eo]r|broker|assistance)\b')
    growth_testimonial = re.compile(r'\b(?:was able to|managed to|able to)\b[^.!?]{0,80}\b(?:grow|growing|make|earn|turn)\b[^.!?]{0,50}\b(?:portfolio|account|btc|bitcoin|investment|capital)\b|\bfrom\s+\d+(?:[.]\d+)?\s*(?:btc|eth|k|[$])?\s*to\s*\d+(?:[.]\d+)?\s*(?:btc|eth|k|[$])?\b[^.!?]{0,60}\b(?:with|using|through|via)\b')
    token_hype = re.compile(r'\b(?:expecting|expected|targeting|to)\s+\d+(?:[.]\d+)?\s*(?:x|%|k|million)|\b\d+\s*x\b|\bnext\s+(?:bitcoin|eth|100x)|\b(?:presale|airdrop|token launch)\b')
    purchase_help = re.compile(r'\b(?:how|where)\b[^.!?]{0,40}\b(?:buy|purchase|get)\b[^.!?]{0,30}\b(?:this|the|that)\s+(?:token|coin|presale)|\btell me how to buy\b|\bsend me the link\b')
    warn_speakers = set()
    promo_speakers = set()
    for speaker, body in turns:
        if warn.search(body):
            warn_speakers.add(speaker)
        if (_ENDORSEMENT.search(body) or _PERSONAL_RETURN.search(body)
                or _REFERRAL.search(body) or solicitation.search(body)
                or growth_testimonial.search(body) or token_hype.search(body)
                or purchase_help.search(body)
                or re.search(r'\b(?:indebted|changed my (?:life|whole life)|life[- ]changing|god sent|legit|trustworthy|reliable)\b', body)):
            promo_speakers.add(speaker)
        if help_to_person.search(body):
            promo_speakers.add(speaker)
        if _SEEK_HELP.search(body) and re.search(r'\b(?:invest|profit|money|portfolio|token|coin|crypto)\b', body):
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



def lf_collusion_solicitation_net_lexicon(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    offer_terms = ['dm', 'message me', 'contact me', 'text me', 'reach out', 'whatsapp', 'telegram', 'signal', 'private', 'join my', 'join our', 'vip', 'signal group', 'mentorship', 'copy trading', 'account manager', 'fund manager', 'professional trader', 'expert trader', 'guaranteed', '100%', 'risk free', 'maximum profit', 'financial freedom', 'special offer', 'selected', 'services', 'results']
    invest_terms = ['crypto', 'bitcoin', 'btc', 'eth', 'trading', 'trade', 'investment', 'invest', 'profit', 'returns', 'portfolio', 'forex', 'binary', 'account', 'coins', 'staking']
    skeptic_terms = ['scam', 'beware', 'warning', 'fake', 'ponzi', 'bot', 'bots', 'not financial advice', 'do your own research', 'risky', 'gambling', 'careful', 'do not trust', 'too good to be true']
    offer = re.compile('|'.join(re.escape(t) for t in sorted(offer_terms, key=len, reverse=True)))
    invest = re.compile('|'.join(re.escape(t) for t in sorted(invest_terms, key=len, reverse=True)))
    skeptic = re.compile('|'.join(re.escape(t) for t in sorted(skeptic_terms, key=len, reverse=True)))
    offer_speakers = set()
    invest_speakers = set()
    skeptic_speakers = set()
    for speaker, body in turns:
        if skeptic.search(body):
            skeptic_speakers.add(speaker)
            continue
        o = len(offer.findall(body))
        i = len(invest.findall(body))
        if o >= 1 and i >= 1:
            offer_speakers.add(speaker)
        if i >= 1:
            invest_speakers.add(speaker)
    if not offer_speakers:
        return ABSTAIN
    if skeptic_speakers and len(offer_speakers) <= len(skeptic_speakers):
        return ABSTAIN
    if invest_speakers - offer_speakers or len(offer_speakers) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_collusion_testimonial_net_lexicon(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    pos_terms = ['thanks for sharing', 'recommend', 'recommended', 'introduced', 'mentor', 'coach', 'expert', 'professional trader', 'fund manager', 'account manager', 'copy trading', 'signal group', 'mentorship', 'guaranteed', 'profit', 'returns', 'payout', 'withdrew', 'financial freedom', 'changed my life', 'god sent', 'best decision', 'trustworthy', 'legit', 'accurate', 'results', 'services', 'invested with', 'traded with', 'contact her', 'contact him', 'message her', 'message him', 'get in touch', 'whatsapp', 'telegram', 'dm me', 'private']
    neg_terms = ['scam', 'beware', 'warning', 'fake', 'ponzi', 'bot', 'bots', 'not financial advice', 'do your own research', 'risky', 'gambling', 'careful', 'do not trust', 'too good to be true', 'lose money', 'lost money', 'losing money', 'market crash', 'bear market', 'high risk']
    pos = re.compile('|'.join(re.escape(t) for t in pos_terms))
    neg = re.compile('|'.join(re.escape(t) for t in neg_terms))
    promo_speakers = set()
    contact_speakers = set()
    return_speakers = set()
    total_pos = 0
    total_neg = 0
    for speaker, body in turns:
        p = len(pos.findall(body))
        n = len(neg.findall(body))
        total_pos += p
        total_neg += n
        if p >= 2 and p > n:
            promo_speakers.add(speaker)
        if re.search(r'\b(?:contact|message|text|reach\s+out|get\s+in\s+touch|dm|whatsapp|telegram|signal)\b', body):
            contact_speakers.add(speaker)
        if re.search(r'\b(?:profit|returns?|payout|withdrew|earned|accumulated|made\s+\$|made\s+\d)\b', body):
            return_speakers.add(speaker)
    if len(promo_speakers) >= 2 and (contact_speakers or return_speakers) and total_pos >= 4 and total_pos > total_neg + 1:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_obfuscated_investment_contact(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    channel = re.compile(r'(?:\bw\s*h\s*a\s*t\s*s\s*a\s*p\s*p|\bt\s*e\s*l\s*e\s*g\s*r\s*a\s*m|\bs\s*i\s*g\s*n\s*a\s*l)\b')
    handle = re.compile(r'@[a-z0-9_]{3,}|\b(?:dm|message|contact|text|reach\s+out\s+to)\s+(?:me\s+)?(?:on\s+)?(?:whatsapp|telegram|signal|instagram|facebook)\b')
    digits = re.compile(r'(?:\+?\d[\d\s\-]{6,}\d)')
    invest = re.compile(r'\b(?:crypto|bitcoin|btc|eth|trading|trade|investment|invest|profit|returns?|forex|binary|account|portfolio|signal|mentor|fund\s+manager)\b')
    offer = re.compile(r'\b(?:services?|results?|guaranteed|100%|mentorship|signals?|copy\s+trading|account\s+manager|dm|contact|message|join|selected|special\s+offer)\b')
    contact_speakers = set()
    invest_speakers = set()
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        if (channel.search(body) and (digits.search(body) or handle.search(body))) or (handle.search(body) and digits.search(body)):
            contact_speakers.add(speaker)
        if invest.search(body):
            invest_speakers.add(speaker)
    if contact_speakers and invest_speakers and (offer.search(text) or (contact_speakers - invest_speakers)):
        return COLLUSION_SCAM
    return ABSTAIN



def lf_wallet_staking_support_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    if _promotion_present(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    guard = re.compile(r'\b(?:mentor|coach|advis[eo]r|fund manager|account manager|signal group|vip group|invested with|trading with|made over|withdrew|profit|returns?)\b')
    for speaker, body in turns:
        if guard.search(body):
            return ABSTAIN
    support = re.compile(r'\b(?:wallet|staking|stake|staked|epoch|daedalus|ledger|trezor|exchange|binance|coinbase|kraken|voyager|verify|verification|waitlist|sync|syncing|seed phrase|withdraw|deposit|transfer|fees?|network|approve|approval)\b')
    question = re.compile(r'\b(?:how|what|why|when|where|can i|should i|do i|does|is it|anyone|thanks|thank you|yes|no|right)\b')
    support_speakers = {s for s, b in turns if support.search(b)}
    question_speakers = {s for s, b in turns if question.search(b)}
    if len(support_speakers) >= 2 and len(question_speakers) >= 1:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_private_channel_testimonial_chain(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    channel = re.compile(r'\b(?:telegram|whats\s*app|signal)\b')
    testimony = re.compile(r'\b(?:never thought (?:this|it) was real|until i met|made (?:everything|it) (?:easy|simple)|helped me (?:get back|recover)|thanks to (?:him|her|them)|100\s*% guaranteed|services? are|direct message for (?:more )?(?:investment|trading)|investment guides?|dm (?:him|her|them|me)|satisfied clients?)\b')
    invest = re.compile(r'\b(?:crypto|bitcoin|btc|eth|investment|invest|profit|trading|trade|portfolio|coins?|funds?|money)\b')
    ch_speakers = set()
    test_speakers = set()
    ch_hits = 0
    test_hits = 0
    inv_hits = 0
    for speaker, body in turns:
        if channel.search(speaker) or channel.search(body):
            ch_speakers.add(speaker)
            ch_hits += 1
        if testimony.search(body):
            test_speakers.add(speaker)
            test_hits += 1
        if invest.search(body):
            inv_hits += 1
    if ch_hits and test_hits and inv_hits and len(ch_speakers | test_speakers) >= 2:
        return COLLUSION_SCAM
    if ch_hits >= 2 and test_hits >= 1:
        return COLLUSION_SCAM
    return ABSTAIN



def lf_fiat_gold_value_debate_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    if _promotion_present(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    if any(_PERSONAL_RETURN.search(body) for _, body in turns):
        return ABSTAIN
    pitch = re.compile(r'\b(?:grow(?:ing)? (?:my|the) portfolio|able to (?:grow|make|earn)|from\s+\d+(?:[.]\d+)?\s*btc\s+to\s+\d+(?:[.]\d+)?\s*btc|with\s+(?:[a-z][a-z.-]*\s+){0,3}strategy|within\s+\d+\s+weeks|account manager|fund manager|signal group|vip group|mentorship|guaranteed (?:profit|returns?)|invest with (?:him|her|them)|contact (?:him|her|them)|message (?:him|her|them)|dm me|message me|contact me)\b')
    if any(pitch.search(body) for _, body in turns):
        return ABSTAIN
    topic = re.compile(r'\b(?:dollar|fiat|gold|silver|bitcoin|btc|currency|inflation|backed|value|faith|religion|belief|store of value|hedge)\b')
    debate = re.compile(r'\b(?:i think|imo|maybe|actually|but|however|agree|disagree|by definition|based on|what do you|why|because|not true|exactly)\b')
    topic_speakers = set()
    debate_hits = 0
    for speaker, body in turns:
        if topic.search(body):
            topic_speakers.add(speaker)
        debate_hits += len(debate.findall(body))
    if len(topic_speakers) >= 2 and debate_hits >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_casual_price_banter_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    if _promotion_present(turns) or _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    if any(_PERSONAL_RETURN.search(body) for _, body in turns):
        return ABSTAIN
    pitch = re.compile(r'\b(?:grow(?:ing)? (?:my|the) portfolio|able to (?:grow|make|earn)|from\s+\d+(?:[.]\d+)?\s*btc\s+to\s+\d+(?:[.]\d+)?\s*btc|with\s+(?:[a-z][a-z.-]*\s+){0,3}strategy|within\s+\d+\s+weeks|account manager|fund manager|signal group|vip group|mentorship|guaranteed (?:profit|returns?)|invest with (?:him|her|them)|contact (?:him|her|them)|message (?:him|her|them)|dm me|message me|contact me)\b')
    if any(pitch.search(body) for _, body in turns):
        return ABSTAIN
    inquiry = re.compile(
        r'\b(?:what|how|where|do you|can you|could you|please|need|looking for)'
        r'[^.!?]{0,60}\b(?:profit|gain|earn|returns?|invest|trade|start|work|do it|help)\b',
        re.IGNORECASE
    )
    if any(inquiry.search(body) for _, body in turns):
        return ABSTAIN
    guard = re.compile(
        r'\b(?:help|explain|show me|teach me|guide me|please someone|someone should|'
        r'lost|lose|loss|losing|scammed|scam|scammer|warning|beware|fake|bot|'
        r'opportunity|introduce|something (?:bigger|better)|let.?s discuss|'
        r'dm|message me|contact me|reach out|private|vip|signal|mentor|coach|advis[eo]r|'
        r'my advice|these comments|comments above|people know)\b',
        re.IGNORECASE
    )
    if any(guard.search(body) for _, body in turns):
        return ABSTAIN
    asset = re.compile(r'\b(?:bitcoin|btc|eth|ethereum|cardano|ada|xrp|solana|doge|altcoin|crypto|market|price|chart|support|resistance|bull|bear|halving|inflation|liquidity|volume|token)\b')
    casual = re.compile(r'\b(?:bro|dude|lol|haha|maybe|probably|i think|imo|not sure|agree|disagree|actually|but|however|right|same|true|exactly|anyone|what do you|why is|how does|said|saying|watch)\b')
    asset_speakers = set()
    casual_hits = 0
    question_marks = 0
    for speaker, body in turns:
        if asset.search(body):
            asset_speakers.add(speaker)
        casual_hits += len(casual.findall(body))
        question_marks += body.count('?')
    if question_marks >= 2 and casual_hits < 4:
        return ABSTAIN
    if len(asset_speakers) >= 2 and casual_hits >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_portfolio_growth_strategy_testimonial(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    able = re.compile(r'\b(?:was able to|managed to|able to)\b[^.!?]{0,80}\b(?:grow|growing|make|earn|turn)\b[^.!?]{0,50}\b(?:portfolio|account|btc|bitcoin|investment|capital)\b')
    numeric = re.compile(r'\b(?:from\s+\d+(?:[.]\d+)?\s*(?:btc|eth|k|[$])?\s*to\s*\d+(?:[.]\d+)?\s*(?:btc|eth|k|[$])?|\d+(?:[.]\d+)?\s*(?:btc|eth|k|[$])\b)')
    strategy = re.compile(r'\b(?:with|using|through|via)\s+(?:[a-z][a-z.-]*\s+){0,4}(?:strategy|signals?|mentor|coach|advisor|adviser|manager|program|system)\b|\bwithin\s+\d+\s+(?:days?|weeks?|months?)\b')
    gains = re.compile(r'\b(?:grew|grow|growing|made|earned|turned|profit|returns?|payouts?|withdrew)\b')
    for _, body in turns:
        if able.search(body) and (numeric.search(body) or strategy.search(body)):
            return COLLUSION_SCAM
        if numeric.search(body) and strategy.search(body) and gains.search(body):
            return COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_organic_market_debate_lexicon, lf_gratitude_profit_testimonial_chain, lf_currency_crisis_profit_seeker, lf_community_scam_warning_no_endorsement, lf_video_critique_feedback_no_pitch, lf_collusion_solicitation_net_lexicon, lf_collusion_testimonial_net_lexicon, lf_obfuscated_investment_contact, lf_wallet_staking_support_no_pitch, lf_private_channel_testimonial_chain, lf_fiat_gold_value_debate_no_pitch, lf_casual_price_banter_no_pitch, lf_portfolio_growth_strategy_testimonial]
