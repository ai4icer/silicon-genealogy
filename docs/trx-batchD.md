# TRX 批次 D：现有学者补标 + 有线 TRX/SerDes 补强（2026-12-30）

只写批次文件，未合并、未推送。基线 commit `3e6139b`（5,317 学者 /
2,305 师承边 / 简介 1,280 条）。主表 `data/field_tags.csv` 此前无
`trx` 标签（rf 309、rfic 166、serdes 90、rfid 46 等）。

## 1. 现有学者 TRX 补标：217 人

产出 `data/field_tags_trx_batchD.csv`（`name,field`，仅 trx 行，
217 行，无重复）。

扫描方法：对 `data/bios.csv` 1,280 条简介（中英双语）以
收发机/transceiver、接收机/receiver、发射机/transmitter、
BLE/蓝牙、Wi-Fi/WLAN、蜂窝/cellular/LTE/5G、毫米波/mm-wave、
无线收发/无线通信、SerDes/有线通信/高速链路/片间通信/光收发
等关键词召回，强关键词并集 376 人；另补查 `field_suggest` 含
serdes 但未命中关键词者。逐条按简介证据判定，217 人入标
（其中 205 人来自关键词召回，12 人来自 serdes 建议补查：
Ali Sheikholeslami、Hongtao Xu、Saurabh Saxena、
Deog-Kyoon Jeong、Sim, JY、Daniel J. Friedman、Long Kong、
M. Schmatz、Ralph Mason、Samuel Palermo、Byungsub Kim、
Francesco Svelto）。同人异名节点（Levantino 三式、Craninckx/
Svelto/Pellerano/Enz/Horowitz/Long 各两式等）按图内节点逐个
标，与既有 rfic 补标口径一致。

### 判定边界（主力产出为 TRX 才标）

标：

- 简介明确以无线/有线/光收发机、接收机、发射机、无线电
  （含软件定义/认知无线电、短距无线电）为研究/设计对象；
- BLE/Wi-Fi/蜂窝/UWB 等标准的收发机/接收机/发射机/射频芯片
  设计（含全数字极化发射机、ADPLL 直接调制发射机等发射架构
  本身为代表方向者）；
- 毫米波/太赫兹通信收发机、相控阵收发芯片、收发前端
  （transceiver front-end、接收前端）；
- SerDes、有线收发、高速链路/串行接口、片间通信、光收发机/
  光链路、高速数据通信电路的设计与研究；
- 以无线通信电路/系统/芯片为明确方向的 RF/毫米波集成电路
  研究（如「面向无线通信的射频/毫米波集成电路与系统」）。

不标（慎标/排除）：

- 纯 PLL/VCO/频率综合为收发机供本振/调制者——简介代表方向
  是锁相环、收发机只是应用语境。如 Taeho Seong（无线收发机
  频率合成器）、Seojin Choi（面向 4G/5G/毫米波收发机的频率
  综合器）、Hanli Liu（蓝牙收发机本振与调制器）、
  Rotem Banin/Li Lin/A. Ravi/Lei Chen（收发机频率合成）、
  Depeng Sun/Chethan Rao/Socrates D. Vamvakos（SerDes 用
  PLL）、Kwanseo Park（面向串行发射机的 PLL）。
- 纯 PA/LNA/天线/滤波器/器件单模块。如 Songcheol Hong
  （RF CMOS 功放）、Alan W. L. Ng（3G/4G/5G 功放模组）、
  Ronghong Jin（超宽带天线）、Mina Rais-Zadeh（RF MEMS
  器件）、Richard C. Ruby（FBAR 滤波器与射频前端）。
- 数据转换器为接收机/5G 服务者。如 Michael P. Flynn
  （面向 5G 的 Sigma-Delta 调制器）、Yan Zhu（毫米波 ADC）。
- 雷达-only 收发机（FMCW/汽车雷达啁啾发生器）不标，雷达与
  通信收发并列者标。如排除 Zipeng Chen、Shufu Wang、
  Wei Zheng、Kai Tang（雷达收发机+PLL 啁啾）；标 Haikun Jia
  （毫米波收发阵列+高速串行接口）、Bodhisatwa Sadhu
  （60 GHz CMOS 收发机+5G 相控阵）。
- RFID 标签/读写器归 `rfid`，不重复标 trx；兼做无线收发者
  标。如排除 Chen Jun、Xi Tan（RFID 读写器）；标 Zhihua Wang
  （低功耗无线收发机）、Hao Min（无线通信射频芯片）、
  Guangjun Wen（无线通信射频集成电路与系统）。
- 无线电能传输、超声唤醒/植入、MRI 接收机、天线/电磁理论、
  编码理论不标。如 Hoi Lee、Al-Thaddeus Avestruz（无线电能）、
  Angad Rekhi（超声唤醒接收机）、Lianbo Wu（MRI 接收机）、
  Mitchell D. Trott（编码与信息理论）。
