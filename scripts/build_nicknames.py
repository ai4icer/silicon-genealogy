#!/usr/bin/env python3
"""Wuxia nicknames -> data/nicknames.csv (rerunnable).

All existing rows are preserved verbatim and never overwritten (the first
504 keep their names). Generated rows cover every scholar with a substantive
record: paper_count>=2, a bio, or an advisor-edge endpoint, plus forced
young scholars. Title tier by power rank + seniority proxies (students/h/papers):
senior ranks get 名宿/巨擘/侠客/剑客， young scholars 少侠/新锐/新秀
(never 宗师）. Prefix = institution short name (from inst-data attribution)
+ field phrase; collisions resolved with deterministic variants.
Nicknames are coined by this site for fun, not official titles.
Build order: build_graph -> build_institutions -> build_nicknames ->
build_graph -> build_fun.
"""
import csv, hashlib, json, math, os, collections, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = json.load(open(os.path.join(ROOT, 'data/graph.json')))
persons = g['persons']
kids = collections.defaultdict(set)
for e in g['advisor_edges']:
    kids[e['advisor']].add(e['student'])

# institution attribution from inst-data.js
inst_of = {}
_p = os.path.join(ROOT, 'site/inst-data.js')
if os.path.exists(_p):
    _s = open(_p).read()
    _d = json.loads(_s[len('window.INST='):].rstrip().rstrip(';'))
    for _i in _d['institutions']:
        for _m in _i['members']:
            inst_of[_m] = (_i.get('name_zh') or _i['name'], _i['name'])

maxw = max((p.get('weighted') or {}).get('score', 0) for p in persons) or 1
maxh = max((p.get('h_index') or {}).get('h', 0) for p in persons) or 1
maxs = max((len(v) for v in kids.values()), default=1) or 1
def ln(x, m): return math.log1p(x) / math.log1p(m)
def power(p):
    w = (p.get('weighted') or {}).get('score', 0)
    h = (p.get('h_index') or {}).get('h', 0)
    return round(100 * (0.5 * ln(w, maxw) + 0.3 * ln(h, maxh)
                        + 0.2 * ln(len(kids[p['id']]), maxs)), 1)
ranked = sorted(persons, key=lambda p: (-power(p), p['name']))
rank_of = {p['id']: i + 1 for i, p in enumerate(ranked)}

FORCED = {  # young scholars explicitly included (Hill 2026-12-31)
    'Cong Tao': ('复旦宽带少侠', 'Young Knight of Fudan Wideband RF'),
    'Chenhui Zhou': ('超声成像新锐', 'Rising Star of Ultrasound Imaging'),
    'Lei Li (HIT)': ('航天读出少侠', 'Young Knight of Space Readout Chips'),
    'Yuxiao Zhao': ('复旦无源感知少侠', 'Young Knight of Fudan Battery-Less Sensing'),
}

