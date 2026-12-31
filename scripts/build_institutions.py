#!/usr/bin/env python3
"""Institution boards -> site/inst-data.js (rerunnable).

Attribution: one primary institution per scholar to avoid double counting.
Priority: (0) affiliation_audit.csv current affiliation (evidence-backed;
deceased/retired-with-no-current-post excluded), (1) current-role institution
named in bio (zh/en; occurrence-level past/degree guards, explicit
现任/转任/起任/后任 transitions win, part-time 兼职/adjunct is last resort),
(2) strict generic bio extraction for institutions outside CANON,
(3) paper-affiliation institution, normalized, (4) clean raw affiliation
segment. Uncertain/ambiguous variants are NOT merged (e.g. bare
"Institute of Microelectronics", "University of California" with no campus,
"Institute of Science" with no Tokyo). Degree institutions are never counted
as current role. Coverage disclosed in meta.
Metrics are in-library only; not an institution quality ranking.
"""
import json, collections, re, os, html, csv, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = json.load(open(os.path.join(ROOT, 'data/graph.json')))
persons = {p['id']: p for p in g['persons']}
TOP = set("ISSCC VLSI IEDM CICC ESSCIRC A-SSCC RFIC ISCAS DAC ICCAD DATE ASP-DAC "
          "JSSC TCAS-I TCAS-II TMTT TCAD TED TVLSI".split())

