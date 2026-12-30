# 芯谱二期第二批 A 线核查日志（ADC 专线，2026-12-30）

产出：`data/advisor_edges_phase2b_batchA.csv` **70 条**（phd 35、co-advised 34、
ms 1，全部 L1/verified），与存量 `data/advisor_edges.csv` 796 条按
(student, advisor) 归一化去重交集 **0**（含 co-advised；本批内部亦无重复）。
中文名 `data/name_zh_phase2b_batchA.csv` **4 条**。
领域标签 `data/field_tags_phase2b_batchA.csv` **77 行 / 77 人**
（adc 69 人 + analog-only 8 人；adc 中 63 人为本批入边人物，
另 6 人为存量已确认 ADC 导师 Boris Murmann、Bernhard Boser、
Borivoje Nikolic、Hae-Seung Lee、Pui-In Mak、Rui P. Martins，本批无新边仅补标签）。

口径：单一 Supervisor/Promotor/Chair/Major Advisor 记 `phd`（硕士论文记 `ms`）；
Co-Supervisor、Co-promotor、双 Promotor、Co Advisor 记 `co-advised`（每位导师一条）。
学位年无证据或来源冲突时留空。课题组覆盖的导师其非 ADC 论文学生照常入谱系边，
但只给 `analog` 标签，不凑 adc 标签。

## 覆盖课题组与入边数

| 组 | 证据源 | 整表？ | 入边 |
|---|---|---|---|
| Nan Sun（UT Austin / 清华） | Sun Lab 主页 Graduated / Jointly Supervised 名单 + 作者页教育经历；UTDA PhD Alumni 名单 `co-supervised by Prof. Nan Sun`；UT Austin 学位论文 Supervisor 页 | 组名单（无逐人机构/年份，逐人另核） | 15（phd 8 + co-advised 7） |
| 澳门大学 Chan/Zhu ADC 线 | UM e-bulletin 博士答辩公告 9 份，逐份 `Supervisor:` / `Co-Supervisor:` 字段 | 否，逐份公告 | 18（9 人 × Supervisor phd + Co-Supervisor co-advised） |
| Oregon State Temes/Moon/Mayaram | OSU Final Exam 事件页 `Major Advisor:` / `Co Advisor:`；OSU 学位论文库摘要批准页 + 致谢 `my advisor`；本人 CV `Advisor:`；OSU 工程学院人物故事 `was advised by` | 否，无 Temes alumni 整表，逐条核 | 12（phd 7 + ms 1 + co-advised 4） |
| TU Delft Makinwa | TU Delft EI 个人页 `PhD thesis … / Promotor:`；TU Delft Repository 学位论文委员会页 / 记录页 Promotor 字段 | 否，逐人页 | 11（phd 5 + co-advised 6） |
| TU Delft Serdijn | TU Delft Bioelectronics 个人页 `PhD thesis … / Promotor:`；Repository 记录页 Promotor 字段 | 否，逐人页 | 7（全部 co-advised；John Long 两条存量已有，未重复） |
| Michigan Flynn 补充 | Flynn Research Group `2018 Graduates` 页逐人 `姓名, Ph.D.` + 论文题 | 组毕业生页（单年） | 3（phd） |
| UCLA Pamarti/Markovic | UCLA eScholarship 学位论文 `Professor …, Chair` / `supervised the research` | 否，逐篇论文 | 2（phd） |
| VUB Wambacq 补充 | VUB Research Portal 学位论文记录 `Supervisor: Yves Rolain (Promotor), Piet Wambacq (Co-promotor)` | 否，逐条记录 | 2（phd 1 + co-advised 1） |

合计 15 + 18 + 12 + 11 + 7 + 3 + 2 + 2 = **70**。

## 措辞核对要点

