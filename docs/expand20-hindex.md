# h-index expand20 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,124 人（HEAD 83a7103，graph persons 16,092）。候选 1,100 人（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 2,002–14,674 名，其中 Top1000 内 0 人）。结果：填上 **112 人**，留空 **988 人**。输出 `data/hindex_expand20.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,124+112=2236 人。填充率 112/1100≈10.2%。
- 来源分布：exaly 61、alphaXiv 29、other 11、Bohrium 8、AD Scientific Index 3。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内分段）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批首轮并行触发 browser.search 429 者均已串行补查，无因 429 未查者。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。OpenAlex 共享额度 0、无免费 key，未批量调用。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv）通常高于 exaly/Bohrium 系；过期/快照/碎片/混同等逐行 label 标 caution。个别口径提示：Pranav N. Ashar 为 Research.com D-Index、Okan Atalar exaly 镜像可能碎片/偏旧、Mani B. Srivastava exaly 值低于其 Scholar 量级，均在 source_label 中标注来源、合并保留不裸比。

## 留空名单及原因（988 人）

下表为候选 1,100 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Lang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokhyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Md Jubayer Shawon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Ge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuuichi Aoki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shankkar Balasubramanian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Gi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daehyun Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunguk Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taewan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel Glassee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duyong Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anuar Dorzhigulov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carsten Wulff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vikas Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heesoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyunghyun Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taejong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myunghun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongmin Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duksoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangyun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Euibong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongmin Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gwangchun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Se-Eun Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pillseong Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyojin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Ukropec | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Gijsenbergh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyan Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jooseok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junho Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungjae Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Claude Desset | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Gielen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chanhong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngsub Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongmin Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tara Julia Hamilton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kamil Yavuz Kapusuz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuseppe Gramegna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongan Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heedo Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunryoul Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An-Sang Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manh Tuan Dao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kihong Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehyug Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunhye Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeongdae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tara Hamilton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Libois | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Suys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luc Pauwels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilja Ocket | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aparna Bhatnagar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel K. Weinlader | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William F. Ellersick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Yung Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sabrina Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Ozan Kabak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lance Stirling Hammond | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian David Carlstrom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Bronson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris De Sa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woongki Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lu Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Papakonstantinou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sven Choden Konigsmark | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith Campbell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Hsuan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Ramachandran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Ci Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daifeng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lijuan Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tin-Yin Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zigang Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuelin Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adel Ejjeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Glenn Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunxiao Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maritha Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Crystal Nattoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Gabourie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Suryavanshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kirby Smithe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feifei Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris English | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michal Mleczko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuanyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sharnali Islam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrique Carrion | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrey Serov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle Grosse | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Dorgan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Wood | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad Zubair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allen Long Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theresa Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjae Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omair Saadat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sameer Joglekar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lili Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elaine McVay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Perozek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junzhe Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Archana Tankasala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Miao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hesameddin Ilatikhameneh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaohua Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengping Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yui-Hong Matthias Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parijat Sengupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunhee Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhijeet Paul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoon Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amritanshu Palaria | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samarth Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammad Usman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neophytos Neophytou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anisur Rahman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Kaiser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhibin Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangjiang Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam T. Neal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sami AL-Ghamdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonil Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhyun Noh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam R. Charnas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pai-Ying Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongqi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuocheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Conrad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Niu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwan-Woo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kongpop U-yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mikkel Andrey Thomas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen T. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anya N. Traille | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Ahmed El-Tanani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel McFarlin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Johnston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Bourke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amith Singhee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward C. Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James D. Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhong Xiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Tiwary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Claire Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhou Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prakash Krishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rodney Phelps | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Krasnicki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pascal Meier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rony Kay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Aktuna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bulent Basaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary Ellis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sujoy Mitra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudip Nag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emil Ochotta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Balsha Robert Stanisic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajeev Jayaraman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Garrod | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Carlson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saul Kravitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dorothy Setliff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hua Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youxin Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiqi Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Shin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud M Rashad Ibrahim Elhebeary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Borislav P. Alexandrov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Denny Lie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Faisal Amir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Diamos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haicheng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Anger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed Minhaj Hassan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suk Chan Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Blaise-Pascal Tine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyue Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pao-Chuan Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengyu Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tarek A. Ameen Beshari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Felipe Mejia Padilla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rifat Ferdous | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshad Sahasrabudhe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xumeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terence Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua D. Griffin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew S. Trotter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajib Bhattacharjea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcin M. Morys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammad Bashir Akbar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Blake Marshall | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher J. Durkin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anil Rohatgi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cody Lamb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lorne Liechty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel T. Prothro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rikai Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Trzecieski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Graf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory A. Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Livingston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanyuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob Schodowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Varner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Corless | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianchong Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soheil Hor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Max Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Sawaby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spyridon Baltsavias | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerry Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcus Weber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miaad Seyed Aliroteh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Nan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Owen Ryan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshuah Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengzhe Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rex Garland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashkan Eghtesadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafa Rangwala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aslan Etminan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Babak Mamandipoor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nemat Dolatsha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mojtaba Fallahpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baptiste Grave | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xue Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lyu Guansheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Jing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cao Wenfei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liu Nuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Du Jiale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Rui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Zhenbing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guo Fangjin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Jun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tang Cong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sun Mingyuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emmanuel Ampoma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oteng Gyasi Kwame | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kingsford Sarkodie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdullah Mujeeb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayg-Taniel Dabag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanghoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Sutono | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Babak Matinpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mekita F. Davis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoseon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fenglin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianfei Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bao Vo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle Laferty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Avish Kosari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Moore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elnaz Ansari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Osama Ullah Khan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Rogel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose Almodovar-Faria | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Gruber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamid Khatibi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Somayyeh Khiabani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guansheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georgios Lilis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aysu Akbari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Emadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yahya Tousi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eythan Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Tom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Everett O'Malley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isaac Rivera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Arias | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hector Andrade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Dalton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luis Valenzuela | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navid Hosseinzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mayank Kumar Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Mehrjoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Agah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arpit Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nader Kalantari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristian Madsen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Gathman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Parlak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Bresprozvanny | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joohwa Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Yi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Chuan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Uday Kulkarni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huy Thong Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farid Shirinfar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hani Esmaeelzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Hsiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hsiu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Jha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeshan Ahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkata Pavan Kumar Yelleswarapu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farzaneh Jalalibidgoli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammad Musab Farooq | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghyun Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajeev Dokania | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niels Van Thienen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paramartha Indirayanti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bram Faes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Vigilante | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wouter Steyaert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shailesh Kulkarni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nico De Clercq | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wouter Volkaerts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maarten Strackx | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brecht Francois | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ercan Kaymaksut | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maarten Tytgat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noel Deferm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Nuyts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brecht Machiels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Crols | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Borremans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan Janssens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Calvillo-Cortes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. S. Golabi Ghezel Ahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harish Kundur Subramaniyan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Ching Lien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Ghahremani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abolhasan Ahmadihaji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Valentina Marazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessio De Prà | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Ricco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicola Cordioli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laura Aschei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mazyar Abedinkhan Eslami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dario Prevedelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ehsan Kargaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ioanna Apostolina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simone Lecchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nimesh Nadishka Miral | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xhulio Selmani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gurjeet Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karan Sohal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammadmehdi Deilam Salehi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arianna Coccia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giacomo Pini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farhad Bozorgi Mooziraji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farshad Piri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junlei Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kambiz Hadipour Abkenar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samaneh Sadeghi-Marasht | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianluca Fontanesi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ciaran Wilson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oscar Castañeda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Hadi Mirfarshbafan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Mahmoud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mattias Andersson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Yuhui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Xinghui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Yuyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhou Junmin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun Loi Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chendi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang Chong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danny Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ravi Shivnaraine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhua Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruben Windey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elly De Pelecijn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wouter Diels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Athanasios Sarafianos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Piet Callemeyn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henk Motte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michal Rakowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fridolin Michel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tom Van Breussegem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hagen Marien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christophe De Roover | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jorg Daniels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Palmers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koen Cornelissens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Crombez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wim Vereecken | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Willem Laflere | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raf Schoofs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bert Serneels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carolien Hermans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philippe Coppejans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koen Mertens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Libin Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jürgen Deveugele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| João Ramos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vesselin Vassilev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Piessens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Vancorenland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anne Van Den Bosch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koen Uyttenhove | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl De Ranter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bram De Muer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Vandenbussche | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yves Geerts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Augusto Marques | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincenzo Peluso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raf Roovers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Ku Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Lin Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Lin Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ko-Wen Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Hsun Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Kai Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Fu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-An Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsien-Che Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Hsuan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-Tung Jen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye-Sing Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hwei-Yu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian-Hao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Fan Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong-Jyi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weihsing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Hung Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Chun Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guang-Kaai Dehng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Rogenmoser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Kuratli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Giovanni Orsatti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pio Balmelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Roth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Altorfer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Bettini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijian Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marie-Christine Gosselin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Sporrer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Truppi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Canavesi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Greco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Onur Aker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| El Mehdi Messaoudi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose Néstor Pardo Herrera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide De Pasquale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bahaaldeen Salih Mahmoud Azzam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonardo Airoldi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giordano-Bruno Aldeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emory T. Enroth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anthony Kopa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustansir Mukadam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jorge Pernillo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunyang Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chetna Malhotra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuozhen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergio Silva | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy Jieming Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ducheng Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makrand Bhagwat Mahalley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuesen Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziming Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guiyi Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haibo Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinxing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Li (HIT) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyi Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoxin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuming Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Zhang (HIT) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengxi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faxin Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guan-Heng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Chang Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Fu Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Honglin Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Xuan Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-Yi Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Hsuan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Jen Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Ren Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Hao Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger Hsueh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wun-Jian Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ya-Shan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Tzung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Yun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hsuan Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hsun Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Hui Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pin-Hao Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ming Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jyun-Ru Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Yu Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| You-Jen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Hao Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-You Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan-Fei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mu-Chen Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chain-Shin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Chin Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ing-June Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-Lin Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Hung Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chein-Lung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Hsu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuan-Kang Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sao-Hung Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tysh-Bin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Lun Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Tsai Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Hua Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Chou Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ju-Lin Chia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieh-Wei Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Shun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shang-Ping Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Tang Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ling-Yi Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Hui Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang-Wei Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Min Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mign-Zhe Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Han Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Shi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shr-Lung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Hsien Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jyh-Woei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Chan Jan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehun Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Fredenburg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhon Alexander Gomez Caicedo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vahip Baris Esen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Mohammadnezhad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Karimi Bidhendi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Han Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uneeb Yaqub Rathore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingting Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chinh Huy Doan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shridhar Mubaraq Mishra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Amory Sobel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Brandon Camera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayden Kwok-Hay So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tina Harriet Smilkstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ian David O'Donnell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan P. Vanderhaegen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sayf H. Alalusi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stanley B.-T. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changchun Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian N. Limketkai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyun Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William R. Davis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis G.-W. Yee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas D. Burd | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trevor A. Pering | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey M. Gilbert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas E. Truman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anthony J. Stratakos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Craig M. Teuscher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuming Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shankar Narayanaswamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew J. Burstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel W. Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Monte F. Mar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lars E. Thon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin T. Kornegay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jane S. Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anton M. Stölzle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William B. Baringer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gordon M. Jacobs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuen-Shen B. Shung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed K. Azim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Yang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter A. Ruetz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert A. Kavaler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen P. Pope | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Chuan Hsiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William L. Abbott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyman J. Murveit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul J. Hurst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Menahem Lowy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tat C. Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronald D. Fellman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiuyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Colorado Reed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bichen Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Walter Moskewicz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Forrest Iandola | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ekaterina I. Gonina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Sheffield | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narayanan Sundaram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bor-Yiing Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bryan Catanzaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Murphy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nadathur Rajagopalan Satish | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaushik Ravindran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Christopher Mihal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Graeme Chinnery | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott J. Weber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niraj R. Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pinhong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James S. Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark D. Spiller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heloise H. Hse | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael M. Shilman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdallah Tabbara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naji S. Ghazal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lixin Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Premal Buch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wendell C. Baker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher K. Lennard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles J. Kring, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian D. N. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian W. O'Krafka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey L. Burns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas L. Quarles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung H. Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rick L. Spickelmier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey T. Deutsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark E. Hofmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth H. Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James E. Kleckner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nooshin M. Estakhri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Glen Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiding Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liren Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Heidari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongki Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Bittner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Mahdi Khalili | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueru Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rômulo Meira-Góes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quinn Burlingame | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guodan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cody Scarborough | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Hill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sydney Williams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehrdad Moharrami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vikas Dhiman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Kvalheim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul T Campbell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lianli Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumitra R. Joy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caroline Crockett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongchan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shurun Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian I. Colli-Menchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayi Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joselyn Torres | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Larsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yung-Chung Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuizhuan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hemasundar Mohan Geddada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Joon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengliang Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Amer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramy Ahmed Saad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ehab Ahmed Sobhy Abdel Ghany | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Wardlaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raghavendra Kulkarni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Pankratz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Salah Mohamed Mobarak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cho-Ying Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed El-Nozahi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hesam Amir Aslanzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel Rojas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rida Shawky Assaad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faisal Hussien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manisha Gambhir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinghua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vijayakumar Dhanasekaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohua Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chinmaya Mishra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haitao Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Fischer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Reza Samadi Boroujeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faramarz Bahmani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Artur Lewinski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bharath Kumar Thandri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Hernandez Garduno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shanfeng Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungtae Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taner Sumesaglam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunyu Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ari Y. Valero-Lopez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingdeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed N. Mohieldin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keliu Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sicheng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengsheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Abdelhakam Ibrahim Elmala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio Francisco Mondragon-Torres | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benoit Provost | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjun Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Abdel Hakam Ibrahim Mostafa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinseok Koh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zhuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy McNamara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elizabeth Foster | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aayushya Agrawal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deepali Garg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naeem Turner-Bandele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Chun Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Sweeney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fazle Sadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amritanshu Pandey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Jackson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaolong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinling Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renzhi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vehbi Calayir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Bromberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Morris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umut Arslan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vyacheslav V. Rovner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gokce Keskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alyssa Bonnoit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kim Yaw Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Padmini Gopalakrishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Veerbhan Kheterpal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayong Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satrajit Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aneesh Koorapaty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emrah Acar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Pandini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ravishankar Arunachalam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Beattie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Altan Odabasioglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhijiang He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florentin Dartu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byron Krauter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohini Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noel Menezes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satyamurthy Pullela | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dah Cherng Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas Holberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nanda Gopal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viswanathan Balasubramanian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arnout Beckers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthias Bucher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonino Caizzone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Camus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raffaele Capoccia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sammy Cerida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jérémie Chabloz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maria-Anna Chalkiadaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Chicco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rafael Fried | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mihaela Grigorie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aravind Prasad Heragu Singaiyengar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huaiqi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anurag Mangla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manfred Punzenberger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jérémy Schlachter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uroschanit Yodprasit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunmin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thierry Bernard Melly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alain-Serge Porret | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dominique Python | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frédéric Zanella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Will Biederman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenting Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Yeager | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesse Aaron Richmond | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhui David Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Te Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Mark | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Poblete Alarcon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simone Gambini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Pletcher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huifang Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jana Van Greunen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roy Allen Sutton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tufan Coskun Karalar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Alan Sheets | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuen Hui Chee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| En-Yi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul C. Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lizhi C. Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcy J. Ammer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suet-Fei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Konstantinos Sarrigeorgidis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marlene Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arthur Abnous | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Varghese George | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David B. Lidsky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ole Bentz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renu Mehra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| My T. T. Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lisa M. Guerra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alfred K.-W. Yeung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul E. Landman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phu D. Hoang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Min Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devereaux C. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wook Koh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alice Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Osoba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Rembert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuang Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yenhao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Yaung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eung Seok Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| WookHyun Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zachery Jacobson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byron Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| MIN CHO | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reinaldo Vega | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hei Kam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pankaj Kalra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Evert Carlson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Blake Ching-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joanna Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carrie Wing-Zin Low | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Albert Good | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Varadarajan Vidya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiu Yung Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marie-Ange Naida Eyoum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sriram Balasubramanian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoungsub Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min She | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuejue Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeh-Jiun Tung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea E. Franke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baris Volkan Gurses | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ailec Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Elliott Williams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Mohammadreza Fatemi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aroutin Khachaturian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Constantine Sideris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abbas Komijani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Behnam Analui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher John White | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meisam Honarvar Nazari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Loh Rui Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juhwan Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Averal Kandala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maryam Tabesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siva Viswanathan Thyagarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| JiaShu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lu Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashkan Borna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cristian Marcu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omar Bakr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiming Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bagher Afshar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ehsan Adabi Firouzjaei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuntachai Poobuapheun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Babak Heydari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohan Vamsi Dunga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Cheng-Hsiang Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adi Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Korok Chatterjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dominic Labanowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Varun Mishra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Debanjan Bhowmik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khalid Md Ashraf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kartik Ganapathi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mauricio Bustamante Eguiguren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michel Maharbiz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oliver Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jordan Edmunds | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alyssa Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Travis Massey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vedavalli Krishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriel Lavella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William J. Holtz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed Zain-Ul-Abideen Zaidi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Cook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Horst Kapraun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Ferrara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanglu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wai Son Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijian Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael James Moewe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Wei Linus Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxue Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Chung-Yi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lukas Chrostowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carlos F. R. Mateus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Cheng Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Hooten | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zunaid Omair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sri Krishna Vadlamani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Michaels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Roe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greggory Scranton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Messer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Lalau Keraly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samarth Bhargava | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vidya Ganapati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Hegyi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Owen Miller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Staffaroni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carol Baumbauer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aminy Ostfeld | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrien Pierre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Corea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Pisano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Chih-Min Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meiling Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxiong Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minshine Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narasimha B. Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shen Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deborah C. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arvind Srinivasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael A. B. Jackson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao-Ming Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Ming Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard H. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Tyng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nang-Ping Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Ping Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin S.-M. Ting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Jeh Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lap-Kit Cheung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theodor K. Breuning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ibrahim N. Hajj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hikmat A. Abed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bill Rothfarb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ranendra N. Biswas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yum Tong Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harold R. Hall | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David M. Layton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Long Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy Tow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minoru Fukada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John D. Patterson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arnold Paige | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose E. Olivares, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
