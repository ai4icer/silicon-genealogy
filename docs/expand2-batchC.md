# 扩批2 批次C 核查日志：Flynn 毕业生 / 邓伟学生整表 / 闵昊 14 候选

日期：2026-12-30。基线 commit `c882e7b`，主表 2,769 边。本批只写批次文件，不改主表、不 commit、不 push。

产出：`data/advisor_edges_expand2_batchC.csv`（6 边）、`data/bios_expand2_batchC.csv`（5 条）、
`data/field_tags_expand2_batchC.csv`（9 条）、`data/name_zh_expand2_batchC.csv`（只有表头：
本批新入边者均无公开中文名证据，不猜汉字）。

纪律：证据均打开页面核措辞；合著、实验室归属、通讯作者、Student Member 身份不作师承证据；
转载源（docslib 学位论文前置页）不作证据、只作线索；争议即隐藏（`Zhao Zhang -> Yue` 本批未触碰）；
同名消歧；与主表零重复（落盘后脚本断言，见文末）。

## 一、Michigan Michael P. Flynn 毕业生：新增 5 边

### 口径修正

上一批（`docs/expand-batchD.md`）记 Flynn 入 15、库内 7→22、自述指导 26 博士、仍差约 4。
本批核到 Michigan 校方 Rackham Distinguished Graduate Mentoring Award 页原文
"Flynn has supervised twenty-six doctoral dissertations."，Flynn 组官网本人页记该奖为 2020 年。
主表 22 边含 2021–2025 年毕业生，因此「26 − 22 ≈ 4」不是同口径差额，早期毕业生缺口实际大于 4。
本批不以凑满 26 为目标，只收有据者。

已试来源：Michigan ECE Alumni in Academia 整页（全文 find `Flynn` 仅 4 处：Taewook Kang、
Lu Jie、Yicai Jiang、Fatih Kocer；Yicai Jiang 为 MSE 2005、Advisors: Michael Flynn and John Hayes，
属硕士共导线索，本批目标为博士毕业生，未再核学位论文，暂不入）；Flynn 组官网 People 页现版
只有在读成员、无 Past Members 整表，上一批日志记录的 Past Members 33 人名单为本批组级归属的
内部依据；Deep Blue 站内搜索 `site:deepblue.lib.umich.edu Flynn dissertation` 只返回 Flynn 任
committee member 的他人论文等无关结果，无可用 Chair 字段整表。

### 入边 5 条（均为 phd、University of Michigan、L1、verified）

1. **Li Li (Michigan) -> Michael P. Flynn, 2012**。WIMS² Horizons 2012 年 7 月通讯
   Doctoral Dissertations 栏原文：`Li Li (May 2012) "Fully Integrated CMOS Phased-Array PLL
   Transmitters" Chair: Michael P. Flynn`。同名消歧：主表已有 `Li Li` 为清华计算机系李漓
   （2004 硕士），与 Michigan 的 Li Li 不是同一人，沿 `Qiang Li (Fudan)` 先例加后缀。
2. **David T. Lin -> Michael P. Flynn, 2012**。同一 WIMS² 通讯原文：`David Lin (March 2012)
   "Flexible Digital-Intensive Wireless Receivers in Nanometer CMOS" Chair: Michael P. Flynn`；
   Michigan ECE 2011 DAC 新闻与论文作者行作 David T. Lin。
3. **Jaehun Jeong -> Michael P. Flynn, 2015**（组级归属，note 明写 Group-level attribution）。
   上一批日志确认其在 Flynn 组 Past Members 名单内；本批补学位证据：Flynn 组官网所载 JSSC 2016
   论文作者简介载 Michigan M.S. 2011、Ph.D. 2015，2015 年加入 Broadcom。docslib 转载学位论文
   前置页显示 Committee Chair 为 Flynn，按纪律不作证据、note 不引用。
4. **Hyo-Gyuem Rhew -> Michael P. Flynn, 2012**（组级归属）。上一批日志确认其在 Past Members
   名单内（作 Ben (Hyo Gyuem) Rhew）；本批补到 Michigan ECE 2012 年事件页载其 Dissertation
   Defense，题名 "Design Techniques for Log Based Closed-loop Neural Stimulation System"，
   日期 2012 年 10 月，姓名作 Ben Hyo Gyuem Rhew；论文作者行作 Hyo-Gyuem Rhew，学生名取后者。
5. **Jeffrey Fredenburg -> Michael P. Flynn, 2015**。上一批暂缓项，本批补两项互证：
   ① Michigan ECE PhD Defenses 2015 页载 `Noise Shaping SAR ADCs / Jeffrey Fredenburg`，
   2015-04-17 Dissertation Defense；② Movellus 团队简介页原文 "He earned his undergraduate and
   graduate degrees from the University of Michigan under excellent guidance of Professor
   Michael P. Flynn."，并明载 B.S.E.、M.S.E.、Ph.D. 均为 Electrical Engineering。
   注意：简介页为 github.io 镜像页（`domparise.github.io/company/`），非 Movellus 官方域名，
   搜索官方页未找到同一措辞，note 已如实标注来源性质并引 ECE 答辩页互证学位/年份。
   学位论文题名页 Chair 明文只见 docslib 转载，不作证据。

