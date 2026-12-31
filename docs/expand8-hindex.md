# h-index expand8 (2026-12-31)

- 基线：`data/hindex.csv` 主表 734 人（`data/graph.json` persons 13,405 人，其中已有 `h_index` 735 人）。本批只写 `data/hindex_expand8.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：680 人 = 首轮 520 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 12–2131 名，其中 Top1000 内尚无 h 且未尝试者 48 人）+ 扩围 160 人（同口径续排至战力第 2295 名，因首轮仅填上 84 人未达约 100 目标）。首轮 8 批中 9 人检索遇 429，已补查（填上 1 人 Shuangxing Zhao）。
- 结果：填上 **116 人**，留空 **564 人**（116+564=680）。输出 `data/hindex_expand8.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。并入主表后覆盖将达 734+116=850 人；战力 Top1000 内本批填上 14 人，合并后 Top1000 有 h 者 426+14=440/1000（44%，其余多为历批已尝试留空者）。自检：116 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（1–77）、URL/label 非空、date 全为 2026-12-31、填上+留空与候选 680 一一对应无遗漏。
- 来源分布：exaly 78 人、alphaXiv 18 人、AD Scientific Index 8 人、Bohrium 3 人、Research.com D-index 1 人、官方 CV/主页 4 人（Thorir Mar Ingolfsson、Haitong Li、Massimo Ghioni、Andrea Neviani）、会议 bio 1 人（Zhiguo Tong）、PaperPulse 1 人（Hanchen Ye）、UNIRANKS 1 人（Giovanni Traverso）、Palsberg 名单 1 人（Trevor Mudge）。

## 方法与口径警告

- 逐人公开源检索（子代理分 8 批 + 429 补查 1 批 + 扩围 2 批，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。
- 未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6/7 同口径）；未调用 OpenAlex/Semantic Scholar API。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse、官方 CV 引 Scholar、Palsberg 名单）通常高于 exaly/Bohrium 系；官方 CV Scopus 口径（Massimo Ghioni、Andrea Neviani）又不同；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（多条 exaly 2025-02-01 快照、Trevor Mudge 名单更新于 2020-01-02、Dongxu Lyu/Bodhisatta Pramanik 数值来自他人 AD 页 Top Collaborators 列表且抓取已约 9 个月）。
- 个别取舍：图内 Brent Carlton 与 Brent R. Carlton 疑同一人两条目（同 h=17），只保留 Brent R. Carlton 一行，Brent Carlton 计入留空表防归一化重复；Julien Ryckaert h=40 为 Research.com D-index（学科 h，非 total h，label 已明标，与历批 D-index 收录口径一致）；Shimeng Yu 取 exaly h=77（Scholar 系 bio 称 82–93，未混用）；Andrea Neviani 弃 exaly h=27（含 CMS 大引用论文疑合并）取官方 CV Scopus h=25；Giovanni Traverso 仅 UNIRANKS 单源 h=63；Hailong Yao 方向匹配靠图内 digital/EDA 标签，把握相对最低；Yue Hao（战力第 12）Research.com 记录混入异方向论文疑合并，留空。

## Top 5（本批新高）

1. Shimeng Yu — h=77（exaly, Georgia Tech record）
2. Giovanni Traverso — h=63（UNIRANKS Open Index, Broad Institute/MIT record）
3. Chris H. Kim — h=62（AD Scientific Index, University of Minnesota record）
4. Krishnendu Chakrabarty — h=60（exaly documents h, Arizona State University record）
5. Francky Catthoor — h=54（exaly documents h, imec/KU Leuven record）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（564 人）

下表为候选 680 人中未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录），Brent Carlton 为与 Brent R. Carlton 疑同一人重复条目。

