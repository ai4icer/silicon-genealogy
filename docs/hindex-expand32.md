# h-index expand32 (2027-01-01)

- 基线：HEAD 4b13fb1，graph persons 18,140，图内已有 `h_index` 2,799 人，`data/hindex.csv` 主表 2,798 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 818 人——Expand31 尝试 110 人后，pool34 新增论文作者使队列回涨，取前 110 人；110 人全部有战力分，战力第 541–7,174 名，score 3.6–47.2，其中 Top1000 内 1 人）。结果：填上 **4 人**，留空 **106 人**，填充率 4/110≈3.6%（上轮 Expand31 为 7/110≈6.4%）。Top1000 内新增 **0 人**（候选 Top1000 内仅 Kahyun Kim，战力第 541 名，留空），Top1000 覆盖 436/1000 → 并入后仍 436/1000（43.6%）。输出 `data/hindex_expand32.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,798+4=2,802 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：alphaXiv 3、exaly 1（4 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，资深/冲突个案补查或打开页面核对）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex。
- **填充率偏低主因**：本轮候选以 pool34 新入图作者为主（SNU/SK hynix/Samsung 有线与存储接口群、西电 GaN/Ga2O3/金刚石/铁电/钙钛矿器件群、Bordeaux IMS RF 等），身份多可由锚点论文确认，但公开源无本人作者级 h 数值（仅论文/ORCID 记录）；少数可见 h 值为同名者（Qihui Xu NLP 同名 h=9、Weitao Yang Duke 化学同名 h=104、Yichen Xu 处可见 h=43 为导师 Mingoo Seok 等）或碎片记录（Jie Su exaly 47 篇 h=32 vs ResearchGate 177 篇/9,601 引无 h、Hyun-Seok Choi exaly 疑合并 64 篇、Jun-Eun Park exaly 碎片列义不明），均留空不凑数。个别取舍：Jung-Hun Park 8、Dewei Wang 9、Sara Ghazvini 3 为 alphaXiv（Google Scholar 镜像）口径；Shihao Xu 1 为 exaly 小记录口径（5 篇/5 引）。自检：4 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（1–9）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：alphaXiv 为 Scholar 镜像、exaly 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（106 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Kahyun Kim | No h-index value found for SNU transceiver author; namesakes dominate |
| Yoona Lee | No anchored h-index profile found; common name |
| Young-Ha Hwang | Soongsil/SNU anchor confirmed but no visible h value in sources |
| Jin-Seok Heo | SNU anchor confirmed via ORCID but no h value visible |
| Hyeri Roh | SNU anchor confirmed but no h-index profile/value found |
| Daeho Yun | No h-index value found for SK hynix/SNU PAM4 author |
| Woonghee Lee | No anchored h value; same-name wireless researchers conflict |
| Jia Park | No anchored h-index profile found; common name |
| Yunhee Lee | No anchored h value; same-name profiles in other fields |
| Sanghyuk Seo | No h-index value found for HBM transceiver author |
| Taehoon Kim | Only same-name profiles (POSTECH/AIST etc.), none matching SNU memory-interface anchor |
| Jusung Lee | No anchored h-index profile found; common name |
| Jun-Eun Park | SNU/SKKU LDO anchor confirmed but no unambiguous h value (exaly fragment columns unclear) |
| Ha-Jung Park | No h-index value found for SNU PAM3 author |
| Hanseok Kim | SNU anchor confirmed but no h value visible; common name |
| Jeongeun Song | No anchored h-index profile found |
| Kwang-Hoon Lee | No anchored h value; same-name medical/other profiles conflict |
| Daehoon Na | No h-index value found for SNU transceiver author |
| Ao Zhou | No anchored h-index profile found; common name, NTU receiver anchor not matched |
| Gokul Krishnan | ASU in-memory/in-sensor anchor matches alphaXiv/Bohrium pages but neither shows an h value |
| Hyun-Seok Choi | No anchored h value; exaly record appears merged/same-name (64 pubs) |
| Paul Xuanyuanliang Huang | Columbia anchor confirmed but no h value visible in sources |
| Jung-Woo Sull | SNU anchor confirmed via ORCID but no h value visible |
| Dongsoo Lee | No anchored h value; same-name Samsung/ML profiles conflict |
| Jun Zheng | No anchored h-index profile found; very common name, Ga2O3 anchor not matched |
| Mengnan Ke | No visible h-index; identity confirmed (Yokohama National Univ. assoc. prof., anchor HZO papers listed) but no h value in snippets |
| Junpeng Li | No visible h-index for diamond/Xidian anchor; common name |
| Yang Zhou | Common name, no institution-matched h-index visible |
| Eonhui Lee | No visible h-index; SK hynix anchor confirmed only |
| Soyeong Shin | No visible h-index in anchor-matched results |
| Kyungmin Baek | No visible h-index; Samsung/SNU anchor confirmed only |
| Xiaoying Wang | Common name, no NTU-matched h-index visible |
| Haobin Wei | No visible h-index for GaN power-module anchor |
| Xiang Zheng | Common name; visible Ga2O3 results are a different (Bristol/Kuball) person, no matched h |
| Hongrui Zhang | Namesake CAS professor dominates results; no Xidian-matched h visible |
| Qihui Xu | Visible h=9 belongs to NLP namesake; no diamond/Xidian-matched h |
| Ran Cheng | No visible h-index; Zhejiang Univ. identity confirmed only |
| Jaeyoon Kim | Common name, no HBM/SNU-matched h-index visible |
| Yiyang Wu | No visible h-index for Ga2O3 anchor |
| Linhai Zhong | No visible h-index; merged/fragmented author listings only |
| Xiaoling Duan | No visible h-index despite Xidian corresponding-author identity |
| Zeyulin Zhang | No visible h-index; PhD-student profile only |
| Wenwu Xiao | No visible h-index for ferroelectric anchor |
| Zhaoqing Feng | No visible h-index for Ga2O3 anchor |
| Jing Ning | No matched h visible; Xidian professor (80+ papers) confirmed, visible h values belong to namesakes |
| Shudong Huo | No visible h-index for GaN rectifier anchor |
| Wei Mao | Common name, no Xidian-matched h-index visible |
| Weitao Yang | Visible h=104 belongs to Duke chemistry namesake; no GaN-matched h |
| Yijiang Li | Visible h values belong to ML/Argonne namesakes; no diamond-matched h |
| Jie Su | Fragmented record: ResearchGate Xidian profile 177 pubs/9,601 citations shows no h; exaly h=32 covers only 47 pubs, inconsistent fragment |
| Haonan Jiang | No visible h-index for GaN anchor |
| Giyeong Heo | No visible h-index; SNU PhD student, ORCID only |
| Haengbeom Shin | No visible h-index for the SNU CDR/HBM author in search results |
| Minsu Park | Common name; anchor author at SK hynix confirmed but no visible h-index |
| Zeheng Wang | No visible h-index tied to AlScN/Genquan Han anchor |
| Haoran Zhang | Common name; Xidian GaN HEMT anchor confirmed but no visible h-index |
| Xuefeng Yang | Common name; no visible h-index tied to AlScN/Genquan Han anchor |
| Yanshuang Ba | Xidian perovskite X-ray anchor confirmed but no visible h-index |
| Pengfei Dong | No visible h-index for the Xidian Ga2O3 author; visible h=5 belonged to a citing author |
| Jieying Wang | No visible h-index tied to AlGaN MOSFET anchor |
| Qinyuan Yan | No visible h-index tied to ferroelectric tunnel junction anchor |
| Fuchao He | Xidian oxide TFT anchor confirmed but no visible h-index |
| Tongmin Zeng | No visible h-index tied to GaN microwave limiter anchor |
| Xianghao Min | Xidian GaN rectifier anchor confirmed but no visible h-index |
| Rémi Quéheille | Bordeaux PA anchor confirmed via ORCID/IMS but no visible h-index |
| Justine Guedey | Bordeaux ultrasonic intra-body anchor confirmed but no visible h-index |
| Mateus B. Moreira | Bordeaux FD-SOI PLL anchor confirmed but no visible h-index |
| Pinyun Yi | NS-SAR ADC anchor confirmed but no visible h-index |
| Gopikrishnan R. Nair | In-sensor DVS anchor confirmed but no visible h-index |
| Chan-Ho Kye | Gachon PAM-4 anchor confirmed but no visible h-index |
| Yichen Xu | Common name; Columbia DLDO anchor confirmed but visible h=43 belonged to advisor Mingoo Seok, not Xu |
| Hanxue Wang | No visible h-index tied to diamond detector anchor |
| Xin Feng | Common name; Xidian GaN thermal anchor confirmed but no visible h-index |
| Danyang Yao | Xidian AlScN anchor confirmed but no visible h-index |
| He Xi | Common/short name; Xidian perovskite identity confirmed in two searches but no visible h-index |
| Yupeng Yao | No visible h-index tied to ferroelectric reconfigurable transistor anchor |
| Wenjing Feng | No visible h-index tied to ferroelectric memcapacitor anchor |
| Jooyeol Rhee | Gachon University anchor confirmed but no visible h-index |
| Wei Mu | No visible h-index for GaN power-module author; common name |
| Xiaowu Gong | Xidian GaN author confirmed, but no visible h-index in search results |
| Qingping Xiao | No anchor-matched profile with visible h-index found |
| Liang Wang | Very common name; Xidian GaN papers found but no visible h-index |
| Bin Cheng | Common name; no anchor-matched h-index profile found |
| Cheng Li | Very common name; no institution-matched visible h-index |
| Yian Ding | No visible h-index for Xidian ferroelectric author |
| Fei Yu | Common name; visible h-index profile was a different Fei Yu |
| Yiru Yan | Ga2O3 papers confirmed, but no visible h-index profile |
| Liru Zeng | Ga2O3 papers confirmed, but no visible h-index profile |
| Hong Dong | Common name; no anchor-matched visible h-index |
| Yingyi Lei | Diamond-FET papers confirmed, but no visible h-index |
| Yufei Xing | Diamond-FET papers confirmed, but no visible h-index |
| Yu-Chen Liu | Common name; no anchor-matched visible h-index |
| Xihui Yuan | Only recent AlScN papers found; no visible h-index |
| Qianyu Chen | Xidian perovskite author confirmed, but no visible h-index |
| Xinyuan Feng | Xidian perovskite author confirmed, but no visible h-index |
| Peng Zhan | No anchor-matched profile with visible h-index found |
| Han-Kyoung Lee | SNU TDC papers confirmed, but no visible h-index |
| Xinxin Yu | Diamond papers span groups; no unambiguous visible h-index |
| Yanni Zhang | No anchor-matched profile with visible h-index found |
| Xianhe Liu | ScienceDirect/Scopus profile is merged across fields and shows no h-index |
| Yuanhang Zhang | Common name; no GaN-anchor-matched visible h-index |
| Qiushuang Li | No anchor-matched profile with visible h-index found |
| Zhengxing Zhang | Xidian identity confirmed via ORCID, but no visible h-index |
| Heng-Shuang Zhang | Xidian GaN/RF papers confirmed, but no visible h-index |
| Ahmed Hassan | Very common name and spelling variants; no visible h-index for DVS author |
| Injune Yeo | ASU/Chosun identity confirmed, but no visible h-index |
