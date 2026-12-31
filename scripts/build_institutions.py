#!/usr/bin/env python3
"""Institution boards -> site/inst-data.js (rerunnable).

Attribution: one primary institution per scholar to avoid double counting.
Priority: (1) current-role institution named in bio (zh/en, role word nearby,
not 曾任/degree), (2) first paper-affiliation institution, normalized.
Uncertain variants are NOT merged. Coverage disclosed in meta.
Metrics are in-library only; not an institution quality ranking.
"""
import json, collections, re, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = json.load(open(os.path.join(ROOT, 'data/graph.json')))
persons = {p['id']: p for p in g['persons']}
TOP = set("ISSCC VLSI IEDM CICC ESSCIRC A-SSCC RFIC ISCAS DAC ICCAD DATE ASP-DAC "
          "JSSC TCAS-I TCAS-II TMTT TCAD TED TVLSI".split())

# canonical: (en, zh, [affiliation substrings], [bio aliases zh/en])
CANON = [
 ("Tsinghua University","清华大学",["Tsinghua University","BNRist"],["清华大学","Tsinghua University"]),
 ("Fudan University","复旦大学",["Fudan University"],["复旦大学","Fudan University"]),
 ("Peking University","北京大学",["Peking University"],["北京大学","Peking University"]),
 ("University of Electronic Science and Technology of China","电子科技大学",
  ["University of Electronic Science and Technology of China"],["电子科技大学","UESTC"]),
 ("Xidian University","西安电子科技大学",["Xidian University"],["西安电子科技大学","Xidian University"]),
 ("Shanghai Jiao Tong University","上海交通大学",["Shanghai Jiao Tong University"],["上海交通大学","Shanghai Jiao Tong"]),
 ("Zhejiang University","浙江大学",["Zhejiang University"],["浙江大学","Zhejiang University"]),
 ("University of Science and Technology of China","中国科学技术大学",
  ["University of Science and Technology of China"],["中国科学技术大学","University of Science and Technology of China"]),
 ("Harbin Institute of Technology","哈尔滨工业大学",[],["哈尔滨工业大学","Harbin Institute of Technology"]),
 ("Southeast University","东南大学",[],["东南大学","Southeast University"]),
 ("Beijing University of Technology","北京工业大学",["Beijing University of Technology"],["北京工业大学"]),
 ("Northwestern Polytechnical University","西北工业大学",["Northwestern Polytechnical University"],["西北工业大学"]),
 ("East China Normal University","华东师范大学",["East China Normal University"],["华东师范大学"]),
 ("Guangdong University of Technology","广东工业大学",["Guangdong University of Technology"],["广东工业大学"]),
 ("Southern University of Science and Technology","南方科技大学",["Southern University of Science and Technology"],["南方科技大学","SUSTech"]),
 ("ShanghaiTech University","上海科技大学",["ShanghaiTech University","Shanghaitech University"],["上海科技大学","ShanghaiTech"]),
 ("Nanjing University of Science and Technology","南京理工大学",["Nanjing University of Science and Technology"],["南京理工大学"]),
 ("Westlake University","西湖大学",["Westlake University"],["西湖大学","Westlake University"]),
 ("Institute of Microelectronics, Chinese Academy of Sciences","中科院微电子研究所",
  ["Institute of Microelectronics of the Chinese Academy of Sciences"],["中国科学院微电子研究所","中科院微电子所"]),
 ("Institute of Semiconductors, Chinese Academy of Sciences","中科院半导体研究所",
  ["Institute of Semiconductors, Chinese Academy of Sciences"],["中国科学院半导体研究所","中科院半导体所"]),
 ("University of Macau","澳门大学",["University of Macau"],["澳门大学","University of Macau"]),
 ("Hong Kong University of Science and Technology (Guangzhou)","香港科技大学（广州）",
  ["Hong Kong University of Science and Technology (Guangzhou)"],["香港科技大学（广州）","HKUST (Guangzhou)"]),
 ("Hong Kong University of Science and Technology","香港科技大学",
  ["Hong Kong University of Science and Technology","HKUST"],["香港科技大学","HKUST"]),
 ("National Taiwan University","国立台湾大学",["National Taiwan University"],["国立台湾大学","台湾大学","National Taiwan University"]),
 ("National Tsing Hua University","清华大学（台湾）",["National Tsing Hua University"],["National Tsing Hua"]),
 ("National Chiao Tung University","交通大学（台湾）",
  ["National Chiao Tung University","National Chiao-Tung University"],["National Chiao"]),
 ("University of Tokyo","东京大学",["University of Tokyo"],["东京大学","University of Tokyo"]),
 # Tokyo Institute of Technology merged into Institute of Science Tokyo (2024 rename)
 ("Institute of Science Tokyo","东京科学大学",
  ["Institute of Science Tokyo","Institute of Science","Tokyo Institute of Technology"],
  ["东京科学大学","Institute of Science Tokyo","东京工业大学","Tokyo Institute of Technology"]),
 ("Keio University","庆应义塾大学",["Keio University"],["庆应义塾大学","Keio University"]),
 ("KAIST","KAIST",["Korea Advanced Institute of Science and Technology","KAIST"],["KAIST"]),
 ("Seoul National University","首尔大学",["Seoul National University"],["首尔大学","Seoul National University"]),
 ("Sungkyunkwan University","成均馆大学",["Sungkyunkwan University"],["成均馆大学","Sungkyunkwan"]),
 ("POSTECH","浦项科技大学",["POSTECH","Pohang University of Science and Technology"],["浦项科技大学","POSTECH"]),
 ("UNIST","蔚山科学技术院",["Ulsan National Institute of Science and Technology"],["蔚山科学技术院","UNIST"]),
 ("Hanyang University","汉阳大学",["Hanyang University"],["汉阳大学","Hanyang University"]),
 ("Yonsei University","延世大学",["Yonsei University"],["延世大学","Yonsei University"]),
 ("Hongik University","弘益大学",["Hongik University"],["弘益大学","Hongik University"]),
 ("Kyung Hee University","庆熙大学",["Kyung Hee University"],["庆熙大学","Kyung Hee"]),
 ("Politecnico di Milano","米兰理工大学",["Politecnico di Milano","Politecnico Di Milano"],["米兰理工大学","Politecnico di Milano"]),
 ("University of Padova","帕多瓦大学",["University of Padova","University of Padua"],["帕多瓦大学","University of Padova","University of Padua"]),
 ("Delft University of Technology","代尔夫特理工大学",
  ["Delft University of Technology","TU Delft"],["代尔夫特理工大学","Delft University of Technology","TU Delft"]),
 ("ETH Zürich","苏黎世联邦理工学院",["ETH Z","ETH Zurich"],["苏黎世联邦理工学院","ETH Zürich","ETH Zurich"]),
 ("KU Leuven","鲁汶大学",["KU Leuven"],["鲁汶大学","KU Leuven"]),
 ("imec","imec",["imec","Imc, Heverlee","Holst Centre"],["imec"]),
 ("University College Dublin","都柏林大学学院",["University College Dublin"],["都柏林大学","University College Dublin"]),
 ("Johannes Kepler University Linz","林茨大学",["Johannes Kepler University"],["林茨大学","Johannes Kepler"]),
 ("King's College London","伦敦国王学院",["King's College London","King&#x2019;s College London"],["伦敦国王学院","King's College London"]),
 ("University of Bordeaux","波尔多大学",["Univ. Bordeaux"],["波尔多大学","University of Bordeaux"]),
 ("TU Berlin","柏林工业大学",["Technische Universitaet Berlin"],["柏林工业大学","TU Berlin"]),
 ("University of Pavia","帕维亚大学",[],["帕维亚大学","University of Pavia"]),
 ("UC Berkeley","加州大学伯克利分校",["University of California, Berkeley"],["加州大学伯克利分校","UC Berkeley","University of California, Berkeley"]),
 ("UCLA","加州大学洛杉矶分校",
  ["University of California at Los Angeles","University of California at Los Angles",
   "University of California, Los Angeles","Los Angeles Los Angeles"],
  ["加州大学洛杉矶分校","UCLA"]),
 ("UC San Diego","加州大学圣迭戈分校",["University of California, San Diego"],["加州大学圣迭戈分校","UC San Diego"]),
 ("UC Santa Barbara","加州大学圣塔芭芭拉分校",["University of California, Santa Babara"],["UC Santa Barbara"]),
 ("University of Illinois Urbana-Champaign","伊利诺伊大学厄巴纳-香槟分校",
  ["University of Illinois"],["伊利诺伊大学","University of Illinois"]),
 ("University of Michigan","密歇根大学",["University of Michigan"],["密歇根大学","University of Michigan"]),
 ("MIT","麻省理工学院",["Massachusetts Institute of Technology"],["麻省理工学院","MIT"]),
 ("Columbia University","哥伦比亚大学",["Columbia University"],["哥伦比亚大学","Columbia University"]),
 ("University of Washington","华盛顿大学",["University of Washington","Univ. of Washington"],["华盛顿大学","University of Washington"]),
 ("University of British Columbia","英属哥伦比亚大学",["University of British Columbia"],["英属哥伦比亚大学","University of British Columbia"]),
 ("University of Virginia","弗吉尼亚大学",["University of Virginia"],["弗吉尼亚大学","University of Virginia"]),
 ("University of Southern California","南加州大学",["University of Southern California"],["南加州大学","University of Southern California"]),
 ("Carleton University","卡尔顿大学",["Carleton University"],["卡尔顿大学","Carleton University"]),
 ("Oregon State University","俄勒冈州立大学",["Oregon State University"],["俄勒冈州立大学","Oregon State University"]),
 ("Texas A&M University","德州农工大学",["Texas A&M University"],["德州农工大学","Texas A&M"]),
 ("University of Idaho","爱达荷大学",["University of Idaho"],["爱达荷大学","University of Idaho"]),
 ("University of Vermont","佛蒙特大学",["University of Vermont"],["佛蒙特大学","University of Vermont"]),
 ("University of Waterloo","滑铁卢大学",["University of Waterloo"],["滑铁卢大学","University of Waterloo"]),
 ("New Jersey Institute of Technology","新泽西理工学院",["New Jersey Institute of Technology"],["新泽西理工学院"]),
 ("IIT Madras","印度理工学院马德拉斯分校",["IIT Madras"],["IIT Madras"]),
 ("Nanyang Technological University","南洋理工大学",["Nanyang Technological University"],["南洋理工大学","Nanyang Technological"]),
 ("University of Toronto","多伦多大学",[],["多伦多大学","University of Toronto"]),
 ("Georgia Tech","佐治亚理工学院",[],["佐治亚理工学院","Georgia Tech","Georgia Institute of Technology"]),
 ("Stanford University","斯坦福大学",[],["斯坦福大学","Stanford University"]),
 ("Princeton University","普林斯顿大学",[],["普林斯顿大学","Princeton University"]),
 ("Cornell University","康奈尔大学",[],["康奈尔大学","Cornell University"]),
 ("University of Minnesota","明尼苏达大学",[],["明尼苏达大学","University of Minnesota"]),
 ("University of Texas at Austin","德州大学奥斯汀分校",[],["德州大学奥斯汀","University of Texas at Austin","UT Austin"]),
 ("University of Texas at Dallas","德州大学达拉斯分校",[],["德州大学达拉斯","University of Texas at Dallas","UT Dallas"]),
 ("Virginia Tech","弗吉尼亚理工大学",[],["弗吉尼亚理工大学","Virginia Tech"]),
 ("Carnegie Mellon University","卡内基梅隆大学",[],["卡内基梅隆大学","Carnegie Mellon"]),
 ("Purdue University","普渡大学",[],["普渡大学","Purdue University"]),
 ("Arizona State University","亚利桑那州立大学",[],["亚利桑那州立大学","Arizona State University"]),
 ("Samsung","三星",["Samsung"],["三星","Samsung"]),
 ("Intel","英特尔",["Intel"],["英特尔","Intel"]),
 ("Broadcom","博通",["Broadcom"],["博通","Broadcom"]),
 ("Ericsson","爱立信",["Ericsson"],["爱立信","Ericsson"]),
 ("MediaTek","联发科",["MediaTek"],["联发科","MediaTek"]),
 ("TSMC","台积电",["TSMC"],["台积电","TSMC"]),
 ("Texas Instruments","德州仪器",["Texas Instruments"],["德州仪器","Texas Instruments"]),
 ("IBM","IBM",["IBM"],["IBM"]),
 ("Analog Devices","亚德诺半导体",["Analog Devices"],["亚德诺","Analog Devices"]),
 ("Marvell","美满电子",["Marvell"],["美满电子","Marvell"]),
 ("Qualcomm","高通",["Qualcomm"],["高通","Qualcomm"]),
 ("NXP","恩智浦",["NXP"],["恩智浦","NXP"]),
 ("Infineon","英飞凌",["Infineon"],["英飞凌","Infineon"]),
 ("STMicroelectronics","意法半导体",["STMicroelectronics"],["意法半导体","STMicroelectronics"]),
 ("Sony","索尼",["Sony"],["索尼","Sony"]),
 ("Toshiba","东芝",["Toshiba"],["东芝","Toshiba"]),
 ("SK hynix","SK海力士",["SK Hynix"],["SK海力士","SK hynix","SK Hynix"]),
 ("Bosch","博世",["Bosch"],["博世","Bosch"]),
 ("Apple","苹果",["Apple Inc."],["苹果公司","Apple"]),
 ("ETRI","韩国电子通信研究院",
  ["Electronics and Telecommnications Research Institute","Electronics and Telecommunications Research Institute"],
  ["韩国电子通信研究院","ETRI"]),
]
ROLE = re.compile(r'教授|副教授|助理教授|研究员|副研究员|讲师|导师|任职|研究者|研究人员|'
                  r'Professor|professor|researcher|Researcher|faculty|chair|Chair|院士')
