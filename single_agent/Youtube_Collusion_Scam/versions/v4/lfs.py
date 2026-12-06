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




def lf_repeated_named_expert_social_proof(text):
    import re
    turns = _turns(text)
    honor = re.compile(r'\b(?:mrs?|ms|mr|dr)\.?\s+([a-z][a-z-]{2,20})|\bexpert\s+([a-z][a-z-]{2,20})')
    generic = {'trader', 'trading', 'broker', 'advice', 'advisor', 'adviser', 'coach', 'mentor', 'manager', 'account', 'financial', 'market', 'crypto', 'bitcoin', 'investment', 'investor', 'signals', 'signal', 'program', 'platform', 'service', 'services', 'team', 'support', 'expert', 'options', 'option'}
    strong = re.compile(r'(?:made|earn(?:ed|ing)?|withdrew|withdraw(?:al|s)?|profit|profits|payout|returns?|portfolio|testimon(?:y|ies)|legit|trustworthy|reliable|changed my|financial (?:status|freedom)|helped me (?:recover|make|earn|see)|keep on earning|method works|account manager|trading (?:with|program)|invest(?:ed|ing)? with|blessing|recommend(?:ed)?|success story|client of hers?|living testimony|mentor|best broker|best trader|verified (?:cfp|trader|broker)|knowledgeable|beneficial)')
    names = set()
    for speaker, body in turns:
        if _SKEPTICISM.search(body) and not strong.search(body):
            continue
        for m in honor.finditer(body):
            name = (m.group(1) or m.group(2) or '').lower()
            if len(name) >= 3 and name not in generic:
                names.add(name)
    for name in names:
        speakers = set()
        for speaker, body in turns:
            if name in body and strong.search(body):
                speakers.add(speaker)
        if len(speakers) >= 2:
            return COLLUSION_SCAM
    return ABSTAIN

def lf_multispeaker_investment_social_proof(text):
    import re
    turns = _turns(text)
    claim = re.compile(r'(?:\b(?:i|we|my)\b[^.!?\n]{0,90}\b(?:made|earned|withdrew|withdraw|got|received|grew|earning|invested|started|deposited|turned)\b[^.!?\n]{0,55}(?:\$\s*\d|\d[\d,.]*\s*(?:k|btc|usd|dollars?|%|weekly|bi-weekly|monthly)|\bprofit|\breturns?|\bportfolio|\bfinancial status|\bwithdrawal)\b)|\b(?:living testimony|changed my financial|helped me recover|keep on earning|made (?:me )?\$|earning \$|withdrew \$|portfolio of \$|profit of over|returns from my|investment every|every \d+ days|weekly profits?)\b')
    proof = re.compile(r'\b(?:legit|trustworthy|reliable|verified|client of|testimon(?:y|ies)|living testimony|changed my|helped me|recommend(?:ed)?|best (?:broker|trader|mentor)|mentor|account manager|success story|good (?:reviews|works)|beneficial|expert|broker|trader)\b')
    marker = re.compile(r'\b(?:mrs?|ms|mr|dr)\.?\s+[a-z]|\b(?:expert|broker|mentor|coach|account manager|fund manager|trader|trading with|invested with|strategy|strategies|program|platform|whats?\s?app|whatsapp|watsap|telegram|telegam|instagram|facebook|signal)\b|\+?\d[\d\s().-]{7,}\d')
    seek = re.compile(r'\b(?:how (?:can|do|did|should) (?:i|we)|where (?:can|do)|please (?:how|can)|reach|contact|get in touch|connect with|write to|message|text|search for|look up)\b')
    proof_speakers = set()
    has_marker = False
    has_seek = False
    for speaker, body in turns:
        if _SKEPTICISM.search(body) and not (claim.search(body) or proof.search(body)):
            continue
        if claim.search(body) or proof.search(body):
            proof_speakers.add(speaker)
        if marker.search(body):
            has_marker = True
        if seek.search(body):
            has_seek = True
    if len(proof_speakers) >= 2 and has_marker and has_seek:
        return COLLUSION_SCAM
    if len(proof_speakers) >= 3 and has_marker:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_contact_with_social_proof(text):
    import re
    turns = _turns(text)
    contact = re.compile(r'\b(?:whats?\s?app|whatsapp|watsap|wh?atsapp|telegram|telegam|instagram|facebook|signal|whtsapp|wass?ap)\b|\+?\d[\d\s().-]{7,}\d')
    proof = re.compile(r'\b(?:profit|earn(?:ed|ing)?|withdrew|withdraw(?:al|s)?|portfolio|testimon(?:y|ies)|legit|trustworthy|reliable|verified|client of|changed my|financial status|helped me|recommend(?:ed)?|best (?:broker|trader|mentor)|mentor|account manager|expert|broker|trader|strategy|strategies)\b')
    seek = re.compile(r'\b(?:how (?:can|do|did|should) (?:i|we)|where (?:can|do)|please (?:how|can)|reach|contact|get in touch|connect with|write to|message|text|search for|look up)\b')
    contact_speakers = set()
    proof_speakers = set()
    seek_speakers = set()
    for speaker, body in turns:
        if _SKEPTICISM.search(body) and not re.search(r'(?:profit|earn|withdraw|portfolio|changed my|helped me|testimon)', body):
            continue
        if contact.search(body):
            contact_speakers.add(speaker)
        if proof.search(body):
            proof_speakers.add(speaker)
        if seek.search(body):
            seek_speakers.add(speaker)
    if contact_speakers and proof_speakers and (len(proof_speakers) >= 2 or seek_speakers):
        return COLLUSION_SCAM
    return ABSTAIN