# (keywords in bio/topics, zh phrase, en phrase) specific -> general
TOPICS = [
    (['backscatter', '反向散射', 'battery-less', 'battery-free', 'ambient iot', '无源'], '无源感知', 'Battery-Less Sensing'),
    (['rfid', '射频识别'], '射频识别', 'RFID'),
    (['超声', 'ultrasound'], '超声成像', 'Ultrasound Imaging'),
    (['neural', '神经网络', 'machine learning', 'deep learning', '人工智能'], '智能计算', 'Intelligent Computing'),
    (['cryogenic', '低温', 'quantum', '量子'], '低温量子', 'Cryogenic & Quantum'),
    (['implant', '植入', 'wearable', '可穿戴'], '植入可穿戴', 'Implantable & Wearable'),
    (['lidar', '激光雷达', 'imaging', '成像'], '智能成像', 'Imaging'),
    (['antenna', '天线'], '天线射频', 'Antennas'),
    (['filter', '滤波'], '射频滤波', 'RF Filters'),
    (['mixer', '混频'], '混频前端', 'Mixers'),
    (['reference', 'bandgap', '基准'], '电压基准', 'Voltage References'),
    (['temperature sensor', '温度传感'], '温度感测', 'Temperature Sensing'),
    (['clock', '时钟', 'timing', 'jitter', '抖动'], '时钟时序', 'Clocking'),
    (['security', '安全', 'puf', 'cryptograph'], '硬件安全', 'Hardware Security'),
    (['reliability', '可靠性', 'aging', '老化'], '可靠性', 'Reliability'),
    (['solar', '光伏', 'photovoltaic'], '光伏能量', 'Photovoltaics'),
    (['motor', '电机', '驱动'], '电机驱动', 'Motor Drives'),
    (['gan', '氮化镓', 'sic', '碳化硅', 'wide-bandgap'], '宽禁带', 'Wide-Bandgap'),
    (['sram', 'dram', '存储器'], '存储电路', 'Memory Circuits'),
    (['risc', 'cpu', '处理器', 'processor'], '处理器', 'Processors'),
    (['fpga', 'accelerator', '加速器'], '加速计算', 'Accelerators'),
    (['verification', '验证', 'formal'], '形式验证', 'Verification'),
    (['synthesis', '综合', 'routing', '布线', 'placement', '布局'], '算图设计', 'EDA'),
    (['transistor', '晶体管', 'mosfet', 'finfet', 'gaa'], '器件物理', 'Devices'),
    (['receiver', '接收机'], '射频接收', 'RF Receivers'),
    (['transmitter', '发射机'], '射频发射', 'RF Transmitters'),
    (['wireless power', '无线充电', '无线供电'], '无线供电', 'Wireless Power'),
    (['航天', '像素硅', '抗辐照', 'radiation', 'space pixel'], '航天读出', 'Space Readout'),
    (['太赫兹', 'terahertz', 'THz'], '太赫兹', 'Terahertz'),
    (['毫米波', 'millimeter', 'mm-wave', 'mmWave'], '毫米波', 'Millimeter-Wave'),
    (['雷达', 'radar'], '雷达射频', 'RF Radar'),
    (['功放', '功率放大', 'power amplifier', ' PA '], '射频功放', 'RF Power Amplifiers'),
    (['锁相', 'PLL', '频率合成', 'frequency synth'], '锁相合成', 'PLL & Frequency Synthesis'),
    (['振荡', 'VCO', 'oscillator'], '振荡锁频', 'Oscillators'),
    (['收发', 'transceiver', 'TRX'], '射频收发', 'RF Transceivers'),
    (['射频', 'RFIC', 'radio-frequency', 'radio frequency'], '射频前端', 'RF Front-Ends'),
    (['模数', 'ADC', 'data converter', '数据转换'], '模数转换', 'Data Converters'),
    (['数模', 'DAC'], '数模转换', 'DACs'),
    (['传感器', 'sensor', '感测'], '智能感测', 'Smart Sensing'),
    (['电源', 'power management', 'DC-DC', '稳压', 'LDO'], '电源管理', 'Power Management'),
    (['能量收集', 'energy harvest'], '能量收集', 'Energy Harvesting'),
    (['有线', 'wireline', 'SerDes', '高速链路'], '高速有线', 'High-Speed Wireline'),
    (['光电', '光子', 'photonic', 'optical'], '光电集成', 'Photonics'),
    (['存储', 'memory', '存算'], '存算一体', 'Memory & Computing'),
    (['封装', 'packaging', '3D IC', '三维'], '三维封装', '3D Packaging'),
    (['EDA', '版图', '布局布线', 'place and route'], '算图设计', 'EDA'),
    (['器件', 'device', '晶体管', 'FinFET'], '器件物理', 'Devices'),
    (['数字', 'digital', '处理器', 'processor'], '数字电路', 'Digital Circuits'),
    (['模拟', 'analog', '运放', '放大器'], '模拟电路', 'Analog Circuits'),
    (['生物', 'biomedical', '医疗'], '生物电子', 'Bioelectronics'),
    (['无线', 'wireless', '通信'], '无线通信', 'Wireless'),
]
FIELD_FALLBACK = {
    'pll': ('锁相合成', 'PLL & Frequency Synthesis'), 'rf': ('射频前端', 'RF Front-Ends'),
    'rfic': ('射频集成', 'RFIC'), 'trx': ('射频收发', 'RF Transceivers'),
    'rfid': ('射频识别', 'RFID'), 'adc': ('模数转换', 'Data Converters'),
    'analog': ('模拟电路', 'Analog Circuits'), 'power': ('电源管理', 'Power Management'),
    'serdes': ('高速有线', 'High-Speed Wireline'), 'digital': ('数字电路', 'Digital Circuits'),
    'eda': ('算图设计', 'EDA'), 'device': ('器件物理', 'Devices'),
}
INST_SHORT = {
    '电子科技大学': '电子科大', '西安电子科技大学': '西电', '哈尔滨工业大学': '哈工大',
    '上海交通大学': '上海交大', '中国科学技术大学': '中国科大', '华中科技大学': '华中科大',
    '南方科技大学': '南科大', '上海科技大学': '上科大', '北京航空航天大学': '北航',
    '南京航空航天大学': '南航', '国防科技大学': '国防科大', '麻省理工学院': '麻省理工',
    '加州大学伯克利分校': '伯克利', '加州大学洛杉矶分校': '洛杉矶加州',
    '加州大学圣迭戈分校': '圣迭戈加州', '佐治亚理工学院': '佐治亚理工',
    '苏黎世联邦理工学院': '苏黎世联邦理工', '洛桑联邦理工学院': '洛桑联邦理工',
    '代尔夫特理工大学': '代尔夫特理工', '米兰理工大学': '米兰理工',
    '都灵理工大学': '都灵理工', '慕尼黑工业大学': '慕尼黑工大',
    '东京科学大学': '东京科学', '东京工业大学': '东京工大', '中科院微电子研究所': '中科院微电子',
    '中科院半导体研究所': '中科院半导体', '国立台湾大学': '台大', '澳门大学': '澳门大学',
    '香港科技大学': '港科大', '香港大学': '港大', '香港中文大学': '港中文',
    '新加坡国立大学': '新国大', '南洋理工大学': '南洋理工', '首尔国立大学': '首尔国立',
    '韩国科学技术院': '韩国科院', '鲁汶大学': '鲁汶', '伊利诺伊大学香槟分校': '伊利诺伊',
    '密歇根大学': '密歇根', '斯坦福大学': '斯坦福', '哈佛大学': '哈佛',
    '普林斯顿大学': '普林斯顿', '康奈尔大学': '康奈尔', '哥伦比亚大学': '哥伦比亚',
    '卡内基梅隆大学': '卡内基梅隆', '普渡大学': '普渡', '德克萨斯大学奥斯汀分校': '奥斯汀',
    '华盛顿大学': '华盛顿', '多伦多大学': '多伦多', '滑铁卢大学': '滑铁卢',
    '帝国理工学院': '帝国理工', '剑桥大学': '剑桥', '牛津大学': '牛津',
}
def inst_short(zh):
    if not zh: return ''
    if zh in INST_SHORT: return INST_SHORT[zh]
    s = re.sub(r'(大学|学院|研究所|研究院|实验室|公司|集团|电子|半导体)$', '', zh)
    s = re.sub(r'(大学|学院)$', '', s)
    return s if 2 <= len(s) <= 5 else (zh[:4] if len(zh) > 5 else zh)