def norm_affil(s):
    s = html.unescape(s)
    for en, zh, subs, _ in CANON:
        if any(x in s for x in subs):
            return en
    return None  # uncertain / dept-only: do not merge, keep raw below if clean
def bio_inst(p):
    text = (p.get('bio_zh') or '') + ' ' + (p.get('bio_en') or '')
    best = None
    for en, zh, _, aliases in CANON:
        for a in aliases:
            i = text.find(a)
            if i < 0: continue
            window = text[max(0, i-6):i+len(a)+40]
            if '曾任' in window or '曾在' in window or '曾为' in window: continue
            seg = text[i:i+len(a)+40]
            m = ROLE.search(seg)
            # degree/alumnus mentions (e.g. 硕士（2021年，导师X）) are not current role
            if m and re.search(r'硕士|博士|毕业生|校友|博士生|MPhil|Ph\.?D', seg[:m.start()]):
                continue
            if m:
                cand = (i, -len(a), en)
                if best is None or cand < best: best = cand
    return best[2] if best else None

primary, source = {}, {}
for pid, p in persons.items():
    b = bio_inst(p)
    if b:
        primary[pid], source[pid] = b, 'bio'
        continue
    for s in p.get('institutions') or []:
        n = norm_affil(s)
        if n:
            primary[pid], source[pid] = n, 'affiliation'
            break
        # clean raw single-institution strings only (no dept/lab prefixes)
        raw = html.unescape(s).strip()
        if not re.search(r'Department|Dept\.|Institute of|Laboratory|School of|College of|'
                         r'Key Laboratory|State Key|Center for|Division|Graduate|Member|Fellow|Student', raw):
            primary[pid], source[pid] = raw.split(',')[0].strip(), 'affiliation-raw'
            break