def lf_named_referral_with_social_proof(text):
    import re
    turns = _turns(text)
    referral = re.compile(r'\b(?:search for|look up|connect with|get in touch with|reach out to|contact|message|write to|text|recommend(?:ed)?|refer(?:red)?)\s+(?:mrs?|ms|mr|dr)?\.?\s*([a-z][a-z-]{2,20})(?:\s+([a-z][a-z-]{2,20}))?')
    generic = {'her', 'him', 'them', 'me', 'us', 'you', 'your', 'the', 'this', 'that', 'these', 'those', 'support', 'team', 'service', 'services', 'expert', 'broker', 'trader', 'mentor', 'account', 'manager', 'whatsapp', 'telegram', 'instagram', 'facebook', 'signal', 'trading', 'investing', 'investment', 'crypto', 'bitcoin'}
    proof = re.compile(r'\b(?:returns?|profit|earn(?:ed|ing)?|portfolio|trustworthy|reliable|legit|verified|helped me|changed my|financial status|testimon(?:y|ies)|client|recommend|best (?:broker|trader|mentor)|expert|broker|trader|cfp|beneficial)\b')
    seek = re.compile(r'\b(?:how (?:can|do|did|should) (?:i|we)|where (?:can|do)|please (?:how|can)|reach|contact|get in touch|connect with|write to|message|text|search for|look up)\b')
    named = False
    proof_speakers = set()
    seek_present = False
    for speaker, body in turns:
        if _SKEPTICISM.search(body) and not proof.search(body):
            continue
        for m in referral.finditer(body):
            name = (m.group(1) or '').lower()
            if name not in generic:
                named = True
        if proof.search(body):
            proof_speakers.add(speaker)
        if seek.search(body):
            seek_present = True
    if named and len(proof_speakers) >= 2 and (seek_present or re.search(r'\b(?:whats?\s?app|whatsapp|telegram|instagram|facebook|signal)\b', text.lower())):
        return COLLUSION_SCAM
    return ABSTAIN



