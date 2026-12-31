# h-index expand11 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,078 人（`data/graph.json` persons 14,420 人，`data/stats.json` hindex_records 1,078 / hindex_nodes 1,079）。本批只写 `data/hindex_expand11.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,120 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 37–5402 名，其中 Top1000 内 122 人，多为并行轮次新论文入图后升位者）。检索中多批遇检索服务 429/配额限流，241 人未完成检索（见文末单独名单，不计入留空表，下轮可重试）。
- 结果：填上 **114 人**，留空 **765 人**，限流未检索 **241 人**（114+765+241=1120）。输出 `data/hindex_expand11.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,078+114=1,192 人；战力 Top1000 内本批填上 1 人（Alexander V. Rylyakov 第761名），当前图内 Top1000 有 h 者 437 人，合并后 438/1000（43.8%）。自检：114 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（2–109）、URL/label 非空、date 全为 2026-12-31、填上+留空+未检索与候选 1120 一一对应无遗漏（14 批逐批计数与检索汇报一致）。
- 来源分布：exaly（含 huf.us 镜像）48 人、alphaXiv 34 人、AD Scientific Index 9 人、Bohrium 8 人、Research.com 6 人、ScienceDirect/Scopus 5 人、官方 faculty 页 1 人、PaperPulse 1 人、Top Italian Scientists 1 人、NJIT 教师列表聚合页 1 人。

## 方法与口径警告

- 逐人公开源检索（子代理分 14 批，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。
- 未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6/7/8/9/10 同口径，token 0）。OpenAlex 无可用 key 且调用返回 429，未采用；Crossref 不提供 h，未用。检索配额耗尽后未换路绕过，未检索者如实列文末。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、官方页引 Scholar）通常高于 exaly/Bohrium 系；Research.com 中 5 条为 D-index 学科 h 非 total h（Alexander V. Rylyakov、Xiu Yin Zhang、Alessandro Vanelli-Coralli、Jongbaeg Kim、Abbas Rahimi），label 已明标，Kaiyou Wang 取 total H-index 59 并注明 D-index 56；ScienceDirect/Scopus 5 条为 Scopus 口径；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（多条 exaly 2025-02-01 快照、Sara Shoouri 为 AD 合作者列表）。
- 个别取舍：Piero Malcovati 取 Top Italian Scientists 的 Scholar MyCitations h=45，其 2024 CV 的 WoS 口径 23 与 Research.com D-index 38 未采用，label 已注明；Ioannis Koutis 来源为 NJIT 教师列表聚合页，把握相对最低，label 已标 weak source；Kenneth E. Goodson 的 AD 记录为学科排名页 URL，身份（Stanford 热/封装）与数值在检索中核对一致。
- 过程事故（不影响数值）：检索中途 VM 重启清空 /tmp，12 批结果文件丢失；填值行（姓名/h/URL/label）与各批填/空/未检索计数已从子代理 transcript 逐行恢复，14 批计数与各批汇报逐批一致后才合并；留空/未检索名单由候选表减填值与各批汇报的未检索名单重建。

## Top 5（本批新高）

1. Kenneth E. Goodson — h=109（AD Scientific Index total h）
2. Kamal Sarabandi — h=83（alphaXiv profile）
3. Xiu Yin Zhang — h=67（Research.com D-index (discipline h-index, not total)）
4. Kaiyou Wang — h=59（Research.com profile total H-index 59 (Materials Science D-index 56 not total)）
5. Abu Sebastian — h=59（Scopus/ScienceDirect profile）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（765 人）

下表为候选 1120 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Zhao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minglei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Na Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanghua Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroyuki Sakai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wim Dehaene | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dengquan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiudeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liqun Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lorenzo Piotto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiwen Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sena Kato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhuo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhicheng Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyang Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunsong Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Mercandelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gengzhen Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenqian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongyi Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Berkhout | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haijun Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiongjie Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guglielmo De Filippi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongfan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Badr Younis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junjie Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingzhi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiseo Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xibi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changuk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud A. Khalil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingfeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Madhavan Swaminathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Wei Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinchen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Riccardo Moleri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Depeng Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zezheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhwan Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohua Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanli Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ling Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guohao Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soroush Araei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyojun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathaniel Safron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianglin Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhizhan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhong Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Herdian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaowen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Gamal Ahmed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangxing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuzhan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongwon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pietro Salvi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Colin Weltin-Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marvin Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haochen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuansheng Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinjing Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daxu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanyu Ge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sayan Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Gallucci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihang Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxin Liu (UT Austin) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongkai Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratap Tumkur Renukaswamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Bu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luc Enthoven | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiang Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che-Fu Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Bozorg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jincheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haihua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amirhossein Jouyaeian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniele Lodi Rizzini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoyang Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yechen Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luke Wormald | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Razavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| ByungJun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tejasvi Anand | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan M. Monroe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carrel da Gomez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xun Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoming Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Traferro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martijn Timmermans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurav Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Pelzers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evgenii Tiurin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gururaja Kasanadi Ramachandra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunus Baykal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carmine Garripoli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hesam Omdeh Ghiasi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maysara Hamada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle van Oosterhout | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gert-Jan van Schaik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meiyi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christine Weston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kefeng Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bangqi Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Yuan Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Sahay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Gangi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabian Schuiki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengjun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Wen Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoming Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danish A. Baig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nusrat Jahan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyuan Miao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinfeng Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihao Xuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwen Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masayuki Yoshiyama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Timmerwilke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saeromi Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henrik Sjoland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriele Manganaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seoyoon Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimitrios Stathis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongsuk Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dengke Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Abdel-moneum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunnong Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songyao Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Mach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biao Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungsik Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huajin Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shekher Kummari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanika Dheman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Detterer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amr Lotfy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-Chun Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Wen Tzeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takafumi Yamaji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanzhe Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengping Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zelu Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hajime Shibata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesus Maldonado | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cancheng Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Balas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Elnaqib | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuy Youn Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giwoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Thakur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taylor Barton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shea Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongwoo Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saverio Trotta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Salma Elabd | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Herbert Knapp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuancheng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianghe Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongming Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daihang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthias Brändli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingchen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shun Nagata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tien-Chien Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruibing Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunjun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seohyeon Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guohe Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Burns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Takahashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomoki Abe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomohiro Murata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroshi Taneda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kei Murayama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makoto Tsukahara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufeng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiaoyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianzuo Xi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raghavasimhan Thirunarayanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| G. Konstanznig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dasom Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyu Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lan Shen Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Hsuan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan W. Grady | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Stepko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Saccon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eduardo Alban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongsheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haixin Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-Hee Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-Hyeok Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangwook Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ikkyun Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juyoung Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daehyeon Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chulho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amrutha Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherif Abdalla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Per Torstein Røine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tuan Thanh Ta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pedro Emiliano Paro Filho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungeun Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Santa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Ho Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tatsuya Kamimura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oren E. Eliezer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul C. P. Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregoìre Le Grand de Mercey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahnaz Hassibi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Sharif Bakhtiar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Joseph DeSantis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerry R. Talbot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofei Kuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongsuk Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao-Huang Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guohua Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yishan Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haitao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qihao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shidong Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meini Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbin Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teruo Jyo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroyuki Takahashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guozhong Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Garry Pranata Kusuma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kota Hatano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hideyuki Nosaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian-Wei Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Lin Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-Chun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yipeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoshinori Kusuda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Moroz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuka Onizuka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hehao Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pascal Nussbaum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Wei Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiachen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maria Atalaia Rosa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunzhu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qilin Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arindam Mallik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anita Flynn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Richards | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josef Danial | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junjie Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratap Renukaswamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Cusmai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Itamar Levin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ari Gordon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaniv Sabag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vitali Rahinski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Idan Lotan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stas Litski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeshayahu Horwitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Mike Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddhartha Sinha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanmay Halder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhizhang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenhao Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giordano Scappucci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Apostolos Georgiadis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anchit Proch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngwoon Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungjun Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungdam Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juncheol Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinseop Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lintao Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luyao Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yucheng Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingting Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shukai Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ran Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwei Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peifang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingting Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mi Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangyin Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| YoungGun Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Hyeok Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoonsoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingling Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diana Marculescu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Size Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongshan Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brucek Khailany | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengfei Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nein-Chih Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vishal Khandelwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yvan Tortorella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianlong Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhijian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutao Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjay K. Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Likun Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maxim Gorbunov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhushan Talele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernard Meyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Sheikh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungmin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Tertinek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Mayer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inhwa Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroyuki Kobayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guo-Wei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Nan Jimmy Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lindfors, Saska | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jay Maxey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakesh H. Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichi Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shanhu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhua Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziqiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuekang Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| HyeGang Gregory Jun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoping Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongming Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunpeng Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhong Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amaan Rahman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudipto Kundu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanguk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayk Gevorgyan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Wiese | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Graening | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Hsueh Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Min Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuechao Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pai Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuean Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jasmine Jan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duixian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Vogt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elisa Donati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chester Holtz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeil Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Bahr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Hong Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahui Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Kielian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristiaan De Greve | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Licheng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose M. de la Rosa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Myers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weibing Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yukai Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinghao Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wansik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nobuyuki Yoshikawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Travis N. Blalock | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongxu Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangxin Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haolun Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinchuang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingchao Jian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunbing Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reed Parker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomohiro Matsumoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenkang Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deyong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Quan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashwin Raghunathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerd Schuppener | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siraj Akhtar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tobias Fritz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Cook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Connor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lars Sundström | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philipp Schönle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haosheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shahaboddin Moazzeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raleigh Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shufu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenqi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James S. Ayers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Hun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ao Ba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khoa Minh Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takashi Kuramochi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Busze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yosuke Ishikawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takayoshi Obara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Jiyang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanghyo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harmke de Groot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mao-Hsuan Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yee William Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makoto Takamiya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pascal Chevalier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vadim Tsinker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Stegmeir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| CUSMAI, MARCO | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerard Socci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiang-Hui Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daihyun Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weipeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Trzcinski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B.A. Bloechel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junao Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dingtao Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giacomo Tombolan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoojung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filippo Osio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ran Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anup Jose | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kotaro Ito | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Issei Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haowen Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanming Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Deaville | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naresh R. Shanbhag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pingyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Vitale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luqiang Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongliang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keiichi Motoi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomoya Kaneko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafa Becermis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieyu Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bert Oude Essink | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koen Beijens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Burak Gonen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Husna T. Ellis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuseppe Moschetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel M. Lopez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunsi Fei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maria Eugenia Inda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timur Zirtiloglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy K. Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James A. Greer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James B. Wieser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changsong Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Dyck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Armina Khakpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quanqin Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lavinia Recchioni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juerg Leuthold | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Erhardt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas Breil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger Quon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deepak Kamalanathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael D. Scott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Rich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Botros | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Bourhis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhas Chethan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Debopriyo Chowdhury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Afsahi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sida Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ce Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antony Joseph | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prabhat Avasare | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Pauwels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bert Moons | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaixuan Cen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dingxuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanyu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengcheng Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Hsiang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyuan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thierry Tambe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filippo Moro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jean-Francois Nodin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuting Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francois Andrieu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jui-Jen Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tung-Ying Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshil Kashyap | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thorgund Nemec | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Yang Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lain-Jong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarthak Antal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Cunha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rebecca Abergel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atul Wokhlu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alain Gravel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jake Whinnery | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard K. Sawyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan E. Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chandrakanth Reddy Chappidi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeyang Sim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniele Dal Maistro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simone Erba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trevor Dean | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengyi Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiacheng Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deming Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Hyuk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gil-Cho Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivia Addington | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nils Wistoff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningfei Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haitao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alix Trouillet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yusuf Leblebici | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongda Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengjun Kris Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Prummel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwoong Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangyi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan Salinas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Gramuglia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elgin Quek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingsheng Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hsiu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongdong Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baotian Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beomseo Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Weiland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ang Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilya Gurin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omid Oliaei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen Bart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Hartwell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rémy Tribhout | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhidong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohadig Rousstia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jielun Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Hashemi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peixin Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingliang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaykant Timbadiya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhangcheng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Kines | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingjing Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carson Dick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Yu Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wessam Ajib | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimitri Galayko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weixin Gai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sitao Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tun-Ju Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoran Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shita Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Ta Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Hung Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tai-Shun Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weihang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shulin Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingfei Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijia Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Sinha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anirban Samanta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vladimir Vesely | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicole Wils | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shida Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linjun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel Bisarra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prasad Gudem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengmeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuepu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pin-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianao Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hsien Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahui Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahe Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Declan Dalton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Rong Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Run Levinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khoi T. Phan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Hyun Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shun-Chi Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Kurth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zexin Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saman Sheikhahmadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Chen Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaewon Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yadong Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanghun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaekwang Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangmin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yupeng Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenzhe Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenggang Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hye-Jung Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greg Taylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefan Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florian Schraut | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Geun Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ade Bekele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihong Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Kai Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenwu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianye He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Majid Jalalifar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wing Fai Loke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kihwan Seong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ranran Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Hun Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianfu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jens Anders | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Claudio Asero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivier Burg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-En Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong, S | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ho, Y.-H | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omar Abdelfattah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Durand Jarrett-Amor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reinhard W. Jungmaier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwoo Sang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lindel Kabalican | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerry Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Susan M. Schober | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuei Morishita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Fenaroli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Hwan Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kamal Aggarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Mattsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Chun Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weichao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tero Tikka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meuleman, G. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanfeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Yuan Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan YangGong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang, J Yang, Jaehyeok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Pridnig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiongxiong Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Jen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shen-Yu Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Win-Ting Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bohan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yikui Jen Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toru Nakura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang-Hsin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuka Kobayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasuyuki Hiraku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sally Safwat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Chen Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jos Bergervoet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keng-Jan Hsiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandra M. Kern | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takayasu Sakurai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiun-Yao Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Congyin Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Ming Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Yuan Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |

## 限流未检索名单（241 人，下轮可重试，不计入留空）

检索服务 429/配额限流导致以下候选本轮未完成检索，未重试绕过：

Bowen Wang, Basem Abdelaziz Abdelmagid, Zheng Liu, Hanyue Li, Tao Zhang, Seungjong Lee, Yongyuan Li, Xiyu He, Ruichang Ma, Moonhyung Jang, Michihiro Ide, Marco Saif, Chen Chen, Qiuyu Peng, Jixuan Mou, Zeyu Zhou, Hannu Korpela, Hongzhong Zheng, Ahmed Hemani, Akshit Agarwal, Heesoo Song, Katheryn A. Flynn, Huayang Cai, Zhoufeng Ying, Tao Chen, Joonhoi Hur, Frank Wang, Yoichi Nakagawa, R. Murji, Jesse Pasterkamp, Fan Zhang, Mahender Kumar, Zhe Yuan, Chih-Jen Shih, Diederik Verkest, Jan Genoe, Sebastian Haesler, Zhenyu Li, Robert A. Stingel, Preston Myers, Lian-Mao Peng, Leo Jen-Chieh Liu, Mingyuan Song, Louis Liu, John R. Hu, John Y. Chen, Jerry A. Yang, Yun-Yan Chung, Mark Van Dal, Ying-Mei Yang, Minn-Tsong Lin, Connor J. McClellan, Andrew Denis Bechdolt, Aaryan Oberoi, Gerben Doornbos, Joerg Appenzeller, Aaron D. Franklin, Siddhartha Nath, Suman Datta, Thomas D. Anthopoulos, Tamer Ali, Alexander Chou, Amirata Tabatabavakili, Surin Gweon, Alec Vercruysse, Nam Woo Cho, Matthew H. Spitzer, Bingjun Tang, Jeongsup Lee, Hossein Najafiaghdam, Sean Huang, Minwo Wang, Hu He, Longxi Xiang, Weiqi Zhi, Fei Shan, Jung-June Park, Chiweon Yoon, Seungnam Choi, Marcin Kacki, Sangwon Lee, Sunggu Yang, Harm van Rumpt, Jiakai Chen, Jiale Li, Peishan Wang, Xiangyi Liu, Ryan Strohman, Guanren Tao, Pablo Aguirre, Florencia Ferrer, Sina Haji Alizad, Jianhua Zhu, Zhangwei Xiang, Chenyu Pan, Noam Roknian, Sundaramoorthy Sridhar, George Bocchetti, Nick Antipa, Daniel Lopez, Laura Waller, Jiajia Wu, Hiren D. Thacker, Francisco Cardenas Beltran, Fahim Foysal, Xingzhuo Guo, Seonghyeon Kang, Ari Noori, Tom Haselhorst, Emma Erickson, Kevin Demsky, Jonathan Kaus, Andy Davies, Scott M. Willenborg, Domenico Maria Lombardo, Yun-Chun Su, Arthur Admiraal, Yusuke Uemichi, Taehyub Kim, Siuchuang Ivan Lu, Ajaypat Jain, Woorim Shin, Shaohua Zhou, Jianguo Ma, Thomas Fox, Shawn D. Chambers, Mustafijur Rahman, Zhongming Wei, Yuhao Shu, Pratibha Kumari, Jing Liu, Naifeng Jing, Alberto Garcia-Ortiz, Hongyu Su, Zhao Han, Leonard F. Register, Nick Winkel, Hwan-Seok Yeo, Scheir, Karen, Yuan Wang, Ting-Hua Wei, Yiliang Guo, Om Prakash, Yu Yao, Xiepeng Chen, Yutian Zhao, Marco Storace, Koji Asami, Miaofeng Li, Jiaming Liu, Chenlong He, Ruogu Deng, Zhihao Yan, Kaize Zhou, Zhinan Zhang, Yu Shao, Hieu Minh Pham, Xiaoxiao Liang, Yang Bai, Hong-Yi Huang, Yuhong Li, Xueli Zhang, Adarsh Kumar Kosta, Jiahe Li, Tianqi Yang, Li Cheng, Kevin Fong, Parikha Mehrotra, Yong Hu, Xiaoyu Sun, Pengkai Rui, Yuxi Zhu, Shuang Song, Leyang Xue, Lixue Kuang, Xiaojin Zhao, Ping Chen, Sahan Gamage, Wenshen Li, Yaobin Zhang, Lang Tong, Xuan Chen, Naoki Noguchi, Koji Kamisuki, Reza Navid, Christian Menolfi, Hiroko Ota, Yoko Nakabayashi, Huizheng Wang, Haiyang Jia, Bonan Zhang, Chia-Hsiang Yang, Chunmeng Dou, Jonas Hansryd, Cheng Gongye, Yu Cao, Junkang Zhu, Abdelrahman Ayman Fathallah, Tiago Knorst, Jia-Min Shieh, Sarika Madhvapathy, Baishakhi Rani Biswas, Cosimo Aprile, Sangbu Yun, Reza Mounesi, Adel Nasiri, Huifeng Ke, Jayashree Adivarahan, Ritvik Sharma, Fredrik Kjolstad, Abdul Rakib Hossain, Fabian Peddinghaus, Yonatan Urman, Jeff Setter, Kavya Sreedhar, Nikhil Bhagdikar, Brandon D’Agostino, Pranil Joshi, Stephen Richardson, Alexander Uran, Krithika Rathinam, Shu-Yan Chuang, Peilin Song, M. Kim, Y. Ahn, Weiwei Chen, Xiaole Jia, Jiandong Ye, Gennady Feygin, Pranav Dayal, Tienyu Chang, Xiaoyong Xue, Ruoyu Wu, William N. Carr, Linran Zhao, Chunping Tang, Linqi Shi, Kehan Zhu, Jee, DW, Seung-Wuk Oh, Chun-Jen Su