# CANON entries: (en, zh, extra affiliation substrings, extra bio aliases).
# en is always an affiliation substring; zh+en are always bio aliases.
# Affiliation substrings match case/accent/punctuation-insensitively;
# single-word or short substrings require word boundaries (Intel !=
# Intelligence); "=x" requires an exact comma segment; "re:x" is a regex
# on the unescaped, case-folded string. Longest match wins.
CANON = [
 # ---- China ----
 # expand22: Shenzhen graduate school is the same university (existing
 # precedent); the 1 in-graph 清华大学深圳 mention already maps here
 ("Tsinghua University","清华大学",["BNRist"],
  ["清华大学深圳研究生院","清华大学深圳"]),
 # expand20: 北京医科大学 merged into Peking University (2000)
 ("Peking University","北京大学",[],["北京医科大学","京师大学堂"]),
 # expand20: 上海医科大学 merged into Fudan University (2000)
 ("Fudan University","复旦大学",[],["上海医科大学","复旦公学"]),
 # expand21: 上海第二医科大学 merged into SJTU (2005)
 ("Shanghai Jiao Tong University","上海交通大学",[],["上海交通大学","Shanghai Jiao Tong","上海第二医科大学","南洋公学"]),
 # expand20: 杭州大学/浙江医科大学 merged into Zhejiang University (1998)
 ("Zhejiang University","浙江大学",[],["杭州大学","浙江医科大学","求是书院"]),
 ("University of Science and Technology of China","中国科学技术大学",[],[]),
 # expand20: 成都电讯工程学院 renamed UESTC (1988)
 ("University of Electronic Science and Technology of China","电子科技大学",["UESTC"],["UESTC","成都电讯工程学院"]),
 # expand21: 西北电讯工程学院 renamed Xidian University (1988)
 ("Xidian University","西安电子科技大学",[],["西北电讯工程学院"]),
 # expand20: 杭州电子工业学院 renamed Hangzhou Dianzi University (2004)
 ("Hangzhou Dianzi University","杭州电子科技大学",[],["杭州电子工业学院"]),
 # expand20: 桂林电子工业学院 renamed Guilin Univ. of Electronic Tech. (2006)
 ("Guilin University of Electronic Technology","桂林电子科技大学",[],["桂林电子工业学院"]),
 # expand22: Shenzhen/Weihai campuses are the same university (existing
 # precedent; in-graph 哈尔滨工业大学（深圳）10 人 8 已归此、2 过期学生记录未覆盖,
 # 哈尔滨工业大学（威海）17 人全已归此, sandbox-verified no flip)
 ("Harbin Institute of Technology","哈尔滨工业大学",["HIT"],
  ["HIT","哈工大","哈尔滨工业大学（深圳）","哈尔滨工业大学（威海）",
   "哈尔滨工业大学威海校区"]),
 ("Harbin Engineering University","哈尔滨工程大学",[],["哈尔滨船舶工程学院"]),
 # expand21: 南京工学院 renamed Southeast University (1988);
 # 南京铁道医学院 merged into it (2000)
 ("Southeast University","东南大学",[],["南京工学院","南京铁道医学院"]),
 ("Nanjing University","南京大学",[],["金陵大学"]),
 ("Nanjing University of Science and Technology","南京理工大学",[],["华东工学院"]),
 ("Nanjing University of Aeronautics and Astronautics","南京航空航天大学",[],
  ["南京航空学院"]),
 ("Nanjing University of Posts and Telecommunications","南京邮电大学",[],
  ["南京邮电学院"]),
 # expand21: 北京工业学院 renamed Beijing Institute of Technology (1988)
 ("Beijing Institute of Technology","北京理工大学",[],["北京工业学院"]),
 ("Beijing University of Technology","北京工业大学",[],[]),
 ("Beijing Jiaotong University","北京交通大学",[],["北方交通大学","北京铁道学院"]),
 # expand21: 北京航空学院 renamed Beihang University (1988)
 ("Beihang University","北京航空航天大学",[],["北航","北京航空学院"]),
 ("Tianjin University","天津大学",[],["北洋大学"]),
 # expand19: 华中理工大学 merged into HUST (2000)
 # expand20: 同济医科大学 also merged into HUST (2000)
 ("Huazhong University of Science and Technology","华中科技大学",[],
  # expand21: 华中工学院 renamed 华中理工大学 (1988), then merged (2000)
  ["华中理工大学","同济医科大学","华中工学院"]),
 # expand19: 武汉测绘科技大学 merged into Wuhan University (2000)
 ("Wuhan University","武汉大学",[],
  # expand21: 武汉水利电力大学/湖北医科大学 merged into Wuhan Univ. (2000)
  ["武汉测绘科技大学","武汉水利电力大学","湖北医科大学"]),
 # expand21: 中山医科大学 merged into Sun Yat-sen University (2001);
 # Taiwan's National Sun Yat-sen University stays a separate entry below
 ("Sun Yat-sen University","中山大学",[],["中山医科大学","中山大学深圳校区"]),
 # expand21: 华南工学院 renamed SCUT (1988)
 ("South China University of Technology","华南理工大学",[],["华南工学院"]),
 ("Shenzhen University","深圳大学",[],[]),
 ("Southern University of Science and Technology","南方科技大学",["SUSTech"],["SUSTech","南科大"]),
 ("ShanghaiTech University","上海科技大学",["Shanghaitech University"],["ShanghaiTech","上科大"]),
 ("Westlake University","西湖大学",[],[]),
 ("East China Normal University","华东师范大学",[],[]),
 ("Guangdong University of Technology","广东工业大学",[],
  ["广东工学院","广东机械学院"]),
 ("Guangdong Technion - Israel Institute of Technology","广东以色列理工学院",
  ["Guangdong Technion"],["广东以色列理工","Guangdong Technion"]),
 ("Northwestern Polytechnical University","西北工业大学",[],["西北工学院"]),
 # expand20: 西安医科大学 merged into Xi'an Jiaotong University (2000)
 ("Xi'an Jiaotong University","西安交通大学",["Xian Jiaotong University"],["西安医科大学"]),
 # expand21: 大连工学院 renamed Dalian University of Technology (1988)
 ("Dalian University of Technology","大连理工大学",[],["大连工学院"]),
 # expand19: 吉林工业大学 merged into Jilin University (2000)
 ("Jilin University","吉林大学",[],
  # expand21: 白求恩医科大学/长春科技大学/长春邮电学院 merged into Jilin Univ. (2000)
  ["吉林工业大学","白求恩医科大学","长春科技大学","长春邮电学院"]),
 # expand21: 山东医科大学/山东工业大学 merged into Shandong University (2000)
 ("Shandong University","山东大学",[],["山东医科大学","山东工业大学"]),
 ("Xiamen University","厦门大学",[],[]),
 ("Hunan University","湖南大学",[],[]),
 # expand21: 重庆建筑大学 merged into Chongqing University (2000)
 ("Chongqing University","重庆大学",[],["重庆建筑大学"]),
 ("Sichuan University","四川大学",[],
  # expand21: 成都科技大学 merged into Sichuan Univ. (1994),
  # 华西医科大学 merged into it (2000)
  ["成都科技大学","华西医科大学"]),
 # expand19: exact entry so a current-role bio normalizes instead of a
 # zh generic fragment; paper-affiliation wording alone still does not
 # qualify (Zhizhan Yang stays uncovered, sandbox-verified)
 ("Southwest Jiaotong University","西南交通大学",[],["唐山铁道学院"]),
 ("National University of Defense Technology","国防科技大学",[],["长沙工学院"]),
 ("Institute of Microelectronics, Chinese Academy of Sciences","中科院微电子研究所",
  ["Institute of Microelectronics of the Chinese Academy of Sciences",
   "Institute of Microelectronics, Chinese Academy of Sciences"],
  ["中国科学院微电子研究所","中科院微电子所","中国科学院微电子所"]),
 ("Institute of Semiconductors, Chinese Academy of Sciences","中科院半导体研究所",
  ["Institute of Semiconductors of the Chinese Academy of Sciences"],
  ["中国科学院半导体研究所","中科院半导体所","中国科学院半导体所"]),
 ("Institute of Computing Technology, Chinese Academy of Sciences","中科院计算技术研究所",
  ["Institute of Computing Technology of the Chinese Academy of Sciences"],
  ["中国科学院计算技术研究所","中科院计算所"]),
 ("Institute of Automation, Chinese Academy of Sciences","中科院自动化研究所",
  ["Institute of Automation of the Chinese Academy of Sciences"],
  ["中国科学院自动化研究所","中科院自动化所"]),
 # expand19: UCAS is a distinct university, not a CAS institute; the two
 # current dual-role bios (CAS institute + UCAS) keep the institute as
 # primary (earliest tier-1 mention), sandbox-verified no flip
 ("University of Chinese Academy of Sciences","中国科学院大学",
  # bare 国科大 NOT added: also used for 国防科技大学, ambiguous
  ["UCAS"],["UCAS","中国科学院研究生院"]),
 # ---- Hong Kong / Macau / Taiwan ----
 ("University of Hong Kong","香港大学",["HKU"],["HKU"]),
 # expand22: CUHK-Shenzhen is a distinct university, not the Hong Kong
 # campus (HKUST (Guangzhou) precedent); 0 in-graph hits, the longer
 # name drops the contained 香港中文大学/CUHK occurrence
 ("Chinese University of Hong Kong, Shenzhen","香港中文大学（深圳）",
  ["CUHK-Shenzhen"],["CUHK-Shenzhen","港中深"]),
 ("Chinese University of Hong Kong","香港中文大学",["CUHK"],["CUHK","港中文"]),
 ("Hong Kong University of Science and Technology (Guangzhou)","香港科技大学（广州）",
  [],["HKUST (Guangzhou)","港科大（广州）"]),
 ("Hong Kong University of Science and Technology","香港科技大学",["HKUST"],["HKUST","港科大"]),
 ("City University of Hong Kong","香港城市大学",
  ["City Polytechnic of Hong Kong"],
  ["港城大","City Polytechnic of Hong Kong","香港城市理工学院"]),
 ("Hong Kong Polytechnic University","香港理工大学",
  ["Hong Kong Polytechnic"],
  ["港理工","Hong Kong Polytechnic","香港理工学院"]),
 ("Hong Kong Baptist University","香港浸会大学",
  ["HKBU","Hong Kong Baptist College"],
  ["HKBU","Hong Kong Baptist College","香港浸会学院"]),
 ("University of Macau","澳门大学",["University of East Asia"],
  ["University of East Asia","东亚大学"]),
 ("Macau University of Science and Technology","澳门科技大学",[],[]),
 ("Macao Polytechnic University","澳门理工大学",
  ["Macau Polytechnic University","Macao Polytechnic Institute"],
  ["Macao Polytechnic Institute","澳门理工学院"]),
 ("National Taiwan University","国立台湾大学",
  ["Taihoku Imperial University"],
  ["台湾大学","台北帝国大学","Taihoku Imperial University"]),
 # expand17: 台湾清华大学/清华大学（新竹） are NTHU, not Beijing Tsinghua;
 # the longer alias occurrence drops the contained 清华大学 occurrence
 ("National Tsing Hua University","清华大学（台湾）",[],
  ["国立清华大学","National Tsing Hua","台湾清华大学",
   "清华大学（新竹）","清华大学(新竹)"]),
 # National Yang-Ming University merged into NYCU (2021), same as Chiao Tung
 ("National Yang Ming Chiao Tung University","阳明交通大学",
  ["National Chiao Tung University","National Chiao-Tung University",
   "National Yang-Ming University"],
  ["国立阳明交通大学","国立交通大学","National Chiao Tung","NYCU",
   "台湾交通大学","台湾阳明交通大学",
   "国立阳明大学","National Yang-Ming University"]),
 ("National Cheng Kung University","国立成功大学",[],
  ["成功大学","台湾省立成功大学"]),
 # expand18: 台湾中央大学 is NCU; bare 中央大学 stays ambiguous/unmerged
 ("National Central University","国立中央大学",[],["台湾中央大学"]),
 ("National Sun Yat-sen University","台湾中山大学",[],["国立中山大学"]),
 ("National Chung Cheng University","国立中正大学",[],["中正大学"]),
 ("National Taipei University","国立台北大学",[],["台北大学"]),
 ("National Chung Hsing University","国立中兴大学",[],["台湾中兴大学","中兴大学"]),
 ("Tamkang University","淡江大学",[],["淡江文理学院"]),
 ("Tunghai University","东海大学",[],["台湾东海大学"]),
 # expand20: "Chung Hua University" is the space variant of the same
 # Hsinchu university (Yao-Huang Kao bio_en), not a distinct school
 ("Chung-Hua University","中华大学",["Chung Hua University"],["Chung Hua University"]),
 ("Industrial Technology Research Institute","台湾工业技术研究院",["ITRI"],["工业技术研究院","ITRI","工研院"]),
 # ---- Japan / Korea / Singapore / India ----
 ("University of Tokyo","东京大学",["The University of Tokyo"],["東京大学"]),
 # Tokyo Institute of Technology + Tokyo Medical and Dental University
 # merged into Institute of Science Tokyo (2024)
 ("Institute of Science Tokyo","东京科学大学",
  ["Tokyo Institute of Technology","Science Tokyo",
   "Tokyo Medical and Dental University"],
  ["东京工业大学","Tokyo Institute of Technology","Science Tokyo",
   "东京医科齿科大学","Tokyo Medical and Dental University",
   # expand20: zh rendering paired with Institute of Science Tokyo
   # in-graph (Yuxuan Liu); prevents a zh generic fragment
   "日本科学技术大学"]),
 ("Kyoto University","京都大学",[],[]),
 ("Osaka University","大阪大学",[],[]),
 ("Nagoya University","名古屋大学",[],[]),
 ("Kyushu University","九州大学",[],[]),
 ("Hokkaido University","北海道大学",[],[]),
 ("Waseda University","早稻田大学",[],["早稲田大学"]),
 ("Keio University","庆应义塾大学",[],["慶應義塾大学"]),
 ("Hiroshima University","广岛大学",[],["広島大学"]),
 # expand20: exact entry so a future current-role bio normalizes instead
 # of a generic fragment; the one in-graph mention is past-only
 # (Masanori Furuta, primary Toshiba, sandbox-verified no flip).
 # Bare 罗马大学/University of Rome deliberately NOT added: Sapienza vs
 # Roma Tre vs Tor Vergata is ambiguous (Francesco Amato past postdoc)
 ("Shizuoka University","静冈大学",[],["静岡大学"]),
 ("Osaka Institute of Technology","大阪工业大学",[],["大阪工業大学"]),
 ("National Institute of Advanced Industrial Science and Technology","日本产业技术综合研究所",
  ["AIST"],["产业技术综合研究所","AIST","产综研","産業技術総合研究所"]),
 ("RIKEN","理化学研究所",[],["理研"]),
 ("Semiconductor Technology Academic Research Center","STARC",
  ["Semiconductor Technology Academic Research Center (STARC)"],["STARC"]),
 ("KAIST","KAIST",["Korea Advanced Institute of Science and Technology"],
  ["韩国科学技术院","Korea Advanced Institute of Science and Technology"]),
 ("Seoul National University","首尔大学",[],["首尔国立大学"]),
 ("Sungkyunkwan University","成均馆大学",[],["韩国成均馆大学"]),
 ("POSTECH","浦项科技大学",["Pohang University of Science and Technology"],
  ["Pohang University of Science and Technology","浦项工科大学"]),
 ("UNIST","蔚山科学技术院",["Ulsan National Institute of Science and Technology"],
  ["Ulsan National Institute of Science and Technology"]),
 ("Hanyang University","汉阳大学",[],[]),
 ("Yonsei University","延世大学",[],[]),
 ("Korea University","高丽大学",[],[]),
 ("Sogang University","西江大学",[],[]),
 ("Hongik University","弘益大学",[],[]),
 ("Kyung Hee University","庆熙大学",[],[]),
 ("Kwangwoon University","光云大学",[],["韩国光云大学"]),
 ("Chung-Ang University","韩国中央大学",[],[]),
 ("Kyungpook National University","庆北大学",[],[]),
 ("Chungbuk National University","忠北大学",[],[]),
 ("Ajou University","亚洲大学（韩国）",[],[]),
 ("Handong Global University","韩东全球大学",[],[]),
 ("ETRI","韩国电子通信研究院",
  ["Electronics and Telecommnications Research Institute",
   "Electronics and Telecommunications Research Institute"],[]),
 ("Korea Institute of Science and Technology","韩国科学技术研究院",["KIST"],["KIST"]),
 ("Korea Aerospace Research Institute","韩国航空宇宙研究院",[],[]),
 ("National University of Singapore","新加坡国立大学",[],["NUS"]),
 ("Nanyang Technological University","南洋理工大学",[],["新加坡南洋理工大学"]),
 ("Singapore University of Technology and Design","新加坡科技设计大学",["SUTD"],["SUTD"]),
 ("Institute of Microelectronics, A*STAR","新加坡微电子研究院",
  ["Agency for Science, Technology and Research"],[]),
 ("IIT Madras","印度理工学院马德拉斯分校",
  ["Indian Institute of Technology Madras"],["Indian Institute of Technology Madras"]),
 ("IIT Bombay","印度理工学院孟买分校",["Indian Institute of Technology Bombay"],
  ["Indian Institute of Technology Bombay"]),
 ("IIT Delhi","印度理工学院德里分校",["Indian Institute of Technology Delhi"],
  ["Indian Institute of Technology Delhi"]),
 ("Indian Institute of Science","印度科学研究所",["IISc"],["IISc"]),
 ("IIT Kanpur","印度理工学院坎普尔分校",
  ["Indian Institute of Technology Kanpur"],
  ["Indian Institute of Technology Kanpur"]),
 ("Universiti Malaya","马来亚大学",["University of Malaya"],
  ["University of Malaya"]),
 ("Burapha University","泰国东方大学",[],["泰国东方大学"]),
 ("Vango Technologies","杭州万高科技",[],["万高科技"]),
 # ---- Europe ----
 ("Politecnico di Milano","米兰理工大学",[],[]),
 ("Politecnico di Torino","都灵理工大学",[],[]),
 ("University of Padova","帕多瓦大学",
  ["University of Padua","Universita degli Studi di Padova"],
  ["University of Padua","Università degli Studi di Padova"]),
 ("University of Pavia","帕维亚大学",["Universita degli Studi di Pavia"],
  ["Università degli Studi di Pavia"]),
 ("University of Bologna","博洛尼亚大学",["Universita di Bologna"],
  ["Università di Bologna"]),
 ("University of Perugia","佩鲁贾大学",["Universita degli Studi di Perugia"],
  ["意大利佩鲁贾大学","Università degli Studi di Perugia"]),
 ("University of Catania","卡塔尼亚大学",["Universita degli Studi di Catania"],
  ["Università degli Studi di Catania"]),
 ("Istituto Italiano di Tecnologia","意大利技术研究院",
  ["Italian Institute of Technology"],["意大利理工学院","Italian Institute of Technology"]),
 ("Delft University of Technology","代尔夫特理工大学",
  ["TU Delft","Kavli Institute of Nanoscience","Technische Hogeschool Delft"],
  ["TU Delft","Technische Hogeschool Delft"]),
 ("University of Twente","特温特大学",["Technische Hogeschool Twente"],
  ["特文特大学","Technische Hogeschool Twente"]),
 ("TU Eindhoven","埃因霍温理工大学",
  ["Eindhoven University of Technology","Technische Hogeschool Eindhoven"],
  ["Eindhoven University of Technology","Technische Hogeschool Eindhoven"]),
 ("ETH Zürich","苏黎世联邦理工学院",
  ["ETH Zurich","=ETH","Eidgenossische Technische Hochschule Zurich"],
  ["ETH Zurich","ETH","Eidgenössische Technische Hochschule Zürich"]),
 ("EPFL","洛桑联邦理工学院",
  ["Ecole Polytechnique Federale de Lausanne"],
  ["École Polytechnique Fédérale de Lausanne"]),
 # expand19: 荷语鲁汶大学/荷语布鲁塞尔自由大学 are the exact Dutch-side
 # names; bare 鲁汶大学/布鲁塞尔自由大学 could denote UCLouvain/ULB in a
 # future bio (0 such hits now), the qualified forms cannot
 ("KU Leuven","鲁汶大学",["Katholieke Universiteit Leuven"],
  ["荷语鲁汶大学","Katholieke Universiteit Leuven"]),
 ("Vrije Universiteit Brussel","布鲁塞尔自由大学",["VUB"],
  ["VUB","荷语布鲁塞尔自由大学"]),
 ("Ghent University","根特大学",["Universiteit Gent","UGent"],
  ["Universiteit Gent","UGent"]),
 ("imec","imec",["=Imc","Holst Centre"],[]),
 ("University College Dublin","都柏林大学学院",[],["都柏林大学"]),
 ("Johannes Kepler University Linz","林茨大学",
  ["Johannes Kepler University","Johannes Kepler Universitat Linz"],
  ["Johannes Kepler","Johannes Kepler Universität Linz"]),
 ("TU Wien","维也纳工业大学",
  ["Vienna University of Technology","Technische Hochschule Wien"],
  ["Vienna University of Technology","Technische Hochschule Wien"]),
 ("TU Graz","格拉茨工业大学",
  ["Graz University of Technology","Technische Hochschule Graz"],
  ["Graz University of Technology","Technische Hochschule Graz"]),
 ("Institute of Science and Technology Austria","奥地利科学技术研究所",["ISTA"],["ISTA"]),
 ("RWTH Aachen University","亚琛工业大学",
  ["RWTH Aachen","Technische Hochschule Aachen"],
  ["RWTH Aachen","Technische Hochschule Aachen"]),
 ("Technical University of Munich","慕尼黑工业大学",
  ["Technische Universitaet Muenchen","TUM","Technische Hochschule Muenchen"],
  ["Technische Universität München","TUM","Technische Hochschule München"]),
 # expand18: English "Technical University of X" forms (generic extraction
 # cannot capture them: bare "Technical University" is ambiguous-blocked)
 ("TU Dresden","德累斯顿工业大学",
  ["Technische Universitaet Dresden","Dresden University of Technology",
   "Technische Hochschule Dresden"],
  ["Technische Universität Dresden","Technical University of Dresden",
   "Dresden University of Technology","Technische Hochschule Dresden"]),
 ("University of Stuttgart","斯图加特大学",["Technische Hochschule Stuttgart"],
  ["Technische Hochschule Stuttgart"]),
 ("Ruhr University Bochum","波鸿鲁尔大学",[],[]),
 ("TU Braunschweig","布伦瑞克工业大学",
  ["Technische Universitaet Braunschweig","Technische Hochschule Braunschweig"],
  ["Technische Universität Braunschweig",
   "Technical University of Braunschweig",
   "Technische Hochschule Braunschweig"]),
 ("TU Berlin","柏林工业大学",
  ["Technische Universitaet Berlin","Technische Universitat Berlin",
   "Technische Hochschule Berlin"],
  ["Technische Universität Berlin","Technical University of Berlin",
   "Technische Hochschule Berlin"]),
 ("University of the Bundeswehr Munich","慕尼黑联邦国防军大学",
  ["University of the Armed Forces Munich"],
  ["慕尼黑联邦国防大学","Universität der Bundeswehr München"]),
 ("FAU Erlangen-Nürnberg","埃尔朗根-纽伦堡大学",
  ["Friedrich-Alexander-Universitaet","University of Erlangen"],
  ["Friedrich-Alexander-Universität","University of Erlangen-Nuremberg",
   "FAU Erlangen"]),
 ("IHP","IHP",
  ["Leibniz Institute for High Performance Microelectronics",
   "Leibniz Institute for Innovative Microelectronics",
   "Leibniz-Institut fur innovative Mikroelektronik"],
  ["莱布尼茨高性能微电子研究所",
   "Leibniz Institute for Innovative Microelectronics",
   "Leibniz-Institut für innovative Mikroelektronik"]),
 ("Fraunhofer Institute","弗劳恩霍夫研究所",
  ["Fraunhofer","Fraunhofer-Gesellschaft"],
  ["Fraunhofer","弗劳恩霍夫","Fraunhofer-Gesellschaft"]),
 ("King's College London","伦敦国王学院",[],[]),
 ("Imperial College London","帝国理工学院",
  ["Imperial College of Science Technology and Medicine"],
  ["Imperial College of Science, Technology and Medicine"]),
 ("University of Cambridge","剑桥大学",[],[]),
 ("University of Oxford","牛津大学",[],[]),
 ("University of Edinburgh","爱丁堡大学",[],[]),
 # expand21: UMIST merged into University of Manchester (2004)
 ("University of Manchester","曼彻斯特大学",
  ["University of Manchester Institute of Science and Technology","UMIST"],
  ["University of Manchester Institute of Science and Technology","UMIST"]),
 ("University of Bordeaux","波尔多大学",["Univ. Bordeaux","Universite de Bordeaux"],
  ["Université de Bordeaux"]),
 ("Lund University","隆德大学",["Lunds universitet"],
  ["瑞典隆德大学","Lunds universitet"]),
 ("KTH Royal Institute of Technology","瑞典皇家理工学院",
  ["KTH","Kungliga Tekniska hogskolan"],["KTH","Kungliga Tekniska högskolan"]),
 ("Chalmers University of Technology","查尔姆斯理工大学",
  ["Chalmers tekniska hogskola"],["Chalmers tekniska högskola"]),
 ("Uppsala University","乌普萨拉大学",["Uppsala universitet"],
  ["Uppsala universitet"]),
 # Helsinki University of Technology merged into Aalto University (2010)
 ("Aalto University","阿尔托大学",
  ["Helsinki University of Technology","Helsingin teknillinen korkeakoulu"],
  ["芬兰阿尔托大学","赫尔辛基理工大学","Helsinki University of Technology",
   "Helsingin teknillinen korkeakoulu"]),
 ("Technical University of Denmark","丹麦技术大学",
  ["DTU","Danmarks Tekniske Universitet"],
  ["DTU","Danmarks Tekniske Universitet"]),
 ("CEA-Leti","CEA-Leti",["CEA Leti"],[]),
 ("Tyndall National Institute","廷德尔国家研究所",["Tyndall"],["Tyndall"]),
 ("VTT","VTT",["VTT Technical Research Centre","Teknologian tutkimuskeskus VTT"],
  ["Teknologian tutkimuskeskus VTT"]),
 ("CSEM","CSEM",["Centre Suisse d'Electronique et de Microtechnique"],
  ["Centre Suisse d'Électronique et de Microtechnique"]),
 # ---- North America ----
 ("MIT","麻省理工学院",["Massachusetts Institute of Technology"],
  ["Massachusetts Institute of Technology"]),
 ("Harvard University","哈佛大学",[],["Harvard"]),
 ("Yale University","耶鲁大学",[],["Yale"]),
 ("Princeton University","普林斯顿大学",["College of New Jersey"],
  ["Princeton","College of New Jersey"]),
 ("Columbia University","哥伦比亚大学",[],[]),
 ("Cornell University","康奈尔大学",[],["Cornell"]),
 ("Brown University","布朗大学",[],[]),
 ("Dartmouth College","达特茅斯学院",[],[]),
 ("University of Pennsylvania","宾夕法尼亚大学",[],["UPenn"]),
 ("Pennsylvania State University","宾夕法尼亚州立大学",
  ["Penn State","Pennsylvania State College"],
  ["Penn State","Pennsylvania State College"]),
 ("Carnegie Mellon University","卡内基梅隆大学",
  ["CMU","Carnegie Institute of Technology"],
  ["CMU","Carnegie Institute of Technology"]),
 ("University of Pittsburgh","匹兹堡大学",
  ["Western University of Pennsylvania"],
  ["Western University of Pennsylvania"]),
 ("New York University","纽约大学",["NYU"],["NYU"]),
 ("Rensselaer Polytechnic Institute","伦斯勒理工学院",["RPI"],["RPI"]),
 ("Rochester Institute of Technology","罗切斯特理工学院",[],[]),
 ("University of Rochester","罗切斯特大学",[],[]),
 ("Syracuse University","雪城大学",[],[]),
 ("Rutgers University","罗格斯大学",[],[]),
 ("New Jersey Institute of Technology","新泽西理工学院",
  ["Newark College of Engineering"],["Newark College of Engineering"]),
 ("Stevens Institute of Technology","史蒂文斯理工学院",[],[]),
 ("Illinois Institute of Technology","伊利诺伊理工学院",
  ["Armour Institute of Technology","Lewis Institute"],
  ["Armour Institute of Technology","Lewis Institute"]),
 ("University of Maryland, College Park","马里兰大学帕克分校",
  ["University of Maryland","Maryland Agricultural College"],
  ["马里兰大学","University of Maryland","Maryland Agricultural College"]),
 # expand22: Baltimore/UMBC are separate campuses, not College Park;
 # 0 in-graph hits, longer names drop the contained bare Maryland alias
 ("University of Maryland, Baltimore County","马里兰大学巴尔的摩县分校",
  ["UMBC"],["UMBC"]),
 ("University of Maryland, Baltimore","马里兰大学巴尔的摩分校",[],[]),
 ("Johns Hopkins University","约翰斯·霍普金斯大学",[],["霍普金斯大学","Johns Hopkins"]),
 ("George Mason University","乔治梅森大学",[],[]),
 ("Virginia Tech","弗吉尼亚理工大学",
  ["Virginia Polytechnic Institute"],["弗吉尼亚理工学院","Virginia Polytechnic Institute",
   "Virginia Polytechnic Institute and State University"]),
 ("University of Virginia","弗吉尼亚大学",[],[]),
 ("Duke University","杜克大学",[],[]),
 ("North Carolina State University","北卡罗来纳州立大学",
  ["NC State","North Carolina State College"],
  ["NC State","North Carolina State College"]),
 ("University of North Carolina at Chapel Hill","北卡罗来纳大学教堂山分校",[],[]),
 ("Georgia Tech","佐治亚理工学院",
  ["Georgia Institute of Technology","Georgia School of Technology"],
  ["Georgia Institute of Technology","Georgia School of Technology"]),
 ("University of Florida","佛罗里达大学",[],[]),
 ("University of Central Florida","中佛罗里达大学",
  ["Florida Technological University"],["Florida Technological University"]),
 ("University of Miami","迈阿密大学",[],[]),
 ("Auburn University","奥本大学",["Alabama Polytechnic Institute"],
  ["Alabama Polytechnic Institute"]),
 ("University of Tennessee","田纳西大学",[],[]),
 ("Vanderbilt University","范德堡大学",[],[]),
 ("Clemson University","克莱姆森大学",["Clemson Agricultural College"],
  ["Clemson Agricultural College"]),
 ("University of Cincinnati","辛辛那提大学",[],[]),
 ("Ohio State University","俄亥俄州立大学",["The Ohio State University"],[]),
 ("Case Western Reserve University","凯斯西储大学",
  ["Case School of Applied Science","Western Reserve University"],
  ["Case School of Applied Science","Western Reserve University"]),
 ("University of Michigan","密歇根大学",[],[]),
 # expand21: Dearborn is a separate campus, not Ann Arbor; the one
 # in-graph mention is past-only (Chris Mi, primary San Diego State
 # University, sandbox-verified no flip). Bare "University of Michigan"
 # occurrence inside the longer Dearborn name is dropped by containment.
 # Flint has 0 in-graph hits and is not added.
 ("University of Michigan-Dearborn","密歇根大学迪尔伯恩分校",[],[]),
 # expand22: Flint is likewise a separate campus, not Ann Arbor; 0 hits
 ("University of Michigan-Flint","密歇根大学弗林特分校",[],[]),
 ("Michigan State University","密歇根州立大学",
  ["Michigan State College","Michigan Agricultural College"],
  ["Michigan State College","Michigan Agricultural College"]),
 ("Wayne State University","韦恩州立大学",[],[]),
 ("University of Wisconsin-Madison","威斯康星大学麦迪逊分校",
  ["University of Wisconsin - Madison","University of Wisconsin, Madison"],[]),
 ("University of Minnesota","明尼苏达大学",[],[]),
 ("University of Illinois Urbana-Champaign","伊利诺伊大学厄巴纳-香槟分校",
  ["University of Illinois at Urbana-Champaign","=University of Illinois","UIUC"],
  ["伊利诺伊大学厄巴纳-香槟分校","伊利诺伊大学香槟分校","UIUC"]),
 ("University of Illinois Chicago","伊利诺伊大学芝加哥分校",
  ["University of Illinois at Chicago","UIC",
   "University of Illinois at Chicago Circle"],
  ["UIC","University of Illinois at Chicago Circle"]),
 ("University of Chicago","芝加哥大学",[],[]),
 ("Northwestern University","西北大学（美国）",[],[]),
 ("Northeastern University","美国东北大学",[],[]),
 ("Purdue University","普渡大学",[],[]),
 # expand22: Northwest is a separate campus, not West Lafayette; 0 hits
 ("Purdue University Northwest","普渡大学西北分校",[],[]),
 ("University of Notre Dame","圣母大学",[],[]),
 ("Iowa State University","爱荷华州立大学",["Iowa State College"],
  ["Iowa State College"]),
 ("University of Iowa","爱荷华大学",[],[]),
 ("Washington University in St. Louis","圣路易斯华盛顿大学",
  ["Washington University in St Louis"],[]),
 ("University of Missouri","密苏里大学",[],[]),
 ("Texas A&M University","德州农工大学",
  ["Agricultural and Mechanical College of Texas"],
  ["得克萨斯农工大学","德克萨斯农工大学","Texas A&M",
   "Agricultural and Mechanical College of Texas"]),
 ("University of Texas at Austin","德州大学奥斯汀分校",
  ["University of Texas, Austin","UT Austin"],
  ["得克萨斯大学奥斯汀分校","德克萨斯大学奥斯汀分校","德州大学奥斯汀","UT Austin"]),
 ("University of Texas at Dallas","德州大学达拉斯分校",
  ["University of Texas, Dallas","UT Dallas"],
  ["得克萨斯大学达拉斯分校","德克萨斯大学达拉斯分校","德州大学达拉斯","UT Dallas"]),
 ("Texas Tech University","德州理工大学",["Texas Technological College"],
  ["Texas Technological College"]),
 ("University of Houston","休斯顿大学",[],[]),
 ("Rice University","莱斯大学",
  ["Rice Institute","William Marsh Rice Institute"],
  ["Rice Institute","William Marsh Rice Institute"]),
 ("Southern Methodist University","南卫理公会大学",[],[]),
 ("University of Colorado Boulder","科罗拉多大学博尔德分校",["CU Boulder"],["CU Boulder"]),
 ("Colorado State University","科罗拉多州立大学",
  ["Colorado Agricultural College"],["Colorado Agricultural College"]),
 ("University of Utah","犹他大学",["University of Deseret"],
  ["University of Deseret"]),
 ("Arizona State University","亚利桑那州立大学",
  ["Arizona State Teachers College","Tempe Normal School"],
  ["Arizona State Teachers College","Tempe Normal School"]),
 ("University of Arizona","亚利桑那大学",[],[]),
 ("University of New Mexico","新墨西哥大学",[],[]),
 ("Brigham Young University","杨百翰大学",["Brigham Young Academy"],
  ["Brigham Young Academy"]),
 ("UC Berkeley","加州大学伯克利分校",
  ["re:university of california[^;]*berkeley","University of California Berkeley"],
  ["University of California, Berkeley","University of California Berkeley"]),
 ("UCLA","加州大学洛杉矶分校",
  ["re:university of california[^;]*los angeles","University of California at Los Angles"],
  ["University of California, Los Angeles","University of California at Los Angeles"]),
 ("UC San Diego","加州大学圣迭戈分校",
  ["re:university of california[^;]*san diego","UCSD"],
  ["加州大学圣地亚哥分校","University of California, San Diego","UCSD"]),
 ("UC Santa Barbara","加州大学圣塔芭芭拉分校",
  ["re:university of california[^;]*(santa barbara|santa babara)","UCSB"],
  ["University of California, Santa Barbara","UCSB"]),
 ("UC Irvine","加州大学欧文分校",
  ["re:university of california[^;]*irvine","UCI"],
  ["University of California, Irvine","UCI"]),
 ("UC Riverside","加州大学河滨分校",
  ["re:university of california[^;]*riverside","UCR"],
  ["University of California, Riverside","UCR"]),
 ("UC Davis","加州大学戴维斯分校",
  ["re:university of california[^;]*davis"],
  ["University of California, Davis"]),
 ("UC Santa Cruz","加州大学圣克鲁兹分校",
  ["re:university of california[^;]*santa cruz","UCSC"],
  ["University of California, Santa Cruz","UCSC"]),
 # expand22: Merced campus was missing; generic extraction captures only
 # the ambiguous bare "University of California" from its full name
 ("UC Merced","加州大学默塞德分校",
  ["re:university of california[^;]*merced"],
  ["University of California, Merced"]),
 ("UC San Francisco","加州大学旧金山分校",
  ["re:university of california[^;]*san francisco","UCSF"],
  ["University of California, San Francisco","UCSF"]),
 ("Caltech","加州理工学院",
  ["California Institute of Technology","Throop College of Technology",
   "Throop Polytechnic Institute"],
  ["California Institute of Technology","Throop College of Technology",
   "Throop Polytechnic Institute"]),
 ("Stanford University","斯坦福大学",["Leland Stanford Junior University"],
  ["Stanford","Leland Stanford Junior University"]),
 ("University of Southern California","南加州大学",[],[]),
 ("San Jose State University","圣何塞州立大学",["San Jose State College"],
  ["San Jose State College"]),
 ("Santa Clara University","圣克拉拉大学",[],[]),
 ("University of Washington","华盛顿大学",["Univ. of Washington"],[]),
 ("Washington State University","华盛顿州立大学",
  ["State College of Washington"],["State College of Washington"]),
 ("Oregon State University","俄勒冈州立大学",
  ["Oregon State College","Oregon Agricultural College"],
  ["Oregon State College","Oregon Agricultural College"]),
 ("University of Oregon","俄勒冈大学",[],[]),
 ("University of Idaho","爱达荷大学",[],[]),
 ("University of Vermont","佛蒙特大学",[],[]),
 ("University of Hawai'i at Manoa","夏威夷大学马诺阿分校",
  ["University of Hawaii at Manoa"],["夏威夷大学","University of Hawaii at Manoa"]),
 ("University of Toronto","多伦多大学",[],[]),
 ("University of Waterloo","滑铁卢大学",[],[]),
 ("University of British Columbia","英属哥伦比亚大学",[],["不列颠哥伦比亚大学"]),
 ("Carleton University","卡尔顿大学",[],[]),
 ("McGill University","麦吉尔大学",["McGill College"],["McGill College"]),
 ("Polytechnique Montréal","蒙特利尔综合理工学院",["Polytechnique Montreal"],[]),
 ("Ecole de technologie superieure","蒙特利尔高等技术学院（ÉTS）",
  ["École de technologie supérieure"],["École de technologie supérieure","ÉTS"]),
 ("Northwest Nazarene University","西北拿撒勒大学",[],[]),
 ("University of Alberta","阿尔伯塔大学",[],[]),
 ("Toronto Metropolitan University","多伦多都会大学",["Ryerson University"],["Ryerson University"]),
 ("McMaster University","麦克马斯特大学",[],[]),
 ("Queen's University","女王大学",["Queen's College at Kingston"],
  ["Queen's College at Kingston"]),
 ("Western University","西安大略大学",["University of Western Ontario"],
  ["University of Western Ontario"]),
 ("University of Ottawa","渥太华大学",[],[]),
 ("University of Calgary","卡尔加里大学",[],[]),
 ("Concordia University","康考迪亚大学",["Sir George Williams University"],
  ["Sir George Williams University"]),
 ("Simon Fraser University","西蒙弗雷泽大学",[],[]),
 ("La Trobe University","拉筹伯大学",[],[]),
 ("American University in Cairo","开罗美国大学",[],[]),
 ("King Abdulaziz City for Science and Technology","沙特阿卜杜勒阿齐兹国王科技城",
  ["KACST"],["KACST"]),
 ("Pyeongtaek University","平泽大学",[],[]),
 ("Ferdowsi University of Mashhad","马什哈德菲尔多西大学",[],[]),
 ("San Diego State University","圣迭戈州立大学",[],[]),
 ("Karlsruhe University of Applied Sciences","卡尔斯鲁厄应用科学大学",
  ["Hochschule Karlsruhe"],["Hochschule Karlsruhe"]),
 ("Ulm University","乌尔姆大学",["Universitat Ulm"],["Universität Ulm"]),
 ("Jet Propulsion Laboratory","美国喷气推进实验室",["JPL"],["喷气推进实验室","JPL"]),
 # ---- companies / labs ----
 ("Samsung","三星",[],["三星电子","三星半导体"]),
 ("SK hynix","SK海力士",["SK Hynix","Hynix Semiconductor"],
  ["SK Hynix","Hynix Semiconductor","海力士半导体"]),
 ("LG","LG",["LG Electronics"],[]),
 ("Hyundai","现代",[],["现代汽车","现代集团"]),
 ("Intel","英特尔",[],[]),
 ("AMD","AMD",[],["超威半导体"]),
 ("NVIDIA","英伟达",["Mellanox"],["Nvidia","Mellanox","迈络思"]),
 ("Apple","苹果",["Apple Inc."],["苹果公司"]),
 ("Google","谷歌",[],[]),
 ("Microsoft","微软",[],[]),
 ("Amazon","亚马逊",[],[]),
 ("Meta","Meta",[],[]),
 ("IBM","IBM",[],[]),
 # expand21: Avago Technologies renamed itself Broadcom (2016); the one
 # in-graph mention is "Avago/Broadcom Fellow" (Richard C. Ruby, primary
 # already Broadcom, sandbox-verified no flip)
 ("Broadcom","博通",["Avago Technologies","LSI Corporation","Brocade"],
  ["Avago Technologies","Avago","LSI Corporation","Brocade"]),
 ("Qualcomm","高通",[],[]),
 ("Marvell","美满电子",["Cavium"],["迈威尔","Cavium"]),
 ("MediaTek","联发科",[],["联发科技股份有限公司"]),
 ("Realtek","瑞昱",[],["瑞昱半导体","瑞昱半导体股份有限公司"]),
 ("Novatek","联咏",[],[]),
 ("Himax","奇景光电",[],["奇景"]),
 ("Richtek","立锜",[],[]),
 ("Global Unichip","创意电子",[],[]),
 ("Alchip","世芯电子",[],["世芯"]),
 ("Faraday Technology","智原科技",[],["智原"]),
 ("eMemory","力旺电子",[],["力旺"]),
 ("TSMC","台积电",[],["台湾积体电路制造股份有限公司"]),
 ("UMC","联华电子",[],["联电","联华电子股份有限公司"]),
 ("SMIC","中芯国际",[],[]),
 ("HiSilicon","海思半导体",[],["华为海思","海思"]),
 ("Huawei","华为",[],[]),
 ("ZTE","中兴通讯",[],["中兴"]),
 ("Xiaomi","小米",[],[]),
 ("Alibaba","阿里巴巴",[],[]),
 ("Tencent","腾讯",[],[]),
 ("Baidu","百度",[],[]),
 ("ByteDance","字节跳动",[],[]),
 ("Unisoc","紫光展锐",["Spreadtrum"],["展锐","展讯","Spreadtrum"]),
 ("Rockchip","瑞芯微",[],[]),
 ("Allwinner","全志科技",[],["全志"]),
 ("Amlogic","晶晨半导体",[],["晶晨"]),
 ("Espressif","乐鑫科技",[],["乐鑫"]),
 ("GigaDevice","兆易创新",[],[]),
 ("Montage Technology","澜起科技",["Montage"],["澜起"]),
 ("Actions Semiconductor","炬芯科技",["Actions"],["炬芯"]),
 ("Innogrit","英韧科技",[],[]),
 ("VeriSilicon","芯原股份",[],["芯原"]),
 ("Cambricon","寒武纪",[],[]),
 ("Horizon Robotics","地平线",[],[]),
 ("Black Sesame Technologies","黑芝麻智能",["Black Sesame"],["黑芝麻"]),
 ("Telink","泰凌微电子",[],["泰凌微"]),
 ("Goodix","汇顶科技",[],["汇顶"]),
 ("BES Technic","恒玄科技",[],["恒玄"]),
 ("Beken","博通集成",[],[]),
 ("SG Micro","圣邦微电子",[],["圣邦"]),
 ("3PEAK","思瑞浦",[],[]),
 ("Novosense","纳芯微",[],[]),
 ("Southchip","南芯科技",[],[]),
 ("Yutai Microelectronics","裕太微电子",[],["裕太微"]),
 ("Texas Instruments","德州仪器",[],["TI"]),
 # expand22: Linear Technology merged into Analog Devices (2017)
 ("Analog Devices","亚德诺半导体",["Linear Technology"],
  ["亚德诺","Linear Technology","凌特"]),
 ("Microchip Technology","微芯科技",["Microchip","Atmel","Microsemi"],
  ["Microchip","Atmel","Microsemi"]),
 ("onsemi","安森美",["Fairchild Semiconductor"],
  ["Fairchild Semiconductor","仙童半导体"]),
 ("Wolfspeed","Wolfspeed",[],[]),
 ("Qorvo","Qorvo",[],[]),
 ("Skyworks","Skyworks",[],[]),
 ("Cirrus Logic","Cirrus Logic",[],[]),
 ("Maxim Integrated","美信集成",[],["美信"]),
 ("Xilinx","赛灵思",[],[]),
 ("Altera","Altera",[],[]),
 ("Lattice Semiconductor","莱迪思",["Lattice"],["Lattice"]),
 ("Rambus","Rambus",[],[]),
 ("Arm","Arm",["ARM"],["ARM","安谋"]),
 ("Imagination Technologies","Imagination",["Imagination"],[]),
 ("CEVA","CEVA",[],[]),
 ("SiFive","SiFive",[],[]),
 ("Andes Technology","晶心科技",[],["晶心"]),
 ("Nuclei System Technology","芯来科技",["Nuclei"],["芯来"]),
 ("StarFive","赛昉科技",[],["赛昉"]),
 ("Synopsys","新思科技",[],[]),
 ("Cadence","楷登电子",[],[]),
 ("Siemens","西门子",[],[]),
 ("Keysight Technologies","是德科技",["Keysight"],["Keysight"]),
 ("Rohde & Schwarz","罗德与施瓦茨",[],[]),
 ("NXP","恩智浦",[],["NXP Semiconductors"]),
 ("Infineon","英飞凌",["Cypress Semiconductor"],
  ["Infineon Technologies","Infineon Technoloaies",
   "Cypress Semiconductor","赛普拉斯"]),
 ("STMicroelectronics","意法半导体",[],[]),
 ("Bosch","博世",["Robert Bosch"],[]),
 ("Continental","大陆集团",[],[]),
 ("Valeo","法雷奥",[],[]),
 ("Ericsson","爱立信",[],[]),
 ("Nokia","诺基亚",[],[]),
 ("Bell Labs","贝尔实验室",["Nokia Bell Labs"],[]),
 ("Philips","飞利浦",[],[]),
 ("ASML","阿斯麦",[],[]),
 ("Sony","索尼",[],[]),
 ("Toshiba","东芝",[],[]),
 ("Panasonic","松下",[],[]),
 ("Murata","村田",[],["村田制作所"]),
 ("TDK","TDK",[],[]),
 ("Renesas","瑞萨",
  ["Integrated Device Technology","Dialog Semiconductor","Intersil"],
  ["瑞萨电子","Integrated Device Technology","Dialog Semiconductor",
   "Intersil"]),
 ("Rohm","罗姆",["Rohm Semiconductor"],["罗姆半导体"]),
 ("NEC","NEC",[],[]),
 ("Fujitsu","富士通",[],[]),
 ("Hitachi","日立",[],[]),
 ("Canon","佳能",[],[]),
 ("Nikon","尼康",[],[]),
 ("Kyocera","京瓷",[],[]),
 ("Advantest","爱德万测试",[],[]),
 ("Tokyo Electron","东京电子",[],[]),
 ("KLA","KLA",[],[]),
 ("Lam Research","泛林集团",[],["泛林"]),
 ("Applied Materials","应用材料",[],[]),
 ("Micron","美光",[],["美光科技"]),
 ("Kioxia","铠侠",[],[]),
 ("Denso","电装",[],[]),
 ("Toyota","丰田",[],[]),
 ("Tesla","特斯拉",[],[]),
 ("Boeing","波音",[],[]),
 ("Lockheed Martin","洛克希德·马丁",[],[]),
 ("Cisco","思科",[],[]),
 ("Syntiant","Syntiant",[],[]),
 ("Movellus","Movellus",[],[]),
 ("SiTime","SiTime",[],[]),
 ("Alphawave Semiconductor","Alphawave",["Alphawave Semi"],["Alphawave Semi"]),
 ("Silicon Creations","Silicon Creations",[],[]),
 ("True Circuits","True Circuits",[],[]),
 ("Aeonsemi","Aeonsemi",[],[]),
 ("Ethernovia","Ethernovia",[],[]),
 ("AttoTude","AttoTude",[],[]),
 ("TalkingHeads Wireless","TalkingHeads Wireless",[],[]),
 ("Volt Harbor","Volt Harbor",[],[]),
 ("Vishay","威世",[],[]),
 ("Bourns","伯恩斯",[],[]),
 ("Amphenol","安费诺",[],[]),
 ("Molex","莫仕",[],[]),
 ("Yageo","国巨",[],[]),
 ("QuTech","QuTech",[],[]),
 ("ONE Semiconductor","ONE Semiconductor",[],[]),
 ("ABOV Semiconductor","ABOV Semiconductor",[],[]),
 ("XINYI Information Technology","XINYI Information Technology",[],[]),
 ("Guizhou Zhenhua Fengguang Semiconductor","贵州振华风光半导体",[],[]),
 ("Danube Integrated Circuit Engineering","Danube Integrated Circuit Engineering",[],[]),
 ("Joywell Semiconductor","Joywell Semiconductor",[],[]),
 ("Hanwha Phasor","Hanwha Phasor",[],[]),
 ("Nplanic","Nplanic",[],[]),
 ("MultiPhy","MultiPhy",[],[]),
 ("Point2 Technology","Point2 Technology",[],[]),
 ("Ubilinx Technology","Ubilinx Technology",[],[]),
 ("MaxLinear","MaxLinear",[],[]),
 ("Speedlink Technology","Speedlink Technology",[],[]),
 ("Qualitas Semiconductor","Qualitas Semiconductor",[],[]),
 ("ICsense","ICsense",[],[]),
 ("Kunrui Electronics","坤锐电子",[],["上海坤锐电子"]),
 ("Cambridge Terahertz","Cambridge Terahertz",[],[]),
 ("DGIST","大邱庆北科学技术院",[],[]),
 ("Asahi Kasei Microdevices","旭化成微电子",[],[]),
 ("Universite du Quebec a Montreal","魁北克大学蒙特利尔分校",
  ["Université du Québec à Montréal","UQAM"],["UQAM"]),
 ("Silicon Labs","芯科科技",["Silicon Laboratories"],["Silicon Laboratories"]),
 ("Cooper Union","库珀联盟学院",[],[]),
 ("Freescale Semiconductor","飞思卡尔半导体",["Freescale"],["Freescale"]),
 ("Forschungszentrum Julich","于利希研究中心",
  ["Forschungszentrum Jülich","Juelich Research Centre"],
  ["Jülich Research Centre"]),
 ("Raytheon","雷神公司",["Raytheon Technologies"],[]),
 ("EchoICs","EchoICs",[],[]),
 ("MinDCet","MinDCet",[],[]),
 ("DJI","大疆",[],[]),
 ("CATL","宁德时代",[],[]),
 ("BYD","比亚迪",[],[]),
 ("Hikvision","海康威视",[],[]),
 ("iFlytek","科大讯飞",[],[]),
 ("SenseTime","商汤科技",[],["商汤"]),
 # ---- expand13确证小扩围 ----
 ("pSemi","pSemi",[],[]),
 ("National Institute of Information and Communications Technology",
  "日本信息通信研究机构",["NICT"],["NICT"]),
 ("Rhonexum","Rhonexum",[],[]),
 ("Axiro","Axiro",[],[]),
 ("IT'IS Foundation","IT'IS基金会",[],["IT'IS 基金会"]),
 ("Gwangju Institute of Science and Technology","光州科学技术院",
  ["GIST"],["GIST"]),
 ("National ASIC System Engineering Research Center",
  "国家专用集成电路系统工程技术研究中心",[],[]),
 # ---- expand14确证小扩围 ----
 ("National Kaohsiung Normal University","国立高雄师范大学",[],
  ["台湾高雄师范大学"]),
 # National Kaohsiung First Univ. of Sci. & Tech. merged into NKUST (2018)
 # expand20: the other two 2018 merger partners of NKUST
 ("National Kaohsiung University of Science and Technology","高雄科技大学",
  ["National Kaohsiung First University of Science and Technology",
   "National Kaohsiung University of Applied Sciences",
   "National Kaohsiung Marine University"],
  ["国立高雄第一科技大学",
   "National Kaohsiung First University of Science and Technology",
   "国立高雄应用科技大学",
   "National Kaohsiung University of Applied Sciences",
   "国立高雄海洋科技大学",
   "National Kaohsiung Marine University"]),
 ("Air Force Research Laboratory","美国空军研究实验室",["AFRL"],["AFRL"]),
 ("MoSys","MoSys",[],[]),
 ("Sana Semiconductors","Sana Semiconductors",[],[]),
 ("AnokiWave","AnokiWave",[],[]),
 ("National Semiconductor","National Semiconductor",[],[]),
 ("Kawasaki Microelectronics America","Kawasaki Microelectronics America",
  [],[]),
 # ---- expand15确证小扩围（泛型提取名归一） ----
 ("King Abdullah University of Science and Technology","阿卜杜拉国王科技大学",
  ["KAUST"],["KAUST"]),
 ("Boston University","波士顿大学",[],[]),
 # ---- expand16确证小扩围（泛型提取名归一，不净增） ----
 ("Ferric Inc","Ferric Inc",[],[]),
 ("Digital Analog Integration Inc","Digital Analog Integration Inc",[],[]),
 ("Radarchip Technology Company","Radarchip Technology Company",[],[]),
 ("Racyics GmbH","Racyics GmbH",[],[]),
 ("Sigchip","夏芯微电子",[],[]),
 # ---- expand23确证小扩围（独立校区/大学，图内0命中） ----
 ("University of Massachusetts Amherst","麻省大学阿默斯特分校",["UMass Amherst"],["UMass Amherst"]),
 ("University of Massachusetts Boston","麻省大学波士顿分校",["UMass Boston"],["UMass Boston"]),
 ("University of Massachusetts Lowell","麻省大学洛厄尔分校",["UMass Lowell"],["UMass Lowell"]),
 ("University of Massachusetts Dartmouth","麻省大学达特茅斯分校",["UMass Dartmouth"],["UMass Dartmouth"]),
 ("University of Connecticut","康涅狄格大学",["UConn"],["UConn"]),
 ("University of Houston-Clear Lake","休斯顿大学清水湖分校",["UHCL"],["UHCL"]),
 ("University of Houston-Downtown","休斯顿大学市中心分校",[],[]),
 ("University of Houston-Victoria","休斯顿大学维多利亚分校",[],[]),
 ("University of Minnesota Duluth","明尼苏达大学德卢斯分校",[],[]),
 ("University of Minnesota Morris","明尼苏达大学莫里斯分校",["UMN Morris"],["UMN Morris"]),
 ("Texas A&M University-Corpus Christi","得克萨斯农工大学科珀斯克里斯蒂分校",["TAMU-CC"],["TAMU-CC"]),
 ("Texas A&M University-Kingsville","得克萨斯农工大学金斯维尔分校",["TAMUK"],["TAMUK"]),
 ("East Texas A&M University","东得克萨斯农工大学",["Texas A&M University-Commerce"],["Texas A&M University-Commerce", "得克萨斯农工大学康默斯分校"]),
 ("Purdue University Global","普渡大学全球分校",["Purdue Global"],["Purdue Global"]),
 ("Purdue University Fort Wayne","普渡大学韦恩堡分校",["PFW"],["PFW"]),
 ("Stony Brook University","石溪大学",["SUNY Stony Brook"],["SUNY Stony Brook", "纽约州立大学石溪分校"]),
 ("University at Buffalo","布法罗大学",["SUNY Buffalo"],["SUNY Buffalo", "纽约州立大学布法罗分校"]),
 ("Binghamton University","宾汉姆顿大学",["SUNY Binghamton"],["SUNY Binghamton", "纽约州立大学宾汉姆顿分校"]),
 ("University at Albany","奥尔巴尼大学",["SUNY Albany"],["SUNY Albany", "纽约州立大学奥尔巴尼分校"]),
 ("University of Wisconsin-Milwaukee","威斯康星大学密尔沃基分校",["UW-Milwaukee", "UWM"],["UW-Milwaukee"]),
 ("Florida State University","佛罗里达州立大学",["FSU"],["FSU"]),
 ("Florida International University","佛罗里达国际大学",["FIU"],["FIU"]),
 ("University of South Florida","南佛罗里达大学",["USF"],["USF"]),
 ("Indiana University Bloomington","印第安纳大学伯明顿分校",[],[]),
 ("Colorado School of Mines","科罗拉多矿业学院",[],[]),
 ("City College of New York","纽约市立学院",["CCNY"],["CCNY"]),
 # ---- expand24确证小扩围（缺失IC相关大学/独立校区，图内0命中） ----
 ("Tongji University","同济大学",[],["德文医学堂", "同济德文医学堂", "国立同济大学"]),
 ("Nankai University","南开大学",[],["私立南开大学"]),
 ("Lanzhou University","兰州大学",[],["国立兰州大学", "兰州中山大学"]),
 ("Ocean University of China","中国海洋大学",[],["山东海洋学院", "青岛海洋大学"]),
 ("Central South University","中南大学",[],["中南工业大学", "湖南医科大学", "长沙铁道学院"]),
 ("Beijing University of Posts and Telecommunications","北京邮电大学",["BUPT"],["BUPT", "北京邮电学院"]),
 ("Hefei University of Technology","合肥工业大学",["HFUT"],["HFUT", "合肥工学院"]),
 ("Fuzhou University","福州大学",[],[]),
 ("Wuhan University of Technology","武汉理工大学",[],["武汉工业大学", "武汉汽车工业大学", "武汉交通科技大学"]),
 ("Chongqing University of Posts and Telecommunications","重庆邮电大学",["CQUPT"],["CQUPT", "重庆邮电学院"]),
 ("Xi'an University of Technology","西安理工大学",[],["陕西机械学院"]),
 ("Nanjing Tech University","南京工业大学",[],["南京化工大学", "南京建筑工程学院"]),
 ("Zhejiang University of Technology","浙江工业大学",[],["浙江工学院"]),
 ("Zhengzhou University","郑州大学",[],["郑州工业大学", "河南医科大学"]),
 ("University of Texas at Arlington","得克萨斯大学阿灵顿分校",["UTA"],["UTA"]),
 ("University of Texas at El Paso","得克萨斯大学埃尔帕索分校",["UTEP"],["UTEP"]),
 ("University of Texas Rio Grande Valley","得克萨斯大学里奥格兰德河谷分校",["UTRGV"],["UTRGV"]),
 ("University of Texas at San Antonio","得克萨斯大学圣安东尼奥分校",["UTSA"],["UTSA"]),
 ("University of Texas at Tyler","得克萨斯大学泰勒分校",[],[]),
 ("University of Texas Permian Basin","得克萨斯大学珀米安盆地分校",[],[]),
 ("Ohio University","俄亥俄大学",[],[]),
 ("Miami University","迈阿密大学（俄亥俄州）",[],["Miami University (Ohio)"]),
 ("Kent State University","肯特州立大学",[],[]),
 ("Bowling Green State University","鲍灵格林州立大学",["BGSU"],["BGSU"]),
 ("Cleveland State University","克利夫兰州立大学",[],[]),
 ("University of Toledo","托莱多大学",[],[]),
 ("University of Akron","阿克伦大学",[],[]),
 ("Wright State University","赖特州立大学",[],[]),
 ("California State University, Long Beach","加州州立大学长滩分校",["CSULB"],["CSULB", "Long Beach State University"]),
 ("San Francisco State University","旧金山州立大学",["SFSU"],["SFSU"]),
 ("California Polytechnic State University, San Luis Obispo","加州理工州立大学圣路易斯-奥比斯波分校",[],["Cal Poly San Luis Obispo"]),
 ("California State Polytechnic University, Pomona","加州州立理工大学波莫纳分校",[],["Cal Poly Pomona"]),
 # ---- expand25确证小扩围（缺失大学/独立校区，图内0命中；裸东北大学/西北大学为大陆校、美国校靠美国前缀长名包含区分，中国石油/地质大学裸名两校存疑只加带校区限定名，法语鲁汶/法语布鲁塞尔自由大学与荷语校分开，SMU/UAB/UWA等同名缩写未加） ----
 ('Northeastern University (China)','东北大学',['Northeastern University, Shenyang'],['东北工学院', '東北大學', 'Northeastern University, Shenyang']),
 ('Northwest University (China)','西北大学',["Northwest University, Xi'an"],['西北大學', "Northwest University, Xi'an"]),
 ('Hohai University','河海大学',[],['河海工程专门学校', '华东水利学院', '河海大學']),
 ('China University of Mining and Technology','中国矿业大学',[],['焦作工学院', '北京矿业学院', '中國礦業大學']),
 ('China University of Mining and Technology (Beijing)','中国矿业大学（北京）',[],['中國礦業大學（北京）']),
 ('China University of Petroleum (Beijing)','中国石油大学（北京）',[],['北京石油学院', '中國石油大學（北京）']),
 ('China University of Petroleum (East China)','中国石油大学（华东）',[],['华东石油学院', '中國石油大學（華東）']),
 ('China University of Geosciences (Beijing)','中国地质大学（北京）',[],['中國地質大學（北京）']),
 ('China University of Geosciences (Wuhan)','中国地质大学（武汉）',[],['中國地質大學（武漢）']),
 ('North China Electric Power University','华北电力大学',[],['北京电力学院', '华北电力学院', '華北電力大學']),
 ('Beijing University of Chemical Technology','北京化工大学',[],['北京化工学院', '北京化工大學']),
 ('University of Science and Technology Beijing','北京科技大学',[],['北京钢铁学院', '北京科技大學']),
 ('East China University of Science and Technology','华东理工大学',[],['华东化工学院', '華東理工大學']),
 ('Donghua University','东华大学',[],['中国纺织大学', '华东纺织工学院']),
 ('Shanghai University','上海大学',[],['上海工业大学', '上海科學技術大學', '上海大學']),
 ('Soochow University (Suzhou)','苏州大学',['Soochow University, Suzhou'],['江苏师范学院', '蘇州大學']),
 ('Jiangnan University','江南大学',[],['无锡轻工大学', '无锡轻工业学院', '江南大學']),
 ('Nanjing Normal University','南京师范大学',[],['南京师范学院', '南京師範大學']),
 ('Nanjing University of Information Science and Technology','南京信息工程大学',[],['南京气象学院', '南京信息工程大學']),
 ('Jiangsu University','江苏大学',[],['江苏理工大学', '江苏工学院', '江蘇大學']),
 ('Yangzhou University','扬州大学',[],['扬州师范学院', '揚州大學']),
 ('Anhui University','安徽大学',[],['國立安徽大學', '安徽大學']),
 ('Nanchang University','南昌大学',[],['江西大学', '江西工业大学', '南昌大學']),
 ('Jiangxi University of Science and Technology','江西理工大学',[],['南方冶金学院', '江西理工大學']),
 ('Shandong University of Science and Technology','山东科技大学',[],['山东矿业学院', '山東科技大學']),
 ('Qingdao University','青岛大学',[],['青岛医学院', '青島大學']),
 ('University of Jinan','济南大学',[],['济南联合大学', '濟南大學']),
 ('Henan University','河南大学',[],['国立河南大学', '河南大學']),
 ('Hubei University','湖北大学',[],['武汉师范学院', '湖北大學']),
 ('Wuhan University of Science and Technology','武汉科技大学',[],['武汉冶金科技大学', '武汉钢铁学院', '武漢科技大學']),
 ('Hunan Normal University','湖南师范大学',[],['湖南师范学院', '湖南師範大學']),
 ('Changsha University of Science and Technology','长沙理工大学',[],['长沙交通学院', '长沙电力学院', '長沙理工大學']),
 ('Xiangtan University','湘潭大学',[],['湘潭大學']),
 ('Jinan University','暨南大学',[],['國立暨南大學', '暨南大學']),
 ('South China Normal University','华南师范大学',[],['华南师范学院', '華南師範大學']),
 ('Guangzhou University','广州大学',[],['广州师范学院', '廣州大學']),
 ('Guangxi University','广西大学',[],['國立廣西大學', '廣西大學']),
 ('Hainan University','海南大学',[],['华南热带农业大学', '海南大學']),
 ('Guizhou University','贵州大学',[],['國立貴州大學', '貴州大學']),
 ('Yunnan University','云南大学',[],['东陆大学', '國立雲南大學', '雲南大學']),
 ('Kunming University of Science and Technology','昆明理工大学',[],['昆明工学院', '云南工业大学', '昆明理工大學']),
 ('Shaanxi Normal University','陕西师范大学',[],['西安师范学院', '陝西師範大學']),
 ("Chang'an University",'长安大学',[],['西安公路交通大学', '長安大學']),
 ('Northwest A&F University','西北农林科技大学',[],['西北农业大学', '西北農林科技大學']),
 ('Lanzhou University of Technology','兰州理工大学',[],['甘肃工业大学', '蘭州理工大學']),
 ('Inner Mongolia University','内蒙古大学',[],['內蒙古大學']),
 ('Liaoning University','辽宁大学',[],['遼寧大學']),
 ('Dalian Maritime University','大连海事大学',[],['大连海运学院', '大連海事大學']),
 ('Northeast Normal University','东北师范大学',[],['東北師範大學']),
 ('Changchun University of Science and Technology','长春理工大学',[],['长春光学精密机械学院', '長春理工大學']),
 ('Harbin University of Science and Technology','哈尔滨理工大学',[],['哈尔滨电工学院', '哈爾濱理工大學']),
 ('Heilongjiang University','黑龙江大学',[],['哈尔滨外国语学院', '黑龍江大學']),
 ('Hebei University','河北大学',[],['天津工商大学', '津沽大学', '河北大學']),
 ('Hebei University of Technology','河北工业大学',[],['河北工学院', '河北工業大學']),
 ('Yanshan University','燕山大学',[],['东北重型机械学院', '燕山大學']),
 ('Taiyuan University of Technology','太原理工大学',[],['太原工业大学', '太原理工大學']),
 ('Shanxi University','山西大学',[],['山西大学堂', '山西大學']),
 ('Tianjin Normal University','天津师范大学',[],['天津师范学院', '天津師範大學']),
 ('Tianjin University of Technology','天津理工大学',[],['天津理工學院']),
 ('Beijing Normal University','北京师范大学',[],['北京高等师范学校', '北京師範大學']),
 ('Renmin University of China','中国人民大学',[],['陕北公学', '华北大学', '中國人民大學']),
 ('China Agricultural University','中国农业大学',[],['北京农业大学', '北京农业工程大学', '中國農業大學']),
 ('Beijing Forestry University','北京林业大学',[],['北京林学院', '北京林業大學']),
 ('Capital Normal University','首都师范大学',[],['北京师范学院', '首都師範大學']),
 ('Capital Medical University','首都医科大学',[],['首都医学院', '首都醫科大學']),
 ('Beijing Information Science and Technology University','北京信息科技大学',[],['北京机械工业学院', '北京信息工程學院']),
 ('National Taiwan University of Science and Technology','国立台湾科技大学',['Taiwan Tech'],['台灣科技大學', '國立臺灣科技大學', 'Taiwan Tech']),
 ('National Taipei University of Technology','国立台北科技大学',['Taipei Tech'],['臺北科技大學', '國立臺北科技大學', 'Taipei Tech']),
 ('Yuan Ze University','元智大学',[],['元智大學']),
 ('Chang Gung University','长庚大学',[],['長庚大學']),
 ('Feng Chia University','逢甲大学',[],['逢甲大學']),
 ('Tatung University','大同大学',[],['大同大學', '大同工学院']),
 ('Ming Chi University of Technology','明志科技大学',[],['明志科技大學', '明志工專']),
 ('National Yunlin University of Science and Technology','国立云林科技大学',['YunTech'],['雲林科技大學', '國立雲林科技大學', 'YunTech']),
 ('Chaoyang University of Technology','朝阳科技大学',[],['朝陽科技大學']),
 ('I-Shou University','义守大学',[],['義守大學']),
 ('National Dong Hwa University','国立东华大学',[],['東華大學', '國立東華大學']),
 ('National Chengchi University','国立政治大学',[],['政治大學', '國立政治大學']),
 ('National Taiwan Normal University','国立台湾师范大学',[],['臺灣師範大學', '國立臺灣師範大學']),
 ('Lingnan University','岭南大学（香港）',['Lingnan University, Hong Kong'],['嶺南大學', 'Lingnan University, Hong Kong']),
 ('Hong Kong Metropolitan University','香港都会大学',['Open University of Hong Kong'],['香港公開大學', 'Open University of Hong Kong', '香港都會大學']),
 ('Hang Seng University of Hong Kong','香港恒生大学',[],['恒生管理学院', '香港恆生大學']),
 ('Hong Kong Shue Yan University','香港树仁大学',[],['樹仁大學', '香港樹仁大學']),
 ('Education University of Hong Kong','香港教育大学',[],['香港教育學院', '香港教育大學']),
 ('City University of Macau','澳门城市大学',[],['澳門城市大學']),
 ('Tohoku University','日本东北大学',[],['東北大学', '东北帝国大学', '東北帝国大学']),
 ('University of Tsukuba','筑波大学',[],['筑波大学', '東京教育大学']),
 ('Kobe University','神户大学',[],['神戸大学']),
 ('Chiba University','千叶大学',[],['千葉大学']),
 ('Yokohama National University','横滨国立大学',[],['横浜国立大学']),
 ('Tokyo Metropolitan University','东京都立大学',[],['東京都立大学', '首都大学東京', '首都大学东京']),
 ('Saitama University','埼玉大学',[],['埼玉大学']),
 ('Kanazawa University','金泽大学',[],['金沢大学']),
 ('Okayama University','冈山大学',[],['岡山大学']),
 ('Kumamoto University','熊本大学',[],['熊本大学']),
 ('Niigata University','新潟大学',[],['新潟大学']),
 ('Gunma University','群马大学',[],['群馬大学']),
 ('Ritsumeikan University','立命馆大学',[],['立命館大学']),
 ('Doshisha University','同志社大学',[],['同志社大学']),
 ('Sophia University','上智大学',[],['上智大学']),
 ('Meiji University','明治大学',[],['明治大学']),
 ('Osaka Metropolitan University','大阪公立大学',[],['大阪公立大学', '大阪市立大学', '大阪府立大学', 'Osaka City University', 'Osaka Prefecture University']),
 ('Nagoya Institute of Technology','名古屋工业大学',[],['名古屋工業大学']),
 ('Kyushu Institute of Technology','九州工业大学',[],['九州工業大学']),
 ('Nara Institute of Science and Technology','奈良先端科学技术大学院大学',['NAIST'],['NAIST', '奈良先端科学技術大学院大学']),
 ('Japan Advanced Institute of Science and Technology','北陆先端科学技术大学院大学',['JAIST'],['JAIST', '北陸先端科学技術大学院大学']),
 ('Okinawa Institute of Science and Technology','冲绳科学技术大学院大学',['OIST'],['OIST', '沖縄科学技術大学院大学']),
 ('Pusan National University','釜山大学',[],['釜山大學']),
 ('Chonnam National University','全南大学',[],['全南大學']),
 ('Jeonbuk National University','全北大学',[],['全北大學']),
 ('Chungnam National University','忠南大学',[],['忠南大學']),
 ('Inha University','仁荷大学',[],['仁荷大學']),
 ('Konkuk University','建国大学（韩国）',[],['建國大學']),
 ('Dongguk University','东国大学',[],['東國大學']),
 ('Sejong University','世宗大学',[],['世宗大學']),
 ('Soongsil University','崇实大学',[],['崇實大學']),
 ('Kookmin University','国民大学（韩国）',[],['國民大學']),
 ('Dankook University','檀国大学',[],['檀國大學']),
 ('Singapore Management University','新加坡管理大学',[],['新加坡管理大學']),
 ('Singapore Institute of Technology','新加坡理工大学',[],['新加坡理工大學']),
 ('IIT Hyderabad','印度理工学院海得拉巴分校',['Indian Institute of Technology Hyderabad'],['Indian Institute of Technology Hyderabad', '印度理工學院海得拉巴分校']),
 ('IIT Guwahati','印度理工学院古瓦哈提分校',['Indian Institute of Technology Guwahati'],['Indian Institute of Technology Guwahati']),
 ('IIT Roorkee','印度理工学院鲁尔基分校',['Indian Institute of Technology Roorkee'],['Indian Institute of Technology Roorkee']),
 ('BITS Pilani','比尔拉理工学院',['Birla Institute of Technology and Science'],['Birla Institute of Technology and Science']),
 ('National Institute of Technology, Tiruchirappalli','印度国立技术学院蒂鲁吉拉帕利分校',['NIT Trichy'],['NIT Trichy']),
 ('Anna University','安纳大学',[],[]),
 ('Jadavpur University','贾达夫普尔大学',[],[]),
 ('Delhi Technological University','德里技术大学',[],['Delhi College of Engineering']),
 ('UCLouvain','法语鲁汶大学',['Universite catholique de Louvain'],['Université catholique de Louvain', '法語魯汶大學']),
 ('Universite libre de Bruxelles','法语布鲁塞尔自由大学',['ULB'],['ULB', 'Université libre de Bruxelles', '法語布魯塞爾自由大學']),
 ('University of Amsterdam','阿姆斯特丹大学',['Universiteit van Amsterdam'],['Universiteit van Amsterdam']),
 ('Utrecht University','乌得勒支大学',['Universiteit Utrecht'],['Universiteit Utrecht']),
 ('Leiden University','莱顿大学',['Universiteit Leiden'],['Universiteit Leiden']),
 ('University of Groningen','格罗宁根大学',['Rijksuniversiteit Groningen'],['Rijksuniversiteit Groningen']),
 ('Radboud University','拉德堡德大学',['Radboud Universiteit'],['Radboud Universiteit', '奈梅亨大学']),
 ('Erasmus University Rotterdam','鹿特丹伊拉斯姆斯大学',[],[]),
 ('University of Antwerp','安特卫普大学',['Universiteit Antwerpen'],['Universiteit Antwerpen']),
 ('Sorbonne University','索邦大学',['Sorbonne Universite'],['Sorbonne Université']),
 ('Paris-Saclay University','巴黎-萨克雷大学',['Universite Paris-Saclay'],['Université Paris-Saclay']),
 ('Grenoble INP','格勒诺布尔理工学院',['Institut Polytechnique de Grenoble'],['Institut Polytechnique de Grenoble']),
 ('INSA Lyon','里昂国立应用科学学院',['Institut National des Sciences Appliquees de Lyon'],['Institut National des Sciences Appliquées de Lyon']),
 ('Ludwig Maximilian University of Munich','慕尼黑大学',['LMU Munich', 'Ludwig-Maximilians-Universitat Munchen'],['LMU Munich', 'Ludwig-Maximilians-Universität München']),
 ('Heidelberg University','海德堡大学',['Ruprecht-Karls-Universitat Heidelberg'],['Ruprecht-Karls-Universität Heidelberg']),
 ('University of Freiburg','弗赖堡大学',['Albert-Ludwigs-Universitat Freiburg'],['Albert-Ludwigs-Universität Freiburg']),
 ('University of Gottingen','哥廷根大学',['Georg-August-Universitat Gottingen'],['Georg-August-Universität Göttingen']),
 ('University of Bonn','波恩大学',['Rheinische Friedrich-Wilhelms-Universitat Bonn'],['Rheinische Friedrich-Wilhelms-Universität Bonn']),
 ('University of Hamburg','汉堡大学',['Universitat Hamburg'],['Universität Hamburg']),
 ('TU Darmstadt','达姆施塔特工业大学',['Technische Universitat Darmstadt'],['Technische Universität Darmstadt', 'Technical University of Darmstadt']),
 ('TU Dortmund','多特蒙德工业大学',['Technische Universitat Dortmund'],['Technische Universität Dortmund', 'Technical University of Dortmund']),
 ('Leibniz University Hannover','汉诺威莱布尼茨大学',['Gottfried Wilhelm Leibniz Universitat Hannover'],['Gottfried Wilhelm Leibniz Universität Hannover']),
 ('Saarland University','萨尔大学',['Universitat des Saarlandes'],['Universität des Saarlandes']),
 ('University of Jena','耶拿大学',['Friedrich-Schiller-Universitat Jena'],['Friedrich-Schiller-Universität Jena']),
 ('Leipzig University','莱比锡大学',['Universitat Leipzig'],['Universität Leipzig']),
 ('Free University of Berlin','柏林自由大学',['Freie Universitat Berlin'],['Freie Universität Berlin']),
 ('Humboldt University of Berlin','柏林洪堡大学',['Humboldt-Universitat zu Berlin'],['Humboldt-Universität zu Berlin']),
 ('University College London','伦敦大学学院',['UCL'],['UCL']),
 ('University of Bristol','布里斯托大学',[],[]),
 ('University of Leeds','利兹大学',[],[]),
 ('University of Sheffield','谢菲尔德大学',[],[]),
 ('University of Birmingham','伯明翰大学',[],[]),
 ('University of Nottingham','诺丁汉大学',[],[]),
 ('University of Southampton','南安普顿大学',[],[]),
 ('University of Glasgow','格拉斯哥大学',[],[]),
 ('Durham University','杜伦大学',[],[]),
 ('University of Warwick','华威大学',[],[]),
 ('Newcastle University','纽卡斯尔大学',[],[]),
 ('University of Liverpool','利物浦大学',[],[]),
 ('Cardiff University','卡迪夫大学',[],[]),
 ("Queen's University Belfast",'贝尔法斯特女王大学',[],[]),
 ('University of Strathclyde','思克莱德大学',[],[]),
 ('Tufts University','塔夫茨大学',[],[]),
 ('Boston College','波士顿学院',[],[]),
 ('Drexel University','德雷塞尔大学',[],[]),
 ('Lehigh University','里海大学',[],[]),
 ('Temple University','天普大学',[],[]),
 ('Georgetown University','乔治城大学',[],[]),
 ('George Washington University','乔治华盛顿大学',[],[]),
 ('College of William & Mary','威廉与玛丽学院',['William & Mary'],['William & Mary']),
 ('Emory University','埃默里大学',[],[]),
 ('Georgia State University','佐治亚州立大学',[],[]),
 ('University of North Carolina at Charlotte','北卡罗来纳大学夏洛特分校',['UNC Charlotte'],['UNC Charlotte']),
 ('North Carolina A&T State University','北卡罗来纳农工州立大学',['North Carolina A&T'],['North Carolina A&T']),
 ('University of South Carolina','南卡罗来纳大学',[],[]),
 ('University of Alabama at Birmingham','阿拉巴马大学伯明翰分校',[],[]),
 ('Louisiana State University','路易斯安那州立大学',['LSU'],['LSU']),
 ('Tulane University','杜兰大学',[],[]),
 ('University of Oklahoma','俄克拉何马大学',[],[]),
 ('Oklahoma State University','俄克拉何马州立大学',[],[]),
 ('University of Kansas','堪萨斯大学',[],[]),
 ('Kansas State University','堪萨斯州立大学',[],[]),
 ('University of Nebraska-Lincoln','内布拉斯加大学林肯分校',[],[]),
 ('Utah State University','犹他州立大学',[],[]),
 ('University of Nevada, Las Vegas','内华达大学拉斯维加斯分校',['UNLV'],['UNLV']),
 ('University of Nevada, Reno','内华达大学雷诺分校',[],[]),
 ('Baylor University','贝勒大学',[],[]),
 ('Texas Christian University','得克萨斯基督教大学',['TCU'],['TCU']),
 ('Texas State University','得克萨斯州立大学',[],['Southwest Texas State University']),
 ('Portland State University','波特兰州立大学',[],[]),
 ('Seattle University','西雅图大学',[],[]),
 ('Gonzaga University','冈萨加大学',[],[]),
 ('York University','约克大学（多伦多）',['York University, Toronto'],['York University, Toronto']),
 ('Universite de Montreal','蒙特利尔大学',['University of Montreal'],['Université de Montréal', 'University of Montreal']),
 ('Laval University','拉瓦尔大学',['Universite Laval'],['Université Laval']),
 ('University of Manitoba','曼尼托巴大学',[],[]),
 ('University of Saskatchewan','萨斯喀彻温大学',[],[]),
 ('Dalhousie University','达尔豪斯大学',[],[]),
 ('Memorial University of Newfoundland','纽芬兰纪念大学',[],[]),
 ('University of Victoria','维多利亚大学（加拿大）',['University of Victoria, Canada'],['University of Victoria, Canada']),
 ('University of Guelph','圭尔夫大学',[],[]),
 ('University of Windsor','温莎大学',[],[]),
 ('Brock University','布鲁克大学',[],[]),
 ('Wilfrid Laurier University','劳里埃大学',[],[]),
 ('Ontario Tech University','安大略理工大学',['University of Ontario Institute of Technology'],['University of Ontario Institute of Technology']),
 ('University of Sydney','悉尼大学',[],[]),
 ('University of Melbourne','墨尔本大学',[],[]),
 ('UNSW Sydney','新南威尔士大学',['University of New South Wales'],['University of New South Wales']),
 ('University of Queensland','昆士兰大学',[],[]),
 ('Monash University','莫纳什大学',[],[]),
 ('Australian National University','澳大利亚国立大学',['ANU'],['ANU']),
 ('University of Adelaide','阿德莱德大学',[],[]),
 ('University of Western Australia','西澳大利亚大学',[],[]),
 ('University of Auckland','奥克兰大学',[],[]),
 ('University of Otago','奥塔哥大学',[],[]),
 ('University of Canterbury','坎特伯雷大学',[],[]),
 ('Technion - Israel Institute of Technology','以色列理工学院',['Technion'],['Technion']),
 ('Hebrew University of Jerusalem','耶路撒冷希伯来大学',[],[]),
 ('Tel Aviv University','特拉维夫大学',[],[]),
 ('Ben-Gurion University of the Negev','内盖夫本-古里安大学',[],[]),
 ('American University of Beirut','贝鲁特美国大学',['AUB'],['AUB']),
 ('Bilkent University','比尔肯特大学',[],[]),
 ('Middle East Technical University','中东技术大学',['METU'],['METU']),
 ('Istanbul Technical University','伊斯坦布尔技术大学',[],[]),
 ('Sharif University of Technology','谢里夫理工大学',[],[]),
 ('University of Tehran','德黑兰大学',[],[]),
 ('Amirkabir University of Technology','阿米尔卡比尔理工大学',[],[]),
 ('University of Cape Town','开普敦大学',[],[]),
 ('University of the Witwatersrand','金山大学',[],['Wits University']),
 ('University of Pretoria','比勒陀利亚大学',[],[]),
 ('University of Sao Paulo','圣保罗大学',['Universidade de Sao Paulo'],['Universidade de São Paulo']),
 ('University of Campinas','坎皮纳斯大学',['Universidade Estadual de Campinas'],['Universidade Estadual de Campinas', 'Unicamp']),
 ('National Autonomous University of Mexico','墨西哥国立自治大学',['UNAM', 'Universidad Nacional Autonoma de Mexico'],['UNAM', 'Universidad Nacional Autónoma de México']),
 ('Tecnologico de Monterrey','蒙特雷科技大学',['ITESM'],['ITESM', 'Instituto Tecnológico y de Estudios Superiores de Monterrey']),
]