def lf_benign_crypto_market_chat(text):
    import re
    turns = _turns(text)
    if _promotion_present(turns):
        return ABSTAIN
    prof = re.compile(r'\b(?:advisor|adviser|consultant|broker|mentor|coach|account manager|fund manager|expert|trader|signal|signals|whats?\s*app|watsap|whtsapp|wass?ap|telegram|telegam|tgram|instagram|facebook)\b|\+?\d[\d\s().-]{7,}\d', re.IGNORECASE)
    if any(prof.search(body) for _, body in turns):
        return ABSTAIN
    topic = re.compile(r'\b(?:btc|bitcoin|eth|ethereum|ada|cardano|xrp|ripple|solana|sol|doge|dogecoin|shib|shiba|altcoin|altcoins|crypto|market|chart|charts|support|resistance|bull|bear|dip|pump|dump|correction|cycle|halving|price|ath|all[- ]time high|hodl|hold|holding|buy|sell|portfolio|staking|stake|defi|nft|metaverse|exchange|coin|coins|token|tokens|recession|inflation)\b', re.IGNORECASE)
    speakers = {speaker for speaker, body in turns if topic.search(body)}
    if len(speakers) >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_pure_scam_warning_thread(text):
    import re
    turns = _turns(text)
    warning = re.compile(r'\b(?:beware|avoid|warning|fake|scam|scammer|impersonat|does not have|don.t have|report)\b', re.IGNORECASE)
    warning_contact = re.compile(r'\b(?:whats?\s*app|watsap|whtsapp|wass?ap|telegram|telegam|tgram|signal|phone|email|number)\b|\+?\d[\d\s().-]{7,}\d', re.IGNORECASE)
    strong_promo = re.compile(r'\b(?:(?:made|earned|withdrew|withdraw(?:al|s)?|got|received)\b[^.!?]{0,45}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k|btc|usd|dollars?|%))|(?:profit|returns?)\s*(?:of|:)?\s*[$€£]?\d|\b(?:broker|mentor|consultant|advisor|adviser|account manager|expert trader)\b|\b(?:recommend(?:ed)?|testimon(?:y|ies)|legit|trustworthy)\b|\b(?:contact|message|dm|text|reach out to)\s+(?:me|him|her|them)\b|\b(?:whats?\s*app|telegram|telegam|tgram|signal)\b|\+?\d[\d\s().-]{7,}\d)\b', re.IGNORECASE)
    warning_speakers = set()
    clean_other = True
    for speaker, body in turns:
        is_warning = bool(warning.search(body)) and (bool(warning_contact.search(body)) or 'scam' in body or 'fake' in body or 'beware' in body or 'avoid' in body)
        if is_warning:
            warning_speakers.add(speaker)
        elif strong_promo.search(body):
            clean_other = False
    if warning_speakers and clean_other:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_repeated_promo_contact_spam(text):
    import re
    turns = _turns(text)
    contact = re.compile(r'\b(?:whats?\s*app|watsap|whtsapp|wass?ap|telegram|telegam|tgram|signal|instagram|facebook)\b|\+?\d[\d\s().-]{7,}\d', re.IGNORECASE)
    promo = re.compile(r'\b(?:dm|msg|message|contact|text|reach|services?|guaranteed|satisfied|clients?|customers?|programming|hacking|recover|refund|investment|invest|trading|trade|profit|earn|withdraw)\b', re.IGNORECASE)
    anti = re.compile(r'\b(?:avoid|beware|warning|scam|scammer|fake|does not have|don.t have|impersonat|report)\b', re.IGNORECASE)
    hits = 0
    for speaker, body in turns:
        if anti.search(body):
            continue
        if contact.search(body) and promo.search(body):
            hits += 1
    if hits >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_named_consultant_referral_cluster(text):
    import re
    turns = _turns(text)
    if len({speaker for speaker, _ in turns}) < 2:
        return ABSTAIN
    prof = re.compile(r'\b(?:consultant|advisor|adviser|broker|mentor|coach|account manager|fund manager|expert trader|trader|expert)\s+(?:is\s+|named\s+|called\s+|like\s+)?(?:mr|mrs|ms|dr\.?\s+)?([a-z][a-z-]{2,20})(?:\s+([a-z][a-z-]{2,20}))?', re.IGNORECASE)
    generic = {'the','this','that','these','those','my','our','your','their','his','her','him','them','with','from','for','and','but','you','she','he','they','people','person','someone','somebody','account','manager','trader','broker','mentor','coach','advisor','adviser','consultant','expert','trading','trade','investment','investor','crypto','bitcoin','market','services','service','platform','program','team','support','group','channel','signal','signals','options','option','forex','stock','stocks','fund','funds','bank','company','sir'}
    authority = re.compile(r'\b(?:found (?:her|him|them) on|cnbc|bloomberg|conference|seminar|webinar|interview|reached out|look (?:her|him|them) up|entry and exit|trade pattern|manage my account|mentorship|signals?)\b', re.IGNORECASE)
    proof = re.compile(r'\b(?:profit|profits|earn(?:ed|ing)?|withdrew|withdraw(?:al|s)?|portfolio|financial|debt|returns?|invest(?:ed|ing|ment|ments)?|investment|trading|forex|crypto|account)\b', re.IGNORECASE)
    named_speakers = set()
    authority_found = False
    for speaker, body in turns:
        if _SKEPTICISM.search(body) and not proof.search(body):
            continue
        for m in prof.finditer(body):
            name = (m.group(1) or '').lower()
            if name and name not in generic and len(name) >= 3:
                named_speakers.add(speaker)
                if authority.search(body):
                    authority_found = True
    if not named_speakers or not authority_found:
        return ABSTAIN
    proof_speakers = {speaker for speaker, body in turns if proof.search(body)}
    if len(proof_speakers - named_speakers) >= 1 or len(named_speakers) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN



