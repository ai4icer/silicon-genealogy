# h-index expand14 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,436 人（`data/graph.json` persons 14,896 人，`data/stats.json` hindex_records 1,436 / hindex_nodes 1,437，HEAD 6e49e11 Expand13）。本批只写 `data/hindex_expand14.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,120 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 3,294–8,577 名，Top1000 内 0 人）。
- 结果：填上 **79 人**，留空 **1,041 人**，限流未检索 **0 人**（79+1041=1120；检索初填 81 人，合并复核剔除 Tim Hugo Taminiau、Tim Taminiau 2 人——与保留的 Tim H. Taminiau 为同一人变体名，计入留空）。输出 `data/hindex_expand14.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,436+79=1,515 人；本批候选无人在战力 Top1000 内，Top1000 有 h 者维持 444/1000（44.4%），距 80% 判据还差 356 人。自检：79 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（1–148）、URL/label 非空、date 全为 2026-12-31、填上+留空与候选 1120 一一对应无遗漏。
- 来源分布：exaly（含 huf.us 镜像） 40 人、AD Scientific Index 13 人、alphaXiv 12 人、官方/会议/机构/个人页等其他 6 人、Bohrium 2 人、Research.com 2 人、OpenAlex 系 2 人、PaperPulse 1 人、ScienceDirect/Scopus 1 人。

## 方法与口径警告

- 逐人公开源检索（4 路子代理交错分批、批内严格串行一次一查，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。本轮四批均未遇 429，限流未检索 0 人（第 2 批 Said Hamdioui 一次检索工具调用失败按留空处理，非已确认限流）。未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6–13 同口径，token 0）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse）通常高于 exaly/Bohrium 系；Research.com 2 条均为 D-index 学科 h 非 total h（Philip Levis、Vincent Fusco），label 已明标；ScienceDirect/Scopus 与 OpenAlex 系各 1–2 条为其各自口径；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（如 Tibor Grasser、Rahajandraibe, Wenceslas 的 2020 快照等）；AD collaborator 列表 1 条为合作者页数值（Christopher Rozell），把握相对最低，label 已标；Timothy R. Andeen h=148 为 ATLAS 大合作 exaly 作者口径，合作论文量级大、不可与个人小团队口径裸比。

## Top 5（本批新高）

1. Timothy R. Andeen — h=148（exaly（含 huf.us 镜像））
2. Alex Zettl — h=143（exaly（含 huf.us 镜像））
3. Marvin L. Cohen — h=142（exaly（含 huf.us 镜像））
4. E. Pop — h=106（官方/会议/机构/个人页等其他）
5. Jong-Hyun Ahn — h=99（AD Scientific Index）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（1,041 人）

下表为候选 1120 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录），Tim Hugo Taminiau、Tim Taminiau 为与保留者同一人变体名。

| name | reason |
|---|---|
| Congyu Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanhao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingshuai Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernhard Wicht | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenbing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyang Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tan Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingxu Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phil Marsh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyunghwan Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William McIntyre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathanael Griesert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greg Winter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Travis Eichhorn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rattanan Saengchan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiqi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karen M. Dowling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Yang Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongnan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheru Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miloš Grubor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Yang Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Walsh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel O'Keeffe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quino Sandifort | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumik Saha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nittya Ananda Biswas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehua Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianfeng Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tilo H. Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayush S. Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyeon Won | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sharvil Patil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Krommenhoek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prawal Shrestha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuang Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sitao Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srinath Ramaswamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Lang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiraag S. Juvekar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanyeong Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xujun Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangning Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter-Antonio Fernandez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuechen He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florian Bohn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenan Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenjie Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dechun Shang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziwei Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guodong Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingjing Zang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Nann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Kleier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zengchuang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaobo Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyong Gui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangjie Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zunxiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Miri Lavasani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanlu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sushila Maharjan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Eggan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthieu R. Bloch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaozhuo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandra Ivonne Grijalva | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Natasha Fernandez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hee Cheol Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joung Won Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Madeline Hays | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Bell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Martinez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregorio B. Lopes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Turbiner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fred Buhler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stef Cuyckens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixiong Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Beamish | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ammaar Junaid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaustubh Pabba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven F. Nagle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shibo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanvi Pande | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diyang Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianglong Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fu Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiting Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesus Grajal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanket Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingyu Ben Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmood Baraani Dastjerdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manoj Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arman Galioglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Colangelo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimitrios Sounas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Abi-Karam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lanyue Gan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianlan Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruyi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianshun Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tara Peña | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anton E. O. Persson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungwhan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zherui Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiming Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuer Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Sen Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Heh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Jhih Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-I Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chueh-Cheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shin-Yuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kris K.H Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang-Ching He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Fan Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Bo Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Tung Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jen-Hao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Wei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erh-Chen Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Hui Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georgios Vellianitis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tse-Ming Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I. M. Datye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. F. Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| X. Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. F. Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| L. G. Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Y. Woon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. S. Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. E. Goodson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| X. Y. Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonho Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Mau Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy D. Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangheon Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae Joon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minseong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Alec Talin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shriram Ramanathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamadali Malakoutian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Donadio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangjin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Dogan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caroline Trippel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samantha Van Rijs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Zuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nate Safron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tathagata Srimani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Chih Haw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shang-Jui Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He-Liang Ching | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan-Gu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengyuan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziehen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kesong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang-Hsiang Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Wei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Han Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Le Coeur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oreste Madia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katie Neilson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Chun Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fa-Rong Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wade E. Shipley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang-I Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Son T. Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanqing Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davood Shahrjerdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Max C. Lemme | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangfeng Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven J. Koester | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shun-Siang Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Chih Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Chen Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nei-Chih Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Ping Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Fu Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wan-Ting Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Da-Chiang Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Kuan Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ankit Kaul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvin Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victoria Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Connor S. Bailey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hye Ryoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul C. Jolly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunfeng Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pascal Vivet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Etienne Nowak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theresia Knobloch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashish V. Penumatcha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inge Asselberghs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uygar E. Avci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navakanta Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajendra Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vahnood Pourahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul K. Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Mostajeran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Tselikov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert F. Kalman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Boley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle Craig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Fitting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Moore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vladimir Milovanovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zichao Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Collins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Vecchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joris Van Kerrebrouck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gertjan Coudyzer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinay Chenna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianluca Brozzetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tali Warshavsky Grafi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dror Lazar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tali Warshavsky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elham Rahimi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Repossi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fortunato Frazzica | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Simeonov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hendrik Benjamin van Ommen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Hugo Taminiau | same person as retained Tim H. Taminiau (name variant); not double-counted |
| Reinaldo E. Alcalde | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamadamin Panahandeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dianne K. Newman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzuru Yamaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Takehara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenzhen Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maoran Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marinus C. van der Maas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Riegelmeyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Benjamin van Ommen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeongho Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang-Il Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixiao Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Massimo Micolitti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liliana B. Edmonds | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mikhail G. Shapiro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyu Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huimin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Bartling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Niklas Schymik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eftychia Tsapanou Katranara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| René Vollmer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Taminiau | same person as retained Tim H. Taminiau (name variant); not double-counted |
| Carmen G. Almudever | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manuel Eggiman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanan Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David J. Thomson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Ebert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Ke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Graham T. Reed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Krishna Pochana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard M. Murray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuichi Miyahara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Tomioka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emilie C. M. Revol | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hendrik Faber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianluca Fiori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taofeeq Ibn-Mohammed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binghui Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Flavio Di Nuzzo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhinav Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gudrun Hoskuldsdottir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Wei Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoyang Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minwook Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonwoo Seong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jewon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongbin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Young Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngchang Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gichang Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhan Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rachel S. Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samhwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyerin Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyeon Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyuil Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keiichiro Kagawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taewoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jejung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filippo Boera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Stanley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyang Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dhruv Vaish | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashwin Rammohan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Savit Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Latham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guillermo Airaldi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Latham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Menglian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youlan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyi Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiuzhe Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adhistira Madhyasta Naradhipa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinmiao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sami Oukassi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Narashimha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinghao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tantan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yishi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zineng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zichen Xi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linbo Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youyuan Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonardo Balocchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew J. Thompson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duy Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carlos Weill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shyue Seng Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michelle Tng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Denis Mandich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Stipčević | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhyeok Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gicheol Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianping Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph P. Kozak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Miskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pius P. Padayatti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Calvin Gardner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Gebhardt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zsolt Majzik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sechang Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas C. Pegard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James F. McMillan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangbo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chee Wei Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack S. Knoll | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shihkai Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P-H. P. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Cazzaniga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baris Efe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Munehiko Nagatani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daichi Fujiki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoru Miyoshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Sveiven | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Cheng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Shirinabadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Fotowat-Ahmady | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Venkatesan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Wesley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luyao Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengfei Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albin J. Gasiewski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-I Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Ting Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Tsou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Yung Jonathan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Das Sarma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruei-Chen Soong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minji Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roberto Maurino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel S. Emer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ding-Hsun Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charlie D. Hess | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Congzhou Xianyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zach A. Myers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myriam Willegems | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve Smout | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Athira Sunil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Jank | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonghoon Chun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laurence Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian-De Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-Chuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Thielemans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nai-Ren Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Ming Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Chen Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Petrie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixin Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Qu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieh-Tsorng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyang Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haotian Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teresa Natale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hazem Hesham Yousef Shalby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Silvano Cortesi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pietro Bonazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liam Boyle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio Vitale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arda Aralioglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gilbert Hardeman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emil Siby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinoth Ilamurugan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yueting Lily Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenming Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hendrik Van Der Ploeg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoni Mehlman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Murat Ozatay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sigurd Wagner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Xiaoxiong Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Kord | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanqing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjie Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guolei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanlai Zang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dooseok Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungwoo Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junseong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taewoo Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonsu Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juhee Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangsung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Eric Rogers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wan Jong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehyun Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woncheol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongjung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonghyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joonggeun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngki Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghwan Harold Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sai Krishna Rayudu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shihchieh Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungsun Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kidong Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongyeol Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joonsuk Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ossama El Boustani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Maassen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bart van Velzen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronald Koster | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Fritzsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jac Romme | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barundeb Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amitoj Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hariharan Nagarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omar Elsayed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anirban Sarkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che-Chun Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick McElwee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abishek Mann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Rydin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daeyoung Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donald Bethune | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Chakravorti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Holger Wetter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uma Srinivasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Hyde | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Otto Torreiter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Kugel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Radko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Na Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fumiya Sakuma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaixiang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asma Beevi Kuriparambil Thekkumpate | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uday Mallappa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aitian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyi Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouzhong Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyang Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanzhi Ruan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenjia Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqiang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooyoung Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jooho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoang Van Phuoc | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxuan Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Ellicott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vipul J. Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Themis Prodromakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heyuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Nam Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinlin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonggi Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengfei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ron Kapusta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Kelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Hensley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Bardsley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Dillon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Rey-Losada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kashif M. Sheikh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Janet Brunsilius | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Bishop | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Wilkins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hassan L'Bahy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaung Myat San Oo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shahab Moazzeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tahseen Shakir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fahmida Brishty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Choon-Haw C. H. Leong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tahseen A. Shakir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fahmida Pervin Brishty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David A. Yokoyama-Martin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenichi Shibata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Quan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan-Laurens P. J. van der Steen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerwin H. Gelinck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sahel Abdinia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gert-Jan Gordebeke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Lemey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Kunzli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyeol Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongwook Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minmin You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingquan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhyeon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungyong Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeongcheol Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngwoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandra Dobrita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiding Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Guillod | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenming Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stylianos D. Asimonis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaochun Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongrui Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Yarovoy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Capotondi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Brunelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guillaume Mocquard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaling Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Lung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Misselwitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngseok Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Moezzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Tung Chin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kamal El-Sankary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kisang Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bisiaux, Pierre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangyoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoxiao Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jennifer Kitchen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Yadav | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ting Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woosung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sijia Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runxi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Hoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pil-Ho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofeng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Woo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jili Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Bader | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sakkarapani Balagopal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Siang Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao, C.-Y. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinsoo Rhim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Gal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangyan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tom A. D. Riley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Choma Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang Ling Goh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinji Shimizu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinn-Shyan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao-Chiao Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Turullols | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lee, JY Lee, Joon-Yeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taejin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Hänzsche | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Freeman Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunihiro Asada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Chun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isamu Hayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Yu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xican Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woonyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoung-Ho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Shuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Lin Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Domenico Pepe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeljko Ignjatovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sin-Hyun Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Contaldo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Yu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoudi, Reza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Yuan Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chung Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Chengwen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masayoshi Tachibana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Szu-Chia Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Håkan K. Olsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che-Wei Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang-Fu Teng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Ling Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lasse Aaltonen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chihun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Suho Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duk-Hyun You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zong-Xi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Nan Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sami Ajram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-Hua Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laurent Camino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiromi Notani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabi Shriki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunseok Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zih-Ting Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangan You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingrui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yidong Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Asker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaskirat Singh Virdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiming Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deng Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byungjun Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filipe Baumgratz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiqiao Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junqi Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiabao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hou-Man Leong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junlong Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kareem Ragab | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shayan Shahramian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianlang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoning Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liancheng Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurab Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhili Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinje Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanmao Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiyue Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luyang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walter Lau Neto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunhong Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongwei Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haipeng Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guixiang Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jialin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiseng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahong Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inho Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeniffer Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reid Pinkham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khakim Akhunov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Floran De Putter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Damiano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huichu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruben Helsen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Che | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibai He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjun Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingtong Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanlong Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Grigor Gasparyan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Kam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alfonso Sanchez-Soares | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dolev Bluvstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas Wainstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jayanth Gopinath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soroush Ghodrati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heechun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lennart Bamberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rawan Naous | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baibhab Chatteijee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Imri Fattal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao-Cheng Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quintin Livingston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoyi He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ama Bandara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jorge Gámez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navaneeth Kunhi Purayil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Antonio Scrugli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mattia Alberto Lucchini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali H. Hassan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robin Hunziker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joachim I. Bas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Loi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Domenic Wüthrich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emmanuel Nieto Casarrubias | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiao Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tongtong Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arianna Cicioni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenghao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuguang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amulya Bhattaram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiwon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myunghun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianwei Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woobean Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dohun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Spetalnick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyoung Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deepak Ravikumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayan B. Pranta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumi Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yatharth Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sina Tayebati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob R. Stevens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Efstathia Soufleri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sourjya Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokho Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arunkumar Salimath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaoxin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongji Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runyu Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiaoyu Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yitian Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Zerbini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Matthew Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijun Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqian Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianjin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingxiang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Salih Ergün | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haolin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungyong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuoyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hainan Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maowen Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinghui Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuliang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuhong Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Wright | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixing Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiqi Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dingguo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linguo Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajie Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hadi Givehchian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kejin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbo Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changying Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Rosenberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel R. Nason-Tomaszewski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nagaraj Ananthapadmanabhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yousr Ismail | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marilyn Wolf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Preisler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Lun Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. P. Campbell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinda Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhimanyu Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sankalp Pundlikrao Nakhate | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratik Bharbat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prerana Singaraju | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcin Ł. Motycki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingeun Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Tsao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heekang Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subash Khanal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wai-Hei Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. de Vries | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Khairul Bashar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehak Ashraf Mir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanglei Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edoardo Ghignone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicky Zimmerman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Konstantin Taranov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Yi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enea Masina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Marty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kirill Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam W. Baker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrico Fraccaroli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jahoon Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayu You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Md. Shahrul Islam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ckristian Duran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haozheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongxing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyao Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naoki Ojima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingyuan Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Jie Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanyi Pi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqu Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huy Do-Quang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruobing Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoze Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zikai Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeong-Hun Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-An Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiasen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jidong Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoxuan Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengjuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huihui Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akira Sato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peishuo Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoguang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuxiao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aji Mattamana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve R. Dooley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jamin J. McCue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pompei L. Orlando | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory L. Creech | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anteneh Gebregiorgis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Said Hamdioui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiting Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Nölke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwanghyun Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hankyu Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wookjin Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changhyun Pyo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaijie Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shihao Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quanbo He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumya Bose | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas Baumann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manolis Sifalakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian-Long Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yukai Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danfeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashish Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanwei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tongde Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary Kurtzman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Borkenhagen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haijin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Santosh Kumpatla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Hsing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixiang Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boi, Giovanni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Versolatto, Fabio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koltsov, Heorhii | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongmao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gunwoo Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baekmin Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yann Deval | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihee Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lesurum A. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Kämpe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roland Strandberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hind Dafallah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mesrop Daghbashyan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tayebeh Ghanavati Nejad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Hägglund | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Nilsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Nygren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mattias Palm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Säll | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sha Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| My-Chien Yee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Sadegh Dadash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Jia Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Dago | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dadian Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toru Yoshioka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Emmei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooham Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Narevsky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmud Chowdhury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Hee Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christophe Beghein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaochuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernard Tenbroek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lanqi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuecheng Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziqing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengdong Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang-Hong Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Chang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shupeng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chio-In Ieong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdellatif Bellaouar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Man Tran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georgia Tsirimokou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chrysoula Vassou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Konstantinos Vastarouchas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aidonia Georgiadou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ioulia Sotiriou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothea Korfiati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Savvas Sgourenas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gunter Fischer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuhei Amakawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Imran Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thi Kim Nga Truong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio Maviglia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Diotalevi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Neidengard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bharatha Kumar Thangarasu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khaled Khalaf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| André Bourdoux | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Larcheveque, R. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rommes, J. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jayeol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheonsu Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Boulestin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Grundrich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davy Thevenet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sébastien Pruvost | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Sherry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| F. Colmagro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| F. Bailleul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hedayat, Christian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haddad, Fayrouz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hilleringmann, Ulrich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongwon Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junghwan Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven E. Turner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas S. Jansen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lawrence J. Kushner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ju Ho Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dae Young Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofeng Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith Krenek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicola Scolari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naim Ben-Hamida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaofang Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Jin Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mauricio Velazquez Lopez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyung-Joun Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rorbert Stazewski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooyeol Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James P. McMillan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher F. Neese | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Groen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Irwin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vithal Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
