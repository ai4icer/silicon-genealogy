# 中文名扩围 expand14 批次A（2026-12-31）

## 口径

沿用 expand13：对象为图内无中文名、且不在 `data/name_zh.csv` 及全部
`data/name_zh*.csv` 批次中者（开工时图内 14,896 人、无中文名 13,974 人、
各批次已有唯一姓名 954 个；严格国内机构——大陆/港/台/澳高校或研究所——
且无中文名、不在任何批次者 146 人）。从中按论文数、拼音独特性与简介
中国高校线索选 34 人核查。串行单条搜索（防 429，本轮未触发 429）；
汉字须公开证据页实际打开核对、机构与方向与图内身份对应才收；
不猜、不自创译名。expand13 近失未收的 Yiyun Mao、Xiangyu Mao 本轮
未重查。

## 结果

核查 34 人，填上 1 人，留空 33 人。译名 0 条。

### 填上（1）

- **Fule Li → 李福乐**（native，清华大学集成电路学院副教授，模拟/混合
  信号、高性能数据转换器，图内论文 16 篇）：清华大学招生目录官方页
  「026 集成电路学院 / 02（全日制）集成电路设计与设计自动化」导师
  名单著录「李福乐」，同列池保勇、尹首一等图内同院学者；同院英文
  教师页（sic.tsinghua.edu.cn）著录 LI Fule，集成电路设计与设计
  自动化研究所、副教授、西电学士/硕士（1996/1999）、清华博士
  （2003）、数据转换器方向，与图内身份一致，拼音独特，身份对应
  成立。证据页已于 2026-12-31 实际打开核对，URL 见
  `data/name_zh_expand14_batchA.csv`。

### 留空（33）

Ruichang Ma、Angxiao Yan、Shiyan Sun、Yumeng Yang、Xuansheng Ji、
Longhao Kuang、Qianxian Liao、Bufan Zhu、Junyang Yin（清华）；
Peng Cao、Yijie Li、Yizhuo Wang、Tenghao Zou、Xinyi Lin（复旦）；
Yuan Gao、Jinhai Xiao、Yixiao Luo、Chenghao Zhang（西电）；
Zhengkun Shen、Ningyuan Zhang、Zherui Zhang、Zexue Liu、
Chuancheng Wu（北大）；Shiwei Zhang（清华，同名物理学者无法对应）；
Yueduo Liu、Zihao Zhu、Rongxin Bao（电子科技大学）；
Jinge Li（澳门大学）；Yanling Zheng、Xueke Cai、Weihao Jie
（上海交大）；Shuangfeng Kong、Fengjun Chen（港科大广州）。

留空原因：公开页面仅英文著录，或汉字命中为同名他人、无法与图内
机构/方向对应，按口径不猜。典型同名陷阱：Yixiao Luo 的汉字命中
「羅伊逍」为华中科技大学电机方向、「罗怡枭」为魔方选手；Zherui
Zhang 的「张哲睿」、Jinge Li 的「李金戈」均为魔方选手同名；
Fengjun Chen 的「陳逢軍」为 RIKEN 材料方向同名——均非图内人，
未收。另对 Zhengkun Shen、Jinhai Xiao 追加中文期刊双语著录角度
复查，仍无可对应汉字。

## 交付与边界

- 只写两个文件：`data/name_zh_expand14_batchA.csv`（列同
  `name_zh.csv`，1 行）与本文件。写前已对全部 `data/name_zh*.csv`
  查重，零重叠。
- 未改主表/graph/site，未 build，未 commit/push。
- 未用 Magpie：汉字须逐页打开公开证据页核实，模型线索不作证据，
  与 expand6–13 相同。
