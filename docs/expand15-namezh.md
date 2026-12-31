# 中文名扩围 expand15 批次A（2026-12-31）

## 口径

沿用 expand14：对象为图内无中文名、且不在 `data/name_zh.csv` 及全部
`data/name_zh*.csv` 批次中者（开工时 HEAD c4bc301，图内 15,055 人、
中文名 923 条、各批次已有唯一姓名 955 个；严格国内机构——大陆/港/
台/澳高校或研究所——线索且无中文名、不在任何批次、且未在历批
`docs/expand*-namezh.md` 与 `docs/name-zh-*.md` 留空名单中出现者，
按简介国内机构线索与论文署名机构两路筛得仅 31 人，本轮全数核查，
未凑数放宽口径）。串行单条搜索（防 429，本轮未触发 429）；汉字须
公开证据页实际打开核对、机构与方向与图内身份对应才收；不猜、
不自创译名。expand14 留空 33 人及历批已尝试者未重查。

## 结果

核查 31 人，填上 4 人，留空 27 人。译名 0 条。

### 填上（4）

- **Chao-Hsin Chien → 簡昭欣**（native，陽明交通大學電子研究所教授，
  器件物理/奈米器件/奈米記憶體，圖內論文 8 篇）：陽明交通大學電子
  研究所官方師資頁標題著錄「簡昭欣 (Chien, Chao-Hsin) 教授」，
  研究方向與圖內身份一致，繁體原樣。
- **Ping K. Ko → 高秉強**（native，曾任香港科技大學工程學院院長，
  MOS 器件物理與建模）：港科大電子及計算機工程學系官方頁標題著錄
  「Ping K. KO 高 秉 強」，正文職經與方向與圖內身份一致，繁體原樣。
- **Seng-Pan U → 余成斌**（native，澳門大學教授、模擬電路與高能效
  數據轉換器）：大灣區科學論壇官方議程頁雙語著錄「余成斌 Seng Pan
  U」，微電子職稱與圖內身份一致。
- **Weixin Gai → 盖伟新**（native，北京大学研究者，bang-bang PLL/
  ADPLL）：北京大学学报（自然科学版）官方页双语引用著录「盖伟新」
  与「GAI Weixin」，全数字锁相环论文与图内方向一致。

证据页均已于 2026-12-31 实际打开核对，URL 见
`data/name_zh_expand15_batchA.csv`。

### 留空（27）

Peng Wang、Guansheng Lv、Yihang Cheng、Fuyuan Zhao、Junlong Gong、
Yue Xi、Sitao Lv（清华）；Girish Pahwa、Chao-Wen Tzeng、
Pei-Ying Chao（台湾高校）；Qiaobo Ma、Fei Tan（澳门大学）；
Zhiang Wang、Liheng Liu、Yuxiao Zhao、Cong Tao、Chenhui Zhou、
Tingting Shi（复旦）；Zhizhan Yang（西南交通大学）；
Jiaxin Liu (UESTC)（电子科技大学）；Ching-Lung Ti（台湾大学）；
Xuan Wu、Tianxin Min、Chi Chung Yip、Chun Loi Wong、Chendi Yu
（港科大）；Lei Li (HIT)（哈尔滨工业大学）。

留空原因：公开页面仅英文著录，或汉字命中为同名他人、无法与图内
机构/方向对应，按口径不猜。典型情形：Girish Pahwa 实验室页仅著录
名「吉里斯」、无姓的通行译名著录，不完整不收；Liheng Liu、Yuxiao
Zhao、Tingting Shi、Lei Li (HIT) 的汉字/同名命中均为医学、材料、
地质等其他领域同名者；Zhiang Wang 追加复旦微电子学院站内角度
复查，仍无可对应汉字。

## 交付与边界

- 只写两个文件：`data/name_zh_expand15_batchA.csv`（列同
  `name_zh.csv`，4 行）与本文件。写前已对全部 `data/name_zh*.csv`
  查重，零重叠。
- 未改主表/graph/site，未 build，未 commit/push。
- 未用 Magpie：汉字须逐页打开公开证据页核实，模型线索不作证据，
  与 expand6–14 相同。
