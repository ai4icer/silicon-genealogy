# 师承边核查日志（第三切片，2026-12-30）

## 结果
- 师承已证实 **224 条**（目标 180，超 44），全部带公开证据 URL，
  每条入边前均打开原文页确认 supervisor/advisor/chair/promotor/导师措辞。
- 分批增量（去重后）：批次A 美国实验室 33、批次B 亚洲实验室 32、
  批次C 欧洲/韩国 32、批次D 52 候选核查新边 16（证实 12/证伪 4/无法证实 28/
  already_verified 8）、批次E 协调者整表 7（Kinget 2、Berkeley 2、HKUST 2、MGP 1）、
  批次F Berkeley/Kinget/Carusone 27、批次G 澳大/Frank Chang 31。
  合并去重 225，剔除争议边 1（下），净 224。
- 导师分布 Top：Martins 25、Luong 18、Yue 15、Kinget 14、Levantino 13、Mak 12、
  Staszewski 11、Hanumolu 11、Hajimiri 8、Razavi 7。

## 争议边处理
- **Zhao Zhang → C. Patrick Yue（原 HKUST 2018）已剔除**：HKUST ICDC 表列其为
  2018 PhD Graduates/Supervisor Yue，但本人简历称 2016 年中科院博士、
  2016–2018 HKUST 博士后，学位性质冲突。按争议即隐藏原则先下线，
  待 HKUST 学位论文记录澄清后再议。
- Chun-Yu Lin → Tsung-Hsien Lin：台大论文库 Advisor 栏原文证实（2022），入边；
  此前同名疑虑已排除。

## 抽检 50 条（随机种子 20261230）
- pass 41 / weak 9 / fail 0。9 条 weak 均为关系措辞明确、仅学位年份在所给
  URL 内未直接锚定（如奖项年/新闻年/答辩公告未确认授学位）或作者名缩写。
- 口径：关系准确率 50/50（100%，≥96% 达标）；年份严格锚定率 41/50（82%），
  weak 条目已在抽检表标注，后续补学位年证据页。
- 逐条判定表：slice3/spot1-result.md、spot2-result.md（工作区存档）。

## 口径与护栏
- 只收公开学术信息；搜索摘要/Wikipedia/仅合著/同实验室不入边。
- 单一导师记 phd，明确双导师记 co-advised（主 phd + 副 co-advised 并存）。
- 文案中性，无负面标签词；不做评价/排名。

## 模型网关 考勤
- main 组 1 次成功：远程模型网关/ai-studio/gemini-4-neon，11,154 token、113.6s，
  产出实验室线索（Kinget/Carusone 等），仅作线索、逐条人工打开页面核实后入边。
- 上轮 504 本轮未复现。
