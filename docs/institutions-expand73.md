# 机构归属扩围 Expand73（增量表待主线集成）

日期：2027-01-02。基线 30f6af7（Expand72 集成后）：机构归属覆盖
1,928/25,335（7.6%，314 个机构）。本轮产出确证增量表
`data/institutions_expand73.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool70 实质学者收尾 + pool71 实质学者起采，共 40 位学者）

沿 Expand72 口径在当前基线复算未覆盖（不在既有
`institutions_expand*.csv` 与图内机构归属中）且姓名图内精确唯一者：
pool67 1 位（非实质）、pool68 5 位（其中 Woonjae Lee 为此前存疑
剔除、维持未覆盖，本轮不重采；其余 4 位非实质）、pool69 47 位
（均非实质）、pool70 76 位（其中实质 22 位，含 Expand72 机构为空
存疑剔除的 Dinesh Kushwaha、Rajiv V. Joshi 2 位，本轮不重采）、
pool71 307 位（实质 179 位）、pool72 275 位（实质 128 位）、
pool73 45 位（实质 29 位，较 Expand72 文档少 1/1 位，为 Expand72
集成后学者与简介变化所致）、pool74 188 位（实质 94 位）、
pool75 87 位（实质 40 位，Expand72 集成新增 pool）。
本轮按「无机构的实质学者/导师端点优先、pool 顺序」续采：实质
学者判据为论文≥2 或有简介或师承端点，先取 pool70 实质学者未核
20 位收尾，再取 pool71 实质学者续列，其中导师/学生端点 7 位
（Bin Li、Philippe Coppejans、Wen-Yang Hsu、Chutham Sawigun、
Fei Chen、Changhao Yan、Zihao Chen）。
间隔约 1.2 秒低频逐 DOI 查 `api.openalex.org/works/doi:{doi}` 的
authorships（polite mailto、无 key），共涉及 13 篇论文 DOI。
结果：13/13 请求返回 200、无 429；13 篇论文作者总数与 pool 作者表
逐篇一致，共核 41 位候选（首批 40 位中 1 位姓名存疑剔除、顺延补入
其后 1 位 Yangfeng Su，与已核论文同 DOI，未新增请求），41/41 位
候选作者位序可定位；OpenAlex institutions 字段非空 40/41，raw
署名非空 41/41（Liang Lu institutions 字段为空、raw 署名明示
AMD，按 raw 确证）。
响应头 `x-ratelimit-remaining` 13 次均为 0，但请求未被拒，与
Expand65–72 实测一致；配额口径仍不明，批量采集前仍应注册 key
并低频跑，429 硬停不绕。

样本说明：实质学者优先选样使样本偏向有简介/多论文者，且 41 人
集中于 13 篇论文，raw 非空率 41/41（100%）存在选样偏乐观，不替代
既有学者口径样本 92.4%–94.7%，署名路线期望估算不因此上调。

## 确证增量 40 人（pool70 署名 20 + pool71 署名 20）

增量表格式 `name,institution,evidence_url,source`，与
Expand72 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool{70,71}_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 4 人姓名为异写（Venkatraman Ramakrishnan 在 OpenAlex 作
姓名顺序相反的 Ramakrishnan Venkatraman；Arvind Kumar Sharma
缩作 Arvind Sharma；Chi-Seng Lam 连字符作 Chi‐Seng Lam；
Shashank Banchhor 含中间名作 Shashank Kumar Banchhor），经作者
位序确认同一作者位；其余 36 人精确一致。

存疑不并剔除 1 人：Xuyang Zhao 在其 pool 首现论文（ASP-DAC 2024，
10.1109/asp-dac58780.2024.10473892）中同作者位 OpenAlex 姓名作
Xiaolan Zhao，名完全不同、无法确证同一人，维持未覆盖、本轮不
重采，已顺延补入 Yangfeng Su。常见名（如 Bin Li、Yun Li、
Jiaqi Zhang、Liang Lu、Fei Chen、Chun Zhang、Ye Lu）仍有图内
同名合并的固有风险；另 Arvind Kumar Sharma、Arvind K. Sharma
与 Expand72 已确证的 Arvind Sharma 为异写并存节点，疑似同一人
多节点，本轮只给本节点归属、不合并节点，集成时可复核，存疑者应
剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：多署名按
raw affiliation 首列取主机构——Caolei Pan 取 University of
Macau（raw 首列 University of Macau，另 Southern University of
Science and Technology）；Bin Li 取 Northwestern Polytechnical
University（raw 首列该校，次列 Xi'an Institute of Space Radio
Technology）；Cheng Nian、Fei Chen、Chun Zhang 的 raw 首列均为
清华大学深圳研究院（Research Institute of Tsinghua University in
Shenzhen），按 canon 口径归 Tsinghua University（canon 含清华
大学深圳别名）；Chenchang Zhan 的 raw 首列为教育部工程研究中心、
次列 School of Microelectronics, Southern University of Science
and Technology，institutions 仅该校，取 Southern University of
Science and Technology；Jiangli Huang、Zhengqi Gao、Zihao Chen
的 raw 首列为复旦大学下属 State Key Lab of ASIC and System，
子单元归其所属 Fudan University。其余多条 raw 署名均同属一
机构，无取舍歧义。
名称归一至 build canon 名：IMEC → imec、Indian Institute of
Technology Roorkee → IIT Roorkee、Intel (India) → Intel、
Texas Instruments (India) → Texas Instruments、The University of
Texas at Dallas → University of Texas at Dallas。其余保留
OpenAlex 拼写；其中 Xi'an Institute of Space Radio Technology
为机构表新增 1 个（canon 尚无此条，集成时按增量表原名入表），
集成后机构数预计 314 → 315。

机构分布（13 个）：Fudan University 11、imec 8、
Tsinghua University 7、IIT Roorkee 2、Texas Instruments 2、
University of Macau 2、Xi'an Institute of Space Radio
Technology 2、Intel 1、
Southern University of Science and Technology 1、
Arizona State University 1、Northwestern Polytechnical
University 1、AMD 1、University of Texas at Dallas 1。

集成后预计覆盖 1,968/25,335 = 7.8%（+40 人，+0.16 个百分点）。

未采余量：pool67 非实质 1 位、pool68 非实质 4 位（另 Woonjae Lee
存疑剔除不重采）、pool69 非实质 47 位、pool70 56 位（其中实质
2 位，均为 Expand72 机构为空剔除，本轮不重采）、pool71 287 位
（实质 159 位，含本轮姓名存疑剔除 Xuyang Zhao 1 位、未核实质
158 位）、pool72 275 位（实质 128 位）、pool73 45 位（实质
29 位）、pool74 188 位（实质 94 位）、pool75 87 位（实质
40 位），可下轮同法续采（实质优先则自 pool71 实质余量起）。

## 距 50% 判据差距

距 50% 判据（需 12,668 人）：基线差 10,740 人，集成后预计
差 10,700 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
