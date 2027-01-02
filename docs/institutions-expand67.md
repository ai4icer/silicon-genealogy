# 机构归属扩围 Expand67（增量表待主线集成）

日期：2027-01-02。基线 36bc33a（Expand66 集成后）：机构归属覆盖
1,686/24,072（7.0%，289 个机构）。本轮产出确证增量表
`data/institutions_expand67.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool67 剩余 + pool68 前段，共 40 位学者）

沿 Expand66 口径续采：pool67 未覆盖且姓名图内精确唯一者余 17 位
全部取完，再按 pool68 出现顺序取前 25 位候选，合计核查 42 位
（涉及 13 篇论文 DOI），间隔约 1.2 秒低频逐 DOI 查
`api.openalex.org/works/doi:{doi}` 的 authorships，无 key。
结果：13/13 请求返回 200、无 429；13 篇论文作者总数与 pool
作者表逐篇一致，42/42 位候选作者位序可定位且机构非空
（样本非空率 100%）。其中 2 人姓名存疑剔除（见下），顺延补入
的 2 人同属已取 DOI，未增加请求。响应头 `x-ratelimit-remaining`
多为 0 但请求未被拒，与 Expand65/66 实测一致；配额口径仍不明，
批量采集前仍应注册 key 并低频跑，429 硬停不绕。

样本说明：顺序取样使 42 人集中于 13 篇论文，非空率 100%
存在选样偏乐观，不替代既有学者口径样本 92.4%–94.7%，
署名路线期望估算不因此上调。

## 确证增量 40 人（pool67 署名 16 + pool68 署名 24）

增量表格式 `name,institution,evidence_url,source`，与
Expand66 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool{67,68}_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 3 人 OpenAlex 姓名连字符为 Unicode 连字符（Zhang-Cheng Hao、
Naofal Al-Dhahir、Hyung-Min Lee），1 人含中间名（Shin Il Han），
1 人空格分写（Hong Seok Kim），经作者位序确认同一作者位；
其余 35 人精确一致。

存疑不并剔除 2 人：Haili Zhang 在 OpenAlex 同位作者名为
Hailong Zhang（名实质不同，且双署名 raw 首列与解析机构顺序
不一致）；Woonjae Lee 在 OpenAlex 同位作者名为 W. H. Lee
（仅首字母可对应）。两人维持未覆盖，待其他证据再议，
不以作者位序强行归属。常见名（如 Kai Wang、Tuo Wu、
Jongmin Lee）仍有图内同名合并的固有风险，集成时可复核，
存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：子单元
State Key Laboratory of Millimeter Waves 归其所属
Southeast University（Hongji Fan、Yiqiu Liang、Kai Wang）；
4 人双/三署名（Jianfeng Zhai、Zhang-Cheng Hao、Wenbo Fan、
Yingyao Zou：Purple Mountain Laboratories + Southeast University
等），取 raw affiliation 首列 Purple Mountain Laboratories
为主机构，同 Expand66 口径。名称归一：Samsung Electronics
Co., Ltd. (South Korea) → Samsung、Hyundai Motor Company
(South Korea) → Hyundai（build canon 公司名，去国别括注同
Expand65/66 口径；Hyundai Mobis 为独立 canon，本轮 raw 为
Hyundai Motors Company，不并入 Mobis）；The University of
Texas at Dallas → University of Texas at Dallas（与图内既有
机构名一致，避免同机构拆分）。其余保留 OpenAlex 拼写，
build canon 均有对应条目；其中 Chongqing University、
Hyundai、Queen Mary University of London、South China
University of Technology、Tohoku University 为机构表新增
（canon 已有中文名），集成后机构数预计 289 → 294。

机构分布（16 个）：Korea University 9、Sungkyunkwan
University 7、Southeast University 5、Purple Mountain
Laboratories 4、Samsung 3、Seoul National University 2、
Ningbo University 1、Chongqing University 1、University of
Utah 1、South China University of Technology 1、Queen Mary
University of London 1、University of Texas at Dallas 1、
Tohoku University 1、University of Pittsburgh 1、Hyundai 1、
Ajou University 1。

集成后预计覆盖 1,726/24,072 = 7.2%（+40 人，+0.17 个百分点）。

pool67 未覆盖唯一姓名作者已清零（余 Haili Zhang 存疑、
Chia-Tung Ho 姓名无精确匹配，维持存疑不并）；pool68 未覆盖
唯一姓名作者余 88 位未采（另 Woonjae Lee 存疑），pool69
未覆盖唯一姓名作者 81 位，可下轮同法续采。

## 距 50% 判据差距

距 50% 判据（需 12,036 人）：基线差 10,350 人，集成后预计
差 10,310 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
