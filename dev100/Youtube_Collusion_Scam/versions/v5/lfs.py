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





def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_profit_testimony_polarity(text):
    import re
    turns = _turns(text)
    if turns:
        body = " ".join(b for s, b in turns)
    else:
        body = text.casefold()
    if len(body) < 150:
        return ABSTAIN
    pos = ["mentor", "mentorship", "coach", "tutor", "guidance", "expert", "professional",
           "accurate", "reliable", "legit", "trustworthy", "genuine", "profit", "profits",
           "withdrawal", "withdrew", "payout", "payouts", "earnings", "testimony",
           "testimonies", "benefited", "benefit", "recommend", "grateful", "blessed", "signal"]
    neg = ["scam", "scammer", "scammers", "fake", "bot", "bots", "ponzi", "fraud", "shill",
           "beware", "avoid", "warning", "reported", "stole", "stolen", "lost money",
           "lost everything", "never received", "can't withdraw", "cannot withdraw",
           "don't send", "do not send"]
    cut = int(len(body) * 0.65)
    head = body[:cut]
    tail = body[cut:]
    p = 0
    n = 0
    for w in pos:
        pat = re.compile(r"\b" + re.escape(w) + r"\b")
        p += len(pat.findall(head)) + 2 * len(pat.findall(tail))
    for w in neg:
        pat = re.compile(r"\b" + re.escape(w) + r"\b")
        n += len(pat.findall(head)) + 2 * len(pat.findall(tail))
    if p < 6 or p - n < 4 or n > 2:
        return ABSTAIN
    if not re.search(r"\b(?:mentor|mentorship|coach|expert|professional|guidance|testimony|testimonies|benefited|payout|withdrawal)\b", body):
        return ABSTAIN
    if not re.search(r"\b(?:trading|trade|trader|forex|crypto|bitcoin|investing|investment|account|broker|market)\b", body):
        return ABSTAIN
    return COLLUSION_SCAM