SUFFIX_EN = {'宗师': 'Grandmaster', '盟主': 'Alliance Chief', '名宿': 'Veteran Master',
             '巨擘': 'Colossus', '侠客': 'Knight', '剑客': 'Swordsman',
             '神手': 'Precise Hand', '巧匠': 'Artisan', '少侠': 'Young Knight',
             '新锐': 'Rising Star', '新秀': 'Rising Talent'}
def suffix_pool(p, rank):
    st = len(kids[p['id']]); h = (p.get('h_index') or {}).get('h', 0)
    papers = p.get('paper_count', 0)
    bio = (p.get('bio_zh') or '') + ' ' + (p.get('bio_en') or '')
    young_bio = any(k in bio for k in ['助理教授', '博士后', '博士研究生', '青年学者',
                                       'Assistant Professor', 'Postdoctoral', 'PhD student'])
    senior_bio = (not young_bio) and any(k in bio for k in
        ['院士', 'Fellow', '讲座教授', '特聘教授', '正教授', '教授', '主任', '院长',
         '首席', '荣休', '退休', '逝世', 'Professor', 'Director', 'Dean', 'Chair'])
    mid_bio = any(k in bio for k in ['副教授', '副研究员', 'Associate Professor'])
    senior = st >= 8 or h >= 45 or senior_bio
    mid = st >= 3 or h >= 25 or papers >= 25 or mid_bio
    if young_bio and not (st >= 8 or h >= 45):
        return ['少侠', '新锐', '新秀'] if rank > 150 else ['剑客', '侠客', '巧匠']
    if rank <= 60: return ['名宿', '巨擘', '侠客', '剑客']
    if rank <= 150 or senior: return ['侠客', '剑客', '名宿', '神手']
    if rank <= 350 and mid: return ['侠客', '剑客', '巧匠', '神手']
    if senior or mid: return ['侠客', '剑客', '巧匠']
    return ['少侠', '新锐', '新秀']