# expand23 alias hardening: exact former/merged names only, keyed by
# CANON en name -> (extra affiliation substrings, extra bio aliases).
# Acquired companies that keep their own CANON entry (Maxim, Xilinx,
# National Semiconductor, Freescale) are NOT merged into the acquirer;
# ambiguous bare names (King's College = Columbia's colonial name,
# Trinity College = Duke 1892-1924, Queen's College = Rutgers' colonial
# name, Rhode Island College = Brown's former name but a current
# distinct college, 国立中央大学 = Nanjing Central Univ. vs Taiwan NCU,
# Cree = current LED company vs Wolfspeed) are deliberately not added.
CANON_EXTRA = {
 "Peking University": (["Yenching University"], ["燕京大学", "Yenching University"]),
 "Tsinghua University": ([], ["清华学堂"]),
 "Harbin Institute of Technology": ([], ["哈尔滨中俄工业学校"]),
 "Sun Yat-sen University": ([], ["国立广东大学"]),
 "Shandong University": (["Cheeloo University"], ["齐鲁大学", "Cheeloo University"]),
 "Sichuan University": (["West China Union University"], ["华西协合大学", "West China Union University"]),
 "East China Normal University": ([], ["大夏大学", "光华大学"]),
 "Beijing Institute of Technology": ([], ["延安自然科学院"]),
 "University of Hong Kong": ([], ["香港西医书院"]),
 "Chung-Hua University": ([], ["中华工学院"]),
 "National Kaohsiung Normal University": ([], ["高雄师范学院"]),
 "University of Tokyo": ([], ["东京帝国大学", "東京帝国大学"]),
 "Kyoto University": ([], ["京都帝国大学"]),
 "Osaka University": ([], ["大阪帝国大学"]),
 "Nagoya University": ([], ["名古屋帝国大学"]),
 "Kyushu University": ([], ["九州帝国大学"]),
 "Hokkaido University": ([], ["北海道帝国大学", "札幌农学校"]),
 "National Institute of Advanced Industrial Science and Technology": ([], ["工业技术院", "工業技術院"]),
 "Seoul National University": ([], ["汉城大学", "京城帝国大学"]),
 "Nanyang Technological University": (["Nanyang Technological Institute"], ["南洋理工学院", "Nanyang Technological Institute"]),
 "Delft University of Technology": (["Technische Universiteit Delft"], ["Technische Universiteit Delft"]),
 "TU Eindhoven": (["Technische Universiteit Eindhoven"], ["Technische Universiteit Eindhoven"]),
 "University of Twente": (["Universiteit Twente"], ["Universiteit Twente"]),
 "imec": (["Interuniversitair Micro-Elektronica Centrum"], ["Interuniversitair Micro-Elektronica Centrum"]),
 "TU Wien": (["Technische Universitat Wien"], ["Technische Universität Wien"]),
 "TU Graz": (["Technische Universitat Graz"], ["Technische Universität Graz"]),
 "RWTH Aachen University": (["Rheinisch-Westfalische Technische Hochschule Aachen"], ["Rheinisch-Westfälische Technische Hochschule Aachen"]),
 "King's College London": ([], ["伦敦大学国王学院"]),
 "University of Manchester": (["Victoria University of Manchester"], ["Victoria University of Manchester"]),
 "Karlsruhe University of Applied Sciences": (["Fachhochschule Karlsruhe"], ["Fachhochschule Karlsruhe"]),
 "University of Pennsylvania": (["College of Philadelphia"], ["College of Philadelphia"]),
 "Carnegie Mellon University": (["Mellon Institute"], ["Mellon Institute"]),
 "New York University": (["University of the City of New York"], ["University of the City of New York"]),
 "Virginia Tech": (["Virginia Agricultural and Mechanical College"], ["Virginia Agricultural and Mechanical College"]),
 "Ohio State University": (["Ohio Agricultural and Mechanical College"], ["Ohio Agricultural and Mechanical College"]),
 "University of Minnesota": ([], ["明尼苏达大学双城分校"]),
 "Northwestern University": ([], ["美国西北大学"]),
 "University of Notre Dame": (["University of Notre Dame du Lac"], ["University of Notre Dame du Lac"]),
 "Iowa State University": (["Iowa Agricultural College"], ["Iowa Agricultural College"]),
 "University of Missouri": ([], ["密苏里大学哥伦比亚分校"]),
 "San Diego State University": (["San Diego State College"], ["San Diego State College"]),
 "Cooper Union": (["Cooper Union for the Advancement of Science and Art"], ["Cooper Union for the Advancement of Science and Art"]),
 "University of Ottawa": (["Universite d'Ottawa"], ["Université d'Ottawa"]),
 "Raytheon": (["RTX Corporation"], ["RTX Corporation"]),
 "Silicon Labs": (["Sigma Designs"], ["Sigma Designs"]),
 "Microchip Technology": (["Micrel", "Supertex", "PMC-Sierra", "Vitesse Semiconductor"], ["Micrel", "Supertex", "PMC-Sierra", "Vitesse Semiconductor"]),
 "NVIDIA": (["EZchip", "Icera"], ["EZchip", "Icera"]),
 "AMD": (["Solarflare", "Pensando Systems"], ["Solarflare", "Pensando Systems"]),
 "Intel": (["Movidius", "Habana Labs", "Nervana Systems", "Barefoot Networks"], ["Movidius", "Habana Labs", "Nervana Systems", "Barefoot Networks"]),
 "Broadcom": (["Emulex", "PLX Technology", "NetLogic Microsystems"], ["Emulex", "PLX Technology", "NetLogic Microsystems"]),
 "Qualcomm": (["Atheros Communications", "Cambridge Silicon Radio"], ["Atheros Communications", "Cambridge Silicon Radio"]),
 "Marvell": (["Inphi", "Aquantia", "Innovium"], ["Inphi", "Aquantia", "Innovium"]),
 "MediaTek": (["MStar"], ["MStar", "晨星半导体"]),
 "TSMC": ([], ["台湾积体电路制造"]),
 "Unisoc": (["RDA Microelectronics"], ["RDA Microelectronics", "锐迪科"]),
 "Texas Instruments": (["Burr-Brown", "Unitrode"], ["Burr-Brown", "Unitrode"]),
 "Analog Devices": (["Hittite Microwave"], ["Hittite Microwave"]),
 "Maxim Integrated": (["Maxim Integrated Products"], ["Maxim Integrated Products"]),
 "onsemi": (["AMI Semiconductor", "SANYO Semiconductor"], ["AMI Semiconductor", "SANYO Semiconductor"]),
 "Qorvo": (["RF Micro Devices", "TriQuint Semiconductor"], ["RF Micro Devices", "TriQuint Semiconductor"]),
 "Cirrus Logic": (["Crystal Semiconductor"], ["Crystal Semiconductor"]),
 "Lattice Semiconductor": (["Silicon Image"], ["Silicon Image"]),
 "CEVA": (["ParthusCeva"], ["ParthusCeva"]),
 "Synopsys": (["Magma Design Automation"], ["Magma Design Automation"]),
 "Cadence": (["Cadence Design Systems"], ["Cadence Design Systems"]),
 "Siemens": (["Mentor Graphics"], ["Mentor Graphics", "明导国际"]),
 "NXP": (["Philips Semiconductors"], ["Philips Semiconductors"]),
 "Infineon": (["International Rectifier"], ["International Rectifier", "国际整流器"]),
 "STMicroelectronics": (["SGS-Thomson"], ["SGS-Thomson"]),
 "Nokia": (["Alcatel-Lucent", "Lucent Technologies"], ["Alcatel-Lucent", "Lucent Technologies", "朗讯科技"]),
 "Panasonic": (["Matsushita Electric"], ["Matsushita Electric", "松下电器"]),
 "Toshiba": ([], ["东京芝浦电气"]),
 "Renesas": (["NEC Electronics"], ["NEC Electronics"]),
 "Applied Materials": (["Varian Semiconductor"], ["Varian Semiconductor"]),
 "Micron": (["Elpida Memory", "Numonyx"], ["Elpida Memory", "尔必达", "Numonyx"]),
 "Kioxia": (["Toshiba Memory"], ["Toshiba Memory", "东芝存储器"]),
 "Cisco": (["Cisco Systems"], ["Cisco Systems"]),
 "LG": ([], ["LG Electronics"]),
 "Apple": (["Apple Computer"], ["Apple Computer"]),
 "IBM": (["International Business Machines"], ["International Business Machines"]),
 "Meta": (["Facebook, Inc."], ["Facebook, Inc."]),
 "pSemi": (["Peregrine Semiconductor"], ["Peregrine Semiconductor"]),
 "National Semiconductor": ([], ["美国国家半导体"]),
}
assert set(CANON_EXTRA) <= {en for en, _, _, _ in CANON}

