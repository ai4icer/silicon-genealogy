# 扩批2 批次A — 刘深渊（台大 ECL）硕士整表

只写批次文件，未改主表、未 commit、未 push。产出：
`data/advisor_edges_expand2_batchA.csv` 118 边（ms 117 + co-advised 1）、
`data/name_zh_expand2_batchA.csv` 107 条、`data/bios_expand2_batchA.csv` 106 条、
`data/field_tags_expand2_batchA.csv` 131 条（analog 113/serdes 9/rf 4/adc 2/rfic 2/power 1）。

## 整表枚举与完成度

- 来源：台大 Electronic Circuits Lab Members 页
  （http://cc.ee.ntu.edu.tw/~ecl/Members/Members.htm ，2026-12-30 打开核对；
  Faculty 仅 Professor Shen-Iuan Liu 劉深淵）。Alumni 整表硕士类
  （M.S. + I.M.S.）共 **150 人**（1996-06 至 2026-08；含 I.M.S. 3 人：
  鄧匡復、周士欽、盧盈君，relation_type 按 ms 入、note 明写）。
  在读 PhD Candidate / Master Student 名单未入边。
- 主表已入硕士 15 人不重复：翁子婷、吳昀達、陳尉銘、吳敏萱、錢源承
  （主表作 Yuan Cheng Qian）、周明翰、張舜棋、蘇冠宇、張亦安、陳先哲、
  林元莆、廖崑勛、高健凱、廖可文、陳弘易（主表刘深渊边共 52：博 37/硕 15）。
- 本批新增 **118 边**；暂缓 17 人（见下）。合并后硕士完成度
  (15+118)/150 = **133/150（88.7%）**，余 17 人待罗马名确证。
- 2026 年两名（林冠亨 Aug. 2026、馬世常 July 2026）核查时（2026-12-30）
  已列 Alumni 且毕业年月已过，按毕业校友入边，note 明写。

## 证据构成（118 边）

1. **学位论文库逐条核 25 边**：NTU TDR 打开/检索索引核
   「指導教授/Advisor: 劉深淵(Shen-Iuan Liu)」、学位、出版年 21 边
   （翁丞甫、彭熙凱、黃文祈、趙晏榆、魏世軒、姚允升、呂咏儒、林偉良、
   邱鈺凱、薛文杰、蘇文建、陳聖宗、蔣季寰、魏志旅、簡佑勛、劉其昀、
   李宗翰、古識涵、鄭閎彧、黃謙勳、王宏旭）；NDLTD 索引字段 4 边
   （盧泓諭、陳信樺、張家潤、鄭為全；NDLTD 直开验证码，字段据检索索引，
   note 逐条明写此口径并附 ECL 整表互证）。
   - 年份以论文库为准、与 ECL 表差一年已 note 标注：古識涵 2012/Dec. 2011、
     鄭閎彧 2011/Nov. 2010。
   - 魏志旅 TDR 明示共同指導教授汪重光，故 relation_type=co-advised；
     汪重光罗马名未核，本批不另入其边，合并时可补。
   - 張家潤 NDLTD 索引片段未明示指导教授字段，师承据 ECL 整表，
     note 已明写合并时抽核 NDLTD 原文。
   - 鄭為全 NDLTD 外文名作「Jan, Wei-Chan」，student 名按索引作
     Wei-Chan Jan，姓氏拼写待抽核（note 明写）。
2. **ECL 校友整表证据 93 边**：note 逐条明写整表原文
   （姓名/中文名/学位/毕业年月）及「学位论文指导教授字段未逐条核，
   合并时建议抽核 NTU TDR/NDLTD」，沿上批博士整表先例。
   此类边存在未发现的共同指导可能，抽核时留意。

## 中文名 / 简介 / 标签

- 中文名繁体原样照 ECL 表/TDR 原文，不猜字；新增 107 条
  （其余 11 人主表已有中文名不重复补；呂咏儒中文名 ECL 表空白、据 TDR 补）。
- 简介新增 106 条（12 人主表已有简介不重复补）：论文库已核者写学位论文
  方向中英简介；ECL 整表者只写图内可证信息（台大硕士年份/导师/ECL 校友）
  并标注「未核现职」。本批未确证任何人的现职高校/顶会顶刊活跃身份
  （陳冠宇等同名者众，未无据认领），故无现职型简介。
- 标签按论文方向标 analog/serdes/rf/rfic/adc/power，未一律标 trx；
  ECL 整表未核论文方向者保守只标 analog（刘组为模拟/混合信号实验室），
  抽核论文后可细化。鄭光偉据学位论文题名（导管式 ADC）标 analog;adc，
  其论文检索片段年份（中華民國九十年六月）与 ECL 表 June 2002 差一年，
  年份暂以 ECL 表为准、note 待抽核。

## 同名消歧与姓名规范

- 黎慧玉 ECL 硕士作 Hweiyu Lee，与主表博士边 Hwei-Yu Lee（2011）同一人，
  student 名与主表统一；黃威仁/卓聯洲/吳家欣/張湘輝主表已有博士边，
  本批补硕士边；薛子建主表另有博士边（→Sudhakar Pamarti 2010），
  本批为台大硕士边。
- 薛文杰 ECL 作 Hsueh Roger，TDR 作 Roger Hsueh，按 TDR；
  賈儒林 ECL 作 Ju-lin Chia，规范为 Ju-Lin Chia；
  劉名哲 ECL 作 Mign-Zhe Liu 照录（疑 Ming-Zhe，待抽核）；
  胡思全 ECL 作 Sy-Chuang Hwu，其 IEICE 2007 合著署名作 Sy-Chyuan Hwu，
  以中文名消歧。合著不作师承证据，本批无合著入边。

## 查无 / 暂缓名单（17 人）

ECL 整表英文名栏空白、且 TDR/NDLTD 检索未确证罗马名者暂缓入边
（不自创音译、不以中文名作 student 名；中文名与毕业年月如下，
待论文库原文抽核后补入）：

何立安（2000-06）、楊建銘（2000-06）、陳忠偉（2000-06）、陳偉弘（2000-06）、
黃以舜（2000-06）、康智凱（1999-06）、張仲銘（1999-06）、許峻銘（1999-06）、
魏智汎（1998-06）、張志田（1998-06）、楊祝原（1998-06）、黃盟珠（1997-06）、
魏毅光（1997-06）、張坤智（1997-06）、黃鼎傑（1997-06）、魏大鈞（1996-06）、
林志馮（1996-06）。

同类已解决 3 人：黃謙勳（Chain-Shin Huang，TDR）、張家潤
（Chia-Jun Chang，NDLTD 索引）、鄭為全（Wei-Chan Jan，NDLTD 索引）。

## 校验

- 生成脚本断言：批内边无重复；与主表 `advisor_edges.csv`（2,769 边）
  零重叠；与并行 expand2 其他批次文件（核查时无）零重叠；
  bios/name_zh/field_tags 均剔除主表已有者后落盘且批内无重复。
- 主表未改动，未 commit；git status 仅新增本批 5 文件。