### 查过但暂不入边

- **Kyojin Choo**：Michigan ECE 校友页明文其 Advisor 为 David Blaauw（PHD 2018），排除。
- **Dan Shi**：Michigan ECE 2008 答辩页载其 Dissertation Defense（2008-05-15）；Co-Chair
  （Flynn + Jack R. East）与致谢 "my advisor, Dr. Michael P. Flynn" 只见 docslib 转载，
  未找到 Deep Blue 一手页或本人主页 advisor 措辞，暂不入，记为强线索待一手源。
- **Mark A. Ferriss / Jongwoo Lee**：JSSC 简介载 Michigan Ph.D. 2008、ECE 2008 答辩页载答辩、
  与 Flynn 合著；无 Chair/advisor 明文一手源，暂不入（主表已有简介；Jongwoo Lee 另有同名数学家）。
- **Shahrzad Naraghi**：Michigan Ph.D. 2009 学位论文存在（Deep Blue handle `2027.42/64787`），
  直开 PDF 返回 403，未重试；无已打开页面的 Chair 明文，暂不入。
- **Joshua Kang**（Joshua Jaeyoung Kang）：简介载 Michigan Ph.D. 2009、与 Flynn 合著；
  无 advisor 明文，暂不入。
- **Mehmet Batuhan Dayanik、Peter Lawrence Brown**：只有合著与在组线索，未核到 Michigan PhD
  学位授予证据，不入。
- 在读博士生 John Kustin、Evangelos/Vangelis Dikopoulos、Evelyn Ware 等只有 advised by 明文
  但未毕业，不入边。

Flynn 主表已有 22 边 + 本批 5 = 27 边（合并后口径）；与 2020 年「26 篇博士论文」口径不可直接
相减，早期毕业生仍可能有缺口，待 Deep Blue Chair 字段整表或本人 CV 再补。

## 二、清华邓伟 Wei Deng 学生整表再试：新增 0 边

背景：邓伟 2019 年起任职清华（教师页明载），首批博士约 2024–2025 年毕业；主表作为导师 0 边，
作为学生有 `Wei Deng -> Kenichi Okada, phd, Tokyo Institute of Technology, 2012` 1 边。
教师页仅载招生信息「每年招收 4-5 名博士和硕士研究生」，无毕业生名单。

本批已试检索（均无导师明文命中）：

- thurid 指导学位论文：`site:thurid.lib.tsinghua.edu.cn "导师:邓伟"` 无集成电路学院邓伟命中
  （命中为邓东灵、邓俊辉等他人）；`thurid 邓伟 指导学位论文 清华`、`"邓伟" thurid 学者
  集成电路学院 指导学位论文` 均无其指导列表。顺带打开池保勇 thurid 指导列表
  （`scholar/dissertation/653324`）核实：**吴奇修（集成电路学院，博士，2024）导师:池保勇**，
  再次确认吴奇修不入邓伟边。
- CNKI/万方导师字段精确短语：`"导师：邓伟" 清华 集成电路 博士`、`"导师:邓伟" 学位论文
  清华大学`、`"导师 邓伟" 清华 博士学位论文 集成电路学院 2024 OR 2025`、
  `万方 邓伟 导师 清华大学 博士学位论文 射频` 均无学生命中；命中同名者为清华美术学院摄影家
  邓伟、山东大学邓伟侨、复旦公卫邓伟等，已排除。
- 清华新闻：集成电路学院 ISSCC 2023 新闻只称「博士研究生杨宇蒙为论文第一作者，邓伟副教授为
  通讯作者」，同篇吴奇修亦为第一作者、邓伟通讯作者——通讯作者不作师承证据，且吴奇修已证
  导师为池保勇，进一步说明不能以通讯作者推导师。杨宇蒙（Yumeng Yang）仍不入。
- 学生本人主页/简历：`杨宇蒙 清华 博士后 导师 邓伟 教育经历`、`"Yumeng Yang" Tsinghua PhD
  advisor Wei Deng biography`、`张诗伟 清华 邓伟 博士 导师 振荡器` 均无导师措辞
  （杨宇蒙仅见博士后资助名单线索；同名 Yumeng Yang 为上海科技大学自旋电子学教师、NUS 博士，
  不是同一人）。
- 英文检索：`"Wei Deng" Tsinghua "my advisor" OR "supervised by" PhD student` 无有效命中；
  `清华 邓伟 指导 博士 学位论文 导师 集成电路`、`"邓伟教授指导" 清华 博士生 集成电路`、
  `清华 集成电路 优秀博士学位论文 邓伟 指导教师`、`清华集成电路学院 邓伟 课题组 毕业生 博士
  2025` 均只返回教师页、招生目录等。