# expand24 alias hardening: exact former/merged names, traditional-Chinese
# renderings, and acquired-company names only, keyed by CANON en name ->
# (extra affiliation substrings, extra bio aliases). Independent campuses
# that contain an existing name (Wuhan/Chongqing/Zhejiang Univ. of
# Technology, Miami University (Ohio), UT/Cal State campuses) are separate
# entries above; bare Cal Poly (San Luis Obispo vs Pomona), bare USC
# (Southern California vs South Carolina), and constituent-college names
# that are also degree traps are deliberately not added. Acquired
# companies that keep their own CANON entry are not merged into the
# acquirer; still-independent subsidiaries/sub-brands are not merged.
CANON_EXTRA24 = {
 "Tsinghua University": ([], ["清华学校"]),
 "Fudan University": ([], ["国立复旦大学"]),
 "Zhejiang University": ([], ["浙江农业大学", "国立浙江大学"]),
 "Wuhan University": ([], ["武昌高等师范学校", "国立武汉大学"]),
 "Huazhong University of Science and Technology": ([], ["武汉城市建设学院"]),
 "Jilin University": ([], ["东北人民大学"]),
 "Dalian University of Technology": ([], ["大连大学工学院"]),
 "Tianjin University": ([], ["北洋工学院", "国立北洋大学"]),
 "Xiamen University": ([], ["私立厦门大学", "国立厦门大学"]),
 "Hunan University": ([], ["岳麓书院"]),
 "Chongqing University": ([], ["国立重庆大学"]),
 "Sichuan University": ([], ["国立四川大学"]),
 "Shandong University": ([], ["国立山东大学"]),
 "Southeast University": ([], ["国立东南大学"]),
 "Harbin Institute of Technology": ([], ["哈尔滨工业大学深圳校区", "哈尔滨工业大学（深圳校区）"]),
 "Westlake University": ([], ["西湖高等研究院"]),
 "Guangdong University of Technology": ([], ["华南建设学院"]),
 "Northwestern Polytechnical University": ([], ["国立西北工学院", "西安航空学院"]),
 "Xi'an Jiaotong University": ([], ["交通大学西安分校"]),
 "National University of Defense Technology": ([], ["国防科学技术大学", "中国人民解放军国防科技大学"]),
 "Southwest Jiaotong University": ([], ["山海关北洋铁路官学堂"]),
 "Nanjing University of Aeronautics and Astronautics": ([], ["南京航空工业专科学校"]),
 "Chinese University of Hong Kong": ([], ["崇基学院", "新亚书院", "香港中文大學"]),
 "Hong Kong Polytechnic University": ([], ["香港工业专门学校", "香港理工大學"]),
 "Hong Kong Baptist University": ([], ["香港浸会书院", "香港浸會大學"]),
 "National Taiwan University": ([], ["國立臺灣大學", "臺灣大學"]),
 "National Tsing Hua University": ([], ["國立清華大學", "臺灣清華大學"]),
 "National Yang Ming Chiao Tung University": ([], ["國立陽明交通大學", "國立交通大學", "國立陽明大學", "陽明交通大學"]),
 "National Cheng Kung University": ([], ["國立成功大學", "成功大學", "台灣省立成功大學"]),
 "National Central University": ([], ["國立中央大學", "台灣中央大學"]),
 "National Sun Yat-sen University": ([], ["國立中山大學", "台灣中山大學"]),
 "National Chung Cheng University": ([], ["國立中正大學", "中正大學"]),
 "National Taipei University": ([], ["國立臺北大學", "臺北大學"]),
 "National Chung Hsing University": ([], ["國立中興大學", "台灣中興大學", "中興大學"]),
 "Tamkang University": ([], ["淡江大學", "淡江文理學院"]),
 "Tunghai University": ([], ["東海大學", "台灣東海大學"]),
 "Chung-Hua University": ([], ["中華大學", "中華工學院"]),
 "Industrial Technology Research Institute": ([], ["台灣工業技術研究院", "工業技術研究院"]),
 "National Kaohsiung Normal University": ([], ["國立高雄師範大學", "高雄師範學院"]),
 "National Kaohsiung University of Science and Technology": ([], ["國立高雄科技大學", "高雄科技大學", "國立高雄第一科技大學", "國立高雄應用科技大學", "國立高雄海洋科技大學"]),
 "Institute of Science Tokyo": ([], ["東京工業大学", "東京医科歯科大学", "東京科学大学"]),
 "Seoul National University": ([], ["漢城大學", "國立首爾大學"]),
 "National University of Singapore": ([], ["新加坡國立大學"]),
 "Nanyang Technological University": ([], ["南洋理工大學", "南洋理工學院"]),
 "Singapore University of Technology and Design": ([], ["新加坡科技設計大學"]),
 "Institute of Microelectronics, A*STAR": (["Institute of Microelectronics, Singapore"], ["Institute of Microelectronics, Singapore", "新加坡微電子研究院"]),
 "IIT Madras": ([], ["印度理工學院馬德拉斯分校"]),
 "IIT Bombay": ([], ["印度理工學院孟買分校"]),
 "IIT Delhi": ([], ["印度理工學院德里分校"]),
 "IIT Kanpur": ([], ["印度理工學院坎普爾分校"]),
 "Indian Institute of Science": ([], ["印度科學研究所"]),
 "Universiti Malaya": ([], ["馬來亞大學"]),
 "Institute of Science and Technology Austria": (["IST Austria"], ["IST Austria"]),
 "FAU Erlangen-Nürnberg": (["Friedrich-Alexander-Universitat Erlangen-Nurnberg"], ["Friedrich-Alexander-Universität Erlangen-Nürnberg"]),
 "University of Bordeaux": (["Universite Bordeaux Segalen", "Universite Montesquieu Bordeaux IV", "Universite Victor Segalen Bordeaux 2"], ["Université Bordeaux Segalen", "Université Montesquieu Bordeaux IV", "Université Victor Segalen Bordeaux 2"]),
 "University of Maryland, College Park": (["University of Maryland College Park"], ["University of Maryland College Park"]),
 "University of Maryland, Baltimore County": (["University of Maryland Baltimore County"], ["University of Maryland Baltimore County"]),
 "University of Maryland, Baltimore": (["University of Maryland Baltimore"], ["University of Maryland Baltimore"]),
 "North Carolina State University": (["North Carolina College of Agriculture and Mechanic Arts", "North Carolina State College of Agriculture and Engineering"], ["North Carolina College of Agriculture and Mechanic Arts", "North Carolina State College of Agriculture and Engineering"]),
 "University of North Carolina at Chapel Hill": (["UNC-Chapel Hill"], ["UNC-Chapel Hill", "UNC Chapel Hill"]),
 "University of Minnesota": (["University of Minnesota Twin Cities", "University of Minnesota-Twin Cities"], ["University of Minnesota Twin Cities", "University of Minnesota-Twin Cities"]),
 "Purdue University": ([], ["Purdue University West Lafayette"]),
 "University of Missouri": (["University of Missouri-Columbia"], ["University of Missouri-Columbia", "University of Missouri Columbia"]),
 "University of Texas at Austin": (["University of Texas Austin"], ["University of Texas Austin"]),
 "University of Texas at Dallas": (["University of Texas Dallas"], ["University of Texas Dallas"]),
 "UC Santa Barbara": ([], ["加州大学圣巴巴拉分校"]),
 "UC Irvine": ([], ["加州大学尔湾分校"]),
 "UC Santa Cruz": ([], ["加州大学圣克鲁斯分校"]),
 "Samsung": ([], ["三星電子", "三星半導體"]),
 "SK hynix": (["Hyundai Electronics"], ["Hyundai Electronics"]),
 "LG": (["Lucky-Goldstar"], ["Lucky-Goldstar", "乐喜金星", "樂喜金星"]),
 "Hyundai": ([], ["Hyundai Motor Company", "Hyundai Motor Group", "現代汽車"]),
 "Intel": (["eASIC", "SigOpt", "Granulate"], ["eASIC", "SigOpt", "Granulate"]),
 "AMD": (["SeaMicro", "Nitero"], ["SeaMicro", "Nitero"]),
 "NVIDIA": (["Cumulus Networks", "SwiftStack", "Bright Computing"], ["Cumulus Networks", "SwiftStack", "Bright Computing"]),
 "Apple": (["PA Semi", "Intrinsity"], ["PA Semi", "Intrinsity"]),
 "Google": (["Android Inc", "Keyhole Inc", "DoubleClick"], ["Android Inc", "Keyhole Inc", "DoubleClick"]),
 "Microsoft": (["Fungible", "Affirmed Networks"], ["Fungible", "Affirmed Networks"]),
 "Amazon": (["Annapurna Labs", "Elemental Technologies"], ["Annapurna Labs", "Elemental Technologies"]),
 "Meta": (["Oculus VR", "CTRL-labs"], ["Oculus VR", "CTRL-labs"]),
 "IBM": (["Rational Software", "Tivoli Systems", "Lotus Development"], ["Rational Software", "Tivoli Systems", "Lotus Development"]),
 "Broadcom": (["Dune Networks", "SandForce"], ["Dune Networks", "SandForce"]),
 "Qualcomm": (["Nuvia", "Wilocity"], ["Nuvia", "Wilocity"]),
 "Marvell": (["QLogic", "Avera Semiconductor"], ["QLogic", "Avera Semiconductor"]),
 "MediaTek": (["Nephos"], ["Nephos"]),
 "Texas Instruments": (["Chipcon", "Luminary Micro"], ["Chipcon", "Luminary Micro"]),
 "Analog Devices": (["Symeo", "OneTree Microdevices"], ["Symeo", "OneTree Microdevices"]),
 "Microchip Technology": (["Standard Microsystems Corporation", "SMSC"], ["Standard Microsystems Corporation", "SMSC"]),
 "onsemi": (["Aptina Imaging", "Truesense Imaging"], ["Aptina Imaging", "Truesense Imaging"]),
 "Qorvo": (["Active-Semi International", "Decawave"], ["Active-Semi International", "Decawave"]),
 "Skyworks": (["Avnera Corporation", "Advanced Analogic Technologies"], ["Avnera Corporation", "Advanced Analogic Technologies"]),
 "Cirrus Logic": (["Wolfson Microelectronics", "Lion Semiconductor"], ["Wolfson Microelectronics", "Lion Semiconductor"]),
 "Maxim Integrated": (["Dallas Semiconductor", "Teridian Semiconductor"], ["Dallas Semiconductor", "Teridian Semiconductor"]),
 "Xilinx": (["PetaLogix", "AutoESL Design Technologies"], ["PetaLogix", "AutoESL Design Technologies"]),
 "Altera": (["Enpirion", "Avalon Microelectronics"], ["Enpirion", "Avalon Microelectronics"]),
 "Lattice Semiconductor": (["Mirametrix", "Vantis Corporation"], ["Mirametrix", "Vantis Corporation"]),
 "Rambus": (["Cryptography Research", "Snowbush IP"], ["Cryptography Research", "Snowbush IP"]),
 "Arm": (["Artisan Components", "Keil Software"], ["Artisan Components", "Keil Software"]),
 "Imagination Technologies": (["HelloSoft", "Caustic Graphics"], ["HelloSoft", "Caustic Graphics"]),
 "CEVA": (["RivieraWaves", "Intrinsix"], ["RivieraWaves", "Intrinsix"]),
 "SiFive": (["Open-Silicon"], ["Open-Silicon"]),
 "Synopsys": (["Avant! Corporation", "Virage Logic"], ["Avant! Corporation", "Virage Logic"]),
 "Cadence": (["Tensilica", "Denali Software"], ["Tensilica", "Denali Software"]),
 "Siemens": (["Solido Design Automation", "UltraSoC"], ["Solido Design Automation", "UltraSoC"]),
 "Keysight Technologies": (["Ixia", "Anite"], ["Ixia", "Anite"]),
 "NXP": (["OmniPHY", "Cohda Wireless"], ["OmniPHY", "Cohda Wireless"]),
 "Infineon": (["GaN Systems", "Imagimob"], ["GaN Systems", "Imagimob"]),
 "STMicroelectronics": (["Inmos", "Norstel"], ["Inmos", "Norstel"]),
 "Ericsson": (["Redback Networks", "Tandberg Television"], ["Redback Networks", "Tandberg Television"]),
 "Nokia": (["Comptel", "Deepfield"], ["Comptel", "Deepfield"]),
 "Bell Labs": (["Bell Telephone Laboratories", "AT&T Bell Laboratories"], ["Bell Telephone Laboratories", "AT&T Bell Laboratories"]),
 "Philips": ([], ["Koninklijke Philips", "Royal Philips"]),
 "ASML": (["Cymer", "Hermes Microvision"], ["Cymer", "Hermes Microvision"]),
 "Panasonic": ([], ["Matsushita Electric Industrial", "松下電器"]),
 "Murata": ([], ["村田製作所", "Murata Manufacturing"]),
 "TDK": (["Tokyo Denki Kagaku"], ["东电化", "Tokyo Denki Kagaku"]),
 "Renesas": (["Celeno Communications", "Panthronics"], ["Celeno Communications", "Panthronics"]),
 "NEC": (["Nippon Electric Company"], ["Nippon Electric Company", "日本电气"]),
 "Fujitsu": ([], ["富士通信机"]),
 "Hitachi": ([], ["日立制作所", "日立製作所"]),
 "Canon": (["Seiki Kogaku Kenkyusho"], ["Seiki Kogaku Kenkyusho", "精机光学研究所"]),
 "Nikon": (["Nippon Kogaku"], ["Nippon Kogaku", "日本光学工业"]),
 "Kyocera": (["Kyoto Ceramic Company"], ["Kyoto Ceramic Company", "京都陶瓷"]),
 "Advantest": (["Verigy", "Essai"], ["Verigy", "Essai"]),
 "KLA": (["KLA-Tencor", "Orbotech"], ["KLA-Tencor", "Orbotech"]),
 "Lam Research": (["Novellus Systems", "Coventor"], ["Novellus Systems", "Coventor"]),
 "Applied Materials": (["Semitool", "Etec Systems"], ["Semitool", "Etec Systems"]),
 "Micron": (["Tidal Systems", "FWDNXT"], ["Tidal Systems", "FWDNXT"]),
 "Kioxia": ([], ["東芝メモリ"]),
 "Denso": ([], ["Nippon Denso", "日本电装"]),
 "Toyota": ([], ["Toyota Motor Corporation", "丰田汽车", "豐田汽車"]),
 "Tesla": ([], ["Tesla Motors"]),
 "Boeing": (["McDonnell Douglas", "Aurora Flight Sciences"], ["McDonnell Douglas", "Aurora Flight Sciences"]),
 "Lockheed Martin": (["Lockheed Corporation", "Martin Marietta", "Terran Orbital"], ["Lockheed Corporation", "Martin Marietta", "Terran Orbital"]),
 "Cisco": (["Scientific Atlanta", "WebEx", "Tandberg"], ["Scientific Atlanta", "WebEx", "Tandberg"]),
 "Raytheon": (["BBN Technologies", "Applied Signal Technology"], ["BBN Technologies", "Applied Signal Technology"]),
 "Silicon Labs": (["Ember Corporation", "Energy Micro"], ["Ember Corporation", "Energy Micro"]),
 "TSMC": ([], ["台灣積體電路製造", "台積電"]),
 "UMC": ([], ["聯華電子", "聯電"]),
 "SMIC": (["Semiconductor Manufacturing International Corporation"], ["中芯國際", "Semiconductor Manufacturing International Corporation"]),
 "HiSilicon": ([], ["華為海思", "海思半導體"]),
 "Unisoc": ([], ["紫光展銳", "銳迪科"]),
}
assert set(CANON_EXTRA24) <= {en for en, _, _, _ in CANON}