def topic_of(p):
    text = ((p.get('bio_zh') or '') + ' ' + ' '.join(p.get('topics') or [])
            + ' ' + ' '.join((pp.get('title') or '').lower()
                             for pp in (p.get('papers') or [])))
    hits = [(zh, en) for kws, zh, en in TOPICS if any(k in text for k in kws)]
    if hits: return hits
    return [FIELD_FALLBACK[f] for f in (p.get('fields') or []) if f in FIELD_FALLBACK] \
        or [('集成电路', 'Integrated Circuits')]

ADJ = ['精微', '灵犀', '玄妙', '清远', '妙手', '潜心', '锋锐', '沉稳', '灵动', '精工',
       '匠心', '明澈', '致远', '笃行', '探微', '观澜', '逐光', '驭波', '凝神', '专精',
       '厚积', '天工', '云章', '星槎', '沧海', '松风', '竹影', '泉石', '霜刃', '玉衡']

def generate(p, used_zh, used_en):
    rank = rank_of[p['id']]
    if p['name'] in FORCED:
        zh, en = FORCED[p['name']]
        used_zh.add(zh); used_en.add(en)
        basis = (f"规则生成（青年学者指定扩围）：战力第{rank}，"
                 f"{(p.get('bio_zh') or '')[:40]}…称号按青年层取少侠/新锐。")
        return zh, en, basis
    topics = topic_of(p)
    inst_zh, inst_en = inst_of.get(p['id'], ('', ''))
    ish = inst_short(inst_zh)
    pool = suffix_pool(p, rank)
    seed = int(hashlib.md5(p['name'].encode()).hexdigest(), 16)
    suffixes = [pool[(seed + i) % len(pool)] for i in range(len(pool))]
    ADJ_EN = ['Precise', 'Insightful', 'Profound', 'Far-Reaching', 'Dexterous',
              'Dedicated', 'Sharp', 'Steady', 'Agile', 'Refined',
              'Craftsmanlike', 'Lucid', 'Aspiring', 'Steadfast', 'Inquisitive',
              'Wave-Watching', 'Light-Chasing', 'Wave-Riding', 'Focused', 'Specialist',
              'Accumulating', 'Heavenly-Craft', 'Cloud-Scroll', 'Star-Raft', 'Vast-Sea',
              'Pine-Wind', 'Bamboo-Shadow', 'Spring-Stone', 'Frost-Blade', 'Jade-Balance']
    def cands():
        rot = [(seed + k) % len(ADJ) for k in range(len(ADJ))]
        for t_zh, t_en in topics[:3]:
            for suf in suffixes:
                if ish: yield (f"{ish}{t_zh}{suf}", t_en, suf, inst_en)
                yield (f"{t_zh}{suf}", t_en, suf, '')
                for a in rot:
                    yield (f"{ADJ[a]}{t_zh}{suf}", t_en, suf, ADJ_EN[a])
                if ish:
                    for a in rot:
                        yield (f"{ish}{ADJ[a]}{t_zh}{suf}", t_en, suf,
                               f"{inst_en}, {ADJ_EN[a]}")
                for a in rot:
                    for b in rot:
                        if a != b:
                            yield (f"{ADJ[a]}{ADJ[b]}{t_zh}{suf}", t_en, suf,
                                   f"{ADJ_EN[a]} {ADJ_EN[b]}")
                for a in rot:
                    for b in rot:
                        for c in rot:
                            if len({a, b, c}) == 3:
                                yield (f"{ADJ[a]}{ADJ[b]}{ADJ[c]}{t_zh}{suf}", t_en, suf,
                                       f"{ADJ_EN[a]} {ADJ_EN[b]} {ADJ_EN[c]}")
    for zh, t_en, suf, tag in cands():
        en = f"{SUFFIX_EN[suf]} of {t_en}" + (f" ({tag})" if tag else '')
        if inst_en and en in used_en and inst_en not in en: en = f"{en} ({inst_en})"
        if zh not in used_zh and en not in used_en:
            used_zh.add(zh); used_en.add(en)
            field_zh = topics[0][0]
            basis = (f"规则生成：战力第{rank}（{power(p)}），{field_zh}方向"
                     + (f"，{inst_zh}" if inst_zh else "")
                     + "；称号按战力/资历分层（青年少侠/新锐，不称宗师）。")
            return zh, en, basis
    raise RuntimeError(f"no unique nickname for {p['name']}")