zh_of = {en: zh for en, zh, _, _ in CANON}
students = collections.Counter(e['advisor'] for e in g['advisor_edges'])
members = collections.defaultdict(list)
for pid, inst in primary.items():
    members[inst].append(pid)

# papers: top-venue dedup by DOI (fallback title)
paper_authors = []
for r in g['papers']:
    if r.get('venue') in TOP:
        paper_authors.append((r.get('doi') or r['title'], r.get('year') or 0, r['authors']))

def metrics(pids):
    s = set(pids)
    dois, recent = set(), set()
    for doi, yr, auth in paper_authors:
        if s.intersection(auth):
            dois.add(doi)
            if 2021 <= yr <= 2026: recent.add(doi)
    hs = [(persons[i].get('h_index') or {}).get('h') for i in pids]
    hs = [h for h in hs if h]
    return {
        'power': round(sum((persons[i].get('weighted') or {}).get('score', 0) for i in pids), 1),
        'papers': len(dois), 'recent': len(recent), 'scholars': len(pids),
        'mentors': sum(1 for i in pids if students[i] > 0),
        'students': sum(students[i] for i in pids),
        'h_sum': sum(hs), 'h_n': len(hs),
    }

FIELDS = "pll analog rf rfic rfid trx adc power serdes digital eda device".split()
insts = []
for inst, pids in members.items():
    by_field = {}
    for f in FIELDS:
        sub = [i for i in pids if f in (persons[i].get('fields') or [])]
        if sub: by_field[f] = metrics(sub)
    insts.append({'name': inst, 'name_zh': zh_of.get(inst, ''),
                  'members': sorted(pids, key=lambda i: -(persons[i].get('weighted') or {}).get('score', 0)),
                  'm': metrics(pids), 'by_field': by_field})