# expand25 alias hardening: exact former/merged names, traditional-Chinese
# renderings, and acquired-company names only, keyed by CANON en name ->
# (extra affiliation substrings, extra bio aliases). Bare 清華大學 is NOT
# added (mainland Tsinghua vs Taiwan NTHU in traditional text), bare
# 中国石油大学/中国地质大学 are NOT added (two campuses each, see the
# qualified entries above), and ambiguous acronyms SMU (Southern
# Methodist vs Singapore Management; the one in-graph SMU is Southern
# Methodist), UAB (Alabama at Birmingham vs Universitat Autonoma de
# Barcelona), UWA (Western Australia vs West Alabama) are not added.
# Acquired companies that keep their own CANON entry are not merged into
# the acquirer; still-independent subsidiaries/sub-brands are not merged.
CANON_EXTRA25 = {'Peking University': ([], ['北京大學', '国立北京大学']),
 'Fudan University': ([], ['復旦大學', '私立复旦大学']),
 'Shanghai Jiao Tong University': ([], ['上海交通大學']),
 'Zhejiang University': ([], ['浙江大學', '之江大学']),
 'University of Science and Technology of China': ([], ['中國科學技術大學']),
 'University of Electronic Science and Technology of China': ([], ['電子科技大學']),
 'Xidian University': ([], ['西安電子科技大學']),
 'Hangzhou Dianzi University': ([], ['杭州電子科技大學']),
 'Guilin University of Electronic Technology': ([], ['桂林電子科技大學']),
 'Harbin Institute of Technology': ([], ['哈爾濱工業大學']),
 'Harbin Engineering University': ([], ['哈爾濱工程大學']),
 'Southeast University': ([], ['東南大學']),
 'Nanjing University': ([], ['南京大學']),
 'Nanjing University of Science and Technology': ([], ['南京理工大學']),
 'Nanjing University of Aeronautics and Astronautics': ([], ['南京航空航天大學']),
 'Nanjing University of Posts and Telecommunications': ([], ['南京郵電大學']),
 'Beijing Institute of Technology': ([], ['北京理工大學']),
 'Beijing University of Technology': ([], ['北京工業大學']),
 'Beijing Jiaotong University': ([], ['北京交通大學', '北方交通大學']),
 'Beihang University': ([], ['北京航空航天大學']),
 'Tianjin University': ([], ['天津大學']),
 'Huazhong University of Science and Technology': ([], ['華中科技大學']),
 'Wuhan University': ([], ['武漢大學']),
 'South China University of Technology': ([], ['華南理工大學']),
 'Shenzhen University': ([], ['深圳大學']),
 'Southern University of Science and Technology': ([], ['南方科技大學']),
 'ShanghaiTech University': ([], ['上海科技大學']),
 'Westlake University': ([], ['西湖大學']),
 'East China Normal University': ([], ['華東師範大學']),
 'Guangdong University of Technology': ([], ['廣東工業大學']),
 'Guangdong Technion - Israel Institute of Technology': ([], ['廣東以色列理工學院']),
 'Northwestern Polytechnical University': ([], ['西北工業大學']),
 "Xi'an Jiaotong University": ([], ['西安交通大學']),
 'Dalian University of Technology': ([], ['大連理工大學']),
 'Jilin University': ([], ['吉林大學']),
 'Shandong University': ([], ['山東大學']),
 'Xiamen University': ([], ['廈門大學']),
 'Hunan University': ([], ['湖南大學', '国立湖南大学']),
 'Chongqing University': ([], ['重慶大學']),
 'Sichuan University': ([], ['四川大學']),
 'Southwest Jiaotong University': ([], ['西南交通大學']),
 'National University of Defense Technology': ([], ['國防科技大學']),
 'University of Chinese Academy of Sciences': ([], ['中國科學院大學']),
 'Tongji University': ([], ['同濟大學', '上海铁道大学']),
 'Nankai University': ([], ['南開大學']),
 'Lanzhou University': ([], ['蘭州大學']),
 'Ocean University of China': ([], ['中國海洋大學']),
 'Central South University': ([], ['中南大學', '中南矿冶学院']),
 'Beijing University of Posts and Telecommunications': ([], ['北京郵電大學']),
 'Hefei University of Technology': ([], ['合肥工業大學']),
 'Fuzhou University': ([], ['福州大學']),
 'Wuhan University of Technology': ([], ['武漢理工大學']),
 'Chongqing University of Posts and Telecommunications': ([], ['重慶郵電大學']),
 "Xi'an University of Technology": ([], ['西安理工大學']),
 'Nanjing Tech University': ([], ['南京工業大學']),
 'Zhejiang University of Technology': ([], ['浙江工業大學']),
 'Zhengzhou University': ([], ['鄭州大學']),
 'University of Hong Kong': ([], ['香港大學']),
 'City University of Hong Kong': ([], ['香港城市大學']),
 'University of Macau': ([], ['澳門大學']),
 'Macau University of Science and Technology': ([], ['澳門科技大學']),
 'Macao Polytechnic University': ([], ['澳門理工大學']),
 'Kyoto University': ([], ['京都大学']),
 'Osaka University': ([], ['大阪大学']),
 'Nagoya University': ([], ['名古屋大学']),
 'Kyushu University': ([], ['九州大学']),
 'Hokkaido University': ([], ['北海道大学']),
 'Intel': (['McAfee', 'Wind River'], ['McAfee', 'Wind River']),
 'AMD': (['Mipsology', 'Nod.ai', 'Silo AI'], ['Mipsology', 'Nod.ai', 'Silo AI']),
 'NVIDIA': (['Run:ai', 'Deci', 'OctoAI'], ['Run:ai', 'Deci', 'OctoAI']),
 'Apple': (['Beats Electronics', 'Shazam', 'Dark Sky'],
           ['Beats Electronics', 'Shazam', 'Dark Sky']),
 'Google': (['AdMob', 'Waze', 'Looker', 'Mandiant'], ['AdMob', 'Waze', 'Looker', 'Mandiant']),
 'Microsoft': (['Nuance Communications', 'SwiftKey', 'Metaswitch'],
               ['Nuance Communications', 'SwiftKey', 'Metaswitch']),
 'IBM': (['HashiCorp', 'Apptio', 'Turbonomic', 'Instana', 'SoftLayer', 'Cloudant'],
         ['HashiCorp', 'Apptio', 'Turbonomic', 'Instana', 'SoftLayer', 'Cloudant']),
 'Broadcom': (['CA Technologies', 'Teknovus', 'Gigle Networks', 'Beceem'],
              ['CA Technologies', 'Teknovus', 'Gigle Networks', 'Beceem']),
 'Qualcomm': (['Cellwize', 'Edge Impulse', 'Ikanos', 'Flarion'],
              ['Cellwize', 'Edge Impulse', 'Ikanos', 'Flarion']),
 'Marvell': (['Galileo Technology', 'NetXen', 'XConn Technologies'],
             ['Galileo Technology', 'NetXen', 'XConn Technologies']),
 'MediaTek': (['Inprocomm'], ['Inprocomm']),
 'Texas Instruments': (['Silicon Storage Technology', 'Graychip', 'Innovasic'],
                       ['德州儀器', 'Silicon Storage Technology', 'Graychip', 'Innovasic']),
 'Analog Devices': (['Chipidea', 'Lyric Semiconductor', 'Empower RF'],
                    ['亞德諾半導體', 'Chipidea', 'Lyric Semiconductor', 'Empower RF']),
 'Microchip Technology': (['ZeroG Wireless', 'Roving Networks', 'EqcoLogic'],
                          ['微芯科技', 'ZeroG Wireless', 'Roving Networks', 'EqcoLogic']),
 'onsemi': (['SensL', 'Quantenna', 'CMOSIS', 'PulseCore Semiconductor'],
            ['SensL', 'Quantenna', 'CMOSIS', 'PulseCore Semiconductor']),
 'Qorvo': (['Cavendish Kinetics', 'Custom MMIC', 'GreenPeak Technologies', 'UnitedSiC'],
           ['Cavendish Kinetics', 'Custom MMIC', 'GreenPeak Technologies', 'UnitedSiC']),
 'Skyworks': (['SiGe Semiconductor', 'Endwave'], ['SiGe Semiconductor', 'Endwave']),
 'Cirrus Logic': (['Peak Audio', 'Luxsonor'], ['Peak Audio', 'Luxsonor']),
 'Lattice Semiconductor': (['Agere FPGA'], ['萊迪思', 'Agere FPGA']),
 'Rambus': (['Diablo Technologies', 'Unity Semiconductor'],
            ['Diablo Technologies', 'Unity Semiconductor']),
 'Arm': (['Geomerics', 'Apical', 'Allinea'], ['Geomerics', 'Apical', 'Allinea']),
 'Synopsys': (['Coverity', 'Black Duck Software', 'Sigrity'],
              ['新思科技', 'Coverity', 'Black Duck Software', 'Sigrity']),
 'Cadence': (['Jasper Design Automation', 'Forte Design Systems', 'AWR Corporation'],
             ['楷登電子', 'Jasper Design Automation', 'Forte Design Systems', 'AWR Corporation']),
 'Siemens': (['Altair Engineering', 'Dotmatics', 'Supplyframe'],
             ['西門子', 'Altair Engineering', 'Dotmatics', 'Supplyframe']),
 'Keysight Technologies': (['Eggplant', 'Scienlab', 'Quantum Benchmark'],
                           ['是德科技', 'Eggplant', 'Scienlab', 'Quantum Benchmark']),
 'NXP': (['TTTech Auto', 'Kinara'], ['TTTech Auto', 'Kinara']),
 'Infineon': (['3db Access'], ['英飛凌', '3db Access']),
 'STMicroelectronics': (['Atollic', 'Sensible Vision'], ['意法半導體', 'Atollic', 'Sensible Vision']),
 'Ericsson': (['Vonage', 'Cradlepoint'], ['愛立信', 'Vonage', 'Cradlepoint']),
 'Nokia': (['Infinera'], ['諾基亞', 'Infinera']),
 'ASML': (['Brion Technologies', 'Mapper Lithography'],
          ['阿斯麥', 'Brion Technologies', 'Mapper Lithography']),
 'Huawei': ([], ['華為']),
 'ZTE': ([], ['中興通訊']),
 'Tencent': ([], ['騰訊']),
 'ByteDance': ([], ['字節跳動']),
 'Realtek': ([], ['瑞昱半導體']),
 'Novatek': ([], ['聯詠']),
 'Richtek': ([], ['立錡']),
 'Global Unichip': ([], ['創意電子']),
 'Alchip': ([], ['世芯電子']),
 'Faraday Technology': ([], ['智原科技']),
 'eMemory': ([], ['力旺電子']),
 'Andes Technology': ([], ['晶心科技']),
 'Maxim Integrated': ([], ['美信集成']),
 'Xilinx': ([], ['賽靈思']),
 'Philips': ([], ['飛利浦']),
 'Renesas': (['Celeno Communications', 'Panthronics'],
             ['瑞薩', 'Celeno Communications', 'Panthronics']),
 'Rohm': ([], ['羅姆']),
 'Fujitsu': ([], ['富士通']),
 'Canon': (['Seiki Kogaku Kenkyusho'], ['佳能', 'Seiki Kogaku Kenkyusho', '精机光学研究所']),
 'Nikon': (['Nippon Kogaku'], ['尼康', 'Nippon Kogaku', '日本光学工业']),
 'Kyocera': (['Kyoto Ceramic Company'], ['京瓷', 'Kyoto Ceramic Company', '京都陶瓷']),
 'Advantest': (['Verigy', 'Essai'], ['愛德萬測試', 'Verigy', 'Essai']),
 'Tokyo Electron': ([], ['東京電子']),
 'Lam Research': (['Novellus Systems', 'Coventor'], ['泛林集團', 'Novellus Systems', 'Coventor']),
 'Applied Materials': (['Semitool', 'Etec Systems'], ['應用材料', 'Semitool', 'Etec Systems']),
 'Kioxia': ([], ['鎧俠', '東芝メモリ']),
 'Denso': ([], ['電裝', 'Nippon Denso', '日本电装']),
 'Toyota': ([], ['豐田', 'Toyota Motor Corporation', '丰田汽车', '豐田汽車']),
 'Boeing': (['McDonnell Douglas', 'Aurora Flight Sciences'],
            ['波音', 'McDonnell Douglas', 'Aurora Flight Sciences']),
 'Lockheed Martin': (['Lockheed Corporation', 'Martin Marietta', 'Terran Orbital'],
                     ['洛克希德·馬丁', 'Lockheed Corporation', 'Martin Marietta', 'Terran Orbital']),
 'Cisco': (['Scientific Atlanta', 'WebEx', 'Tandberg'],
           ['思科', 'Scientific Atlanta', 'WebEx', 'Tandberg']),
 'Silicon Labs': (['Ember Corporation', 'Energy Micro'],
                  ['芯科科技', 'Ember Corporation', 'Energy Micro']),
 'Freescale Semiconductor': ([], ['飛思卡爾半導體']),
 'Raytheon': (['BBN Technologies', 'Applied Signal Technology'],
              ['雷神公司', 'BBN Technologies', 'Applied Signal Technology']),
 'CATL': ([], ['寧德時代']),
 'BYD': ([], ['比亞迪']),
 'Hikvision': ([], ['海康威視']),
 'iFlytek': ([], ['科大訊飛']),
 'SenseTime': ([], ['商湯科技']),
 'Rockchip': ([], ['瑞芯微']),
 'Allwinner': ([], ['全志科技']),
 'Amlogic': ([], ['晶晨半導體']),
 'Espressif': ([], ['樂鑫科技']),
 'GigaDevice': ([], ['兆易創新']),
 'Montage Technology': ([], ['瀾起科技']),
 'Actions Semiconductor': ([], ['炬芯科技']),
 'VeriSilicon': ([], ['芯原股份']),
 'Cambricon': ([], ['寒武紀']),
 'Horizon Robotics': ([], ['地平線']),
 'Telink': ([], ['泰凌微電子']),
 'Goodix': ([], ['匯頂科技']),
 'BES Technic': ([], ['恒玄科技']),
 'SG Micro': ([], ['聖邦微電子']),
 'Novosense': ([], ['納芯微']),
 'Yutai Microelectronics': ([], ['裕太微電子']),
 'Kunrui Electronics': ([], ['坤銳電子']),
 'Asahi Kasei Microdevices': ([], ['旭化成微電子'])}