- 简介只有泛称（「无线应用」「毫米波集成电路」）而无收发/
  通信系统指向者不标。如 Piet Wambacq（面向无线应用的
  RF/毫米波 IC）、Gabriel Rebeiz（毫米波 RFIC、相控阵与
  天线，简介未提收发机）、Ali Hajimiri（毫米波/太赫兹 IC、
  功放与雷达）。
- 两个边界个案：Mike Shuo-Wei Chen 的主表简介只写数据转换器/
  时钟/功放，未提收发机，按「按简介证据」本批不标（其 USC
  组页写 wireless/wireline transceiver designs，待简介更新后
  再标）；Junyan Ren 简介写射频/数模混合与毫米波/太赫兹 IC，
  未提以太网 PHY/SerDes，本批不标（其早期千兆以太网物理层
  工作见下节学生论文）。

## 2. 有线 TRX/SerDes 组补边：新增 7 条

产出 `data/advisor_edges_trx_batchD.csv`（表头同主表，7 行，
已与主表 2,305 条查重，无重复）、`data/bios_trx_batchD.csv`
（7 条，`field_suggest` 均为 `trx;serdes`）、
`data/name_zh_trx_batchD.csv`（1 条）。边证据均为公开页措辞，
合著不推断，中文名不猜（仅吴新华有论文封面原名）。

各组核查结果：

- Toronto Carusone（主表已有 35 条，ISL People 整表已收）：
  整表外新增 2 条。Richard Barrie（M.A.Sc. 2024，DesignCon
  幻灯片列其为 ISL 的 M.A.Sc. candidate，页脚 PI 为
  Carusone；作者简介确认 2024 年硕士）；Durand
  Jarrett-Amor（IEEE Toronto 简介明写博士研究「under the
  supervision of Professor Anthony Chan Carusone」，有线通信
  方向，年份未公布留空）。Ming Yang（多伦多 Ph.D. 2024、
  ISL 成员）因与图内清华杨明（Ming Yang）同名、姓名键会
  误合并，本批不入边，待消歧机制处理；ISL 表内 B.A.Sc./
  M.Eng.（Sabrina Liao、Michael Georgas、Denis Daly、
  Xunjun Mo）按既有口径不入。
- Toronto Sheikholeslami（主表已有 8 条，无 alumni 整表）：
  新增 3 条。Wahid Rahman（本人 CV 明写 M.A.Sc. 2017、
  Advisor: Prof. Ali Sheikholeslami，28 Gb/s 有线接收机）；
  Danny Yoo（硕士 2018，高速波特率 CDR 论文）与
  Ravi Shivnaraine（硕士 2012，bang-bang CDR）据多伦多
  TSpace 学位论文记录聚合页（academicancestry.org）的
  supervised 名单入边——TSpace 原记录抓取返回 403，
  evidence_url 指向聚合页并在 evidence_note 中注明，
  合并时如需更强证据可再核 TSpace 原文。Hui William Song
  （MRAM 方向）非 SerDes，本批不入。
- USC Mike Chen（主表已有 11 条，组页 Alumni 整表已收）：
  新增 1 条。Mostafa Ayesh（组页 Alumni 列名、M.Sc. USC
  2022；USC 官方 presenter 页明写 Advisor: Mike Chen、
  Expected Graduation: Spring 2024；博士完成年份无公开页
  确认，degree_year 留空）。在读博士生（Maysara Hamada 等
  6 人）不入边。
- 复旦任俊彦（主表已有 4 条，无课题组整表）：新增 1 条。
  Xinhua Wu 吴新华（硕士 2005，论文封面指导教师任俊彦教授，
  1000Base-T 判决反馈译码器，千兆以太网物理层接收端；
  证据为论文镜像页，evidence_note 已注明）。周军（2007 级
  硕士，指导老师任俊彦/叶凡，MB-OFDM UWB，复旦科技简报
  明写）因图内已有同名 Jun Zhou 节点（2015 A-SSCC 弛豫
  振荡器作者，疑为他人）、姓名键会误合并，本批不入边，
  待消歧。CNKI 博士论文库检索仅命中已入边的程龙、陆雯青、
  陈诚，无新增博士边。

## 3. 数字汇总

- trx 补标：217 人（新标签，主表此前 0 人）。
- 新增师承边：7 条（Carusone 2、Sheikholeslami 3、
  Mike Chen 1、任俊彦 1；phd 2、ms 5）。
- 新增简介：7 条（与新边学生一一对应）。
- 新增中文名：1 条（吴新华，native，论文封面原名）。
- 因同名消歧暂缓：Ming Yang（Toronto）、Jun Zhou（复旦周军）
  各 1 条，证据已记于上，待姓名消歧机制。
