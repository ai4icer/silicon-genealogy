# 芯谱 C 批待复核论文补核日志（papers-pool2-recheckC）

日期：2026-12-30。仓库 commit f994438。本轮只写本文件，未改任何 CSV/graph/site，未 commit/push。

## 范围与方法

- 解析 `docs/papers-pool-batchC.md` 入选清单：196 篇，✓ 54 篇、待补 142 篇（与原文口径一致）。
- 142 篇待补 DOI 与 `data/papers_extra.csv`（629 行、DOI 唯一 629）对照：全部在主表、无重复、无缺失。清单表与主表标题/venue/年份仅 1 处排版差（10.1109/jssc.2026.3721929 清单作「Fractional- N」、主表作「Fractional-N」）。
- 按清单顺序逐 DOI 查 `api.crossref.org/works/{doi}`，顺序请求、间隔 2.2 秒；核对主表该行标题/venue/年份/作者顺序。标题比对先归一化（去 HTML 标签、大小写、连字符与标点、µ→u），Fractional-N/Class-F/连字符/大小写等排版差异不算不一致；venue 将 Crossref container-title 按批次 C 归一规则（A-SSCC 优先、VLSI 认 Technology and Circuits）映射后与主表规范名比对；年份与 Crossref published 年比对；作者比对人数、顺序（姓氏序列+名首字母），批次 C 已记录的作者名归一（中间名展开等）不算不一致。
- 背景：STATE 记协调者合并时已补核 31 篇但清单未标记哪 31 篇，本轮对 142 篇从头顺序补核，不区分重叠。

## 结果

- 待补总数：142 篇。
- 本轮已核：57 篇（清单顺序前 57 篇；年份 2026 年 38、2025 年 19；venue JSSC 20、VLSI 7、CICC 6、ISSCC 5、RFIC 4、ISCAS 3、TCAS-I 3、TMTT 3、ASP-DAC 3、TCAS-II 2、A-SSCC 1），全部 HTTP 200。
- 一致：57/57。标题归一化后逐字一致 57/57；venue 一致 57/57；年份与 Crossref published 年一致 57/57；作者人数与顺序一致 57/57。
- 不一致清单：无（0 篇）。无需剔除或修正。
- 作者名表面差异共 15 处，全部为批次 C 文档已记录的归一（Mostafa G. Ahmed→Mostafa Gamal Ahmed 5 处、Pavan K. Hanumolu→Pavan Kumar Hanumolu 2 处、Simone M. Dartizio→Simone Mattia Dartizio 2 处、Mohamed Younis→Mohamed Badr Younis、Mohamed Selim→Mohamed Osama Selim、Mohamed Aly→Mohamed Saad Aly、Ahmed Abdelrahman→Ahmed E. AbdelRahman、Mahmoud Khalil→Mahmoud A. Khalil、Carrel de Gomez→Carrel da Gomez 各 1 处），顺序与人数无变化，不算不一致。Crossref 部分作者 family 字段含中间名（如「Kumar Hanumolu」「Osama Selim」），系注册库字段切分差异，非顺序差异。

## 429 阻断与剩余

- 第 58 篇（10.1109/tmtt.2025.3592277）请求返回 HTTP 429，按规则硬停，未重试、未换源。
- 剩余未核：85 篇（含 429 的第 58 篇），清单见下。注：协调者此前补核的 31 篇未标记，若其中部分落在这 85 篇内，真实待补数小于 85，无法从现有记录区分；下轮限流解除后按本清单顺序续核即可，已核 57 篇不必重核。

### 剩余 85 篇（清单顺序，年/venue/DOI）

