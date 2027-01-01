# 通讯作者替代来源验证 Expand56

日期：2027-01-02。基线 HEAD e08fb30。本批只写本文，不写
`data/corresponding_expand56.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0 与
TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文 pmcid 1/40、
Semantic Scholar 无字段、OpenCitations 0、OpenAIRE 元数据 0/40
与全文实例上限 4/40、fatcat 元数据 0/40 与存档全文 0/40、
HAL 0/40、BASE API 需 IP 注册被拒、出版方脚注已入图 152 篇）。
Dimensions 申请待提交，本批未碰。

## 选源过程（CORE 429 硬停，改验 INSPIRE-HEP）

首选 **CORE（`api.core.ac.uk/v3/search/works`）**：此前仅
Expand53 有 1 个探针、未做样本验证。本批以固定种子样本
（见下）顺序低频查询（间隔 10 秒）：第 1 篇
`10.1109/tbcas.2026.3752447` 精确命中，记录作者对象只有
`name`、全记录无 correspond/email/contact 键，
`downloadUrl` 为空、`sourceFulltextUrls` 0 条、
`fullText` 仅 35 字符（非正文）、`contributors` 为空，
即该篇元数据与全文两条路线均无通讯标记；第 2 篇
`totalHits=0` 未收录；第 3 篇返回 **429**
（`x-ratelimit-limit: 10`、剩余 0、retry-after 约 10 分钟后，
与并行任务共享出口配额），按口径硬停不绕、未重试。
CORE 样本因此只完成 2/40，不据此报覆盖率；待配额窗口
恢复后可按同一样本补完（种子与顺序见下，续查从第 3 篇起）。

候选探针另有 2 个、均 1 个请求即判定不可用、未绕过：
IEEE Xplore DOI 落地页返回 202 空响应（机器人挑战，
出版社落地页路线对本库主体 IEEE 不可达）；dblp 搜索 API
返回机器人拦截页（Anubis），无法取结构化记录。

本批完成样本验证的主源：**INSPIRE-HEP**
（`inspirehep.net/api/literature`，免 key）。理由：它是
独立于已验来源的学科文献库，支持按 DOI 精确检索
（`q=doi:<doi>`），作者对象带结构化字段（姓名/机构/标识符），
理论上可核通讯标记填充；Expand54 候选评估时只指出其
收录范围以高能物理为主、未做样本，本批实测其对本库的
实际覆盖与标记情况。

## 方法

- 样本：`data/papers_extra.csv` 中 DOI 非空的 7,273 篇里以
  固定种子 `random.Random(56)` 随机抽 40 篇。样本年份字段
  2021–2026 年（2021 年 5 篇、2022 年 8 篇、2023 年 3 篇、
  2024 年 5 篇、2025 年 10 篇、2026 年 9 篇），18 个 venue，
  以 JSSC（9）/TCAS-II（4）/ISSCC（3）/VLSI（3）/TED（3）/
  ISCAS（3）为主。CORE 与 INSPIRE 用同一样本、同顺序。
- INSPIRE 逐篇顺序低频请求（间隔 2 秒，共 40 个）：
  `q=doi:"<doi>"`（实际语法 `doi:<doi>`）、
  `fields=titles,authors,dois,publication_info`，只认返回
  记录 `dois[].value` 与样本 DOI 精确一致（大小写不敏感）
  者；命中者记录作者对象键集与通讯标记。403/429 硬停
  不绕（本批未触发，40/40 均为 200）。
- 请求数合计：INSPIRE 样本 40 + CORE 样本 3（2 次 200、
  1 次 429）+ IEEE 落地页探针 1 + dblp 探针 1 +
  INSPIRE 字段探针 1（`authors.corresponding_author:true`
  检索返回 total 0，该字段不可按此语法检索，未作证据）。
  原始记录在私有工作目录（未入仓）。

## 结果：INSPIRE 收录 2/40，通讯标记 0/40，未过门

- 收录覆盖：DOI 精确命中 **2/40（5%）**，均为量子计算
  交叉题材——VLSI 2026
  `10.1109/vlsitechnologyandcir65830.2026.11577344`
  （Cryo-CMOS DAC for spin qubits）与 ICCAD 2024
  `10.1145/3676536.3676819`（silicon-based quantum
  computing layout synthesis）；其余 38 篇 `total=0`。
  2 篇命中证明查询语法有效，低覆盖是收录范围所致
  （高能物理/量子信息交叉），非查询错误。
- 通讯字段：2 篇命中记录共 14 位作者，作者对象键集为
  `affiliations/first_name/full_name/
  full_name_unicode_normalized/ids/last_name/
  raw_affiliations/recid/record/uuid`，无通讯标记键，
  通讯作者覆盖 **0/40（0%）**；即便收录的 2 篇也无标记
  可用。
- 准确性：样本与 `data/corresponding*.csv` 脚注真值
  （154 篇）重叠 0 篇，可比对 0 篇，**准确性未验**。
  覆盖 5% 且标记 0% 未过门，不写
  `data/corresponding_expand56.csv`，不批量。

## 距 80% 判据的差距

- 当前带标记 152/8,498（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,799 篇，差约 78.2 个百分点、约 6,647 篇。
- INSPIRE 对本库样本收录仅 5% 且无通讯标记，不能补齐
  缺口；CORE 样本因 429 只完成 2/40（第 1 篇命中但无标记
  无全文、第 2 篇未收录），是目前唯一未验完的聚合源，
  后续轮次可在配额恢复后按种子 56 样本从第 3 篇续查补完，
  或靠 Dimensions 获批后样本验证、逐篇脚注核实，
  不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
