# 机构归属扩围 Expand69（增量表待主线集成）

日期：2027-01-02。基线 c527d06（Expand68 集成后）：机构归属覆盖
1,767/24,560（7.2%，300 个机构）。本轮产出确证增量表
`data/institutions_expand69.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool68 后段，共 40 位学者）

沿 Expand68 口径在当前基线复算：pool68 未覆盖且姓名图内精确唯一者
48 位（另 Woonjae Lee 上轮存疑剔除、维持未覆盖，本轮不重采），
pool69 未覆盖唯一姓名作者 81 位、pool70 未覆盖唯一姓名作者
158 位，与 Expand68 文档数字一致。按出现顺序取 pool68 前 40 位
候选，间隔约 1.2 秒低频逐 DOI 查
`api.openalex.org/works/doi:{doi}` 的 authorships（polite mailto、
无 key），共涉及 12 篇论文 DOI。结果：12/12 请求返回 200、无 429；
12 篇论文作者总数与 pool 作者表逐篇一致，40/40 位候选作者
位序可定位且机构非空（样本非空率 100%），本轮无存疑剔除、
无需顺延补入。响应头 `x-ratelimit-remaining` 均为 0 但请求
未被拒，与 Expand65–68 实测一致；配额口径仍不明，批量采集前
仍应注册 key 并低频跑，429 硬停不绕。

样本说明：顺序取样使 40 人集中于 12 篇论文，非空率 100%
存在选样偏乐观，不替代既有学者口径样本 92.4%–94.7%，
署名路线期望估算不因此上调。

## 确证增量 40 人（pool68 署名 40）

增量表格式 `name,institution,evidence_url,source`，与
Expand68 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool68_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 7 人姓名为异写（Youngmin Kim、Young-Min Shon 在
OpenAlex 为 Unicode 连字符分写；Jae-Yeol Lee 为空格分写；
Nikhil H. Poole 省略中间名首字母；Johannes Kuosmanen 含
中间名首字母 Johannes L. P. Kuosmanen；Josh Jenkins 在
OpenAlex 仅作首字母 J. A. Jenkins；Alberto
Sangiovanni-Vincentelli 含中间名 Alberto Luigi
Sangiovanni-Vincentelli），经作者位序确认同一作者位；
其余 33 人精确一致。

存疑不并剔除 0 人。常见名（如 Youngmin Kim、Taewoo Kim、
Junho Song）仍有图内同名合并的固有风险；另 Kwonhong Lee 与
图内 Kwon-Hong Lee、Sung-Min Yoo 与图内 Sungmin Yoo 为异写
并存节点（Expand68 文档已 flag），疑似同一人双节点，本轮只给
本节点归属、不合并节点，集成时可复核，存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：多署名按
raw affiliation 首列取主机构——Khalil B. Ramadi 取 MIT
（另 NYU Abu Dhabi、Brigham and Women's Hospital/Harvard、
NYU）、Shriya S. Srinivasan 取 Brigham and Women's Hospital
（raw 为 Brigham and Women's Hospital, Harvard Medical
School；另 Koch Institute/MIT）、Young-Min Shon 取
Sungkyunkwan University（另 Samsung Medical Center）、
Hangue Park 取 Texas A&M University（另 Sungkyunkwan
University）、Sohaib Iftikhar Abbasi 取 Fondazione Bruno
Kessler（另 University of Trento）；raw 中的共同一作/共同
指导脚注字符串不作署名。例外：Ki-Duk Kim、Seunghyun Park
raw 首列为 C&Tech、次列 KAIST，C&Tech 未被 OpenAlex 建为
机构实体，取 OpenAlex 唯一机构 KAIST，集成时可复核。
子单元 Samsung Advanced Institute of Technology 归其所属
Samsung（Chisung Bae、Sang Joon Kim，同 Expand68 口径）。
名称归一至 build canon 名：Samsung Electronics Co., Ltd.
(South Korea) → Samsung（去国别括注）、Massachusetts
Institute of Technology → MIT、California Institute of
Technology → Caltech、University of California, Berkeley →
UC Berkeley、Korea Advanced Institute of Science and
Technology → KAIST。其余保留 OpenAlex 拼写；其中 MIT、
Caltech、UC Berkeley、KAIST、Brigham and Women's Hospital、
Samsung Medical Center 为机构表新增（前四者 canon 已有
中文名，Brigham and Women's Hospital、Samsung Medical
Center 尚无 canon 中文名，集成时可补），集成后机构数预计
300 → 306。

机构分布（13 个）：Korea University 9、Samsung 8、Caltech 5、
MIT 4、Samsung Medical Center 3、Sungkyunkwan University 3、
KAIST 2、Brigham and Women's Hospital 1、Texas A&M
University 1、University of Trento 1、University of Southern
California 1、UC Berkeley 1、Fondazione Bruno Kessler 1。

集成后预计覆盖 1,807/24,560 = 7.4%（+40 人，+0.16 个百分点）。

pool68 未覆盖唯一姓名作者余 8 位未采（另 Woonjae Lee 存疑），
pool69 未覆盖唯一姓名作者 81 位、pool70 未覆盖唯一姓名作者
158 位，可下轮同法续采。

## 距 50% 判据差距

距 50% 判据（需 12,280 人）：基线差 10,513 人，集成后预计
差 10,473 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
