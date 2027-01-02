# 机构归属扩围 Expand70（增量表待主线集成）

日期：2027-01-02。基线 f21383b（Expand69 集成后）：机构归属覆盖
1,807/24,850（7.3%，302 个机构）。本轮产出确证增量表
`data/institutions_expand70.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（实质学者优先，共 40 位学者）

沿 Expand69 口径在当前基线复算未覆盖且姓名图内精确唯一者：
pool68 8 位（另 Woonjae Lee 上轮存疑剔除、维持未覆盖，本轮不重采）、
pool69 81 位、pool70 158 位、pool71 307 位、pool72 274 位。
本轮按「无机构的实质学者/导师端点优先」选样：实质学者判据为
论文≥2 或有简介或师承端点，按 pool 顺序取实质学者前 40 位
（pool68 4 位、pool69 34 位、pool70 2 位），其中导师/学生端点
12 位。间隔约 1.2 秒低频逐 DOI 查
`api.openalex.org/works/doi:{doi}` 的 authorships（polite mailto、
无 key），共涉及 24 篇论文 DOI。结果：24/24 请求返回 200、无 429；
24 篇论文作者总数与 pool 作者表逐篇一致，40/40 位候选作者
位序可定位且机构非空（样本非空率 100%），本轮无存疑剔除、
无需顺延补入。响应头 `x-ratelimit-remaining` 多数为 0、少数
850，但请求未被拒，与 Expand65–69 实测一致；配额口径仍不明，
批量采集前仍应注册 key 并低频跑，429 硬停不绕。

样本说明：实质学者优先选样使样本偏向有简介/多论文者，非空率
100% 存在选样偏乐观，不替代既有学者口径样本 92.4%–94.7%，
署名路线期望估算不因此上调。

## 确证增量 40 人（pool68 署名 4 + pool69 署名 34 + pool70 署名 2）

增量表格式 `name,institution,evidence_url,source`，与
Expand69 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool{68,69,70}_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 6 人姓名为异写（Hanh-Phuc Le 在 OpenAlex 为 Unicode
连字符分写；Young-Kyu Choi 简作 Young Choi；Wei He 展开为
Wei Ping He；Alexander Yarovoy 含中间名 Alexander Georgievic
Yarovoy；Oleg Krasnov 含中间名首字母 Oleg A. Krasnov；
Tworit Dash 展开为 Tworit Kumar Dash），经作者位序确认同一
作者位；其余 34 人精确一致。

存疑不并剔除 0 人。常见名（如 Kevin He、Wei He、Yang Yang、
Rui Wang、Tony Wu）仍有图内同名合并的固有风险；另 Vighnesh
Iyer 与图内 Vighnesh M Iyer、Ronny Gerhard Guendel 与图内
Ronny G. Guendel、Oleg Krasnov 与图内 Oleg A. Krasnov /
O. A. Krasnov 为异写并存节点，疑似同一人多节点，本轮只给
本节点归属、不合并节点，集成时可复核，存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：多署名按
raw affiliation 首列取主机构——Zhaoxin Hu 取 UC San Diego
（另 Extreme Waves, Inc.）、Simon P. Hehenberger 取 Delft
University of Technology（另 German Aerospace Center）、
Min Ding 取 Delft University of Technology（另 State Grid
Corporation of China）。名称归一至 build canon 名：University
of California, Berkeley → UC Berkeley、University of California
San Diego → UC San Diego、Nvidia (United States) → NVIDIA、
The University of Texas at Austin → University of Texas at
Austin。其余保留 OpenAlex 拼写；其中 European Organization
for Nuclear Research、University of Udine、Inha University、
Rochester Institute of Technology、Deutsches Zentrum für
Luft- und Raumfahrt e. V. (DLR)、United States Naval Research
Laboratory、Aalborg University 为机构表新增 7 个（尚无 canon
中文名，集成时可补），集成后机构数预计 302 → 309。

机构分布（16 个）：Delft University of Technology 13、
UC San Diego 5、UC Berkeley 5、European Organization for
Nuclear Research 2、Rochester Institute of Technology 2、
Aalborg University 2、Boston University 2、University of
Udine 1、NVIDIA 1、Inha University 1、Stanford University 1、
Deutsches Zentrum für Luft- und Raumfahrt e. V. (DLR) 1、
United States Naval Research Laboratory 1、Tianjin
University 1、University of Texas at Austin 1、Southeast
University 1。

集成后预计覆盖 1,847/24,850 = 7.4%（+40 人，+0.16 个百分点）。

未采余量：pool68 非实质 4 位、pool69 非实质 47 位、pool70
156 位（其中实质 102 位）、pool71 307 位、pool72 274 位，
可下轮同法续采（实质优先则自 pool70 实质余量起）。

## 距 50% 判据差距

距 50% 判据（需 12,425 人）：基线差 10,618 人，集成后预计
差 10,578 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