insts.sort(key=lambda x: -x['m']['power'])
mem = {pid: {'name': persons[pid]['name'], 'name_zh': persons[pid].get('name_zh'),
             'fields': persons[pid].get('fields') or [],
             'w': (persons[pid].get('weighted') or {}).get('score', 0),
             'h': (persons[pid].get('h_index') or {}).get('h'),
             'students': students[pid]} for pid in primary}
meta = {'persons': len(g['persons']), 'covered': len(primary),
        'coverage_pct': round(100 * len(primary) / len(g['persons']), 1),
        'institutions': len(insts),
        'by_source': dict(collections.Counter(source.values())),
        'method': 'one primary institution per scholar: bio current-role first, else paper affiliation (normalized); uncertain variants not merged'}
out = {'meta': meta, 'institutions': insts, 'members': mem}
open(os.path.join(ROOT, 'site/inst-data.js'), 'w').write(
    'window.INST=' + json.dumps(out, ensure_ascii=False) + ';\n')
print(json.dumps(meta, ensure_ascii=False))
for key in ['power', 'papers', 'recent', 'scholars', 'mentors', 'students', 'h_sum']:
    top = sorted(insts, key=lambda x: -x['m'][key])[:5]
    print(key, [(x['name_zh'] or x['name'], x['m'][key]) for x in top])
