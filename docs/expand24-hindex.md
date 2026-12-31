# h-index expand24 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,684 人（HEAD 3fc9f6f，graph persons 16,732，图内已有 `h_index` 2,685 人）。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 258 人，取前 110 人，战力第 926–11,901 名，其中 Top1000 内 1 人；多为 pool26 新入图合著者（NJUST 微波/天线组与 SJTU 等，图内论文数多为 1–3 篇、机构字段多为空，以代表作标题与方向为身份锚点））。结果：填上 **6 人**，留空 **104 人**。输出 `data/hindex_expand24.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,684+6=2,690 人。填充率 6/110≈5.5%（候选以年轻合著者为主，公开源多无可隔离的作者级 h 记录）。
- 来源分布：exaly 3、alphaXiv 1、AD Scientific Index 1、PaperPulse 1（6 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内串行一次一查）：仅当机构、方向、论文量/代表作与图内信息一致时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批全程未出现 browser.search 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（exaly 等 label 注明 OpenAlex 口径者为页面自述口径）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse 镜像）通常高于 exaly（OpenAlex）系，均在 source_label 标注并带 caution，合并保留不裸比。Qingqing Wu h=101 为 AD Scientific Index（Scholar 系）口径、Lei Zhu h=84 为 alphaXiv（Scholar 系）口径，与 exaly 口径不可直接比较。自检：6 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（10–101）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。

## 留空名单及原因（104 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Xin Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-Dong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruoyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanxing Suo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowei Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianpeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipeng Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing-Yuan Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiaoyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deng-Yue Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunfang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junnan Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengwei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Miao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi-Yuan Zong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiarun Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongqi Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Xia Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangyi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanghua Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhepu Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenzhong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongdong Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiasheng Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingrui Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haipeng Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifang Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meixin Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song-Zhao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke-Long Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayu Kuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing-Yi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenwang Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiyi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhong-Xiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junxiang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huangyan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhijie Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenwei Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songsong Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byonghyo Shim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinrong Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiao-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongfang Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shi-Shan Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao-Han Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanlin Hei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziang Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuze Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wangzilu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingbing He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhi Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Troy J. Beukema | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuping Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan-Ting Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junze Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihao Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neng-Yuan Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui-Lin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhua Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhezhi He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guisheng Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunjie Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Zuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianguo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaobo Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhua Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daying Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhicheng Sang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxin Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenpeng Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siwen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zi-Hao Niu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin-Yu Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengwei Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunhong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lintong He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinlei Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajie Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guo-Xiao Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi-Hao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunxia Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song-Song Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Yang Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