assert set(CANON_EXTRA25) <= {en for en, _, _, _ in CANON}
CANON = [(en, zh, subs + CANON_EXTRA.get(en, ([], []))[0]
          + CANON_EXTRA24.get(en, ([], []))[0]
          + CANON_EXTRA25.get(en, ([], []))[0],
          aliases + CANON_EXTRA.get(en, ([], []))[1]
          + CANON_EXTRA24.get(en, ([], []))[1]
          + CANON_EXTRA25.get(en, ([], []))[1])
         for en, zh, subs, aliases in CANON]
CANON = [(en, zh, list(dict.fromkeys([en] + subs)),
          list(dict.fromkeys([a for a in [zh, en] + aliases if a])))
         for en, zh, subs, aliases in CANON]
zh_of = {en: zh for en, zh, _, _ in CANON}

def fold(s):
    s = unicodedata.normalize('NFKD', html.unescape(s or ''))
    s = ''.join(c for c in s if not unicodedata.combining(c)).casefold()
    return re.sub(r'[^a-z0-9\u4e00-\u9fff]+', ' ', s).strip()

def fold_raw(s):
    s = unicodedata.normalize('NFKD', html.unescape(s or ''))
    return ''.join(c for c in s if not unicodedata.combining(c)).casefold()

# precompiled affiliation matchers: (en, kind, pattern, specificity)
SUB_MATCHERS = []
for en, zh, subs, _ in CANON:
    for sub in subs:
        if sub.startswith('re:'):
            SUB_MATCHERS.append((en, 're', re.compile(sub[3:]), 60))
        elif sub.startswith('='):
            SUB_MATCHERS.append((en, 'exact', fold(sub[1:]), 80))
        else:
            f = fold(sub)
            if ' ' not in f or len(f) <= 8:
                SUB_MATCHERS.append((en, 'word',
                    re.compile(r'(?<![a-z0-9])' + re.escape(f) + r'(?![a-z0-9])'), len(f)))
            else:
                SUB_MATCHERS.append((en, 'sub', f, len(f)))

