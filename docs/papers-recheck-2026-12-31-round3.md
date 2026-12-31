# 论文逐 DOI 复核续跑（2026-12-31，第三轮）

本轮只写本文件，未改主表/graph/site，未 git 提交。不一致只记录、不改主表（本轮无不一致）。

## 清单口径核对

- 旧池：`docs/papers-recheck-pool6.md` 记剩余 804 篇；本轮按清单实盘重建队列复核口径：旧池剩余表（`docs/papers-pool3-recheck.md`，243 条）自 pool6 续核点第 88 条 10.1109/cicc53496.2022.9772864 起 156 条 + pool3-A 待补 64 + pool3-D 待补 122 + pool4-A 待补 226 + pool4-B 待补 244，去重 812 条，其中 4 条不在主表（同 round2 记录，无需复核），**主表内实际待核 808 篇**。与 804 的差 4 篇即 pool5 文件已指出的 round2 计数口径差（称已核 14 篇、起止描述对应剩余表前 10 条），本轮以实盘 808 为准。
- 第五圈：pool5 三批清单待核 643 条（184+335+124），其中在主表 636 篇（7 条不在主表）。第六圈：pool6 三批待核 196 条（0+151+45），全部在主表。本轮开始前三池主表内待核合计 808+636+196 = **1,640 篇**。
- 本轮取旧池队列前 300 篇为目标（旧池剩余表续段 156 + pool3-A 64 + pool3-D 前 80）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，带 mailto polite-pool 参数（ai4icer@users.noreply.github.com，User-Agent 同步含 mailto），顺序请求、未并行，请求间隔 1.5 秒。对照基准 `data/papers_extra.csv` 主表同 DOI 行，核对：标题归一化（去 HTML/LaTeX 命令/标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 按 A-SSCC/ESSCIRC（含 ESSERC）/TCAS-I/II/OJ-SSCS/SSCL 等长名优先规则映射）、年份（Crossref published-print，无则 published/published-online/issued）、作者人数与顺序（姓氏+名首字母逐位比对，中间名展开/缩写等表面差不算不一致）。

## 结果

- 本轮计划 300 篇，已核 **169 篇**，一致 **169 篇**，不一致 **0 篇**。已核构成：旧池剩余表续段 156 篇 + pool3-A 13 篇（pool3-D 未及开核）。
- 429 情况：**1 次**。第 170 篇 10.1109/esserc62670.2024.10719549 返回 HTTP 429，按任务要求立即硬停、未重试、未换端点、未降速续跑。
- 不一致清单：无。已核部分无需剔除或修正。
- 表面差异：34 篇有标题/作者名表面差（HTML 标签、中间名展开/缩写等，归一化后一致，不算不一致），明细见文末。
- 剩余待核：旧池 808−169 = **639 篇**（下轮自 10.1109/esserc62670.2024.10719549 续核，其后 pool3-A 余 51 + pool3-D 122 + pool4-A 226 + pool4-B 244）；加第五圈 636 + 第六圈 196，三池合计剩余 **1,471 篇**。

## 已核 DOI 清单