- Nan Sun：主页自述已毕业 26 名博士，名单分 `PhD Students Graduated` 与
  `Jointly Supervised PhD Students Graduated` 两栏；机构与年份逐人以作者页/
  机构页核对（note 内附 URL）。Yunsong Tao 毕业年未见原文，留空。
  Sungjin Hong 年份 UTDA 作 05/2021、Sun Lab 作者页作 2020，冲突故留空，
  关系本身两源一致（co-supervised）照入。Dengquan Li 主页拼作 Denquan，
  作者页简介作 Dengquan，取后者并在 note 标注。存量已有
  Mingtao Zhan → Nan Sun（清华 2024），未重复。
- 澳门：9 份答辩公告导师均为下一代 ADC 导师 Chi Hang Chan / Yan Zhu
  互为 Supervisor 与 Co-Supervisor；Pui In Mak 在其中仅任答辩委员会
  Chair，未据 Chair 入边。学位年取答辩公告年份（2023–2026，含 2026 年
  已公告答辩 2 人）。Mak/Martins 本人作 Supervisor 的近期 ADC 学生
  未核到新整表，Martins CV 整表（至 2019）存量已入，未重复。
- Oregon State：Temes 无公开 alumni 整表（校方简介称指导 100+ 研究生，
  无名单），逐条以 Final Exam 页 / 论文 / CV 核。Kartikeya Mayaram
  取官方事件页全名（非 Karti）。Emanuel Caceres 为 MS 论文，记 `ms`。
- TU Delft：Makinwa 线含精密模拟论文（Witte、Fan、van Vroonhoven 温度传感器）
  入边但只给 analog 标签；Bolatkale、Sehgal、Akter 为明确 ADC 论文。
  K. Bult 全名 Klaas Bult、S. Akter 全名 Md Shakil Akter，均经 TU Delft
  页面核对后入。Serdijn 线 Yongjia Li（Level-Crossing ADC）、Yao Liu
  （Phase Domain ADC）给 adc 标签；Totev（负反馈放大器）、Sawigun
  （纳瓦生物医学模拟）只给 analog。
- Michigan Flynn：2018 届 3 人中 Sunmin Jang（数字波束成形接收机，
  含 CT ΔΣ 调制器与 DAC）、Daniel Weyer（ΔΣ TDC）给 adc 标签；
  Adam Mendrela（神经接口）只给 analog。存量 Flynn 学生 4 人未重复。
- UCLA：任务提示的 Song/Abraham ADC 组未能对应到 UCLA 实际课题组，
  不臆造身份；实际核入 Pamarti（Abhishek Ghosh，宽带 A/D 转换器论文）
  与 Markovic（Rashmi Nanda，含 A/D Converters 章）各 1 条。
  Markovic 姓名形式与存量一致作 Dejan Marko Markovic。
  Razavi（存量 24）/ Abidi（存量 4）无 alumni 整表，本批未补。
- VUB：Julien Ryckaert 全名经 EPFL 讲者简介核对（PhD VUB 2007，
  专长含 analog-to-digital converters）；论文为 UWB 收发机（含 ADC），
  给 adc 标签，Yves Rolain 只给 analog。

## 中文名新增（4）

陶云松（Yunsong Tao）、古明阳（Mingyang Gu）、仲易（Yi Zhong）均出
Sun Lab 中文作者页标题原文；施为（Wei Shi）出本人主页自述
`I am Wei Shi (施为)`。存量已有孙楠、沈林晓、诸嫣等未重复。
其余人物无机构中文页/中文署名证据，不按拼音猜汉字，未填。

## 查过无整表 / 未入及原因

- Stanford Murmann：组 People 页名单最新至 2023 年 12 月，存量 46 条
  已含 Giordano、Nyikayaramba、Qianyun Lu（2023）等最新毕业生，
  无新增可补；postdoc/visiting/Engineer's Degree 条目此前已排除。
- Berkeley Boser（存量 21）/ Nikolic（存量 44）、MIT Hae-Seung Lee
  （存量 21）：已有整表，按任务要求未重复；仅补 adc 标签（Boser/Nikolic/Lee）。
- 复旦：Zhiliang Hong 存量 3 条；未找到带明确导师字段的 alumni 整表/
  答辩公告。媒体文章称某学生师从洪志良学 ADC/DAC，但学位类型/年份与
  机构证据不足，未入。
