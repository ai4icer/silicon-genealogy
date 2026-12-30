# 简介扩围 + RFID/RFIC + 顶会顶刊计数批次（2026-12-30）

## 简介扩围（≥2 篇学者高频段）
- 目标池：≥2 篇学者 1,110 人中无简介者 1,027 人，按篇数/度数排序，
  本批覆盖 ≥4 篇段 282 个节点（281 个唯一姓名，Andrea L. Lacaita
  图内双节点），七批（A–G）并行核查，原始表 `data/bios_ge2_batchA–G.csv`。
- 结果：新增简介 281 条（带公开证据 255、graph-only 26，同名无法消歧/
  无可靠公开页者仅写图内信息）；≥2 篇覆盖 83→385/1,110（34.7%）。
- 剩余 725 人（3 篇 198 人、2 篇 527 人）待后续批次续跑，口径同
  docs/bios-batch.md。

## RFID / RFIC 领域
- 标签方案：新增 `rfid`（RFID/无源感知/反向散射）与 `rfic`
  （射频集成电路，`rf` 的显式子集）；`rf` 保留不更名、与 `rfic` 并存，
  搜索 `rf`/`rfic` 互通命中、`RFID` 命中 rfid（站点别名映射）。
- 现有 rf 学者补标（批次 J，依据图内已核 bio/topics/论文标题）：
  rfic 68 人、rfid 3 人（Hao Min 的 rfid 为推断、无字面证据，已剔除）；
  uncertain 151 人不补、明确不补 44 人。原始表
  `data/field_tags_rfic_batchJ.csv`（含判定 basis）。
- 课题组扩边（批次 H/I，整表/学位名单/论文委员会页逐条核措辞）：
  新增师承边 114 条（2,185→2,299）：GT Durgin（RFID）26、
  Stanford Arbabian 31、Princeton Sengupta 11、清华陈文华 10、
  西电 5、电子科大 13、复旦闵昊 1（UHF RFID 读写器硕士论文）、
  UCSD 6、GT Laskar 6/Hua Wang 4/Tentzeris 1。
  同步简介 +24 条、中文名 +32 条、领域标签行 +190。
- 查无整表：UW Joshua R. Smith 无 alumni 整表、MIT 无确证整表组、
  清华杨帆/张志军/李越未定位、复旦 RFICAE 往届页打开失败、
  东南无带导师列整表、Laskar/Rebeiz 余者缺原文（详见 missing-labs）。
- 现标签人数：rfid 33 人、rfic 168 人、rf 463 人。

## 顶会顶刊计数（中性指标）
- 口径：顶会 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/
  ICCAD/DATE/ASP-DAC；顶刊 JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI。
  A-SSCC、ISCAS 为库内大户（入图论文中 98/81 篇），与 ISSCC 等同列
  顶会；TVLSI 列顶刊（器件/系统向，与 TCAD/TED 同档取舍）。
- 数据源：仅图内入图论文 1,275 篇（种子 PLL/VCO 调研库匹配部分，
  其中顶会顶刊 1,245 篇），覆盖学者 3,217 人；人物卡分 venue 列计数
  + 顶会/顶刊拆分 + 一作/末位拆分 + 年份范围，搜索可按 venue 名/
  领域筛选并按计数排序，文本树带 [顶会X/顶刊Y] 短版。
- 非全生涯发表记录、非排名/总分；同名归属以消歧 v1 人物节点为准。
  私人文献库未用作公开计数来源（避免馆藏清单外泄与口径混杂）。
