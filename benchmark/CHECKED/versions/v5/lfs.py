"""CHECKED 冷启动规则。按正文的主张投票，线索不足时弃权。"""

ABSTAIN = -1


def lf_real_official_notice(text):
    """发布主体、发布动作和具体事项同时出现。"""
    import re

    if re.search(r"(?:假冒|冒充|伪造|并未发布)", text):
        return ABSTAIN
    if re.search(
        r"(?:卫健委|卫生健康委员会|疾控中心|疫情防控指挥部|世界卫生组织)"
        r"[^。！？\n]{0,20}(?:发布|通报|公布)[^。！？\n]{0,24}"
        r"(?:病例|新增|确诊|患者|疫情数据|防控措施|诊疗方案)",
        text,
    ):
        return 0
    return ABSTAIN


def lf_real_case_update(text):
    """有统计时间和明确病例项目的疫情简报。"""
    import re

    if re.search(r"网传|谣言|不实|伪造|辟谣", text):
        return ABSTAIN
    if re.search(r"(?:截至|截止)[^。！？\n]{0,30}(?:新增确诊|累计确诊|累计报告|治愈出院|现有确诊)", text):
        return 0
    return ABSTAIN


def lf_real_attributed_report(text):
    """明确新闻来源和报道动作，并有可核对的时间或数量。"""
    import re

    if re.search(r"据说|有传言|小道消息|未经证实", text):
        return ABSTAIN
    if re.search(r"\d{1,2}月\d{1,2}日|\d{1,2}日(?:上午|下午|晚)|\d+例", text) and re.search(
        r"(?:据|援引)(?:新华社|央视新闻|人民日报|中新社)[^。！？\n]{0,16}(?:报道|消息)"
        r"|(?:新闻发布会|新闻发言人)[^。！？\n]{0,26}(?:表示|通报|介绍|公布)",
        text,
    ):
        return 0
    return ABSTAIN


def lf_fake_forwarded_alert(text):
    """识别匿名转发警报或带有群体感染和异常后果的耸动传言。"""
    import re

    if re.search(r"不实|谣言|辟谣|勿信|不要转发|网传.*?并非", text):
        return ABSTAIN
    alert = r"紧急通知|内部消息|刚接到通知|群里通知|紧急提醒"
    action = r"(?:赶紧|速|务必|请大家|人人|马上|都要|都)[^。！？\n]{0,10}(?:转发|转告|扩散)"
    claim = r"封城|封路|封小区|停课|确诊|感染|患者逃离|抢购"
    if re.search(r"(?:卫健委|疾控中心|政府|指挥部)[^。！？\n]{0,10}(?:正式发布|公告|通报)", text):
        return ABSTAIN
    if re.search(alert, text) and re.search(action, text) and re.search(claim, text):
        return 1
    if re.search(
        r"(?:全部|所有人|全体|整车|全车|无一例外)[^。！？\n]{0,25}(?:确诊|感染)"
        r"[^。！？\n]{0,55}(?:逃离|逃跑|偷跑|被开枪|枪击)",
        text,
    ):
        return 1
    return ABSTAIN


def lf_fake_unverified_incident(text):
    """有传言标记的突发事件转述，正文未提供明确证据或核查结论。"""
    import re

    if re.search(r"不实|谣言|辟谣|勿信|系误传|并未发生|官方通报|记者核实", text):
        return ABSTAIN
    if len(text) > 350:
        return ABSTAIN
    if re.search(
        r"(?:网传|网曝|网爆|网上流传|据传|据说|听说|群里说|内部消息|朋友转来|爆料)"
        r"[^。！？\n]{0,50}(?:着火|起火|停运|封城|封路|停课|"
        r"确诊|感染|隔离|出征|赶赴|抵达|到达|空降|枪击|开枪|偷跑|逃离)",
        text,
    ):
        return 1
    return ABSTAIN


