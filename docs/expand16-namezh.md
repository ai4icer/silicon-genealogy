# 中文名扩围 expand16 批次A（2026-12-31）

## 口径

沿用 expand15：对象为图内无中文名、且不在 `data/name_zh.csv` 及全部
`data/name_zh*.csv` 批次中者（开工时 HEAD 3d8ec19，图内 15,204 人、
中文名 927 条、各批次已有唯一姓名 959 个；严格国内机构——大陆/港/
台/澳高校或研究所——线索且无中文名、不在任何批次、且未在历批
`docs/expand*-namezh.md` 与 `docs/name-zh-*.md` 留空名单中出现者，
按简介国内机构线索与论文署名机构两路筛得仅 17 人，本轮全数核查，
未凑数放宽口径）。串行单条搜索（防 429，本轮未触发 429）；汉字须
公开证据页实际打开核对、机构与方向与图内身份对应才收；不猜、
不自创译名，译名须通行译名证据并标 transliteration。expand15 留空
27 人及历批已尝试者未重查。

## 结果

核查 17 人，填上 0 人，留空 17 人。译名 0 条。

### 填上（0）

无。本轮候选均为近年论文作者，公开页面仅英文著录，未找到可打开
核对、且机构与方向与图内身份对应的汉字著录页，故
`data/name_zh_expand16_batchA.csv` 仅含表头（列同
`name_zh_expand15_batchA.csv`）。

### 留空（17）

Huanyu Ge、Dongze Li、Guo Wei、Ruichen Wan、Ziyuan Guo、
Yunzhao Nie、Siqi Zhang、Junfeng Liu、Chuanming Zhu、Ning Pu
（清华）；Haoqi Qin、Yechen Tian、Rui Yin、Huaiyu Liu（复旦）；
Haochen Zhang、Zhongyu Zhao、Qi Zhou（澳门大学）。

留空原因：公开页面仅英文著录，或汉字命中为同名他人、无法与图内
机构/方向对应，按口径不猜。典型同名陷阱：Haochen Zhang 的汉字
命中为钢琴家、Zhongyu Zhao 与 Siqi Zhang 的命中为医学等其他领域
同名者、Dongze Li 的「李东泽」为中国科学院自动化研究所计算机视觉
方向、Ruichen Wan 的「万瑞晨」为魔方选手——均非图内人，未收。
另对 Huanyu Ge、Haochen Zhang 追加英文机构/会议角度复查，
Yunzhao Nie 追加专利角度复查，仍无可对应汉字。

## 交付与边界

- 只写两个文件：`data/name_zh_expand16_batchA.csv`（列同
  `name_zh.csv`，0 行数据）与本文件。写前已对全部
  `data/name_zh*.csv` 查重，零重叠。
- 未改主表/graph/site，未 build，未 commit/push。
- 未用 Magpie：汉字须逐页打开公开证据页核实，模型线索不作证据，
  与 expand6–15 相同。