| 年 | venue | DOI |
|---|---|---|
| 2025 | TMTT | [10.1109/tmtt.2025.3592277](https://doi.org/10.1109/tmtt.2025.3592277) |
| 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11075175](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075175) |
| 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11074823](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074823) |
| 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11074869](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074869) |
| 2025 | VLSI | [10.23919/vlsitechnologyandcir65189.2025.11074812](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074812) |
| 2024 | A-SSCC | [10.1109/a-sscc60305.2024.10848567](https://doi.org/10.1109/a-sscc60305.2024.10848567) |
| 2024 | A-SSCC | [10.1109/a-sscc60305.2024.10848583](https://doi.org/10.1109/a-sscc60305.2024.10848583) |
| 2024 | ISCAS | [10.1109/iscas58744.2024.10558040](https://doi.org/10.1109/iscas58744.2024.10558040) |
| 2024 | ISCAS | [10.1109/iscas58744.2024.10558031](https://doi.org/10.1109/iscas58744.2024.10558031) |
| 2024 | ISSCC | [10.1109/isscc49657.2024.10454289](https://doi.org/10.1109/isscc49657.2024.10454289) |
| 2024 | ISSCC | [10.1109/isscc49657.2024.10454273](https://doi.org/10.1109/isscc49657.2024.10454273) |
| 2024 | JSSC | [10.1109/jssc.2023.3322134](https://doi.org/10.1109/jssc.2023.3322134) |
| 2024 | JSSC | [10.1109/jssc.2023.3308562](https://doi.org/10.1109/jssc.2023.3308562) |
| 2024 | JSSC | [10.1109/jssc.2024.3353067](https://doi.org/10.1109/jssc.2024.3353067) |
| 2024 | JSSC | [10.1109/jssc.2023.3349002](https://doi.org/10.1109/jssc.2023.3349002) |
| 2024 | JSSC | [10.1109/jssc.2024.3368281](https://doi.org/10.1109/jssc.2024.3368281) |
| 2024 | RFIC | [10.1109/rfic61187.2024.10599980](https://doi.org/10.1109/rfic61187.2024.10599980) |
| 2024 | RFIC | [10.1109/rfic61187.2024.10600001](https://doi.org/10.1109/rfic61187.2024.10600001) |
| 2024 | TCAS-I | [10.1109/tcsi.2024.3365862](https://doi.org/10.1109/tcsi.2024.3365862) |
| 2024 | TCAS-I | [10.1109/tcsi.2024.3424880](https://doi.org/10.1109/tcsi.2024.3424880) |
| 2024 | TCAS-I | [10.1109/tcsi.2024.3371969](https://doi.org/10.1109/tcsi.2024.3371969) |
| 2024 | TED | [10.1109/ted.2024.3412866](https://doi.org/10.1109/ted.2024.3412866) |
| 2024 | VLSI | [10.1109/vlsitechnologyandcir46783.2024.10631537](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631537) |
| 2024 | VLSI | [10.1109/vlsitechnologyandcir46783.2024.10631501](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631501) |
| 2024 | VLSI | [10.1109/vlsitechnologyandcir46783.2024.10631487](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631487) |
| 2023 | CICC | [10.1109/cicc57935.2023.10121264](https://doi.org/10.1109/cicc57935.2023.10121264) |
| 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268811](https://doi.org/10.1109/esscirc59616.2023.10268811) |
| 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268767](https://doi.org/10.1109/esscirc59616.2023.10268767) |
| 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268721](https://doi.org/10.1109/esscirc59616.2023.10268721) |
| 2023 | ESSCIRC | [10.1109/esscirc59616.2023.10268688](https://doi.org/10.1109/esscirc59616.2023.10268688) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067602](https://doi.org/10.1109/isscc42615.2023.10067602) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067451](https://doi.org/10.1109/isscc42615.2023.10067451) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067713](https://doi.org/10.1109/isscc42615.2023.10067713) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067283](https://doi.org/10.1109/isscc42615.2023.10067283) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067719](https://doi.org/10.1109/isscc42615.2023.10067719) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067351](https://doi.org/10.1109/isscc42615.2023.10067351) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067629](https://doi.org/10.1109/isscc42615.2023.10067629) |
| 2023 | ISSCC | [10.1109/isscc42615.2023.10067737](https://doi.org/10.1109/isscc42615.2023.10067737) |
| 2023 | JSSC | [10.1109/jssc.2022.3227139](https://doi.org/10.1109/jssc.2022.3227139) |
| 2023 | JSSC | [10.1109/jssc.2023.3272829](https://doi.org/10.1109/jssc.2023.3272829) |
| 2023 | JSSC | [10.1109/jssc.2022.3232137](https://doi.org/10.1109/jssc.2022.3232137) |
| 2023 | JSSC | [10.1109/jssc.2023.3312535](https://doi.org/10.1109/jssc.2023.3312535) |
| 2023 | TCAS-I | [10.1109/tcsi.2022.3211177](https://doi.org/10.1109/tcsi.2022.3211177) |
| 2023 | TCAS-II | [10.1109/tcsii.2023.3277838](https://doi.org/10.1109/tcsii.2023.3277838) |
| 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185338](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185338) |
| 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185370](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185370) |
| 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185423](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185423) |
| 2023 | VLSI | [10.23919/vlsitechnologyandcir57934.2023.10185368](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185368) |
| 2022 | A-SSCC | [10.1109/a-sscc56115.2022.9980814](https://doi.org/10.1109/a-sscc56115.2022.9980814) |
| 2022 | CICC | [10.1109/cicc53496.2022.9772812](https://doi.org/10.1109/cicc53496.2022.9772812) |
| 2022 | CICC | [10.1109/cicc53496.2022.9772819](https://doi.org/10.1109/cicc53496.2022.9772819) |
| 2022 | CICC | [10.1109/cicc53496.2022.9772857](https://doi.org/10.1109/cicc53496.2022.9772857) |
| 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911503](https://doi.org/10.1109/esscirc55480.2022.9911503) |
| 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911339](https://doi.org/10.1109/esscirc55480.2022.9911339) |
| 2022 | ESSCIRC | [10.1109/esscirc55480.2022.9911328](https://doi.org/10.1109/esscirc55480.2022.9911328) |
| 2022 | ISCAS | [10.1109/iscas48785.2022.9937854](https://doi.org/10.1109/iscas48785.2022.9937854) |
| 2022 | ISCAS | [10.1109/iscas48785.2022.9937809](https://doi.org/10.1109/iscas48785.2022.9937809) |
| 2022 | ISSCC | [10.1109/isscc42614.2022.9731557](https://doi.org/10.1109/isscc42614.2022.9731557) |
| 2022 | ISSCC | [10.1109/isscc42614.2022.9731713](https://doi.org/10.1109/isscc42614.2022.9731713) |
| 2022 | JSSC | [10.1109/jssc.2022.3179166](https://doi.org/10.1109/jssc.2022.3179166) |
| 2022 | JSSC | [10.1109/jssc.2021.3096190](https://doi.org/10.1109/jssc.2021.3096190) |
| 2022 | JSSC | [10.1109/jssc.2021.3134486](https://doi.org/10.1109/jssc.2021.3134486) |
| 2022 | RFIC | [10.1109/rfic54546.2022.9863148](https://doi.org/10.1109/rfic54546.2022.9863148) |
| 2022 | TCAS-I | [10.1109/tcsi.2021.3122984](https://doi.org/10.1109/tcsi.2021.3122984) |
| 2022 | TCAS-I | [10.1109/tcsi.2022.3146788](https://doi.org/10.1109/tcsi.2022.3146788) |
| 2022 | TCAS-II | [10.1109/tcsii.2022.3182217](https://doi.org/10.1109/tcsii.2022.3182217) |
| 2022 | TCAS-II | [10.1109/tcsii.2022.3161063](https://doi.org/10.1109/tcsii.2022.3161063) |
| 2022 | VLSI | [10.1109/vlsitechnologyandcir46769.2022.9830286](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830286) |
| 2022 | VLSI | [10.1109/vlsitechnologyandcir46769.2022.9830274](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830274) |
| 2021 | ASP-DAC | [10.1145/3394885.3431650](https://doi.org/10.1145/3394885.3431650) |
| 2021 | ASP-DAC | [10.1145/3394885.3431645](https://doi.org/10.1145/3394885.3431645) |
| 2021 | ASP-DAC | [10.1145/3394885.3431653](https://doi.org/10.1145/3394885.3431653) |
| 2021 | ASP-DAC | [10.1145/3394885.3431648](https://doi.org/10.1145/3394885.3431648) |
| 2021 | CICC | [10.1109/cicc51472.2021.9431565](https://doi.org/10.1109/cicc51472.2021.9431565) |
| 2021 | ESSCIRC | [10.1109/esscirc53450.2021.9567781](https://doi.org/10.1109/esscirc53450.2021.9567781) |
| 2021 | ESSCIRC | [10.1109/esscirc53450.2021.9567838](https://doi.org/10.1109/esscirc53450.2021.9567838) |
| 2021 | ISSCC | [10.1109/isscc42613.2021.9365968](https://doi.org/10.1109/isscc42613.2021.9365968) |
| 2021 | ISSCC | [10.1109/isscc42613.2021.9365956](https://doi.org/10.1109/isscc42613.2021.9365956) |
| 2021 | JSSC | [10.1109/jssc.2021.3098495](https://doi.org/10.1109/jssc.2021.3098495) |
| 2021 | JSSC | [10.1109/jssc.2020.3045258](https://doi.org/10.1109/jssc.2020.3045258) |
| 2021 | TCAS-I | [10.1109/tcsi.2020.3033540](https://doi.org/10.1109/tcsi.2020.3033540) |
| 2021 | TCAS-I | [10.1109/tcsi.2021.3090567](https://doi.org/10.1109/tcsi.2021.3090567) |
| 2021 | TCAS-I | [10.1109/tcsi.2020.3043466](https://doi.org/10.1109/tcsi.2020.3043466) |
| 2021 | TCAS-II | [10.1109/tcsii.2020.3032149](https://doi.org/10.1109/tcsii.2020.3032149) |
| 2021 | VLSI | [10.23919/vlsicircuits52068.2021.9492496](https://doi.org/10.23919/vlsicircuits52068.2021.9492496) |

### 本轮已核一致 57 篇 DOI

- 10.1109/cicc65509.2026.11509515
- 10.1109/cicc65509.2026.11509620
- 10.1109/cicc65509.2026.11509475
- 10.1109/cicc65509.2026.11509599
- 10.1109/cicc65509.2026.11509607
- 10.1109/cicc65509.2026.11509576
- 10.1109/iscas66217.2026.11562289
- 10.1109/isscc49663.2026.11409004
- 10.1109/jssc.2026.3665184
- 10.1109/jssc.2026.3765868
- 10.1109/jssc.2026.3653449
- 10.1109/jssc.2026.3657367
- 10.1109/jssc.2025.3607917
- 10.1109/jssc.2026.3695546
- 10.1109/jssc.2026.3695362
- 10.1109/jssc.2026.3721929
- 10.1109/jssc.2026.3681940
- 10.1109/jssc.2026.3677432
- 10.1109/jssc.2026.3763543
- 10.1109/jssc.2025.3641547
- 10.1109/jssc.2026.3759135
- 10.1109/rfic70222.2026.11602305
- 10.1109/rfic70222.2026.11602204
- 10.1109/rfic70222.2026.11602346
- 10.1109/tcsi.2026.3704009
- 10.1109/tcsi.2026.3657294
- 10.1109/tcsi.2026.3652827
- 10.1109/tcsii.2025.3632634
- 10.1109/tmtt.2025.3619939
- 10.1109/tmtt.2025.3625564
- 10.1109/tmtt.2026.3748505
- 10.1109/vlsitechnologyandcir65830.2026.11577332
- 10.1109/vlsitechnologyandcir65830.2026.11577364
- 10.1109/vlsitechnologyandcir65830.2026.11577644
- 10.1109/vlsitechnologyandcir65830.2026.11577481
- 10.1109/vlsitechnologyandcir65830.2026.11577235
- 10.1109/vlsitechnologyandcir65830.2026.11577400
- 10.1109/vlsitechnologyandcir65830.2026.11577405
- 10.1109/a-sscc67472.2025.11349426
- 10.1145/3658617.3698483
- 10.1145/3658617.3698488
- 10.1145/3658617.3698487
- 10.1109/iscas56072.2025.11043907
- 10.1109/iscas56072.2025.11043220
- 10.1109/isscc49661.2025.10904607
- 10.1109/isscc49661.2025.10904741
- 10.1109/isscc49661.2025.10904710
- 10.1109/isscc49661.2025.10904639
- 10.1109/jssc.2025.3569172
- 10.1109/jssc.2024.3515640
- 10.1109/jssc.2025.3577051
- 10.1109/jssc.2024.3433026
- 10.1109/jssc.2024.3523474
- 10.1109/jssc.2024.3442013
- 10.1109/jssc.2025.3611233
- 10.1109/rfic61188.2025.11082890
- 10.1109/tcsii.2024.3503771
