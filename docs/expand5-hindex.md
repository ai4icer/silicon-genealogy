# h-index expand5 (2026-12-31)

- 基线：`data/hindex.csv` 主表 410 人（`graph.json` persons 11,409 人，其中已有 `h_index` 410 人）。本批只写 `data/hindex_expand5.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit。
- 候选：160 人 = 尚无 h 的导师端点 12 人（按学生数降序：Lawrence T. Pileggi 57、Edgar Sánchez-Sinencio 38、Christian Enz 30、Jose Silva-Martinez 18、Aydin Karsilayan 7、Sherif H. K. Embabi 5、Sebastian Hoyos 3、Kamran Entesari 2、Andrzej Strojwas 2、Ugur Cilingiroglu 1、Franco Maloberti 1、Joseph T. Rahmeh 1）+ `graph.json` persons 按 `weighted.score` 降序尚无 h 者补足。排除：图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/hindex*.md` 留空表已尝试者、别名重复。填满 100 人即停（停在候选 #160 Yuanjin Zheng）。
- 结果：填上 **100 人**，留空 **60 人**（100+60=160）。导师端点 12 人中填 10、空 2（Sherif H. K. Embabi、Joseph T. Rahmeh）。输出 `data/hindex_expand5.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。并入主表后覆盖将达 410+100=510 人。自检：100 行、无重复姓名（exact 与归一化均无）、与既有 `hindex*.csv` 零重叠、h 均为正整数（1–81）、URL 非空。

## 方法与口径警告

- 逐人公开源检索（每批 8 人并行）：exaly 75 人 + exaly mirror（huf.us）4 人、Science Explorer 6 人、Rankless 5 人、Epsilon Atlas 4 人、AD Scientific Index 3 人、Top Italian Scientists / Bohrium / Concepedia 各 1 人；仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL。
- OpenAlex API 本批首次调用即 429、Semantic Scholar API paper/batch 返回 429，均硬停未再重试；Science Explorer / Rankless / Epsilon Atlas / Concepedia 等 OpenAlex 衍生站的搜索摘要仍在用并在 `source_label` 标注。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、Top Italian Scientists 的 Google Scholar MyCitations）通常高于 exaly/OpenAlex 系；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注（个别取文章页作者表 PR h 的亦已标注）；拆分/部分记录、疑合并记录逐行标注（partial、caution merged、记录机构/别名），逐行以来源与日期为准。
- 个别取舍：Jose Silva-Martinez 取 AD Scientific Index h=55（本人 profile 页数值未在抓取文本中，两处 AD 协作者列表一致显示 Texas A&M 的 Jose Silva-Martinez H-index 55，label 已注明；exaly 57 篇 h=19 为部分记录未用，Research.com 页无数值）；Shubin Liu 取 Xidian 记录 h=22（不取 UNC 化学同名者 h=63）；Christian Enz 取 EPFL 记录 h=40；Ugur Cilingiroglu 取 Rankless 42 篇 h=13（exaly partial h=3 未用）；Longjie Zhong 取 Science Explorer/OpenAlex h=16（exaly 较新页 29 篇 h=12，口径差）；Andreia Cathelin 取 exaly h=33（alphaXiv h=41 未用）；Francesco Conti 取 exaly 153 篇 h=36（旧 h-index 页 28、Scopus 31）；Yuanjin Zheng 取 exaly 419 篇 h=49（Science Explorer/OpenAlex h=54 未用）；Shengman Li 取 exaly 16 篇 h=15（同记录旧快照 8 篇 h=7）；Ahmed Afifi 取 exaly documents h=6（PR h=4）；Changuk Lee 只找到疑似合并的 Chang-Uk Lee 记录（91 篇、h=33）未用；Depeng Sun、Xiaoxian Liu、Feng Bu、Jincheng Zhang 等同名/合并记录未隔离，留空。

## Top 5（本批新高）

1. Edgar Sánchez-Sinencio — h=81（AD Scientific Index (Google Scholar source; Texas A&M record)）
2. Lawrence T. Pileggi — h=75（AD Scientific Index (Google Scholar source; CMU record)）
3. Franco Maloberti — h=56（Top Italian Scientists (Google Scholar MyCitations; Pavia record)）
4. Jose Silva-Martinez — h=55（AD Scientific Index (Google Scholar source; Texas A&M record; h shown in AD collaborator listings)）
5. Yuanjin Zheng — h=49（exaly (NTU/NUS record)）

其后：Christian Enz h=40、Kamran Entesari h=38、Francesco Conti h=36、Andreia Cathelin h=33、Hun-Seok Kim h=31。注意 Top 5 中前四为 Scholar 口径、第五为 exaly 口径，不可裸比。

## 留空名单及原因（60 人）

| name | reason |
|---|---|
| Sherif H. K. Embabi | no author-level h-index record found (industry; patents/papers only) |
| Joseph T. Rahmeh | no author-level h-index record found |
| Minglei Zhang | University of Macau ADC record confirmed but no h-index figure found |
| Dengquan Li | Xidian ADC record confirmed but no h-index figure found |
| Yang Liu | common name; HKUST/Xidian power record split across partial records |
| Jin Hu | common name; Xidian record not isolated with h figure |
| Li Wang | common name; HKUST wireline record not isolated |
| Xiudeng Wang | Ningbo University record confirmed but no h-index figure found |
| Zhicheng Dong | Xidian PLL record confirmed but no h-index figure found |
| Tao Zhang | common name; RF record not isolated with h figure |
| Changuk Lee | Yonsei/Berkeley record confirmed but only merged namesake h figure found |
| Yongyuan Li | Xidian power record confirmed but no h-index figure found |
| Depeng Sun | Xidian PLL record confirmed but only namesake h figure found |
| Ling Wang | common name; Xidian sensor record not isolated |
| Xiaoxian Liu | split records (TSV vs analog) not isolated with confidence |
| Li Xu | common name; Michigan record not isolated with h figure |
| Jianglin Du | UCD ADPLL record confirmed but no h-index figure found |
| Lei Wang | common name; CS-fusion PLL record not isolated |
| Haoyang Jia | UCD record confirmed but no h-index figure found |
| Fuzhan Chen | HKUST wireline record confirmed but no h-index figure found |
| Hao Zhang | common name; digital/analog record not isolated with h figure |
| Ruichang Ma | Tsinghua VCO/PLL record confirmed but no h-index figure found |
| Moonhyung Jang | Yonsei/Stanford/NUS ADC record confirmed but no h-index figure found |
| Xin Liu | common name; transceiver/DLL record not isolated with h figure |
| Qinjing Pan | Fudan bioimpedance record confirmed but no h-index figure found |
| Daxu Zhang | Institute of Science Tokyo DPLL record confirmed but no h-index figure found |
| Huanyu Ge | Tsinghua VCO record confirmed but no h-index figure found |
| Michihiro Ide | Tokyo Tech transceiver record confirmed but no h-index figure found |
| Stefano Gallucci | Politecnico di Milano DPLL record confirmed but no h-index figure found |
| Nathaniel Safron | TSMC CNT device record confirmed but no h-index figure found |
| Yihang Cheng | only single-document partial exaly record found; Tsinghua record not isolated |
| Jiaxin Liu (UT Austin) | UESTC/UT Austin ADC record confirmed but no h-index figure found |
| Zhongkai Wang | UC Berkeley PLL/wireline record confirmed but no h-index figure found |
| Pratap Tumkur Renukaswamy | imec PLL record confirmed but no h-index figure found |
| Jiawen Chen | common name; UCD VCO record not isolated with h figure |
| Charles A. Lynch | Georgia Tech mmID record confirmed but no h-index figure found |
| Peng Wang | common name; Tsinghua ADC record not isolated with h figure |
| Sayan Kumar | UCD PLL record confirmed but no h-index figure found |
| Feng Bu | Xidian PLL record confirmed but only merged MEMS/PLL exaly record found |
| Xuansheng Ji | Tsinghua transceiver record confirmed but no h-index figure found |
| Marco Saif | ETH sensor/ADC record confirmed but no h-index figure found |
| Luc Enthoven | TU Delft cryo-CMOS record confirmed but no h-index figure found |
| Yuxiang Tang | common name; Fudan AFE record not isolated with h figure |
| Che-Fu Liang | MediaTek PLL record confirmed but no h-index figure found |
| Amir Bozorg | UCD transceiver record confirmed but no h-index figure found |
| Haihua Li | common name; Macau oscillator record not isolated with h figure |
| Amirhossein Jouyaeian | TU Delft sensor record confirmed but no h-index figure found |
| Daniele Lodi Rizzini | Politecnico di Milano DPLL record confirmed but no h-index figure found |
| Long Kong | Apple/UCLA PLL record confirmed but no author-level h-index figure found |
| Chaoyang Xing | Tsinghua ADC record confirmed but no h-index figure found |
| Yuhang Zhang | common name; transceiver record not isolated with h figure |
| Yechen Tian | Fudan record confirmed but no h-index figure found |
| Jincheng Zhang | Xidian device record not isolated from namesake records with confidence |
| Jaeho Kim | common name; SNU PLL record not isolated with h figure |
| Luke Wormald | Michigan record confirmed but no h-index figure found |
| Marco Berkhout | NXP/Goodix record confirmed but no author-level h-index figure found |
| Chen Chen | common name; power record not isolated with h figure |
| Qiuyu Peng | Tsinghua transceiver record confirmed but no h-index figure found |
| Hossein Razavi | only 2-paper partial exaly record (h=2) vs 6 papers in graph; alternate h=6 record ambiguous |
| ByungJun Kim | POSTECH record confirmed but exaly records institution-mismatched/ambiguous |