- 西电：Zhangming Zhu 存量 3 条；团队页成员身份不算导师证据，
  未找到朱张明 alumni 整表。本批 Dengquan Li、Haoyu Zhuang 为西电
  学位、Nan Sun 联合指导，部分覆盖西电 ADC 线。
- 清华：经 Nan Sun 组覆盖（陶云松、古明阳为清华学位）；Baoyong Chi
  存量 5 条（学位论文指导名单）未重复。
- Nan Sun 名单未入：Chaoyang Xing、Zhishuai Zhang、Xing Wang、
  Wenjuan Guo、Xiangxing Yang 仅见头像文件名，无渲染标题与机构证据；
  Yanlong Zhang、Yi Shen 列联合指导但学位机构/年份未核实；
  Deqi Wu 为硕士毕业生，机构/年份未核实；Raghunandan Kolar
  Ranganathan、Manzur Rahman、Abhishek Mukherjee、Zhenkai Xu
  有作者页 UT Austin 博士记录但不在现行毕业名单且未核到导师措辞，未入。
- 澳门未入：Yu Duan（2024，PLL 论文非 ADC）；Zehang Wu（2026，
  Minglei Zhang 指导、Chan 共同指导）仅见搜索摘要未打开核对；
  Liwen Lin / Fei Tan（Mak 指导）为发射机/关键词识别方向，非 ADC，未入本批。
- Oregon State 未入：Yanchao Wang、Runpeng Gao 仅见 preliminary exam；
  Jorge Grilo 仅见助研措辞未明导师；Jyotindra Shakya 毕业未核实；
  Saurabh Saxena 博士学位在 UIUC（Hanumolu 指导），Oregon 仅为研究助理，
  不入 Oregon 学位边；Bohui Xiao MS 论文为 LDO 环形放大器非 ADC，未入。
- TU Delft Makinwa 未入：Bahman Yousefzadeh（2024 温度传感器）、
  Ugur Sonmez（2020 热传感器）、Hui Jiang（2019 桥式读出）三页
  打开时遇 429 限流，未重试、未入；Huajun Zhang（Class-D 音频放大器）、
  Jiawei Xu（EEG 有源电极）ADC 相关性弱，未入；Kamran Souri、
  Mahdi Kashmiri、Saleh Heidary Shalmany promotor 措辞未核实；
  Tianqi Lu 毕业未核实。
- TU Delft Serdijn 未入：Andre Mansano、Mark Stoopman、Gustavo C. Martins
  为 RF 能量收集/无线供电方向，ADC 相关性弱，未入；
  Francesc Varkevisser、Alessandro Urso 毕业未核实。
- Michigan Flynn 未入：Jeffrey Fredenburg（2015，Noise-Shaping SAR ADCs）
  仅镜像站见 `Professor Michael P. Flynn, Chair`，Michigan Deep Blue
  原记录页元数据未渲染 Chair 字段，证据不足未入；
  Yicai Jiang（MSE 2005，Advisors: Michael Flynn and John Hayes）
  为 EE:S 系统方向非 ADC，未入；Past Members 页无学位/导师区分，不据此入边。
- UCLA 未入：Pamarti 其余学生（Sameed Hameed、Farid Shirinfar、
  Nitin Nidhi、Hani Esmaeelzadeh）为接收机/PA-VCO/时钟方向，
  非明确 ADC，未入本批；2026 年硕士论文 2 篇（Jun Sang Lee DAC 校准、
  Samyak Chakrabarty 存算一体）仅见搜索摘要未打开核对，未入。

## 查重结果

脚本按归一化（去音标、小写、去非字母数字）(student, advisor) 比对：
本批 70 条与存量 796 条交集 0，本批内部重复 0；中文名 4 条与存量
`data/name_zh.csv` 无重名；field 标签 77 人无重复行。
入边人物共 71 人全部有标签（adc 63 + analog-only 8），
另 6 名存量 ADC 导师仅补 adc 标签。