def lf_fake_policy_overstatement(text):
    """将文字中明确限定的临时措施夸大成全面措施。"""
    import re

    if re.search(r"不实|谣言|辟谣|并非|不是所有|并不意味着", text):
        return ABSTAIN
    if re.search(
        r"(?:暂时|临时|暂停|部分)[^。！？\n]{0,30}(?:签证|入境|通行|航班|道路)", text
    ) and re.search(r"正式封国|全面封国|一律不得入境|所有航班取消|所有道路封闭", text):
        return 1
    return ABSTAIN




def lf_real_daily_cumulative(text):
    import re
    if not text:
        return -1
    t = text
    if not re.search(r'\d{1,2}月\d{1,2}日\s*(?:0时至24时|0—24时|0-24时|以来|截至)', t):
        if not re.search(r'截至.{0,16}\d{1,2}月\d{1,2}日', t):
            return -1
    if not re.search(r'(?:新增|累计|报告).{0,24}(?:确诊|病例|无症状|疑似).{0,24}\d+\s*例', t):
        return -1
    if re.search(r'在院|观察|隔离|检测|排查|防控|疫情|确诊|无症状', t):
        return 0
    return -1

def lf_fake_sensational_rumor(text):
    import re
    if not text:
        return -1
    t = text.strip()
    fake_words = ['细思极恐','细思恐极','不寒而栗','阴谋','背后','警惕','第二波','反弹','复发','再次爆发','求你了','要哭了','别再来了','完了','失控','大爆发','空降','出征','再次出征','耀眼','点赞','致敬','英雄','泪目','感动']
    real_words = ['截至','通报','发布','介绍','记者','主任','委员','确诊','病例','新增','累计','检测','排查','观察','隔离','卫健委','疾控','指挥部','发布会','人民日报','新华社']
    f = sum(1 for w in fake_words if w in t)
    r = sum(1 for w in real_words if w in t)
    if r == 0 and f >= 2 and len(t) <= 100:
        return 1
    if f >= 3 and f - r >= 3:
        return 1
    return -1

def lf_fake_heroic_short(text):
    import re
    if not text:
        return -1
    t = text.strip()
    if len(t) > 140:
        return -1
    praise = ['点赞','致敬','英雄','耀眼','感动','泪目','最美','了不起','辛苦了','伟大','榜样','骄傲']
    if not any(w in t for w in praise):
        return -1
    if not (('！' in t) or ('!' in t) or ('👍' in t)):
        return -1
    if re.search(r'\d{1,2}月\d{1,2}日|\d+\s*例|\d+\s*人|新增|累计|截至|通报|确诊', t):
        return -1
    if re.search(r'[（(][^）)]{2,14}(?:社|报|台|网|视点|新闻|日报|央视|新华|人民|通讯)[^）)]{0,8}[）)]', t):
        return -1
    if re.search(r'记者|报道|来源[:：]|新华社|央视新闻|人民日报|通讯社|电视台|日电', t):
        return -1
    if re.search(r'医护|护士|医生|社区工作者|志愿者|民警|消防|救援人员|一线人员|工作人员', t) and re.search(r'抗疫|防疫|救援|防汛|救灾|战疫|一线', t):
        return -1
    if re.search(r'加油|共同|一起|同心', t) and re.search(r'战疫|抗疫|防疫', t):
        return -1
    if ('视频' in t) or ('微博' in t) or ('#' in t) or ('转发' in t):
        return 1
    return -1

def lf_real_briefing_speaker(text):
    import re
    if not text:
        return -1
    t = text
    if not re.search(r'(?:疫情防控工作领导小组|社区防控组|市委组织部|卫健委|疾控中心|疫情防控指挥部|新闻发言人|办公室成员)', t):
        return -1
    if not re.search(r'(?:介绍|通报|表示|指出|回应|发布|说明)', t):
        return -1
    if not re.search(r'\d{1,2}月\d{1,2}日|\d+\s*(?:例|人|个|万|次)|核酸检测|排查|观察', t):
        return -1
    return 0