- 合著学生线索名（仅合著，未核导师，不入边）：Yumeng Yang 杨宇蒙、Shiwei Zhang、Angxiao Yan、
  Bufan Zhu、Ziying Huang、Hongzhuo Liu 等，均为邓伟教师页论文列表作者行。

结论：0 边。邓伟首批毕业生学位论文导师字段尚未公开可查（thurid 无其指导列表），待 thurid/CNKI
收录后或学生本人主页写明导师再补；吴奇修排除理由如上。

## 三、复旦闵昊 14 候选导师明文再试：新增 1 边

14 人名单（`docs/expand-batchE.md`）：Haoyu Jiang、Yuxiao Zhao、Jing Feng、Taotao Wu、
Shaoting Guan、Yu Lu、Wentao Liu、Zihan Wu、Shujiang Ji、Yizhuo Wang、Xianhong Xiu、
Meng Liu、Hanyang Wang、Kuanfeng Tang。上一批已试教师页、RFICAE 团队页、精确短语
「导师：闵昊」等、学位论文/答辩/奖学金名单、AUTO-ID 校友页、候选主页/ORCID、主题反查中文
学位论文，均无明文。本批逐人再试 `"<Name>" 复旦 闵昊 导师`（及学位论文/RFID 变体）、
RFICAE 个人页（`site:rficae.fudan.edu.cn`）、`"导师：闵昊" 复旦 学位论文`。

### 入边 1 条

- **Shujiang Ji -> Hao Min, co-advised, Fudan University, 年份空**。RFICAE 成员个人页
  （`https://rficae.fudan.edu.cn/fe/78/c48264a720504/page.htm`，已打开核措辞）原文：
  "PhD student of the School of Microelectronics, Fudan University (SOMS) in 18, supervised by
  Prof. Min Hao/ Prof. Yan Na, who is mainly engaged in the research and design of low-power
  and high-performance frequency synthesizers during his PhD period." 与严娜（Na Yan）共同指导，
  relation_type 取 co-advised（沿主表 Lei Lu、Zhenyu Yang 先例）；毕业年份无据留空。
  本批范围只收闵昊边，未另加 Ji -> Na Yan 边，合并时可考虑补。Ji 主表已有简介，本批只补
  field_tags（analog、rf）。
- 附带线索（不在 14 候选内，本批未入边）：RFICAE 个人页另有 Tingting Shi「PhD student of
  Fudan University, class of 2014, supervised by Prof. Min Hao and Prof. Yan Na」，供后续批次。

### 仍查无明文 13 人（逐项）

- **Haoyu Jiang**：检索只命中同名他人（农学、机械、统计等）与合著记录，无导师明文。
- **Yuxiao Zhao**：arXiv 稿载 Graduate Student Member、AUTO-ID 实验室归属与复旦邮箱，
  属在读/归属信息，非导师明文；其余为合著与同名他人。
- **Jing Feng**：只命中同名他人与合著（ISCAS 2025 SAR ADC 第一作者），无导师明文。
- **Taotao Wu**：只命中同名他人（UGA 生物力学教师等）与合著，无导师明文。
- **Shaoting Guan**：ISCAS 2024 合著、IEEE CASS 学生旅行奖名单（Student 身份非师承证据），
  无导师明文。
- **Yu Lu**：只命中同名他人与合著，无导师明文。
- **Wentao Liu**：ORCID 载 Fudan Ph.D. Student（集成电路与微纳电子学院）及与闵昊合著，
  无导师字段；其余同名他人。
- **Zihan Wu**：ORCID/合著记录混杂（北大博士等同名合并嫌疑），与闵昊仅合著，无导师明文。
- **Yizhuo Wang**：RFICAE 个人页已打开——载 Fudan 博士 2019-09 至 2024-06、现任职振华风光，
  但全文无导师措辞；论文与闵昊、严娜合著（另有严娜末位作者论文），合著不入边。
  学位类型/年份已确认为博士 2024，待导师明文源。
- **Xianhong Xiu**：ISCAS 2025 合著（作者行含闵昊、于晓华、倪熔华），无导师明文。
- **Meng Liu**：只命中同名他人与合著，无导师明文。
- **Hanyang Wang**：只命中同名他人与合著（Sensors 2025 温度传感器末位闵昊），无导师明文。
- **Kuanfeng Tang**：IEEE RFID 2021–2024 合著与会议程序记录，无导师明文。

`"导师：闵昊" 复旦 学位论文` 只返回博士后招收简章中「导师：闵昊，教授」的课题组介绍
（非学生师承）。上一批单列不入项（王肖 Xiao Wang、何捷 Jie He、殷韵 Yun Yin）本批未扩大范围。

## 校验

落盘后脚本断言：批内边无重复；与主表边按 (student, advisor) 零重叠；bios/field_tags 与主表
去重（Ji 简介主表已有故未重复写，field_tags 为新增）；name_zh 只有表头；四文件表头与主表
对应文件逐字一致；git status 只新增本批 5 文件、主表未改。结果见汇报。