| # | 批 | 年 | venue（主表） | DOI | 作者数 | 判定 |
|---|---|---|---|---|---|---|
| 1 | 旧池 | 2022 | CICC | [10.1109/cicc53496.2022.9772864](https://doi.org/10.1109/cicc53496.2022.9772864) | 4 | 一致 |
| 2 | 旧池 | 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911347](https://doi.org/10.1109/esscirc55480.2022.9911347) | 4 | 一致 |
| 3 | 旧池 | 2022 | ISCAS | [10.1109/iscas48785.2022.9937296](https://doi.org/10.1109/iscas48785.2022.9937296) | 7 | 一致 |
| 4 | 旧池 | 2022 | ISCAS | [10.1109/iscas48785.2022.9937254](https://doi.org/10.1109/iscas48785.2022.9937254) | 8 | 一致 |
| 5 | 旧池 | 2022 | ISCAS | [10.1109/iscas48785.2022.9937288](https://doi.org/10.1109/iscas48785.2022.9937288) | 6 | 一致 |
| 6 | 旧池 | 2022 | ISCAS | [10.1109/iscas48785.2022.9937261](https://doi.org/10.1109/iscas48785.2022.9937261) | 4 | 一致 |
| 7 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731552](https://doi.org/10.1109/isscc42614.2022.9731552) | 7 | 一致 |
| 8 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731637](https://doi.org/10.1109/isscc42614.2022.9731637) | 10 | 一致 |
| 9 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731651](https://doi.org/10.1109/isscc42614.2022.9731651) | 2 | 一致 |
| 10 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731769](https://doi.org/10.1109/isscc42614.2022.9731769) | 4 | 一致 |
| 11 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731629](https://doi.org/10.1109/isscc42614.2022.9731629) | 14 | 一致 |
| 12 | 旧池 | 2022 | JSSC | [10.1109/jssc.2022.3211828](https://doi.org/10.1109/jssc.2022.3211828) | 7 | 一致 |
| 13 | 旧池 | 2022 | JSSC | [10.1109/jssc.2022.3202814](https://doi.org/10.1109/jssc.2022.3202814) | 10 | 一致 |
| 14 | 旧池 | 2022 | JSSC | [10.1109/jssc.2022.3149526](https://doi.org/10.1109/jssc.2022.3149526) | 3 | 一致 |
| 15 | 旧池 | 2022 | JSSC | [10.1109/jssc.2021.3135481](https://doi.org/10.1109/jssc.2021.3135481) | 7 | 一致 |
| 16 | 旧池 | 2022 | JSSC | [10.1109/jssc.2021.3107428](https://doi.org/10.1109/jssc.2021.3107428) | 8 | 一致 |
| 17 | 旧池 | 2022 | JSSC | [10.1109/jssc.2021.3101665](https://doi.org/10.1109/jssc.2021.3101665) | 3 | 一致 |
| 18 | 旧池 | 2022 | JSSC | [10.1109/jssc.2022.3146720](https://doi.org/10.1109/jssc.2022.3146720) | 8 | 一致 |
| 19 | 旧池 | 2022 | RFIC | [10.1109/rfic54546.2022.9863134](https://doi.org/10.1109/rfic54546.2022.9863134) | 5 | 一致 |
| 20 | 旧池 | 2022 | RFIC | [10.1109/rfic54546.2022.9863121](https://doi.org/10.1109/rfic54546.2022.9863121) | 4 | 一致 |
| 21 | 旧池 | 2022 | RFIC | [10.1109/rfic54546.2022.9863208](https://doi.org/10.1109/rfic54546.2022.9863208) | 5 | 一致 |
| 22 | 旧池 | 2022 | RFIC | [10.1109/rfic54546.2022.9863124](https://doi.org/10.1109/rfic54546.2022.9863124) | 4 | 一致 |
| 23 | 旧池 | 2022 | RFIC | [10.1109/rfic54546.2022.9863084](https://doi.org/10.1109/rfic54546.2022.9863084) | 4 | 一致 |
| 24 | 旧池 | 2022 | TCAS-I | [10.1109/tcsi.2022.3174292](https://doi.org/10.1109/tcsi.2022.3174292) | 7 | 一致 |
| 25 | 旧池 | 2022 | TCAS-I | [10.1109/tcsi.2022.3150408](https://doi.org/10.1109/tcsi.2022.3150408) | 6 | 一致 |
| 26 | 旧池 | 2022 | TCAS-I | [10.1109/tcsi.2022.3201016](https://doi.org/10.1109/tcsi.2022.3201016) | 10 | 一致 |
| 27 | 旧池 | 2022 | TCAS-I | [10.1109/tcsi.2022.3177283](https://doi.org/10.1109/tcsi.2022.3177283) | 4 | 一致 |
| 28 | 旧池 | 2022 | TCAS-II | [10.1109/tcsii.2022.3184762](https://doi.org/10.1109/tcsii.2022.3184762) | 5 | 一致 |
| 29 | 旧池 | 2022 | TCAS-II | [10.1109/tcsii.2021.3093571](https://doi.org/10.1109/tcsii.2021.3093571) | 7 | 一致 |
| 30 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2022.3186311](https://doi.org/10.1109/tmtt.2022.3186311) | 7 | 一致 |
| 31 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2021.3112163](https://doi.org/10.1109/tmtt.2021.3112163) | 6 | 一致 |
| 32 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2021.3131199](https://doi.org/10.1109/tmtt.2021.3131199) | 6 | 一致 |
| 33 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2021.3125326](https://doi.org/10.1109/tmtt.2021.3125326) | 8 | 一致 |
| 34 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2022.3205930](https://doi.org/10.1109/tmtt.2022.3205930) | 5 | 一致 |
| 35 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2022.3162867](https://doi.org/10.1109/tmtt.2022.3162867) | 5 | 一致 |
| 36 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2022.3154756](https://doi.org/10.1109/tmtt.2022.3154756) | 4 | 一致 |
| 37 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2022.3149538](https://doi.org/10.1109/tmtt.2022.3149538) | 4 | 一致 |
| 38 | 旧池 | 2022 | TMTT | [10.1109/tmtt.2022.3159244](https://doi.org/10.1109/tmtt.2022.3159244) | 9 | 一致 |
| 39 | 旧池 | 2022 | TVLSI | [10.1109/tvlsi.2022.3151383](https://doi.org/10.1109/tvlsi.2022.3151383) | 8 | 一致 |
| 40 | 旧池 | 2021 | A-SSCC | [10.1109/a-sscc53895.2021.9634822](https://doi.org/10.1109/a-sscc53895.2021.9634822) | 5 | 一致 |
| 41 | 旧池 | 2021 | CICC | [10.1109/cicc51472.2021.9431534](https://doi.org/10.1109/cicc51472.2021.9431534) | 3 | 一致 |
| 42 | 旧池 | 2021 | ESSCIRC | [10.1109/esscirc53450.2021.9567743](https://doi.org/10.1109/esscirc53450.2021.9567743) | 5 | 一致 |
| 43 | 旧池 | 2021 | ISCAS | [10.1109/iscas51556.2021.9401089](https://doi.org/10.1109/iscas51556.2021.9401089) | 5 | 一致 |
| 44 | 旧池 | 2021 | ISCAS | [10.1109/iscas51556.2021.9401056](https://doi.org/10.1109/iscas51556.2021.9401056) | 3 | 一致 |
| 45 | 旧池 | 2021 | ISSCC | [10.1109/isscc42613.2021.9365858](https://doi.org/10.1109/isscc42613.2021.9365858) | 6 | 一致 |
| 46 | 旧池 | 2021 | ISSCC | [10.1109/isscc42613.2021.9365830](https://doi.org/10.1109/isscc42613.2021.9365830) | 3 | 一致 |
| 47 | 旧池 | 2021 | ISSCC | [10.1109/isscc42613.2021.9365970](https://doi.org/10.1109/isscc42613.2021.9365970) | 3 | 一致 |
| 48 | 旧池 | 2021 | JSSC | [10.1109/jssc.2020.3045046](https://doi.org/10.1109/jssc.2020.3045046) | 4 | 一致 |
| 49 | 旧池 | 2021 | JSSC | [10.1109/jssc.2021.3078485](https://doi.org/10.1109/jssc.2021.3078485) | 2 | 一致 |
| 50 | 旧池 | 2021 | JSSC | [10.1109/jssc.2021.3085571](https://doi.org/10.1109/jssc.2021.3085571) | 10 | 一致 |
| 51 | 旧池 | 2021 | JSSC | [10.1109/jssc.2021.3070800](https://doi.org/10.1109/jssc.2021.3070800) | 2 | 一致 |
| 52 | 旧池 | 2021 | JSSC | [10.1109/jssc.2020.3038882](https://doi.org/10.1109/jssc.2020.3038882) | 5 | 一致 |
| 53 | 旧池 | 2021 | JSSC | [10.1109/jssc.2021.3078322](https://doi.org/10.1109/jssc.2021.3078322) | 3 | 一致 |
| 54 | 旧池 | 2021 | RFIC | [10.1109/rfic51843.2021.9490472](https://doi.org/10.1109/rfic51843.2021.9490472) | 6 | 一致 |
| 55 | 旧池 | 2021 | RFIC | [10.1109/rfic51843.2021.9490490](https://doi.org/10.1109/rfic51843.2021.9490490) | 5 | 一致 |
| 56 | 旧池 | 2021 | RFIC | [10.1109/rfic51843.2021.9490455](https://doi.org/10.1109/rfic51843.2021.9490455) | 7 | 一致 |
| 57 | 旧池 | 2021 | RFIC | [10.1109/rfic51843.2021.9490442](https://doi.org/10.1109/rfic51843.2021.9490442) | 5 | 一致 |
| 58 | 旧池 | 2021 | TCAS-I | [10.1109/tcsi.2020.3037295](https://doi.org/10.1109/tcsi.2020.3037295) | 8 | 一致 |
| 59 | 旧池 | 2021 | TCAS-I | [10.1109/tcsi.2021.3072591](https://doi.org/10.1109/tcsi.2021.3072591) | 5 | 一致 |
| 60 | 旧池 | 2021 | TCAS-II | [10.1109/tcsii.2020.3047726](https://doi.org/10.1109/tcsii.2020.3047726) | 8 | 一致 |
| 61 | 旧池 | 2021 | TCAS-II | [10.1109/tcsii.2021.3053309](https://doi.org/10.1109/tcsii.2021.3053309) | 6 | 一致 |
| 62 | 旧池 | 2021 | TCAS-II | [10.1109/tcsii.2020.3031877](https://doi.org/10.1109/tcsii.2020.3031877) | 8 | 一致 |
| 63 | 旧池 | 2021 | TCAS-II | [10.1109/tcsii.2020.3037808](https://doi.org/10.1109/tcsii.2020.3037808) | 5 | 一致 |
| 64 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3076184](https://doi.org/10.1109/tmtt.2021.3076184) | 4 | 一致 |
| 65 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3069858](https://doi.org/10.1109/tmtt.2021.3069858) | 6 | 一致 |
| 66 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3057390](https://doi.org/10.1109/tmtt.2021.3057390) | 8 | 一致 |
| 67 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3067034](https://doi.org/10.1109/tmtt.2021.3067034) | 5 | 一致 |
| 68 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3057393](https://doi.org/10.1109/tmtt.2021.3057393) | 6 | 一致 |
| 69 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3074583](https://doi.org/10.1109/tmtt.2021.3074583) | 7 | 一致 |
| 70 | 旧池 | 2021 | TMTT | [10.1109/tmtt.2021.3092342](https://doi.org/10.1109/tmtt.2021.3092342) | 7 | 一致 |
| 71 | 旧池 | 2021 | TVLSI | [10.1109/tvlsi.2020.3046016](https://doi.org/10.1109/tvlsi.2020.3046016) | 6 | 一致 |
| 72 | 旧池 | 2025 | TMTT | [10.1109/tmtt.2025.3592277](https://doi.org/10.1109/tmtt.2025.3592277) | 4 | 一致 |
| 73 | 旧池 | 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11075175](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075175) | 19 | 一致 |
| 74 | 旧池 | 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11074823](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074823) | 33 | 一致 |
| 75 | 旧池 | 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11074869](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074869) | 13 | 一致 |
| 76 | 旧池 | 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11074812](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074812) | 16 | 一致 |
| 77 | 旧池 | 2024 | A-SSCC | [10.1109/a-sscc60305.2024.10848567](https://doi.org/10.1109/a-sscc60305.2024.10848567) | 6 | 一致 |
| 78 | 旧池 | 2024 | A-SSCC | [10.1109/a-sscc60305.2024.10848583](https://doi.org/10.1109/a-sscc60305.2024.10848583) | 10 | 一致 |
| 79 | 旧池 | 2024 | ISCAS | [10.1109/iscas58744.2024.10558040](https://doi.org/10.1109/iscas58744.2024.10558040) | 6 | 一致 |
| 80 | 旧池 | 2024 | ISCAS | [10.1109/iscas58744.2024.10558031](https://doi.org/10.1109/iscas58744.2024.10558031) | 6 | 一致 |
| 81 | 旧池 | 2024 | ISSCC | [10.1109/isscc49657.2024.10454289](https://doi.org/10.1109/isscc49657.2024.10454289) | 9 | 一致 |
| 82 | 旧池 | 2024 | ISSCC | [10.1109/isscc49657.2024.10454273](https://doi.org/10.1109/isscc49657.2024.10454273) | 19 | 一致 |
| 83 | 旧池 | 2024 | JSSC | [10.1109/jssc.2023.3322134](https://doi.org/10.1109/jssc.2023.3322134) | 3 | 一致 |
| 84 | 旧池 | 2024 | JSSC | [10.1109/jssc.2023.3308562](https://doi.org/10.1109/jssc.2023.3308562) | 12 | 一致 |
| 85 | 旧池 | 2024 | JSSC | [10.1109/jssc.2024.3353067](https://doi.org/10.1109/jssc.2024.3353067) | 16 | 一致 |
| 86 | 旧池 | 2024 | JSSC | [10.1109/jssc.2023.3349002](https://doi.org/10.1109/jssc.2023.3349002) | 16 | 一致 |
| 87 | 旧池 | 2024 | JSSC | [10.1109/jssc.2024.3368281](https://doi.org/10.1109/jssc.2024.3368281) | 3 | 一致 |
| 88 | 旧池 | 2024 | RFIC | [10.1109/rfic61187.2024.10599980](https://doi.org/10.1109/rfic61187.2024.10599980) | 4 | 一致 |
| 89 | 旧池 | 2024 | RFIC | [10.1109/rfic61187.2024.10600001](https://doi.org/10.1109/rfic61187.2024.10600001) | 4 | 一致 |
| 90 | 旧池 | 2024 | TCAS-I | [10.1109/tcsi.2024.3365862](https://doi.org/10.1109/tcsi.2024.3365862) | 5 | 一致 |
| 91 | 旧池 | 2024 | TCAS-I | [10.1109/tcsi.2024.3424880](https://doi.org/10.1109/tcsi.2024.3424880) | 3 | 一致 |
| 92 | 旧池 | 2024 | TCAS-I | [10.1109/tcsi.2024.3371969](https://doi.org/10.1109/tcsi.2024.3371969) | 7 | 一致 |
| 93 | 旧池 | 2024 | TED | [10.1109/ted.2024.3412866](https://doi.org/10.1109/ted.2024.3412866) | 4 | 一致 |
| 94 | 旧池 | 2024 | VLSI | [10.1109/vlsitechnologyandcir46783.2024.10631537](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631537) | 11 | 一致 |
| 95 | 旧池 | 2024 | VLSI | [10.1109/vlsitechnologyandcir46783.2024.10631501](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631501) | 10 | 一致 |
| 96 | 旧池 | 2024 | VLSI | [10.1109/vlsitechnologyandcir46783.2024.10631487](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631487) | 18 | 一致 |
| 97 | 旧池 | 2023 | CICC | [10.1109/cicc57935.2023.10121264](https://doi.org/10.1109/cicc57935.2023.10121264) | 3 | 一致 |
| 98 | 旧池 | 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268811](https://doi.org/10.1109/esscirc59616.2023.10268811) | 3 | 一致 |
| 99 | 旧池 | 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268767](https://doi.org/10.1109/esscirc59616.2023.10268767) | 6 | 一致 |
| 100 | 旧池 | 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268721](https://doi.org/10.1109/esscirc59616.2023.10268721) | 6 | 一致 |
| 101 | 旧池 | 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268688](https://doi.org/10.1109/esscirc59616.2023.10268688) | 8 | 一致 |
| 102 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067602](https://doi.org/10.1109/isscc42615.2023.10067602) | 6 | 一致 |
| 103 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067451](https://doi.org/10.1109/isscc42615.2023.10067451) | 25 | 一致 |
| 104 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067713](https://doi.org/10.1109/isscc42615.2023.10067713) | 3 | 一致 |
| 105 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067283](https://doi.org/10.1109/isscc42615.2023.10067283) | 6 | 一致 |
| 106 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067719](https://doi.org/10.1109/isscc42615.2023.10067719) | 11 | 一致 |
| 107 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067351](https://doi.org/10.1109/isscc42615.2023.10067351) | 10 | 一致 |
| 108 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067629](https://doi.org/10.1109/isscc42615.2023.10067629) | 18 | 一致 |
| 109 | 旧池 | 2023 | ISSCC | [10.1109/isscc42615.2023.10067737](https://doi.org/10.1109/isscc42615.2023.10067737) | 3 | 一致 |
| 110 | 旧池 | 2023 | JSSC | [10.1109/jssc.2022.3227139](https://doi.org/10.1109/jssc.2022.3227139) | 9 | 一致 |
| 111 | 旧池 | 2023 | JSSC | [10.1109/jssc.2023.3272829](https://doi.org/10.1109/jssc.2023.3272829) | 9 | 一致 |
| 112 | 旧池 | 2023 | JSSC | [10.1109/jssc.2022.3232137](https://doi.org/10.1109/jssc.2022.3232137) | 18 | 一致 |
| 113 | 旧池 | 2023 | JSSC | [10.1109/jssc.2023.3312535](https://doi.org/10.1109/jssc.2023.3312535) | 20 | 一致 |
| 114 | 旧池 | 2023 | TCAS-I | [10.1109/tcsi.2022.3211177](https://doi.org/10.1109/tcsi.2022.3211177) | 4 | 一致 |
| 115 | 旧池 | 2023 | TCAS-II | [10.1109/tcsii.2023.3277838](https://doi.org/10.1109/tcsii.2023.3277838) | 4 | 一致 |
| 116 | 旧池 | 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185338](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185338) | 5 | 一致 |
| 117 | 旧池 | 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185370](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185370) | 9 | 一致 |
| 118 | 旧池 | 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185423](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185423) | 15 | 一致 |
| 119 | 旧池 | 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185368](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185368) | 16 | 一致 |
| 120 | 旧池 | 2022 | A-SSCC | [10.1109/a-sscc56115.2022.9980814](https://doi.org/10.1109/a-sscc56115.2022.9980814) | 7 | 一致 |
| 121 | 旧池 | 2022 | CICC | [10.1109/cicc53496.2022.9772812](https://doi.org/10.1109/cicc53496.2022.9772812) | 5 | 一致 |
| 122 | 旧池 | 2022 | CICC | [10.1109/cicc53496.2022.9772819](https://doi.org/10.1109/cicc53496.2022.9772819) | 9 | 一致 |
| 123 | 旧池 | 2022 | CICC | [10.1109/cicc53496.2022.9772857](https://doi.org/10.1109/cicc53496.2022.9772857) | 4 | 一致 |
| 124 | 旧池 | 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911503](https://doi.org/10.1109/esscirc55480.2022.9911503) | 4 | 一致 |
| 125 | 旧池 | 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911339](https://doi.org/10.1109/esscirc55480.2022.9911339) | 5 | 一致 |
| 126 | 旧池 | 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911328](https://doi.org/10.1109/esscirc55480.2022.9911328) | 5 | 一致 |
| 127 | 旧池 | 2022 | ISCAS | [10.1109/iscas48785.2022.9937854](https://doi.org/10.1109/iscas48785.2022.9937854) | 4 | 一致 |
| 128 | 旧池 | 2022 | ISCAS | [10.1109/iscas48785.2022.9937809](https://doi.org/10.1109/iscas48785.2022.9937809) | 7 | 一致 |
| 129 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731557](https://doi.org/10.1109/isscc42614.2022.9731557) | 12 | 一致 |
| 130 | 旧池 | 2022 | ISSCC | [10.1109/isscc42614.2022.9731713](https://doi.org/10.1109/isscc42614.2022.9731713) | 5 | 一致 |
| 131 | 旧池 | 2022 | JSSC | [10.1109/jssc.2022.3179166](https://doi.org/10.1109/jssc.2022.3179166) | 16 | 一致 |
| 132 | 旧池 | 2022 | JSSC | [10.1109/jssc.2021.3096190](https://doi.org/10.1109/jssc.2021.3096190) | 18 | 一致 |
| 133 | 旧池 | 2022 | JSSC | [10.1109/jssc.2021.3134486](https://doi.org/10.1109/jssc.2021.3134486) | 5 | 一致 |
| 134 | 旧池 | 2022 | RFIC | [10.1109/rfic54546.2022.9863148](https://doi.org/10.1109/rfic54546.2022.9863148) | 13 | 一致 |
| 135 | 旧池 | 2022 | TCAS-I | [10.1109/tcsi.2021.3122984](https://doi.org/10.1109/tcsi.2021.3122984) | 5 | 一致 |
| 136 | 旧池 | 2022 | TCAS-I | [10.1109/tcsi.2022.3146788](https://doi.org/10.1109/tcsi.2022.3146788) | 6 | 一致 |
| 137 | 旧池 | 2022 | TCAS-II | [10.1109/tcsii.2022.3182217](https://doi.org/10.1109/tcsii.2022.3182217) | 10 | 一致 |
| 138 | 旧池 | 2022 | TCAS-II | [10.1109/tcsii.2022.3161063](https://doi.org/10.1109/tcsii.2022.3161063) | 3 | 一致 |
| 139 | 旧池 | 2022 | VLSI | [10.1109/vlsitechnologyandcir46769.2022.9830286](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830286) | 8 | 一致 |
| 140 | 旧池 | 2022 | VLSI | [10.1109/vlsitechnologyandcir46769.2022.9830274](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830274) | 18 | 一致 |
| 141 | 旧池 | 2021 | ASP-DAC | [10.1145/3394885.3431650](https://doi.org/10.1145/3394885.3431650) | 5 | 一致 |
| 142 | 旧池 | 2021 | ASP-DAC | [10.1145/3394885.3431645](https://doi.org/10.1145/3394885.3431645) | 6 | 一致 |
| 143 | 旧池 | 2021 | ASP-DAC | [10.1145/3394885.3431653](https://doi.org/10.1145/3394885.3431653) | 6 | 一致 |
| 144 | 旧池 | 2021 | ASP-DAC | [10.1145/3394885.3431648](https://doi.org/10.1145/3394885.3431648) | 4 | 一致 |
| 145 | 旧池 | 2021 | CICC | [10.1109/cicc51472.2021.9431565](https://doi.org/10.1109/cicc51472.2021.9431565) | 5 | 一致 |
| 146 | 旧池 | 2021 | ESSCIRC | [10.1109/esscirc53450.2021.9567781](https://doi.org/10.1109/esscirc53450.2021.9567781) | 12 | 一致 |
| 147 | 旧池 | 2021 | ESSCIRC | [10.1109/esscirc53450.2021.9567838](https://doi.org/10.1109/esscirc53450.2021.9567838) | 5 | 一致 |
| 148 | 旧池 | 2021 | ISSCC | [10.1109/isscc42613.2021.9365968](https://doi.org/10.1109/isscc42613.2021.9365968) | 13 | 一致 |
| 149 | 旧池 | 2021 | ISSCC | [10.1109/isscc42613.2021.9365956](https://doi.org/10.1109/isscc42613.2021.9365956) | 7 | 一致 |
| 150 | 旧池 | 2021 | JSSC | [10.1109/jssc.2021.3098495](https://doi.org/10.1109/jssc.2021.3098495) | 8 | 一致 |
| 151 | 旧池 | 2021 | JSSC | [10.1109/jssc.2020.3045258](https://doi.org/10.1109/jssc.2020.3045258) | 25 | 一致 |
| 152 | 旧池 | 2021 | TCAS-I | [10.1109/tcsi.2020.3033540](https://doi.org/10.1109/tcsi.2020.3033540) | 12 | 一致 |
| 153 | 旧池 | 2021 | TCAS-I | [10.1109/tcsi.2021.3090567](https://doi.org/10.1109/tcsi.2021.3090567) | 4 | 一致 |
| 154 | 旧池 | 2021 | TCAS-I | [10.1109/tcsi.2020.3043466](https://doi.org/10.1109/tcsi.2020.3043466) | 4 | 一致 |
| 155 | 旧池 | 2021 | TCAS-II | [10.1109/tcsii.2020.3032149](https://doi.org/10.1109/tcsii.2020.3032149) | 5 | 一致 |
| 156 | 旧池 | 2021 | VLSI | [10.23919/vlsicircuits52068.2021.9492496](https://doi.org/10.23919/vlsicircuits52068.2021.9492496) | 22 | 一致 |
| 157 | pool3-A | 2026 | ESSCIRC | [10.1109/esserc71398.2026.11782136](https://doi.org/10.1109/esserc71398.2026.11782136) | 3 | 一致 |
| 158 | pool3-A | 2026 | ISCAS | [10.1109/iscas66217.2026.11562211](https://doi.org/10.1109/iscas66217.2026.11562211) | 3 | 一致 |
| 159 | pool3-A | 2026 | ISCAS | [10.1109/iscas66217.2026.11563056](https://doi.org/10.1109/iscas66217.2026.11563056) | 2 | 一致 |
| 160 | pool3-A | 2026 | JSSC | [10.1109/jssc.2025.3615160](https://doi.org/10.1109/jssc.2025.3615160) | 5 | 一致 |
| 161 | pool3-A | 2026 | JSSC | [10.1109/jssc.2026.3753535](https://doi.org/10.1109/jssc.2026.3753535) | 4 | 一致 |
| 162 | pool3-A | 2026 | TCAS-II | [10.1109/tcsii.2026.3750276](https://doi.org/10.1109/tcsii.2026.3750276) | 3 | 一致 |
| 163 | pool3-A | 2026 | TMTT | [10.1109/tmtt.2026.3718851](https://doi.org/10.1109/tmtt.2026.3718851) | 4 | 一致 |
| 164 | pool3-A | 2026 | VLSI | [10.1109/vlsitechnologyandcir65830.2026.11577651](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577651) | 8 | 一致 |
| 165 | pool3-A | 2025 | ESSCIRC | [10.1109/esserc66193.2025.11214013](https://doi.org/10.1109/esserc66193.2025.11214013) | 2 | 一致 |
| 166 | pool3-A | 2025 | ISSCC | [10.1109/isscc49661.2025.10904780](https://doi.org/10.1109/isscc49661.2025.10904780) | 6 | 一致 |
| 167 | pool3-A | 2025 | JSSC | [10.1109/jssc.2025.3611139](https://doi.org/10.1109/jssc.2025.3611139) | 7 | 一致 |
| 168 | pool3-A | 2025 | TCAS-I | [10.1109/tcsi.2025.3525619](https://doi.org/10.1109/tcsi.2025.3525619) | 2 | 一致 |
| 169 | pool3-A | 2024 | ESSCIRC | [10.1109/esserc62670.2024.10719409](https://doi.org/10.1109/esserc62670.2024.10719409) | 4 | 一致 |

## 表面差异明细（不算不一致）

- 10.1109/isscc42614.2022.9731552：title surface
- 10.1109/rfic54546.2022.9863134：title surface
- 10.1109/tcsi.2022.3174292：title surface
- 10.1109/tcsii.2022.3184762：title surface
- 10.1109/tmtt.2021.3125326：title surface
- 10.1109/jssc.2021.3085571：author surface Adam Y. Wang vs Adam Wang
- 10.1109/tmtt.2021.3069858：title surface
- 10.23919/vlsitechnologyandcir65189.2025.11075175：author surface Ahmed E. AbdelRahman vs Ahmed Abdelrahman；author surface Mohamed Osama Selim vs Mohamed O. Selim；author surface Mohamed Badr Younis vs Mohamed B. Younis；author surface Mohamed Saad Aly vs Mohamed S. Aly
- 10.1109/a-sscc60305.2024.10848567：title surface
- 10.1109/jssc.2023.3308562：title surface；author surface Ashbir Aviat Fadila vs Ashibir Aviat Fadila
- 10.1109/rfic61187.2024.10600001：title surface
- 10.1109/esscirc59616.2023.10268688：author surface Mostafa Gamal Ahmed vs Mostafa G. Ahmed；author surface Pavan Kumar Hanumolu vs Pavan K. Hanumolu
- 10.1109/isscc42615.2023.10067602：author surface Mostafa Gamal Ahmed vs Mostafa G. Ahmed
- 10.1109/isscc42615.2023.10067713：title surface
- 10.1109/isscc42615.2023.10067283：title surface
- 10.1109/isscc42615.2023.10067719：author surface Simone Mattia Dartizio vs Simone M. Dartizio
- 10.1109/isscc42615.2023.10067351：author surface Simone Mattia Dartizio vs Simone M. Dartizio
- 10.1109/isscc42615.2023.10067629：author surface Ashbir Aviat Fadila vs Ashibir Aviat Fadila
- 10.1109/jssc.2022.3227139：title surface；author surface Ahmed E. AbdelRahman vs Ahmed Abdelrahman
- 10.1109/jssc.2023.3312535：title surface；author surface Ashbir Aviat Fadila vs Ashibir Aviat Fadila
- 10.1109/tcsi.2022.3211177：author surface Simone Mattia Dartizio vs Simone M. Dartizio
- 10.23919/vlsitechnologyandcir57934.2023.10185338：title surface
- 10.23919/vlsitechnologyandcir57934.2023.10185370：author surface Andrea L. Lacaita vs Andrea Lacaita
- 10.1109/cicc53496.2022.9772819：author surface Ahmed E. AbdelRahman vs Ahmed Abdelrahman
- 10.1109/isscc42614.2022.9731713：title surface
- 10.1109/jssc.2021.3096190：title surface
- 10.1109/jssc.2021.3134486：author surface Andrea Leonardo Lacaita vs Andrea L. Lacaita
- 10.1109/rfic54546.2022.9863148：author surface Ashbir Aviat Fadila vs Ashbir Fadila
- 10.1145/3394885.3431645：author surface Korkut Kaan Tokgoz vs Korkut K. Tokgoz
- 10.1109/cicc51472.2021.9431565：title surface
- 10.1109/esscirc53450.2021.9567781：title surface
- 10.1109/isscc42613.2021.9365956：title surface
- 10.1109/tcsi.2020.3033540：title surface
- 10.1109/isscc49661.2025.10904780：title surface；author surface Dante G. Muratore vs Dante Gabriel Muratore