def norm_affil(s):
    """Canonical institution for an affiliation string, or None if uncertain."""
    if not s:
        return None
    folded, raw = fold(s), fold_raw(s)
    segments = [fold(x) for x in re.split(r'[,;]', html.unescape(s))]
    best = None
    for en, kind, pat, spec in SUB_MATCHERS:
        hit = (pat.search(raw) if kind == 're' else
               pat in segments if kind == 'exact' else
               pat.search(folded) if kind == 'word' else
               pat in folded)
        if hit and (best is None or spec > best[0]):
            best = (spec, en)
    return best[1] if best else None

AMBIGUOUS_RAW = {
    'institute of microelectronics', 'institute of science',
    'university of california', 'university of illinois',
    'university of texas', 'university of wisconsin',
    'university of colorado', 'institute of technology',
    'university of technology', 'polytechnic university',
    'national university', 'technical university', 'university',
    'institute', 'college', 'laboratory', 'research center',
    'research centre', 'semiconductor', 'electronics', 'technologies',
}
DEPT_SEG = re.compile(
    r'^(department|dept|school|college|faculty|division|graduate|'
    r'state key|key laboratory|state-key|dipartimento|information and|'
    r'electrical|electronic|computer|member|fellow|student|senior member)\b', re.I)
INST_SEG = re.compile(
    r'\b(university|institute|college|polytechnic|technion|academy|'
    r'laboratories|laboratory|labs|research center|research centre|'
    r'semiconductor|technologies|electronics|systems|corporation|'
    r'company|inc|ltd|gmbh|group|centre|center)\b', re.I)

def clean_raw_affil(s):
    """Clean single-institution segment from an affiliation string, or None."""
    raw = html.unescape(s or '').strip()
    for seg in re.split(r'[,;]', raw):
        seg = seg.strip(' .')
        if not seg or DEPT_SEG.search(seg) or not INST_SEG.search(seg):
            continue
        if fold(seg) in AMBIGUOUS_RAW or len(seg) < 4:
            continue
        # strip leading lab/center prefixes inside the segment
        seg = re.sub(r'^(state key laboratory|key laboratory|laboratory|'
                     r'center|centre|division|department|dept\.?|school|'
                     r'college|faculty|graduate institute|institute of '
                     r'[a-z ]+?)( of| for)?\s+', '', seg, flags=re.I) \
            if ',' not in seg and 'University' in seg else seg
        return seg
    return None

# ---- bio matching ----
ROLE_AFTER = re.compile(
    r'博士生导师|硕士生导师|研究生导师|教授|副教授|助理教授|讲师|教师|研究员|'
    r'副研究员|助理研究员|研究者|研究人员|工程师|科学家|博士后|主任|院长|副院长|'
    r'校长|副校长|系主任|所长|副所长|负责人|创始人|总裁|副总裁|总经理|董事长|'
    r'首席|党委书记|党委副书记|主管|课题组成员|组成员|实验室成员|架构师|协调人|顾问|'
    r'\b[Pp]rofessor\b|\b[Rr]esearcher\b|\b[Ss]cientist\b|\b[Ee]ngineer\b|'
    r'\bfaculty\b|\b[Dd]irector\b|\b[Dd]ean\b|\b[Cc]hair\b|\b[Ff]ounder\b|'
    r'\b[Mm]anager\b|\b[Pp]resident\b|\bCEO\b|\bCTO\b|\bVP\b|'
    r'\bpostdoctoral\b|\bpostdoc\b|\b[Ff]ellow\b')
ROLE_BEFORE = re.compile(
    r'任职于|任教于|就职于|供职于|工作于|隶属于|隶属|加入|现任|现为|转任|起任|'
    r'后任|后转|转入|转至|后于|任职|任教|兼职|兼任|'
    r'\b[Pp]rofessor\b|\b[Rr]esearcher\b|\b[Ss]cientist\b|\b[Ee]ngineer\b|'
    r'\bfaculty\b|\b[Dd]irector\b|\b[Dd]ean\b|\b[Cc]hair\b|\b[Ff]ounder\b|'
    r'\b[Mm]anager\b|\b[Pp]resident\b|\bjoined\b|\bjoining\b|\bCEO\b|\bCTO\b|'
    r'\baffiliated with\b|\bmember of\b|\bnow with\b|\bnow at\b|'
    r'\bcurrently at\b|\bcurrently with\b|\blater at\b')
EXPLICIT_BEFORE = re.compile(r'现任|现为|转任|起任|后任|后转|转入|转至|后于|后在|后到|加入|任职于|任教于|就职于|供职于|目前任职|现隶属|现任职|现就职|目前隶属')
PAST_BEFORE = re.compile(
    r'曾任职于|曾任职|曾任|曾在|曾为|曾经|曾就职|曾隶属|曾加入|此前|之前|原任|'
    r'前任|离开|生前|早期在|'
    r'\bformerly\b|\bpreviously\b|\bformer\b|\bwas a\b|\bwas an\b|\bwas at\b|'
    r'\bleft\b|\bworked\b', re.I)
DEGREE_AFTER = re.compile(
    r'硕士生(?!导师)|博士生(?!导师)|研究生(?!导师)|硕士(?!生导师|研究|论文|期间)|博士(?!后|生导师|研究|论文|期间)|学士|本科|毕业生|校友|在读|学生|'
    r'学位|毕业|'
    r'\bPh\.?D\.?\b|\bM\.?S\.?\b|\bB\.?S\.?\b|\balumnus\b|\balumna\b|'
    r'\bgraduate\b|\bstudent\b', re.I)
DEGREE_BEFORE = re.compile(
    r'毕业于|就读于|'
    r'\bdegree from\b|\bPh\.?D\.? from\b|\bgraduated from\b|'
    r'\balumnus of\b|\balumna of\b|\bstudent at\b', re.I)
PART_TIME = re.compile(r'兼职|兼任|缩减聘任|客座|荣誉教授|名誉教授|访问教授|\badjunct\b|\bpart-time\b|\bvisiting professor\b', re.I)

ALIAS_PATTERNS = []  # (en, alias, compiled-or-None for zh substring)
for en, zh, _, aliases in CANON:
    for a in aliases:
        if re.search(r'[\u4e00-\u9fff]', a):
            ALIAS_PATTERNS.append((en, a, None))
        else:
            flags = re.I if a == a.lower() else 0
            ALIAS_PATTERNS.append((en, a, re.compile(
                r'(?<![A-Za-z0-9])' + re.escape(a) + r'(?![A-Za-z0-9])', flags)))

def alias_occurrences(text):
    occ = []
    for en, a, pat in ALIAS_PATTERNS:
        if pat is None:
            i = text.find(a)
            while i >= 0:
                occ.append((i, i + len(a), en, a))
                i = text.find(a, i + 1)
        else:
            for m in pat.finditer(text):
                occ.append((m.start(), m.end(), en, a))
    # drop occurrences strictly contained in a longer different-institution
    # occurrence (国立清华大学 > 清华大学, 西安电子科技大学 > 电子科技大学)
    occ.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    keep = []
    for o in occ:
        if any(k[2] != o[2] and k[0] <= o[0] and o[1] <= k[1]
               and (k[1] - k[0]) > (o[1] - o[0]) for k in occ):
            continue
        keep.append(o)
    return keep

EMPLOY_ROLE = re.compile(
    r'教授|研究员|工程师|科学家|教师|讲师|博士后|总监|经理|总裁|副总裁|总经理|'
    r'创始人|负责人|副主任|研究者|研究人员|顾问')
def _tainted_institutions(text, occ=None):
    """Institutions named only as a past employer in this language's bio
    (曾任X教授/曾加入X/自X退休/formerly at X). A past admin title alone
    (曾任X院长) does not taint: the person may still be faculty there.
    An explicit current marker for the same institution rescues it."""
    tainted, rescued = set(), set()
    for start, end, en, alias in (occ if occ is not None else alias_occurrences(text)):
        before = text[max(0, start - 64):start]
        before_close = text[max(0, start - 16):start]
        after = text[end:end + 28]
        if re.search(r'现任|现为|转任|起任|后任|后在|后到|任职于|任教于|就职于|供职于|现隶属|现任职|'
                     r'(?<!曾)加入', before_close):
            rescued.add(en)
        if re.search(r'曾任职于|曾任职|曾在|曾为|曾加入|曾就职|曾隶属|此前任|'
                     r'此前为|此前在', before_close):
            tainted.add(en)
        elif '曾任' in before_close and EMPLOY_ROLE.search(after[:24]):
            tainted.add(en)
        elif '自' in before_close[-4:] and '退休' in after[:8]:
            tainted.add(en)
        elif re.search(r'兼职|兼任', after[:10]) and \
                re.search(r'（至\s*20\d\d|\(至\s*20\d\d', after[:24]):
            tainted.add(en)
        elif re.search(r'\bformerly\b|\bpreviously\b', before, re.I) and \
                not re.search(r'\bnow\b', before, re.I):
            # formerly earlier in the same clause, alias is its object
            clause = re.split(r'[。；;]', before)[-1]
            # "(formerly <old name>)" after the current name denotes the
            # institution's former name, not past employment there
            former_name = bool(re.search(
                r'[(（]\s*formerly\s+$', before_close, re.I)) and \
                after[:1] in (')', '）')
            if not former_name and \
                    re.search(r'\bformerly\b|\bpreviously\b', clause, re.I) and \
                    len(clause) <= 72:
                tainted.add(en)
    return tainted - rescued