# preserve all existing rows verbatim (first 504 never renamed)
path = os.path.join(ROOT, 'data/nicknames.csv')
manual, manual_names = [], set()
if os.path.exists(path):
    for r in csv.DictReader(open(path, encoding='utf-8')):
        if r.get('name'):
            manual.append(r); manual_names.add(r['name'])
used_zh = {r['nickname_zh'] for r in manual}
used_en = {r['nickname_en'] for r in manual}

endpoints = set()
for e in g['advisor_edges']:
    endpoints.add(e['advisor']); endpoints.add(e['student'])
selected = [p for p in ranked
            if p['name'] not in manual_names
            and (p.get('paper_count', 0) >= 2 or p.get('bio_zh')
                 or p['id'] in endpoints)]
for name in FORCED:
    if name not in manual_names and all(p['name'] != name for p in selected):
        selected.append(next(p for p in persons if p['name'] == name))
rows = list(manual)
seen_names = set(manual_names)
for p in sorted(selected, key=lambda p: (p['name'] not in FORCED, rank_of[p['id']])):
    if p['name'] in seen_names: continue  # same-name nodes share one row
    seen_names.add(p['name'])
    zh, en, basis = generate(p, used_zh, used_en)
    rows.append({'name': p['name'], 'nickname_zh': zh, 'nickname_en': en, 'basis': basis})
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['name', 'nickname_zh', 'nickname_en', 'basis'])
    w.writeheader(); w.writerows(rows)
print(f"manual={len(manual)} generated={len(rows)-len(manual)} total={len(rows)}")
for n in FORCED:
    r = next(r for r in rows if r['name'] == n); print(n, r['nickname_zh'], r['nickname_en'])
