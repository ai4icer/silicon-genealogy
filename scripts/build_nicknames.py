#!/usr/bin/env python3
"""Wuxia nicknames -> data/nicknames.csv (rerunnable).

Manual rows (basis not starting with 规则生成） are preserved verbatim and
never overwritten. Generated rows cover the power Top 500 (same formula as
build_fun.py; scholars with a bio or weighted score) plus forced young
scholars. Title tier by power rank + seniority proxies (students/h/papers):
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
ranked = sorted((p for p in persons
                 if p.get('bio_zh') or (p.get('weighted') or {}).get('score', 0) > 0),
                key=lambda p: (-power(p), p['name']))
rank_of = {p['id']: i + 1 for i, p in enumerate(ranked)}

FORCED = {  # young scholars explicitly included (Hill 2026-12-31)
    'Cong Tao': ('复旦宽带少侠', 'Young Knight of Fudan Wideband RF'),
    'Chenhui Zhou': ('超声成像新锐', 'Rising Star of Ultrasound Imaging'),
    'Lei Li (HIT)': ('航天读出少侠', 'Young Knight of Space Readout Chips'),
}

# (keywords in bio/topics, zh phrase, en phrase) specific -> general
TOPICS = [
    (['超声', 'ultrasound'], '超声成像', 'Ultrasound Imaging'),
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
    text = (p.get('bio_zh') or '') + ' ' + ' '.join(p.get('topics') or [])
    hits = [(zh, en) for kws, zh, en in TOPICS if any(k in text for k in kws)]
    if hits: return hits
    return [FIELD_FALLBACK[f] for f in (p.get('fields') or []) if f in FIELD_FALLBACK] \
        or [('集成电路', 'Integrated Circuits')]

ADJ = ['精微', '灵犀', '玄妙', '清远', '妙手', '潜心', '锋锐', '沉稳', '灵动', '精工']

def generate(p, used_zh, used_en):
    rank = rank_of[p['id']]
    if p['name'] in FORCED:
        zh, en = FORCED[p['name']]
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
              'Dedicated', 'Sharp', 'Steady', 'Agile', 'Refined']
    cands = []
    for t_zh, t_en in topics[:3]:
        for suf in suffixes:
            if ish: cands.append((f"{ish}{t_zh}{suf}", t_en, suf, inst_en))
            cands.append((f"{t_zh}{suf}", t_en, suf, ''))
            a = seed % len(ADJ)
            cands.append((f"{ADJ[a]}{t_zh}{suf}", t_en, suf, ADJ_EN[a]))
            if ish:
                a2 = (seed + 3) % len(ADJ)
                cands.append((f"{ish}{ADJ[a2]}{t_zh}{suf}", t_en, suf, f"{inst_en}, {ADJ_EN[a2]}"))
            a3, a4 = (seed + 5) % len(ADJ), (seed + 7) % len(ADJ)
            cands.append((f"{ADJ[a3]}{ADJ[a4]}{t_zh}{suf}", t_en, suf, f"{ADJ_EN[a3]} {ADJ_EN[a4]}"))
            for k in range(len(ADJ)):
                cands.append((f"{ADJ[k]}{t_zh}{suf}", t_en, suf, ADJ_EN[k]))
            for k in range(len(ADJ)):
                for m in range(len(ADJ)):
                    if k != m:
                        cands.append((f"{ADJ[k]}{ADJ[m]}{t_zh}{suf}", t_en, suf,
                                      f"{ADJ_EN[k]} {ADJ_EN[m]}"))
    for zh, t_en, suf, tag in cands:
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

# preserve manual rows
path = os.path.join(ROOT, 'data/nicknames.csv')
manual, manual_names = [], set()
if os.path.exists(path):
    for r in csv.DictReader(open(path, encoding='utf-8')):
        if r.get('name') and not (r.get('basis') or '').startswith('规则生成'):
            manual.append(r); manual_names.add(r['name'])
used_zh = {r['nickname_zh'] for r in manual}
used_en = {r['nickname_en'] for r in manual}

selected = [p for p in ranked[:500] if p['name'] not in manual_names]
for name in FORCED:
    if name not in manual_names and all(p['name'] != name for p in selected):
        selected.append(next(p for p in persons if p['name'] == name))
rows = list(manual)
for p in sorted(selected, key=lambda p: rank_of[p['id']]):
    zh, en, basis = generate(p, used_zh, used_en)
    rows.append({'name': p['name'], 'nickname_zh': zh, 'nickname_en': en, 'basis': basis})
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['name', 'nickname_zh', 'nickname_en', 'basis'])
    w.writeheader(); w.writerows(rows)
print(f"manual={len(manual)} generated={len(rows)-len(manual)} total={len(rows)}")
for n in FORCED:
    r = next(r for r in rows if r['name'] == n); print(n, r['nickname_zh'], r['nickname_en'])