def bio_inst(bio_zh, bio_en, occ_zh=None, occ_en=None, tainted=None):
    text = (bio_zh or '') + ' ' + (bio_en or '')
    if not text.strip():
        return None
    if occ_zh is None:
        occ_zh = alias_occurrences(bio_zh or '')
    if occ_en is None:
        occ_en = alias_occurrences(bio_en or '')
    if tainted is None:
        tainted = _tainted_institutions(bio_zh or '', occ_zh) | \
            _tainted_institutions(bio_en or '', occ_en)
    offset = len(bio_zh or '') + 1
    occurrences = occ_zh + [(a + offset, b + offset, en, al)
                             for a, b, en, al in occ_en]
    # dual "affiliated with X and Y" in one clause: primary is ambiguous,
    # skip those occurrences (存疑不并); a separate explicit role elsewhere
    # for the same institution still counts via its own occurrence
    affil_skip = set()
    for m in re.finditer(r'affiliated with', text, re.I):
        clause_end = len(text)
        for sep in ('。', '；', ';', '.'):
            i = text.find(sep, m.end())
            if i >= 0:
                clause_end = min(clause_end, i)
        span = [(st, en) for st, en_, en, _al in occurrences
                if m.end() <= st < clause_end and st - m.end() <= 64]
        if len({en for _st, en in span}) >= 2:
            affil_skip.update(st for st, _en in span)
    cands = []  # (tier, position-key, en)
    for start, end, en, alias in occurrences:
        if start in affil_skip:
            continue
        if en in tainted:
            continue
        before = text[max(0, start - 96):start]
        before_close = text[max(0, start - 14):start]
        after = text[end:end + 48]
        after_clause = re.split(r'[。；;]', after)[0]
        before_clause = re.split(r'[。；;]', before)[-1]
        # clause-level past guard: 曾任/formerly earlier in the clause
        # taints this mention unless an explicit current marker follows it
        past = list(PAST_BEFORE.finditer(before_clause))
        if past:
            tail = before_clause[past[-1].end():]
            if not EXPLICIT_BEFORE.search(tail) and len(tail) <= 56:
                continue
        # sponsored chair title ("Texas Instruments Professor ... at
        # Texas A&M") is not employment at the sponsor
        if re.match(r'\s+(Professor|Chair Professor|Distinguished Professor)'
                    r'\b[^.;]{0,64}\bat\b', after_clause):
            continue
        if re.search(r'前教授|前任', after_clause[:8]) or \
                re.search(r'（至\s*20\d\d|\(至\s*20\d\d', after_clause[:24]):
            continue
        if '自' in before_close[-4:] and '退休' in after_clause[:8]:
            continue
        if re.search(r'访学|访问学者|访问教授|visiting (scholar|professor|'
                     r'researcher)', before_clause[-32:] + after_clause[:14],
                     re.I):
            continue
        # current-student affiliation (在读) counts as current institution,
        # unlike a degree institution (毕业/学位) or a stale entry-year
        # record (20XX级 / 20XX-entry, 存疑不并). Past guard above already
        # excludes formerly/was-a-student mentions.
        clause = before_clause + after_clause
        stale_student = bool(re.search(
            r'20\d\d\s*级|20\d\d年入学|\b20\d\d[- ]entry\b|'
            r'\bentered in 20\d\d\b|\bclass of 20\d\d\b|'
            r'20\d\d\s*年简介|\b20\d\d bio\b', clause, re.I))
        stu_zh = re.search(
            r'博士研究生|博士生(?!导师)|硕士研究生|研究生(?!导师)|'
            r'博士候选人|博士课程学生', after_clause[:28])
        student_current = bool(
            not stale_student and (
                (stu_zh and not re.search(
                    r'毕业|学位|（20\d\d）|\(20\d\d\)',
                    after_clause[:stu_zh.end() + 8]))
                or re.search(
                    r'\b(?:student|candidate|doctoral researcher|'
                    r'student researcher|graduate researcher)\b'
                    r'[^.;]{0,72}\bat\s+(?:the\s+)?$',
                    before_clause[-96:], re.I)))
        # degree guard: degree token right after the institution, or
        # 毕业于/degree-from right before it; a role word before the
        # degree token (X大学教授，Y大学博士) still qualifies X.
        deg = DEGREE_AFTER.search(after_clause[:20])
        role_after = ROLE_AFTER.search(after_clause)
        if deg and not student_current and \
                not (role_after and role_after.start() < deg.start()):
            continue
        if DEGREE_BEFORE.search(before_clause[-40:]) and \
                not student_current and \
                not EXPLICIT_BEFORE.search(before_close):
            continue
        # degree-advisor parenthetical ("Cornell ECE, 2018 (chair Alyssa
        # Apsel)", "University of Michigan, 2017 (advisor ...)"): the
        # chair/advisor inside the parenthesis is the degree advisor, not
        # a current role at that institution; a role word before the
        # parenthesis (X大学博士后（博士导师Y）) or current-student status
        # (X大学博士生（导师Y）) still qualifies
        paren_adv = re.search(
            r'[(（]\s*(?:chair|advisor|advised by|导师|博士导师|硕士导师)\b',
            after_clause[:36], re.I)
        if paren_adv and not student_current and not (
                role_after and role_after.start() < paren_adv.start()):
            continue
        # "（后 X）" = later at X (bare 后 elsewhere is too ambiguous)
        explicit = bool(EXPLICIT_BEFORE.search(before_clause[-16:])) or \
            bool(re.search(r'[（(]后\s*$', before_close))
        # zh sponsored chair ("Texas A&M 大学 ECE 系 TI 模拟工程讲席教授",
        # "National Semiconductor 杰出教授" at UC Berkeley): the sponsor
        # named right before 讲席/杰出教授, with the employing university
        # earlier in the clause, is not the employer
        if not explicit and \
                re.search(r'讲席教授|杰出教授', after_clause[:28]) and \
                re.search(r'大学|学院|系', before_clause[-32:]) and \
                not re.search(r'大学|学院|University|College', alias):
            continue
        # role ... at X with a department in between ("director of the
        # Institute ... at FAU Erlangen", "Researcher in the Department
        # ... at Burapha University"); degree words in between disqualify
        # "advisor" only in role...at form ("scientific advisor for the
        # ... at CEA-Leti"); bare advisor after an institution is the
        # degree-advisor trap ("University of Michigan, 2022 (advisor
        # Michael Flynn)") and must not qualify that institution
        role_at = re.search(
            r'\b(?:professor|researcher|scientist|engineer|director|'
            r'dean|chair|founder|manager|president|faculty|architect|'
            r'advisor|postdoc|postdoctoral)\b'
            r'[^.;]{0,80}\bat\s+(?:the\s+)?$',
            before_clause[-112:], re.I)
        if role_at and re.search(
                r'\b(?:ph\.?d|degree|graduated|earned|received|'
                r'formerly|previously)\b', role_at.group(0), re.I):
            role_at = None
        role = explicit or student_current or bool(role_at) or \
            bool(role_after) or bool(ROLE_BEFORE.search(before_clause[-56:]))
        if not role and re.search(r'博士后在\s*$', before_close):
            role = True
        # "列其单位为X" = listed affiliation; a dated listing ("IMS 2020
        # ...单位为X", superseded by a later one) does not count
        if not role and re.search(r'单位为\s*$', before_close) and \
                not re.search(r'20\d\d', before_clause[-24:]):
            role = True
        # 在X研究 counts only when 研究 directly follows the institution
        # (or its lab/center suffix); "收录于X机构典藏，研究方向…" is a
        # repository mention, not employment
        if not role and re.search(r'(在|于)\s*$', before_close) and \
                (re.search(r'从事|领导|主持|负责|任', after_clause[:28]) or
                 re.match(r'(?:实验室|研究所|研究院|中心|基金会)?研究',
                          after_clause)):
            role = True
        if not role:
            continue
        if re.search(r'\bIEEE\b', before_clause[-12:]) and alias.lower() == 'fellow':
            continue
        part_time = bool(PART_TIME.search(before_clause[-32:] + after_clause[:14]))
        tier = 2 if part_time else 0 if explicit else 1
        # explicit transitions: the latest one is current; otherwise the
        # earliest current-role mention is the primary institution
        pos = -start if tier == 0 else start
        cands.append((tier, pos, -len(alias), en))
    if not cands:
        return None
    cands.sort()
    return cands[0][0], cands[0][3]

# ---- strict generic bio extraction (institutions outside CANON) ----
ZH_AMBIGUOUS = {
    '加州大学','得克萨斯大学','德克萨斯大学','伊利诺伊大学','威斯康星大学',
    '科罗拉多大学','亚洲大学','中央大学','东北大学','西北大学','交通大学',
    '科技大学','理工大学','工业大学','师范大学','医科大学','农业大学',
    '财经大学','政法大学','外国语大学','民族大学','体育大学','传媒大学',
    '中国科学院','大学','学院','研究所','研究院','实验室','公司','集团',
    '微电子研究所','集成电路研究所','电子研究所','信息研究所',
    '国家重点实验室','重点实验室','工程实验室','联合实验室',
}
ZH_DEPT = re.compile(
    r'(集成电路|电子工程|微电子|信息|工程|工|理|医|商|法|文|外国语|数学|物理|'
    r'化学|生物|材料|机械|电气|计算机|软件|自动化|通信|光电|航空|航天|能源|'
    r'环境|土木|建筑|管理|经济|金融|统计|数据|人工智能|网络|微纳电子|电子科学与技术|'
    r'电气工程与计算机科学|电机工程|电子与信息|信息科学与工程|集成电路与系统)学院$')
ZH_ROLE = (r'(?:教授|教师|研究员|研究人员|研究者|工程师|科学家|主任|院长|校长|'
           r'负责人|博士后|讲师|总监|经理|总裁|创始人|顾问|从事|领导|主持|负责)')
ZH_GENERIC = [
    re.compile(r'(?:现任|现为|转任|起任|后任|任职于|任教于|就职于|供职于|加入|'
               r'隶属于|隶属)([\u4e00-\u9fff]{2,16}?(?:大学|学院|研究所|研究院|'
               r'公司|集团|实验室|中心))(?=[^，。；]{0,24}?' + ZH_ROLE + r')'),
    re.compile(r'(?:^|[，。；])([\u4e00-\u9fff]{2,16}?(?:大学|学院|研究所|研究院|'
               r'公司|集团))[^，。；]{0,24}?' + ZH_ROLE),
    re.compile(r'在([\u4e00-\u9fff]{2,16}?(?:大学|学院|研究所|研究院|公司|集团|'
               r'实验室))(?:从事|任|领导|主持|负责)'),
    re.compile(r'(?:后任职|任职于|就职于|供职于|加入|现任|后任)'
               r'([\u4e00-\u9fff]{2,10}?)(?=模拟|数字|射频|芯片|电路|研发|设计|'
               r'技术|工程|产品|担任|从事|负责|副总经理|总经理|总监|经理|工程师|'
               r'科学家|负责人|总裁|副总裁|创始人|董事长|主管|主任|[，。；、])'),
    re.compile(r'(?:创立|创办|创建)([\u4e00-\u9fff]{2,12}?(?:公司|微电子|科技|'
               r'半导体|电子))'),
]
EN_GENERIC = [
    re.compile(r'\b(?:[Pp]rofessor|[Rr]esearcher|[Ss]cientist|[Ee]ngineer|'
               r'faculty|[Dd]irector|[Dd]ean|[Cc]hair|[Ff]ounder|[Mm]anager|'
               r'[Pp]resident|CEO|CTO)\b[^.;]{0,40}?\bat (?:the )?'
               r'([A-Z][A-Za-z&.\'-]+(?: [A-Z][A-Za-z&.\'-]+){0,5} '
               r'(?:University|Institute|College|Laboratories|Laboratory|Labs|Semiconductors|Semiconductor|'
               r'Corporation|Company|GmbH|Inc\.?))\b'),
    re.compile(r'\b(?:joined|joining) (?:the )?'
               r'([A-Z][A-Za-z&.\'-]+(?: [A-Z][A-Za-z&.\'-]+){0,5} '
               r'(?:University|Institute|College|Laboratories|Laboratory|Labs|Semiconductors|Semiconductor|'
               r'Corporation|Company|GmbH|Inc\.?))\b'),
]
ALIAS_TO_EN = {}
for en, zh, _, aliases in CANON:
    for a in aliases:
        ALIAS_TO_EN.setdefault(a, en)
        ALIAS_TO_EN.setdefault(fold(a), en)

def _past_tainted(text, pos):
    before = re.split(r'[。；;]', text[max(0, pos - 96):pos])[-1]
    past = list(PAST_BEFORE.finditer(before))
    if '曾' in before[-6:] or '此前' in before[-8:]:
        return True
    return bool(past and not EXPLICIT_BEFORE.search(before[past[-1].end():])
                and len(before[past[-1].end():]) <= 56)

def generic_bio_inst(text, tainted=frozenset()):
    for pat in ZH_GENERIC:
        for m in pat.finditer(text):
            raw_name = m.group(1)
            if re.search(r'曾|此前|前任|历任|离开|学位|毕业|导师|硕士|博士|（|）|\d',
                         raw_name):
                continue
            name = raw_name
            for sep in ('为', '是'):
                if sep in name and len(name.split(sep)[-1]) >= 4:
                    name = name.split(sep)[-1]
            name = re.sub(r'^(现|后|任|在|于|加入|隶属|任职于|任教于)+', '', name)
            if name in ZH_AMBIGUOUS or ZH_DEPT.search(name) or len(name) < 4:
                continue
            if _past_tainted(text, m.start()):
                continue
            if re.search(r'博士生(?!导师)|硕士生(?!导师)|学生|'
                         r'（至\s*20\d\d|已退休|退休',
                         text[m.end(1):m.end(1) + 24]):
                continue
            en = ALIAS_TO_EN.get(name)
            if not en:  # captured name contains a known alias (三星电子华城公司)
                hits = [(len(a), e) for a, e in ALIAS_TO_EN.items()
                        if len(a) >= 4 and a in name]
                if hits:
                    en = max(hits)[1]
            if en and en in tainted:
                continue
            return (en, zh_of[en]) if en else (name, name)
    for pat in EN_GENERIC:
        for m in pat.finditer(text):
            name = m.group(1).strip()
            if fold(name) in AMBIGUOUS_RAW or re.search(
                    r'Department|School of|College of|Faculty of|Graduate', name):
                continue
            if _past_tainted(text, m.start()):
                continue
            before = text[max(0, m.start() - 24):m.start()]
            if DEGREE_BEFORE.search(before):
                continue
            en = ALIAS_TO_EN.get(name) or ALIAS_TO_EN.get(fold(name))
            if en and en in tainted:
                continue
            return (en, zh_of[en]) if en else (name, '')
    return None

# ---- affiliation audit overrides (evidence-backed current affiliation) ----
AUDIT_NAME_MAP = {'Michiel Steyaert': 'Michiel S. J. Steyaert'}
AUDIT_OVERRIDE = {  # dual appointments: academic/primary post
    'Ru Huang': 'Southeast University',
    'Ming Liu': 'Fudan University',
    'Asad A. Abidi': 'UCLA',
    'Gabor Temes': 'Oregon State University',
    'Anthony Chan Carusone': 'Qualcomm',
    'Junfa Mao': 'Guangdong Technion - Israel Institute of Technology',
    'Eric Brewer': 'UC Berkeley',
}
audit = {}
audit_path = os.path.join(ROOT, 'data/affiliation_audit.csv')
if os.path.exists(audit_path):
    for row in csv.DictReader(open(audit_path)):
        name = AUDIT_NAME_MAP.get(row['name'], row['name'])
        cur = (row.get('current_affiliation') or '').strip()
        if re.match(r'(Deceased|已逝世|Retired)\b', cur) or cur.startswith('已逝世'):
            audit[name] = None  # no current institution
        elif name in AUDIT_OVERRIDE:
            audit[name] = AUDIT_OVERRIDE[name]
        else:
            occ = alias_occurrences(cur)
            audit[name] = (sorted(occ, key=lambda x: (x[0], -(x[1] - x[0])))[0][2]
                           if occ else norm_affil(cur))

# bios.csv fallback for graph persons whose bio was not merged into graph
bios_csv = {}
bios_path = os.path.join(ROOT, 'data/bios.csv')
if os.path.exists(bios_path):
    for row in csv.DictReader(open(bios_path)):
        bios_csv[row['name']] = row

primary, source = {}, {}
extra_zh = {}
audit_excluded = deceased_excluded = 0
for pid, p in persons.items():
    name = p['name']
    if name in audit:
        if audit[name]:
            primary[pid], source[pid] = audit[name], 'audit'
        else:
            audit_excluded += 1
        continue
    bio_zh = p.get('bio_zh') or (bios_csv.get(name) or {}).get('bio_zh') or ''
    bio_en = p.get('bio_en') or (bios_csv.get(name) or {}).get('bio_en') or ''
    if re.search(r'逝世|去世|已故', bio_zh):
        deceased_excluded += 1
        continue
    text = bio_zh + ' ' + bio_en
    occ_zh = alias_occurrences(bio_zh)
    occ_en = alias_occurrences(bio_en)
    tainted = _tainted_institutions(bio_zh, occ_zh) | \
        _tainted_institutions(bio_en, occ_en)
    b = bio_inst(bio_zh, bio_en, occ_zh, occ_en, tainted)
    if b and b[0] <= 1:
        primary[pid], source[pid] = b[1], 'bio'
        continue
    gen = generic_bio_inst(text, tainted)
    if not gen and b:
        primary[pid], source[pid] = b[1], 'bio'
        continue
    if gen:
        primary[pid], source[pid] = gen[0], 'bio-generic'
        if gen[1]:
            extra_zh[gen[0]] = gen[1]
        continue
    affils = p.get('institutions') or []
    for s in affils:
        n = norm_affil(s)
        if n:
            primary[pid], source[pid] = n, 'affiliation'
            break
    else:
        for s in affils:
            raw = clean_raw_affil(s)
            if raw:
                primary[pid], source[pid] = raw, 'affiliation-raw'
                break

students = collections.Counter(e['advisor'] for e in g['advisor_edges'])
members = collections.defaultdict(list)
for pid, inst in primary.items():
    members[inst].append(pid)

# papers: top-venue dedup by DOI (fallback title)
paper_authors = []
for r in g['papers']:
    if r.get('venue') in TOP:
        paper_authors.append((r.get('doi') or r['title'], r.get('year') or 0, r['authors']))

person_papers = collections.defaultdict(set)
person_recent = collections.defaultdict(set)
for doi, yr, auth in paper_authors:
    for a in auth:
        person_papers[a].add(doi)
        if 2021 <= yr <= 2026:
            person_recent[a].add(doi)

def metrics(pids):
    dois = set().union(*(person_papers[i] for i in pids)) if pids else set()
    recent = set().union(*(person_recent[i] for i in pids)) if pids else set()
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
    insts.append({'name': inst, 'name_zh': zh_of.get(inst, extra_zh.get(inst, '')),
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
        'canon_entries': len(CANON),
        'audit_excluded': audit_excluded,
        'deceased_excluded': deceased_excluded,
        'method': 'one primary institution per scholar: affiliation audit '
                  '(deceased/retired excluded) first, else bio current role '
                  '(past/degree mentions excluded, uncertain variants not '
                  'merged), else paper affiliation (normalized)'}
out = {'meta': meta, 'institutions': insts, 'members': mem}
open(os.path.join(ROOT, 'site/inst-data.js'), 'w').write(
    'window.INST=' + json.dumps(out, ensure_ascii=False) + ';\n')
print(json.dumps(meta, ensure_ascii=False))
for key in ['power', 'papers', 'recent', 'scholars', 'mentors', 'students', 'h_sum']:
    top = sorted(insts, key=lambda x: -x['m'][key])[:5]
    print(key, [(x['name_zh'] or x['name'], x['m'][key]) for x in top])
