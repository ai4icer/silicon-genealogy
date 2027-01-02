# 机构归属扩围 Expand65（增量表待主线集成）

日期：2027-01-02。基线 98824f1（Expand64 集成后）：机构归属覆盖
1,606/23,740（6.8%，277 个机构；来源 bio 1,139、
affiliation 422、audit 42、bio-generic 3）。本轮产出确证增量表
`data/institutions_expand65.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 实测（小批样本 40 位学者）

无可用 OpenAlex key（key 待注册），本轮实测无 key 公开 API：
按 pool67 出现顺序取前 40 位未覆盖、且姓名在 graph 中精确唯一
匹配的作者（涉及 9 篇论文 DOI），间隔约 1.2 秒低频逐 DOI 查
`api.openalex.org/works/doi:{doi}` 的 authorships。结果：
9/9 请求返回 200、无 429、无需 key 拒绝；40/40 位学者作者位序
与 pool67 作者表一致、机构非空（非空率 100%）。响应头
`x-ratelimit-limit: 1000`、`x-ratelimit-remaining` 多为 0，
但请求未被拒——无 key 当前可用，惟配额口径不明，批量采集前
仍应注册 key 并按 polite pool 低频跑，429 硬停不绕。

样本说明：顺序取样使 40 人集中于 9 篇论文（机构分布见下），
非空率 100% 存在选样偏乐观，不替代既有学者口径样本
92.4%–94.7%，署名路线期望估算不因此上调。

## 确证增量 40 人（pool67 署名）

增量表格式 `name,institution,evidence_url,source`（data/ 下无
既有 institutions 表先例）：evidence_url 为 OpenAlex work 页，
source 标注 `openalex_authorship_pool67_doi:{doi}` 逐条可溯。
入选判据：未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship
一致。其中 2 人姓名顺序与 OpenAlex 相反（Li Qian/Qian Li、
Jun Hua/Hua Jun），经作者位序确认同一作者位；2 人 OpenAlex
姓名含中间名（Haoxing Mark Ren、Hong Yu Zhou），其余精确一致。
常见名（如 Wei Li、Yu Xu）仍有图内同名合并的固有风险，
集成时可复核，存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：子单元
State Key Laboratory of Millimeter Waves 归其所属
Southeast University；5 人有双署名机构（Weiheng Chen、
Zhiqiang Yu、Jianyi Zhou、Wei Hong、Haitao Zhao），取
raw affiliation 首列机构为主机构。名称归一：
Nvidia (United States) → NVIDIA、Sabancı Üniversitesi →
Sabanci University（据 raw affiliation 拼写）。

机构分布（10 个）：Ningbo University 11、Xidian University 8、
NVIDIA 5、Daegu Gyeongbuk Institute of Science and Technology 4、
Southeast University 4、Purple Mountain Laboratories 3、
Nanjing University of Posts and Telecommunications 2、
Carnegie Mellon University 1、Sabanci University 1、
University of Birmingham 1。

集成后预计覆盖 1,646/23,740 = 6.9%（+40 人，+0.17 个百分点）。

## 存量简介提取：增量仍为 0 人

未覆盖 22,133 行构成：无简介 8,406、模板简介 13,152、
非模板简介 575（与 Expand64 相同）。Expand64 新增 220 篇
简介全部为模板简介、强现职措辞命中 0，未带来可提取现职。
未覆盖非模板简介 575 人强现职措辞扫描命中仍为同 13 人，
按 Expand64 逐条分类均为过去任职/已逝世/已退休，维持排除。
未覆盖者带 institutions 字段者仍仅 4 人，均为存疑不并的
裸机构名（无校区别的「Institute of Microelectronics」2 人、
无校区「University of California」2 人），维持不并。
career_path / industry_destination / degree_institution
三字段全图仍为空。存量确定性增量为 **0 人**，与上轮结论一致。

pool67 共 40 篇、作者位 252、唯一作者 104 位：已覆盖 6 位、
未覆盖且姓名唯一 97 位、姓名无精确匹配 1 位（Chia-Tung Ho，
异写变体，存疑不并）。本轮样本取其中前 40 位入增量表，
余 57 位可下轮同法续采。

## 距 50% 判据差距

距 50% 判据（需 11,870 人）：基线差 10,264 人，集成后预计
差 10,224 人。未覆盖中论文 ≥1 篇者 14,108 行，署名路线
理论上限 (1,606+14,108)/23,740 = 66.2%；按既有非空率
92.4%–94.7% 估算批量采集期望覆盖约 61%–63%，可越过判据，
但未扣同名歧义与存疑不并损耗。本轮实测证明无 key 公开 API
当前可低频使用（9/9 返回 200），批量采集的阻塞项由「key
待注册」降为「配额口径不明、宜注册 key 后低频批量」；
逐圈 40 人量级无法闭合缺口，仍须批量署名采集。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 实测，模型线索不作证据。