| name | reason |
|---|---|
| Yue Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhan Mi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ling Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefeng Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyue Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Agrawal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chupeng Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhewen Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingjie Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Can Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaozhong Yue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunlong He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ritaro Takenaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhai Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengdi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guike Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohua Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ximing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiale Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saisai Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuangming Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuehua Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoli Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Timmerwilke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaihang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunzhou Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danmei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runjiang Dou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devin Underwood | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiming Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaxiong Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Hull | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junjie Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mayank Palaria | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingyuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangyu Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pat Rosno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Inoue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Sagazio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingshu Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiwen Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mao Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuchun Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Lekuch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longbing Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomohiro Nezuka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajiv V. Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianhao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashutosh Verma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Ramirez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyeong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myungjun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maryam Dodangeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viswesh Kendae Ramkumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixuan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdullah Abdulslam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hikmet Çeliker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navid Naseh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuseppe Tagliavini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moonjoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anthony Agnesina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanhuan Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufan Yue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aline Eid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aravindh Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungbin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufeng Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichen Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Chiun Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Chun Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongyoon Won | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhuo Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ya-Chen Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Melillo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Micah Roschelle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangli Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoer Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donglai Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sirui An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jielong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Seong Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pawan K. Khanna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weidong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sina Arjmandpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pak-Kim Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Yuan Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengyang Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shui Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunjie Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alfred Davidson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keshari Nandan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guan-Yu Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanfan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Kai Wei Low | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nesara Eranna Bethur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bob Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin P. Heimerl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohit Kumar Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sikai Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hung Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujia Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengying Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongun Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Osama Waqar Bhatti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunhaeng Heo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad Khairi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian P. Otis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouyi Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruizhe Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Herschel A. Ainspan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinshui Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiwen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zichen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Jung Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsun-Ming Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoshikazu Furuta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinghua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brent Carlton | duplicate graph entry of Brent R. Carlton (same person, h recorded there) |
| Shiro Dosho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lily Jiaxin Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouqing Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingxiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanzhe Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vadim Issakov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joren Dumoulin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiming Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxiang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianghui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tengxiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aidan Fitzpatrick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Sung Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingtao Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runhao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inchan Ju | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhang Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngjun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Miao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanchen Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danzhu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiqi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cong Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xichen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boxun Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sota Kano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyun Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Keaveney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farah B. Yahya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao-Peng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinxin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhih-Wei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Meraj Ghanbari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan H. C. van den Heuvel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyun Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josse Van Delm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keigo Bunsen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dexian Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boxun Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoondeok Na | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jade Pinkenburg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Yu Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vamshi Krishna Chillara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hieu Minh Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rishabh Mittal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiadi Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamidreza Aghasi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xining Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianbo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gibong Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John F. Bulzacchelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyun Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tai-You Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joren Vaes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omid Ghadami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Hao Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong Ho Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaozhong Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cihan Berk Güngör | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Batuhan Dayanik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Che Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Tasca | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyung-Jin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Park, DM Park, Dong-Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deok-Soo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaomeng An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammadreza Zeinali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chin Brian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junlin Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Somok Mondal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wan Luan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohan Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rulin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linjun Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gyuha Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kui Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengjun Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhichao Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhui Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longge Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefei Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dante G. Muratore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew L. Johnston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiumeng Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian Kneip | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunlin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Fritz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daibashish Gangopadhyay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiliang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenchang Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeonggeun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hwasuk Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaning Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangshu Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yikuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sorin P. Voinigescu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin D. Parker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joonsung Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tommaso Polonelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuguo Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bozhi Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessia Ceroni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sujay Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karim Elmeligy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhou Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quanyong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongxin Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akifumi Kasamatsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arya Behzad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian P. Gaucher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Lung Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungryul Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Grubb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengqi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijing Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungchun Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-Yeh Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingbing Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liwen Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangjin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumanth Kamineni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinpeng Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joonhee Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haotian Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junying Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Narayanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nektar Xama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tom R. Molderez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ajibayo O. Adeyeye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Buhui Rui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjie Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningyuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang-Chun Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tobias Buckel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Houdebine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Wei Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinwon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngmin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. ITALIA | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhijith Arakali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Cheng Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen P. Bruss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Volodymyr Kratyuk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Che Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruicong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdurrahman H. Aljuhani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingfan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia Xing Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matias Jara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingyun Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peishuo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarthak Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arpan Suravi Prasad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Ting Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Ting Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangqiao Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hua Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianqiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Ferraris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tugce Kobal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunyi Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neha Bajpai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Remco Schalk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyuan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Ravera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhijian Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maoteng Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuhan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Coleman DeLude | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Yun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayan Biswas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Gug Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maxwell Strange | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dereje Yilma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijie Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiwei Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangmin Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeongseol Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanlong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Ju Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahnaz Islam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tinghuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tetsuro Itakura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiji Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weitao He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuze Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tyler McGrew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jincheng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meghna Roy Chowdhury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haotian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kerim Ture | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingwei Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mina Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kameswaran Vengattaramane | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonghae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixiang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runchen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aijia Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biqi Rebekah Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinqing Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che-Wei Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ren-Chieh Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Efraim Eland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ki Yong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Helaly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bohan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrice Abbie D. Legaspi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixuan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijiang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zolboo Byambadorj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Tiebout | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junfeng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huakang Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiming Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zekai Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Steffan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Chun Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gil Zussman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanjie Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaohua Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yepu Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanming Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kishore Kumar Pakkirisami Churchill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suprio Bhattacharya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Seebacher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edoardo Bonizzoni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry L. Bishop | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pumiao Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Novello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elham Erfani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Foo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Kartsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed ElShater | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiqing Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Frey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greg Unruh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjing Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjun He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongwha Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filippo Svelto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Islam A. Tolaib | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mykhailo Tymchenko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongqiu Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Da Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lachlan Cuskelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mazhareddin Taghivand | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank O'Mahony | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kadaba Lakshmikumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aodong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kodai Ueyoshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoav Segal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongyang Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud Hassan Kamel Hmada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chin B. Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhensheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Wei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyi Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhouhua Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian-Li Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian W. Baks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaoxiu Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shi Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bing Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Thomann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-Yuan Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiuding Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dooseok Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongliang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Govindaraj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Alvin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dirk R. Englund | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Reza Haghighat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wannes Meert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Bochen Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haibing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngho Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuangfeng Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feifei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guyue Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Su Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiming Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yapeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomohiro Ueno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ming Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Narasimha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Hao Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Sheng Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amur Ghose | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aman Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tyler Hack | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stijn Ringeling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Yang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xintao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank K. Gürkaynak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soner Yaldiz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aydin Babakhani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shreyam Natani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Mahaveer Sathaiya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiaoyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dorothy Wisnieff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raphael Robertazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haining Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moritz Brunion | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heng Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Bartolone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chixiao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuseppe M. Sarda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Jui Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivia Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weimin Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sayak Kundu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zherui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunchol Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuekai Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clifford D. Cheon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruining Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bichoy Bahr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaolan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Heng Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Riccardo Tonietto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryosuke Hasaba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