def lf_named_expert_cross_speaker_returns(text):
    import re
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        speaker, sep, body = s.partition(': ')
        if sep and 0 < len(speaker.strip()) <= 120:
            turns.append([speaker.strip(), body])
        elif turns:
            turns[-1][1] += ' ' + s
    speakers = {t[0] for t in turns}
    if len(speakers) < 2:
        return ABSTAIN
    name_pat = re.compile(r'\b([A-Z][A-Za-z-]{2,20})(?:\s+[A-Z]\.?)?\s+([A-Z][A-Za-z-]{2,25})\b')
    proof = re.compile(r'\b(?:made|earned|earning|withdrew|withdraw(?:al|s)?|profit(?:s)?|returns?|portfolio|financial (?:status|freedom)|helped me|changed my|legit|trustworthy|reliable|recommend(?:ed)?|best (?:broker|trader|mentor)|account manager|client of|testimon(?:y|ies)|paid|payout|weekly income|scaled up|grew|verified|finra|sec verifiable|[$€£]\s*\d|\d[\d,.]*\s*(?:btc|k|usd|dollars?))\b', re.I)
    ref = re.compile(r'\b(?:telegram|telegr|tgram|whats?\s*app|whatsap|watsap|whtsapp|wass?ap|instagram|facebook|linkedin|twitter|email|phone|number|contact|message|text|reach|get in touch|write to|look (?:her|him|them|name) up|search (?:for|her|him|online|the web)|drop a msg|dm|inbox|recommend|referred|via)\b|@[a-z0-9_]{3,}|\+?\d[\d\s().-]{7,}\d', re.I)
    bad = re.compile(r'\b(?:scam|beware|fake|warning|impersonat|do not|don.t)\b', re.I)
    generic = {'financial','advisor','adviser','investment','investor','trading','trade','trader','broker','mentor','coach','manager','account','market','crypto','bitcoin','ethereum','cardano','ada','eth','xrp','coin','coins','token','tokens','blockchain','defi','wallet','exchange','price','stock','stocks','fund','funds','bank','company','service','services','platform','program','team','support','group','channel','signal','signals','option','options','forex','history','video','content','youtube','news','asset','assets','digital','smart','contract','contracts','network','project','projects','bull','bear','fees','gas','dollar','dollars','usd','btc','sec','finra','ceo','mr','mrs','ms','dr','expert','best','good','great','real','same','that','this','these','those','the','and','but','for','with','from','your','you','they','them','their','have','been','will','would','could','should','about','after','before','into','over','under','more','most','some','only','also','just','very','when','what','where','which','while','who','why','how','his','her','him','she','he','our','out','not','can','may','all','one','two','new','old','first','last','next','other','people','person','someone','somebody','client','clients','testimony','returns','profit','profits','income','money','cash','payment','payments','strategy','strategies','guide','guidance','method','system','software','website','web','google','telegram','whatsapp','instagram','facebook','twitter','linkedin','phone','number','contact','message','text','reach','look','search','recommend','referred','via','join','available','active','below','above','line','check','found','send','sent','received','started','invested','deposited','withdrew','big','thanks','thank','awesome','nice','love','glad','wow','hello','hi','yes','no','okay','ok','please','sorry','congrats','congratulations'}
    named_speakers = set()
    proof_speakers = set()
    ref_speakers = set()
    candidates = set()
    for speaker, body in turns:
        if ref.search(body):
            ref_speakers.add(speaker)
        if proof.search(body):
            proof_speakers.add(speaker)
        for m in name_pat.finditer(body):
            a = (m.group(1) or '').lower()
            b = (m.group(2) or '').lower()
            if a in generic or b in generic:
                continue
            if len(a) < 3 or len(b) < 3:
                continue
            candidates.add(a + ' ' + b)
    found_name = False
    for name in candidates:
        parts = name.split()
        first = parts[0]
        last = parts[-1]
        for speaker, body in turns:
            low = body.lower()
            if first in low and last in low:
                if bad.search(body) and not proof.search(body):
                    continue
                if proof.search(body):
                    named_speakers.add(speaker)
                    found_name = True
    if found_name and (len(named_speakers) >= 2 or (named_speakers and len(proof_speakers) >= 2) or (named_speakers and proof_speakers and len(ref_speakers) >= 2 and len(speakers) >= 3)) and ref_speakers:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_multiple_returns_broad_referral(text):
    import re
    turns = _turns(text)
    claim = re.compile(r'\b(?:i|we|my|our)\b[^.!?]{0,90}\b(?:made|earned|earning|withdrew|withdraw|got|received|grew|grow|scaled up|invested|started|deposited|turned|changed)\b[^.!?]{0,70}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k|btc|usd|dollars?|%|weekly|monthly)?\b|\bprofit|\breturns?|\bportfolio|\bincome|\bfinancial)\b', re.I)
    ref = re.compile(r'\b(?:telegram|telegr|tgram|whats?\s*app|whatsap|watsap|whtsapp|wass?ap|instagram|facebook|linkedin|phone|number|contact|message|text|reach (?:him|her|them)|get in touch|write to|look (?:him|her|them|name) up|search (?:for|him|her)|website|web|google|recommend|referred|drop (?:a )?msg|dm|inbox|via)\b|@[a-z0-9_]{3,}|\+?\d[\d\s().-]{7,}\d', re.I)
    service = re.compile(r'\b(?:mentor|coach|broker|trader|advisor|adviser|account manager|fund manager|expert|signals?|strategies|strategy|platform|program|service|trading with|invested with|guide|guidance|analysis)\b', re.I)
    returns = set()
    refs = set()
    service_found = False
    for speaker, body in turns:
        if claim.search(body):
            returns.add(speaker)
        if ref.search(body):
            refs.add(speaker)
        if service.search(body):
            service_found = True
    if len(returns) >= 2 and refs and service_found:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_obfuscated_contact_with_testimonials(text):
    import re
    turns = _turns(text)
    low = text.casefold()
    contact = re.compile(r'(?:w\W*h\W*a\W*t\W*s?\W*a\W*p\W*p?|w\W*a\W*t\W*s\W*a\W*p\W*p?|w\W*a\W*t\W*a\W*p\W*p?|w\W*h\W*t\W*s\W*a\W*p\W*p?|w\W*a\W*s\W*s?\W*a\W*p\W*p?|t\W*e\W*l\W*e\W*(?:g|q)\W*r\W*a\W*m|t\W*g\W*r\W*a\W*m|instagram|facebook|\bfb\b|\bsignal\b|@[a-z0-9_]{3,}|\+?\d[\d\s().-]{7,}\d)', re.I)
    proof = re.compile(r'\b(?:made|earned|earning|withdrew|withdraw(?:al|s)?|profit(?:s)?|returns?|portfolio|financial (?:status|freedom)|helped me|changed my|legit|trustworthy|reliable|recommend(?:ed)?|best (?:broker|trader|mentor)|account manager|client of|testimon(?:y|ies)|paid|payout|weekly income|scaled up|grew|verified|finra|sec verifiable|[$€£]\s*\d|\d[\d,.]*\s*(?:btc|k|usd|dollars?))\b', re.I)
    expert = re.compile(r'\b(?:broker|trader|mentor|coach|advisor|adviser|account manager|fund manager|expert|signals?|strategies|strategy|trading|investment|service|program|platform|guide|guidance)\b', re.I)
    if not contact.search(low):
        return ABSTAIN
    proof_speakers = set()
    expert_found = False
    for speaker, body in turns:
        if _SKEPTICISM.search(body) and not proof.search(body):
            continue
        if proof.search(body):
            proof_speakers.add(speaker)
        if expert.search(body):
            expert_found = True
    if len(proof_speakers) >= 2 and expert_found:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_benign_crypto_talk_without_solicitation(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    topic = re.compile(r'\b(?:crypto|bitcoin|btc|eth|ethereum|ada|cardano|xrp|ripple|solana|doge|shib|altcoin|altcoins|coin|coins|token|tokens|blockchain|defi|nft|wallet|staking|stake|exchange|market|markets|price|prices|chart|charts|support|resistance|bull|bear|halving|mining|liquidity|volatility|inflation|interest rates?|portfolio|invest(?:ing|ment|ments)?|trading|trade|trader|hodl|holding|hold|buy|sell|pump|dump|correction|cycle|ath|all[- ]time high|fees|gas fees?|project|projects|smart contracts?)\b', re.I)
    if not any(topic.search(body) for _, body in turns):
        return ABSTAIN
    phone = re.compile(r'\+?\d[\d\s().-]{7,}\d|@[a-z0-9_]{3,}', re.I)
    social = re.compile(r'\b(?:telegram|telegr|tgram|whats?\s*app|whatsap|watsap|whtsapp|wass?ap|instagram|facebook|linkedin|signal)\b', re.I)
    contact_words = re.compile(r'\b(?:contact|message|text|reach|via|through|available|active|join|dm|inbox|link|below|above|line|on)\b', re.I)
    expert = re.compile(r'\b(?:broker|trader|mentor|coach|advisor|adviser|account manager|fund manager|expert|signals?|trading service|investment service|platform|program|guidance|guide|strategy|strategies)\b', re.I)
    seek = re.compile(r'\b(?:how (?:can|do|did|should) (?:i|we|you)|where (?:can|do)|please|reach|contact|get in touch|connect with|message|text|write to|look (?:him|her|them|name) up|search (?:for|him|her)|recommend|refer|dm|inbox)\b', re.I)
    proof = re.compile(r'\b(?:made|earned|earning|withdrew|withdraw(?:al|s)?|profit(?:s)?|returns?|financial (?:status|freedom)|helped me|changed my|legit|trustworthy|reliable|recommend(?:ed)?|best (?:broker|trader|mentor)|account manager|client of|testimon(?:y|ies)|paid|payout|weekly income|[$€£]\s*\d|\d[\d,.]*\s*(?:btc|k|usd|dollars?))\b', re.I)
    claim = re.compile(r'\b(?:i|we|my|our)\b[^.!?]{0,90}\b(?:made|earned|earning|withdrew|withdraw|got|received|grew|grow|scaled up|invested|started|deposited|turned|changed)\b[^.!?]{0,70}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k|btc|usd|dollars?|%|weekly|monthly)?\b|\bprofit|\breturns?|\bportfolio|\bincome|\bfinancial)\b', re.I)
    strong = False
    for speaker, body in turns:
        if phone.search(body):
            strong = True
        if social.search(body) and (contact_words.search(body) or expert.search(body) or proof.search(body)):
            strong = True
        if seek.search(body) and expert.search(body):
            strong = True
        if claim.search(body) and expert.search(body):
            strong = True
        if re.search(r'\b(?:mr|mrs|ms|dr|expert)\b', body) and proof.search(body) and expert.search(body):
            strong = True
        if proof.search(body) and expert.search(body) and re.search(r'\b(?:telegram|telegr|tgram|whats|instagram|facebook|signal|contact|message|reach|recommend|refer)\b', body):
            strong = True
    if strong:
        return ABSTAIN
    return NO_COLLUSION_SCAM

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_repeated_named_expert_social_proof, lf_multispeaker_investment_social_proof, lf_contact_with_social_proof, lf_named_referral_with_social_proof, lf_benign_crypto_market_chat, lf_pure_scam_warning_thread, lf_repeated_promo_contact_spam, lf_named_consultant_referral_cluster, lf_named_expert_cross_speaker_returns, lf_multiple_returns_broad_referral, lf_obfuscated_contact_with_testimonials, lf_benign_crypto_talk_without_solicitation]