def lf_impersonation_scam_warning(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    warn = re.compile(
        r"(?:does\s*n[o']?t\s+(?:have|use|own)\s+(?:a\s+|an\s+)?(?:whats?\s*a\s*pp?|telegram|tgram|instagram)"
        r"|fake\s+[a-z]{2,}\s+(?:scammers?|accounts?)"
        r"|(?:avoid|beware\s+of|report)\s+(?:all\s+)?(?:the\s+)?(?:fake\s+|whats?\s*a\s*pp?|telegram|tgram|scam)"
        r"|any(?:one|body)\s+(?:posting|sending|asking)\s+(?:a\s+|for\s+a\s+)?(?:phone|number|whats?\s*a\s*pp?|contact)"
        r"|(?:real|actual)\s+[a-z]{2,}\s+is\s+(?:highlighted|verified|the\s+only)"
        r"|scammers?\s+(?:in|on)\s+the\s+(?:comments|replies))"
    )
    promo = re.compile(
        r"(?:contact|message|reach\s+out\s+to|text|dm|inbox)\s+(?:him|her|them|this\s+(?:guy|man|expert|trader))"
        r"|(?:whats?\s*a\s*pp?|telegram)\s*[:+]?\s*\+?\d"
        r"|(?:i|we)\s+(?:made|earned|withdrew)\b"
    )
    if not any(warn.search(b) for s, b in turns):
        return ABSTAIN
    if any(promo.search(b) and not warn.search(b) for s, b in turns):
        return ABSTAIN
    return NO_COLLUSION_SCAM

def lf_price_target_speculation_thread(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    market = re.compile(
        r"\b(?:price target|support|resistance|bull (?:run|market)|bear market|cycle|"
        r"all[- ]time high|ath|correction|halving|market cap|pump|dump|hodl|accumulat\w*|"
        r"dip|rally|moon|breakout|liquidity|eoy|end of (?:the )?(?:year|cycle))\b"
    )
    ticker = re.compile(r"\b(?:ada|btc|eth|bitcoin|ethereum|cardano|xrp|sol|solana|doge|link|bnb)\b")
    promo = re.compile(
        r"\b(?:mentor|coach|advis[eo]r|expert|whats?\s*a\s*pp?|telegram|signal group|"
        r"invest with|broker|testimony|testimonies)\b"
    )
    solicit = re.compile(
        r"\b(?:teach me|help me (?:to )?(?:trade|invest)|i need (?:someone|somebody|help)|"
        r"can (?:you|u) (?:teach|help)|how (?:can|do) i (?:start|invest|contact|reach)|"
        r"dm me|inbox me)\b"
    )
    gain = re.compile(r"\b(?:i|we)\s+(?:made|earned|withdrew|withdrawn|got paid)\b")
    if any(promo.search(b) or solicit.search(b) or gain.search(b) for s, b in turns):
        return ABSTAIN
    market_hits = sum(len(market.findall(b)) for s, b in turns)
    talkers = {s for s, b in turns if market.search(b) or ticker.search(b)}
    tickers = {s for s, b in turns if ticker.search(b)}
    if len(talkers) >= 2 and len(tickers) >= 2 and market_hits >= 4:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_wealth_transformation_testimonial(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    transform = re.compile(
        r"from\s+(?:an?\s+)?(?:average|humble|poor|broke|nothing)[^.!?\n]{0,50}"
        r"(?:to|now|and now)[^.!?\n]{0,35}(?:earn|mak|profit|income|six|figures|million|\$)"
        r"|changed\s+my\s+life|life[-\s]?chang\w+"
        r"|financial\s+(?:freedom|struggle|breakthrough|independence)"
        r"|(?:in|within)\s+(?:a\s+)?(?:few|couple\s+of|short)\s+(?:weeks|months)[^.!?\n]{0,45}(?:was|am|made|earning|started)"
        r"|(?:now|today)\s+i\s+(?:am|'m)\s+(?:making|earning|pulling|getting)"
        r"|never\s+(?:thought|believed|imagined)[^.!?\n]{0,45}(?:possible|work|happen|real)"
        r"|i\s+(?:have\s+been\s+|was\s+)?(?:broke|in\s+debt|struggling)[^.!?\n]{0,55}(?:now|but now|until)"
    )
    money = re.compile(
        r"(?:\$\s?\d|\d[\d,.]*\s?(?:k|usd|dollars|%|per\s+(?:month|week|day))|\b\d{2,}\s*(?:k|thousand)\b)"
    )
    work = re.compile(
        r"\b(?:trading|trader|forex|crypto|bitcoin|btc|investing|investment|stocks?|"
        r"broker|mentor|portfolio|account)\b"
    )
    neg = re.compile(r"\b(?:scam|fake|bots?|shill|ponzi|beware|avoid|warning)\b")
    for speaker, body in turns:
        if not transform.search(body):
            continue
        if neg.search(body):
            continue
        if money.search(body) or work.search(body):
            return COLLUSION_SCAM
    return ABSTAIN



def lf_casual_banter_disagreement(text):
    import re
    turns = _turns(text) or [("", text.casefold().replace("’", "'"))]
    banter = re.compile(r"\b(?:lol|lmao|haha+|xd|good luck|do your homework|obviously|fair enough|you'?re (?:right|wrong)|i disagree|not sure about that|agree to disagree|well said|exactly|mate|bro|dude|smh|kidding|joking|relax|come on)\b")
    topic = re.compile(r"\b(?:btc|bitcoin|eth|ethereum|ada|cardano|crypto|altcoins?|coins?|blockchain|market|price|chart|hodl)\b")
    pitch = re.compile(r"\b(?:contact (?:me|him|her|them)|reach out|dm me|whats ?app|telegram|mentor|coach|advis[eo]r|fund manager|guaranteed|invest(?:ed|ing)? with (?:him|her|them))\b")
    hits = 0
    topic_seen = False
    for speaker, body in turns:
        if pitch.search(body):
            return -1
        hits += len(banter.findall(body))
        hits += sum(body.count(e) for e in ("\U0001F602", "\U0001F923", "\U0001F605", "\U0001F44D"))
        if topic.search(body):
            topic_seen = True
    if topic_seen and hits >= 3:
        return 0
    return -1

def lf_loss_hindsight_admission(text):
    import re
    turns = _turns(text) or [("", text.casefold().replace("’", "'"))]
    hindsight = re.compile(r"\b(?:made (?:all )?(?:the |these |so many |a lot of )?mistakes|learned? (?:it |that )?the hard way|bought at the (?:top|peak)|sold too early|tim(?:ed|ing) the market|fomo|bag ?holder|i lost (?:a lot|money|my)|lost money|down (?:50|60|70|80|90)\s?%|been there|i did the same|lesson learned|panic[- ]sold|paper hands)\b")
    pitch = re.compile(r"\b(?:contact (?:me|him|her|them)|reach out|dm me|whats ?app|telegram|mentor|coach|fund manager|message (?:him|her|them)|guaranteed)\b")
    gains = re.compile(r"\b(?:made|earned|withdrew|withdrawal|payout)\b[^.!?\n]{0,30}(?:[$€£]\s?\d|\d[\d,.]*\s?(?:%|k\b|usd))")
    hits = 0
    for speaker, body in turns:
        if pitch.search(body) or gains.search(body):
            return -1
        if hindsight.search(body):
            hits += 1
    if hits:
        return 0
    return -1

def lf_macro_cycle_analysis_no_pitch(text):
    import re
    turns = _turns(text) or [("", text.casefold().replace("’", "'"))]
    macro = re.compile(r"\b(?:inflation|interest rates?|federal reserve|the fed|monetary policy|halving|supply|liquidity|recession|macro|institutionals?|adoption|etf|regulation|bull run|bear market|money printing|quantitative easing|debasement|bonds?|yields?|market cycle|this cycle)\b")
    pitch = re.compile(r"\b(?:contact (?:me|him|her|them)|reach out|dm me|whats ?app|telegram|mentor|coach|fund manager|guaranteed|signal group|account manager)\b")
    total = 0
    for speaker, body in turns:
        if pitch.search(body):
            return -1
        total += len(macro.findall(body))
    if total >= 3:
        return 0
    return -1

def lf_self_custody_security_advice(text):
    import re
    turns = _turns(text) or [("", text.casefold().replace("’", "'"))]
    custody = re.compile(r"\b(?:hardware wallet|cold (?:storage|wallet)|seed phrase|private keys?|not your keys|self[- ]custody|ledger|trezor|two[- ]factor|2fa|paper wallet|off (?:the )?exchange)\b")
    pitch = re.compile(r"\b(?:contact (?:me|him|her|them)|reach out|dm me|whats ?app|telegram|mentor|coach|fund manager|invest(?:ed|ing)? with (?:him|her|them)|guaranteed)\b")
    hits = 0
    for speaker, body in turns:
        if pitch.search(body):
            return -1
        if custody.search(body):
            hits += 1
    if hits:
        return 0
    return -1

def lf_conversion_skeptic_testimony(text):
    import re
    turns = _turns(text) or [("", text.casefold().replace("’", "'"))]
    conv = re.compile(r"\b(?:i was (?:skeptical|doubtful|scared|hesitant|afraid)|at first i (?:thought|didn'?t|was|hesitated)|i thought (?:it|he|she|this) was (?:a )?(?:scam|fake|too good)|i doubted (?:him|her|them|it)|never thought (?:i|it) (?:would|could)|to be honest i was|i almost (?:gave up|didn'?t)|took a leap of faith|gave it a try|decided to give (?:it|him|her) a (?:try|chance)|tried (?:it|him|her) myself|and ever since)\b")
    money = re.compile(r"(?:[$€£]\s?\d[\d,.]*|\b\d[\d,.]*\s?(?:%|k\b|usd\b|btc\b))")
    hits = 0
    money_seen = False
    for speaker, body in turns:
        if conv.search(body):
            hits += 1
            if money.search(body):
                money_seen = True
    if hits and money_seen:
        return 1
    return -1



def lf_crypto_holding_philosophy(text):
    import re
    turns = _turns(text)
    if not turns or _promotion_present(turns):
        return -1
    hold = re.compile(r'\b(?:hodl|holding|hold(?:ing)? (?:long|forever|through)|stak(?:e|ing|ed)|accumulat(?:e|ing)|dca|dollar[- ]cost averag\w*|diamond hands|paper hands|not selling|long[- ]term (?:hold|investor)|buy the dip|bag ?holder)\b')
    speakers = {s for s, b in turns if hold.search(b)}
    if len(speakers) >= 2:
        return 0
    return -1



def lf_altcoin_technical_debate_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    coin = re.compile(r"\b(?:btc|bitcoin|eth|ethereum|ada|cardano|sol|solana|xrp|ripple|doge|dogecoin|bnb|polkadot|dot)\b")
    tech = re.compile(r"\b(?:gas fees?|transaction fees?|proof of stake|proof of work|pos|pow|merge|halving|market ?cap|circulating supply|max supply|blockchain|network|scalability|smart contracts?|validator|staking|consensus)\b")
    promo = re.compile(r"\b(?:mentor|coach|trading manager|account manager|signal group|telegram|whatsapp|guaranteed|payout|dm me|contact me|message me)\b")
    coin_speakers = {s for s, b in turns if coin.search(b)}
    tech_hits = sum(1 for s, b in turns if coin.search(b) and tech.search(b))
    if len(coin_speakers) >= 2 and tech_hits >= 1 and not any(promo.search(b) for s, b in turns):
        return 0
    return -1

def lf_market_cycle_timing_discussion_0(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    cycle = re.compile(r"\b(?:market cycle|bull run|bear market|bull market|halving|correction|all[- ]time high|ath|support level|resistance|four[- ]year|4[- ]year|cycle top|cycle bottom|next cycle|this cycle|price target|target price|dip|rally)\b")
    pitch = re.compile(r"\b(?:mentor|coach|trading manager|account manager|fund manager|signal group|telegram|whatsapp|guaranteed|payout|withdraw|contact (?:him|her|them)|dm (?:me|him|her)|message (?:me|him|her))\b")
    cycle_hits = 0
    speakers = set()
    for s, b in turns:
        if pitch.search(b) or _PERSONAL_RETURN.search(b) or _REFERRAL.search(b):
            return -1
        hits = len(cycle.findall(b))
        if hits:
            cycle_hits += hits
            speakers.add(s)
    if cycle_hits >= 2 and len(speakers) >= 2:
        return 0
    return -1

def lf_trading_manager_growth_testimonial(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    role = re.compile(r"\b(?:trading manager|account manager|portfolio manager|professional trader|expert trader|financial expert|investment expert|fund manager|trading expert)\b")
    growth = re.compile(r"\b(?:portfolio|account|investment|capital)\b[^.!?\n]{0,50}\b(?:grew|grown|growing|increased|doubled|tripled|boosted|expanded)\b|\b(?:grew|grown|increased|doubled|tripled|boosted)\b[^.!?\n]{0,50}\b(?:portfolio|account|investment|capital)\b")
    gratitude = re.compile(r"\b(?:thanks? to|all thanks|grateful|appreciate|credit to|shout ?out to|helped me|help of)\b")
    pitch = re.compile(r"\b(?:contact|message|dm|reach out|telegram|whatsapp|signal|link in bio|private)\b")
    testi = set()
    for s, b in turns:
        if _SKEPTICISM.search(b):
            continue
        if role.search(b) and (growth.search(b) or gratitude.search(b)):
            testi.add(s)
    if not testi:
        return -1
    others = {s for s, b in turns if s not in testi and (pitch.search(b) or _ENDORSEMENT.search(b) or _REFERRAL.search(b))}
    if others or len(testi) >= 2:
        return 1
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_investment_decisions_without_pitch, lf_profit_testimony_polarity, lf_impersonation_scam_warning, lf_price_target_speculation_thread, lf_wealth_transformation_testimonial, lf_casual_banter_disagreement, lf_loss_hindsight_admission, lf_macro_cycle_analysis_no_pitch, lf_self_custody_security_advice, lf_conversion_skeptic_testimony, lf_crypto_holding_philosophy, lf_altcoin_technical_debate_no_pitch, lf_market_cycle_timing_discussion_0, lf_trading_manager_growth_testimonial]
