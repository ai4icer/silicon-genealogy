# 论文逐 DOI 复核（2026-12-31，第九轮）

## 清单口径

- 接第八轮（`docs/papers-recheck-2026-12-31-round8.md`）：续核第七圈 `data/papers_pool7.csv` 数据行第 618 行起（行号为数据行序号，不含表头；pool7 共 842 数据行），余 225 篇，计划核 200–300 篇（即核完本池 225 篇）。
- 起点待核沿用 STATE.md 口径约 2,503 篇（含旧池+第五/六圈 1,171、第七圈余 225、第八圈 481、第九圈 150、第十圈 307、第十一圈 187 待补抽核）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，带 mailto polite-pool 参数（User-Agent 同步含 mailto），顺序请求、未并行，请求间隔 6.0 秒（本轮按子任务要求由第八轮的 2.0 秒加严）；429 立即硬停、不重试、不换端点。
- 对照 CSV 同 DOI 行，核对标题归一化（去 HTML 标签/实体、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 缩写映射比对）、年份（Crossref published-print，无则 published/published-online/issued）、作者人数与作者姓名逐字比对。
- 本轮与并行论文圈子任务同 IP 共用 Crossref，429 风险已预披露；实际在第 800 行触发，见下。

## 结果

- 已核 **182 篇**（pool7 数据行第 618–799 行），实质不一致 **0 篇**：
  - 标题一致 181/182，唯一原始不一致（第 743 行，DOI `10.1109/a-sscc53895.2021.9634795`）为归一化假象：Crossref 标题含 `BER&lt;6.7×10<sup>-6</sup>`，实体解码后 `<6.7×10<sup>` 被误作 HTML 标签剥除；人工比对 CSV 标题与 Crossref 标题一致。
  - 年份一致 182/182，作者人数一致 182/182。
  - venue 原始映射一致 159/182，23 篇原始不一致全为 ISSCC 容器名写法假象：Crossref container-title 作 "2021/2022 IEEE International Solid- State Circuits Conference (ISSCC)"（连字符后带空格），未命中 "solid-state" 映射串；人工核对 venue 均为 ISSCC，与 CSV 一致。
  - 作者姓名逐字一致 144/182，38 篇为中间名首字母有无的写法差异（如 CSV "David T. Blaauw" vs Crossref "David Blaauw"、"Drew Hall" vs "Drew A. Hall"、"Rui P. Martins" vs "R. P. Martins"），人数与顺序均一致，不作不一致计，建议后续归一化时忽略中间名首字母。
- 第 800 行（DOI `10.1109/ojsscs.2021.3113889`）请求返回 **429**（2026-12-31 06:58 UTC，无 Retry-After 头），按护栏立即硬停（本轮 429 共 1 次），未重试、未绕行。
- pool7 剩余待核 **43 篇**（数据行第 800–842 行）。
- 全队列剩余待核约 **2,321 篇**（STATE 口径 2,503 − 182）。DOI 待核清零判据尚差约 2,321 篇。
- 下一轮续核起点：pool7 数据行第 800 行起（余 43 篇），其后 pool8（481）/pool9（150）/pool10（307）/pool11（187）与旧池+第五/六圈余量（1,171）；并行新增论文圈的待核量由主线合并时更新 STATE 口径。
