# h-index expand19 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,071 人（HEAD d3b331e，graph persons 15,926）。候选 1,100 人（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 85–13,432 名，其中 Top1000 内 9 人、本批填上 1 人（Jongsoo Lee 第988））。结果：填上 **53 人**，留空 **1,047 人**。输出 `data/hindex_expand19.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,071+53=2,124 人。填充率 53/1100≈4.8%，明显低于 expand18 的 124/1100：候选池经多轮挖掘后剩余多为单篇/产业作者，无公开 h 档案或同名无法消歧，按规则宁缺毋填，未为凑约100放宽口径。
- 来源分布：exaly 32、alphaXiv 8、Bohrium 8、other 3、AD Scientific Index 2。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内串行，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。检索中触发 browser.search 429 多次，涉及者换词/串行补查或记 blank 并在批次记录中披露（batch0 约 9 人、batch3 8 人等未完全核实，属未核实而非确认无 h）。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。OpenAlex 共享额度 0、无 key，未批量调用。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv）通常高于 exaly/Bohrium 系；过期/快照/碎片/混同等逐行 label 标 caution。

## 留空名单及原因（1,047 人）

下表为候选 1,100 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Hongzhi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liping Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiongshi Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuxu Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weitao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinkuang Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Hunt-Schroeder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barosaim Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Suk Bang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soo-Min Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongha Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taiyang Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pingyi Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonjun Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ik-Hwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Catherine Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takahiro Nomiyama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byoungjoong Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seki Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbo Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilhoon Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soheyl Faghir Hagh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moo-Yeol Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Honggul Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taejin Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongil Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunkwon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongpil Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungchan Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zengda Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuewei You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehyuk Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonuk Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erjing Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwangmin Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwonwoo Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parmida Amngostar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woongki Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sinyoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chanho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Younghwan Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myungjin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inhwan Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngsea Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haopei Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| DongHoon Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chilun Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anna Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sodam Ju | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunji Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihoon Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bojun Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qijin Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungung Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Ung Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokwon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongkyun Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhyeon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaekwon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhyeong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumin Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiyoung Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyukjun Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungyoub Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Ho Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanyuan Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiep Pham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geunhaeng Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaojun Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuya Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijing Niu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francisco Javier Hernandez Santiago | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lida Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenkang Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungjong Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruixian Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Degada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qilin Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gyusik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongchang Qiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehyun Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongyoung Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sewhan Na | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangjoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uijong Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Wook Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanghoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Hyun Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiyoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joohan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beomkon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanguk Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhan Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungyoung Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Susie Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woosik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongkwang Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Young Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeokju Na | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukjin Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danping Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayi Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinghua Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhong Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyongmin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuxuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaekeun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Eun Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaorong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhua Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juncheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minyoung Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parker Lin-Butler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juzhe Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingjie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dryver Huston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Younggyun Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheolhwan Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungjun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyoungjoong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonji Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iljin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guodong Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanming Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaojuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soonwoo Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suseob Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongzhe Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soomin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutao Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guodong Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiwei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junghwan Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linchun Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangtao Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingchen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolei Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengshuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungbeom Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Misuk Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongshen Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Young Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehyuk Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gihyeok Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yelim Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byunghak Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Younghyun Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunseok Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| MooYeol Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Youb Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongwon Joo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joongho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suseop Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeseung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Won Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heejin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyuokju Na | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Swarup Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingchen Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenghao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhang Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haochen Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farzad Niknia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan S. Rentmeister | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Jurkov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Janko Čeliković | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyukjae Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiatong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinsong Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linyun Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junpeng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoxuan Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gibum Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Briga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyi Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baek-Min Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunjie Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weisong Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Li u | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhifei Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yawei Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Armin Tajalli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myung-Cheol Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinglian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| HyojunKim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sijie Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongqian Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoung-Rog Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwantae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zelin Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunsik Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myeong-Cheol Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yon Jun Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae-Gun Noh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunhye Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gyumin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Do-Hyun Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaenam Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wengang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaozong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xindan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahan Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhang Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sejun Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daechul Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ki Yong Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongsu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xirui Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zining Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengfei Gou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deliang Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehwan Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pilsung Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heeseon Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chanbin Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junseong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minki Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehyeok Byun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeongbae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miri Noh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungchul Pyo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongki Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daeseok Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sowmya Srinivasa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renu Krishna Gutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pankaj D Solanki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han-Woong Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Foad A. Malekzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venumadhav Bhagavatula | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juanjuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zewen Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueqin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runjian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaojing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duoli Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajun Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjie Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenling Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingtao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haode Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiu Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tangyu Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuiwen Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clayton J. Williams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ana M. Morales-Williams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shanshan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Z. Petric | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahui Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhua Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Mishra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshio Yasue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Hassan Kiani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingli Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Yan-Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Volnei A. Pedroni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard A. Andersen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Ju Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenggao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Dell’Atti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikolas Roeske | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinying Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Helga Bernardi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Segessenmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jakub Osieleniec | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rhesa Ramadhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luigi Mastrodomenico | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Wille | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Upasana Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adriano Bernini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pauline Ducouret | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christos Papavassiliou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiantao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| José Martins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Flamand | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunnan Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Garg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liebin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenhong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linfeng Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minghong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangyuan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangqi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martino Dazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evangelos Eleftheriou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Saxe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ket Chong Yap | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kathy Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luke Theogarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sejin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhee Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changyoon Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hsing Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Wouters | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sombuddha Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nastaran Darabi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Divake Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeshwanth Venkatesha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dinithi Jayasuriya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nethmi Jayasinghe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco P. E. Apolinario | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Houle Gan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan P. Douglas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harish K. Krishnamurthy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongbo Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evan Dogariu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Nadler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chankyu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsuk Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akhilesh Jaiswal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daisuke Hayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhoupeng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weipeng He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yajuan He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jixin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Klatser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungsuk Shim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungha Roh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edoardo Botti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yitae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesuk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Sarah Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| F. Albert Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingjie Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anji Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leheng Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanglei Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyu Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingsen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che-An Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichen Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| HaoYu Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| İbrahim Arif | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Serdar Atalay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Serhat Ege İnanç | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oguzhan Herkiloğlu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammed Ozberk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alim Kerem Erdogmus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Kafalı | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dilara Bayar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammed Oğuz Taş | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabio Gelati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinghong Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beomseok Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yimeng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eliah Aronoff Spencer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rundong Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weihong Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Lang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingbao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudhir Kudva | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Thomas Gray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Everest Litchford | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengju Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shizhe Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaunak Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steffen Lehmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Derek Chow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bangfei Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sha Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungkyu Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Valery Veprinsky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roman Volkov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiale Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yueyun Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishant Bhaskar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Schulman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunwei Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wataru Saito | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeshuai An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Edwards | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cliff Drowley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linyi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erda Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Edwards | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew S. Willsey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Von Jutrzenka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thuan Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose Rizo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Macklan Weinstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raymond Lobaton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trevor Sauerbrey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cruz Sigala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kathryne Bailey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul J. Mudondo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashesh Ray Chaudhuri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanwen Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhang Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adilson S. Cardoso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hannes Stahr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Morianz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linping Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liwei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenlong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rituraj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aleksei Vasilev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Choudhary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsubasa Koyama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jintao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqin Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Watson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parker Allred | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bibhu Datta Sahoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nancy Fulda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungsoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeman Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Likang Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuhan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Gang Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Ho Seok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheolbok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lalitha Parameswaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Rickley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Kopanski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lauren Cantley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Austin Coon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Bernasconi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tairan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathaniel Livesey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Werner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Somaya Mansour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Chun Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihao Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anish Seshadri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Begovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Basile Bougenot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manuel Glahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felicien Ndozi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicola Farronato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Walser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuta Hasegawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koichiro Masuko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuki Suto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoshiharu Fujisaku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yawei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frazer A. Kelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anne G. Bang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Greco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katherine Gates | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Won Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Tom Soh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Gobbo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Franco Fummi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naoto Usami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiying Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taifang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjian Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yimin Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| YuXiang Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lubing Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binglu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yachao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Borui Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruqing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dinghan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peilin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoqing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuequn Shang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haifeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junchun Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Saunders | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaguang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaijie Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sami Alghamdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunxu Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kui Dang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuzhou Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lili Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongxu Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yusen Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoping Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinming Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengsheng Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengshuang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Frougier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuang-Ming Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinni Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenchang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianghao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junbo Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lengjun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank F. Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingxiao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuning Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devon Merrill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Chung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianli Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxu Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Yun Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Lin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linlin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjia Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lianhao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zirui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ho-Keun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daehoon Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxuan Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Won Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jang-Su Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angelo Pereira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jürgen Lübbe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spoorti Patil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith Kunz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanhua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandeep Miryala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiehui Ted Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeonghoon Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuecong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiujing Man | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiacheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoonse Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pietro Russo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyu Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenglong Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sharifah Fatmadiana Wan Muhamad Hatta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuxing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ketan J. Pol | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kajetan Sarnowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishant Bakshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Adachi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masatoshi Itoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masanori Hashimoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jialuo Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Herman Oprins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jifeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luyao Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xugang Ke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Campbell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haolang Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingbo Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhujun Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingzhang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinfan Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinze Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sijia Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongxia Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dandan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zizhong Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Christie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhou Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsu Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Monireh Dehabadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyeol Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongkoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woncheol Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doohyun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongkwon Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanghyun Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| De Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangxi Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinghua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dezhen Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sujuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Reiter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niccolò Lacaita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongsuk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Ting Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Kurachi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tamara I. Ahrens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose Daniel Lara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed Bari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiongying Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josquin Tille | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Anderegg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Björn Forsberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyu Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chongzheng Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenxuan Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey T. Auletta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haocong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammadreza Bahramian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanket Hanamashetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woojun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sevrin Mathys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Zimmaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenghui Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyang Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiran Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enmao Diao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Childs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuhao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongkang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dino Ruic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Swahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahesh Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prakhar Ganesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anna Goldie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyi Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Plinio Silveira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rodrigo Antunes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Izzat El Hajj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Glaucimar Aguiar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pedro Bruel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergey Serebryakov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Can Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dejan Milojicic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaizhong Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robin Geens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Wiesner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurav K. Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Annachiara Spagnolo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maarten De Bock | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sovan Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanna Mueller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Pollo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evgenii Vinogradov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luohan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fantao Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengzhu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziwei Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Calder Wilson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evan C. Markwell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dingsong Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianle Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weikang Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raphael Fischer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Fariselli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Romain Donze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Serge Monnerat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilian Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingting Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiarong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dehong Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhong Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongge Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linfeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimitrios Stamoulis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ho-jin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arashi Takakura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuto Umeki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keita Yasutomi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyo-Sung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John G. Kauffman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Herbst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sixuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxing Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanzhe Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoyun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhao Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixing Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhimeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haonan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanming Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenqi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runhan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregor G. Taylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuang Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanfei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quentin Schmidt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antoine Faurie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yvain Thonnart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baptiste Jadot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xavier Jehl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinhwan Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoungmin Koh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yike Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandra Geciova | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saideep Cherukuri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anfu Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hailong You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenxiao Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianghua Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simone Contardi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iacopo Nannipieri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Virginia Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zafrir Levy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco D'Avino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengxing Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bobba Bhavani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yadala Venkat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nagaditya Poluri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunyang He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Da Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Keith McElveen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas Cairns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doug Overland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keng-Tuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florian Klemme | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramin Rahimzadeh Khorasani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohit Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inna Partin-Vaisband | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katherine Shu-Min Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger T. Howe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Jin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Yu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sooyong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwanwoo Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Kron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Selbert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Garzola | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Russo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ludovico Dindelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Plozza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Zihlmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seonyeong Heo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marko Kozomara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Denise Franke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger Germann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Gubler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florian J. Wegehaupt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hesheng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sonia Srinivas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matilde Dirodi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mariana D. Rocha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mridula Prathapan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Austin Carter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierluigi Cenci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atsushi Tomiki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasuo Yano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pisen Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Sarmiento | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khai-Duy Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trong-Thuc Hoang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haowen Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fenghe Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianrui Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruixuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changhao Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Cestero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Crystal Castellanos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Silvestre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Lucarini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| E. Leobandung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Yi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qichao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihong Qing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaohan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingzi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Esmee Tackx | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rony E. Amaya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxiao Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kagan Irez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lufei Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianhao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xun He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junua Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thao Cao-Chau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binh-Minh Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Apoorva Bhatia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianye Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitch Thornton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gul Rahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| You Jang Pyeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunjoong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangmoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Hyun Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunsik Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heungjoo Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shilong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhishui Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pingying Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Zhen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yusang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaobao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K.K Pakkirisami Churchill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Shidqi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Wa U | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Hou Cheong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cumhur Erdin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cecilia Possanzini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Irena Zivkovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minglun Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luka Tepavčević | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyosang Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myrthe van der Ven | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roberta Grasso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marrit Jen Hong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyan Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Modena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| May Wheeler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guillaume Fichet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan D. Castro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanghyuk An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhoon Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanishkan Vadivel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Xuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liru Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Appala Raju Badireddy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jessica Sheridan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Zylka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maddy Zimmerman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lauren Cresanti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spencer Karins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jarlath Patrick O’Neil-Dunne | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koa Ritz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dylan Burns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saba Molaei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Gallant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Weigand | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wiren Dale Becker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Fisher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Cooper | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingyu Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thamer S. Almoneef | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Germain Haugou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Li (HIT) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangfa Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinxiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyang Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiacheng Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyu Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangyu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiaosha Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chad C. Kessens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey I. Lipton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyue Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woojin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diego Favaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungsuek Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ghida Shehadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Çağla Özsoy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xosé Luís Deán-Ben | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrico Chesta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Salvatore Danzeca | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rudy Ferraro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Panagiotis Gkountoumis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zilong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziteng Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kefei Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengqing Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhui Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junshan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas M. A. O. Pollet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaap M. J. den Toonder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hai Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saraf Ray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung Suk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Ta Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshihiko Yoshimasu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rodrigo Henriquez-Auba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alfred Krister Ulvog | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashwanth Senthil Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhemin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Kammere | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soran Majied | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nader Rohani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taewon Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nobuyuki Itoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Yonemura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaochuan Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zherui Jerry Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinglei Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaohua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhargab B. Bhattacharya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Maxim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Gheorghe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiru Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milad Kalantarimahmoodabadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duona Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wing Lun Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sujiang Rong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuzuo Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sin Luen Cheung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sy-Chyuan Hwu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qaiser Nehal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang Young Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward A. Keehr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roberto Aparicio Joo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timir Nandi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashok Swaminathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerard E. Taylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-An Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myung-Chul Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adilson Cardoso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saeed Zeinolabedinzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Wier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cliff Cheon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff Teng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nashrah Afroze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chinsung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Lynch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anthony Gaskell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaifeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haozhang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linbo Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyuan Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bahman Yousefzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ugur Sonmez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuning Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bharadwaj S. Amrutur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Padmanava Sen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuttapong Srirattana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rana J. Pratap | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dane Thompson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lara J. Martin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Valeria Palazzari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eui Min Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Yu Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Curtis Ling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walid Ali-Ahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guan-Leng Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy Muldavin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jad Rizk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuikui Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziheng Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengyuan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zain Asgar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Danowitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sameh Galal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Metha Jeeradit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omid Jalal Azizi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Firoozshahian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