def lf_fake_heroic_expert_rumor(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.strip()
    if len(t) > 150:
        return -1
    if not re.search(r'(院士|专家|医生|护士|教授|主任)', t):
        return -1
    if not re.search(r'(空降|出山|再次|为了|奔赴|逆行|累倒|高龄|致敬)', t):
        return -1
    if not re.search(r'(加油|致敬|感动|泪目|🙏|#.*?#|视频|转发|祝福)', t):
        return -1
    if re.search(r'(据.{0,10}(?:消息|通报|发布|报道)|记者|卫健委|发布会|核实|辟谣|官方)', t):
        return -1
    return 1



def lf_real_news_lexicon_tail(text):
    t = text or ''
    if len(t) < 80:
        return -1
    pos_words = ['消息','通报','发布','记者','日报','卫健委','卫生部','疾控','新闻发布会','确诊病例','新增','累计','治愈','隔离','检测','防控','社区','治疗','医学观察','排查','确诊','病例','核酸','人民日报']
    neg_words = ['听说','据说','网传','转发','扩散','紧急','速看','出大事','不要再','赶紧','愤怒','质问','为什么','不晓得','求扩散','注意了','内部消息','炸了','真相了','气死']
    pos = 0
    neg = 0
    for w in pos_words:
        if w in t:
            pos += 1
    for w in neg_words:
        if w in t:
            neg += 1
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    tail_pos = 0
    tail_neg = 0
    for w in pos_words:
        if w in tail:
            tail_pos += 1
    for w in neg_words:
        if w in tail:
            tail_neg += 1
    score = (pos + 2 * tail_pos) - (neg + 2 * tail_neg)
    if pos >= 3 and neg <= 1 and score >= 4:
        return 0
    return -1

def lf_fake_social_video_callout(text):
    import re
    t = text or ''
    if len(t) > 160:
        return -1
    if '@' not in t:
        return -1
    if '视频' not in t and '微博视频' not in t:
        return -1
    if not re.search(r'(为什么|哪里|不晓得|了吗|注意|赶紧|愤怒|质问|来源|检疫|吃出|明目张胆|！|？)', t):
        return -1
    if re.search(r'(据.{0,8}(消息|通报|报道)|新闻发布会|记者|卫健委|卫生部|防控工作|领导小组)', t):
        return -1
    return 1



def lf_fake_mass_transfer_rumor(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text
    if len(t) > 220:
        return -1
    mass = re.search(r'(所有|全部|整|几百|上千|大批).{0,12}(商户|人员|居民|人|市场|小区).{0,16}(拉走|拉去|拉至|隔离|转运|排队)', t)
    bus = re.search(r'(几百|数十|上百|大量).{0,6}(辆|台)?(大巴|客车|车).{0,10}(排队|拉人|转运|隔离)', t)
    mention = ('@' in t) or ('转发' in t)
    if mass or (bus and (mention or '隔离' in t)):
        return 1
    return -1

def lf_real_qna_conference(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.strip()
    if len(t) < 120:
        return -1
    qa = re.search(r'(有记者提问|记者提问|记者问|提问称|问：)', t)
    official = ('外交部' in t) or ('例行记者会' in t) or ('发言人' in t) or ('新闻办' in t) or ('卫健委' in t) or ('疾控中心' in t)
    response = ('回应' in t) or ('表示' in t) or ('介绍' in t) or ('强调' in t) or ('说，' in t) or ('称，' in t)
    evidence = ('据' in t) or ('报道' in t) or ('月' in t) or ('日' in t) or ('决议' in t) or ('研究' in t) or ('数据' in t)
    if qa and official and response and evidence:
        return 0
    return -1

LFS = [lf_real_official_notice, lf_real_case_update, lf_real_attributed_report, lf_fake_forwarded_alert, lf_fake_unverified_incident, lf_fake_policy_overstatement, lf_real_daily_cumulative, lf_fake_sensational_rumor, lf_fake_heroic_short, lf_real_briefing_speaker, lf_fake_heroic_expert_rumor, lf_real_news_lexicon_tail, lf_fake_social_video_callout, lf_fake_mass_transfer_rumor, lf_real_qna_conference]
