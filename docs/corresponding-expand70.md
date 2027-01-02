# 通讯作者替代来源验证 Expand70

日期：2027-01-02。基线 HEAD `f21383b`（Expand69）。本批
主源公开 OA PDF 脚注提取未过门（标记产出 2/40、真值召回
0/3），补验源 KoreaScience 收录 0/40 未过门；不写
corresponding 批次表、不改主表/graph/site/README/STATE，
未 build、未 commit、未 push。判据不降，不以首位/末位
作者或邮箱冒充通讯作者，只下公开 OA 副本，不登录、不
付费、不绕付费墙/反爬挑战；403/429 硬停不绕（本批触发
403 一次，见下；429 未触发）。

选源说明：已验未过门源不重复（OpenAlex、Crossref、
Semantic Scholar、Europe PMC、出版方落地页、PubMed、
DOAJ、CiNii、arXiv、CORE、TechRxiv、DataCite、INSPIRE、
HAL、fatcat、OpenAIRE、BASE、Scilit、Unpaywall 标记、
Wikidata、ORCID、OSF、engrXiv、OSTI、J-STAGE、NDL、
Internet Archive、OpenCitations、zbMATH，及私人库脚注
已入图 152 篇）。注意本批主源与已验的「Unpaywall 标记」
不同：此前验的是 Unpaywall 元数据自身的通讯标记
（准确性 57.1% 未过门）；本批只借 Unpaywall 定位公开
OA PDF 直链，通讯标记来自 PDF 首页脚注原文的显式
"Corresponding author" 字样。补验源原定 dblp 公开 API，
探针 3 次均无响应（连接被断开），不绕行；按预定替代
顺序探 KoreaScience 与 ScienceOpen，ScienceOpen 首页
2 次均连接中断，KoreaScience 搜索页可达，选
KoreaScience 正式样本。dblp 与 ScienceOpen 本批仅记
探针不可达，不据此关闭。

样本（两源共用）：自基线 HEAD 的 `data/graph.json`
论文 9,239 篇、DOI 非空且唯一 9,136 篇中，排除脚注
真值对照 2 篇后，对排序后的唯一 DOI 列表以固定种子
`random.Random(70)` 抽 40 篇（DOI 前缀 10.1109 共 39
篇、10.1145 共 1 篇；年份 2007–2026；TMTT/ISSCC 各
4、ISCAS/JSSC/TCAS-II/TCAS-I/ESSCIRC 各 3、TAP/IMS/
CICC/TVLSI 各 2，其余 9 个 venue 各 1），另加脚注
真值阳性对照 2 篇（`data/corresponding_expand49.csv`
前 2 篇，CICC 2026 与 IMS 2025，真值通讯作者分别为
Libo Qian 与 Theodore W. Callis），合计 42 篇。样本
40 篇与脚注真值表（154 行，其中 152 篇在 graph 内）
另有 1 篇重叠（JSSC 2024，真值通讯作者 Jaeho Im），
故本批真值已知共 3 篇。逐篇顺序低频请求（间隔
≥1.2 秒，诚实 User-Agent），403/429 硬停不绕：API
源触发即停该源；PDF 下载按主机计，某主机 403/429
后不再请求该主机。运行中发现工作区 graph 已被并行
改动重建，首批按漂移基线抽的 42 篇作废，改以 HEAD
只读基线重抽重跑，作废批请求计入下方账目。

## 主源：公开 OA PDF 脚注提取，OA 直链 4/40、标记 2/40，未过门

方法：以 DOI 查 Unpaywall API
（`api.unpaywall.org/v2/<doi>`，带诚实邮箱参数），
仅取返回的 `best_oa_location.url_for_pdf` 直链下载
公开 OA 副本（不取其他 oa_locations、不抓落地页），
原始 PDF 与首页文本存私有工作目录不入仓；以
pdftotext 提取首页文本，解析显式 "Corresponding
author(s)" 脚注，并以标题 token 重合核对 PDF 与
样本论文一致、提取姓名须在作者名单内。方法探针：
已知 OA 论文 DOI 一篇，Unpaywall 返回 is_oa 与
PDF 直链，证明定位路线可用；但该直链下载返回
HTML 而非 PDF，方法正对照在下载一步未走通，提取
环节的可用性由下方样本内 2 篇成功提取证明。

结果（样本 40 篇）：Unpaywall 判定 is_oa **7/40
（17.5%，Wilson 95% 区间 8.7–32.0%）**（closed 33、
hybrid 3、green 3、gold 1）；其中 best_oa_location
带 PDF 直链 **4/40（10.0%）**，另 3 篇 is_oa 但
best 位置只有落地页链接（按本批口径不取）。4 条
直链下载结局：成功取得 PDF **2 篇**（均为 IEEE
hybrid cc-by 出版版），1 篇仓储直链返回 HTML 页
而非 PDF，1 篇 ACM 直链返回 **403**（该主机硬停、
未重试未绕行）。成功下载的 2 篇首页脚注均有显式
通讯标记并成功提取：TMTT 2024 一篇
（10.1109/tmtt.2024.3354828）脚注
"(Corresponding authors: Yatao Peng; Jad Benserhir.)"；
TCAS-I 2022 一篇（10.1109/tcsi.2021.3084684）脚注
"(Corresponding author: Zolboo Byambadorj.)"。两篇
标题 token 重合均为 1.0，提取姓名均在各自作者
名单内。阳性对照 2 篇 Unpaywall 均判 closed、
无 OA 直链。

统计口径汇总：OA PDF 直链可达率 4/40（10.0%），
PDF 实际下载成功率 2/40（5.0%），脚注显式通讯
标记可提取率样本内 **2/40（5.0%，Wilson 95% 区间
1.4–16.5%）**、下载成功内 2/2、直链内 2/4。

准确性：真值已知 3 篇（2 篇阳性对照 + 1 篇样本
重叠）均无 OA 直链，标记召回 **0/3**，准确性无
真值支持；提取出的 2 篇不在真值表内，无从交叉
核对，精确率无定义（仅有脚注原文显式标记、标题
一致、姓名在作者名单内的表面效度）。失败点不在
提取环节（下载成功即 2/2 提取），而在覆盖上限：
即便提取完美，本路线产出上限也被 is_oa 17.5% 与
直链 10.0% 封顶，与 80% 判据差一个数量级。

结论：公开 OA PDF 脚注提取标记真实、提取可行，
但覆盖上限约 5–10%，未过门，不批量、不写批次表。
该路线不关闭：可作为 OA 子集逐篇脚注核实的补充
手段（与私人库脚注同性质，逐条带原文证据），但
不能承担 80% 覆盖的主力。后续若放宽到
oa_locations 任一位置的 PDF 直链（本批口径外），
样本内至多再增 2 篇候选，仍不改上限判断。

## 补验源：KoreaScience，收录 0/40、标记 0/40，未过门

方法：KoreaScience（韩国学术期刊平台）无免 key
公开 API，用其公开搜索页按清洗后完整标题检索
（`koreascience.kr/search.page?keywords=<标题>`），
返回文章链接标题与样本标题 token 重合 ≥90% 才认
命中，命中才抓文章页查通讯标记。方法正对照：
单关键词检索返回大量结果；以其站内已知收录文章
的完整标题检索，精确返回该文章 1 条，证明全标题
检索路线可用。

结果：样本命中 **0/40（0%）**，阳性对照 **0/2**，
全部为 HTTP 200 零候选结果（其中 4 篇首查连接
失败、同路线重试一次后均为 200 零结果），无文章
页可抓，显式通讯标记 **0/40**。即本库 IEEE/ACM
主体论文未进入 KoreaScience 收录范围（其收录以
韩国国内期刊为界）。

准确性：真值已知 3 篇均无记录，标记召回 **0/3**，
无阳性预测、精确率无定义。

结论：KoreaScience 对本库样本收录 0%、无通讯
标记，未过门，不批量，该源关闭（除非未来其收录
范围大幅扩展至 IEEE/ACM 主体再议）。

## 请求账目

- 探针：dblp 3 次尝试全无响应；ScienceOpen 首页
  2 次连接中断；KoreaScience 首页 1 次超时、搜索
  正对照 2 次（全 200）；Unpaywall 方法探针 1 次
  （200）。另有 1 次探针会话无回执，未计入。
- Unpaywall 正式跑批：作废批 42 次 + 正式批 42 次
  （全 200，无 403/429）。
- OA PDF 下载：5 次（方法正对照 1 次返回 HTML；
  样本 4 次：PDF 成功 2、HTML 1、403 硬停 1）。
- KoreaScience 正式跑批：42 次 + 失败重试 4 次
  （最终 42 篇全 200 零结果，无 403/429）。
- 总计 144 次尝试。原始逐篇响应、PDF 与首页文本
  存私有工作目录（未入仓；公开文档不含邮箱等
  个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/9,239（1.6%，出版方脚注提取，
  基线 HEAD 口径），80% 判据需 ≥7,392 篇，差约
  78.4 个百分点、约 7,240 篇。
- 本轮 OA PDF 脚注路线产出 2/40（上限约 10%）与
  KoreaScience（收录 0/40）均未补齐缺口。后续靠
  CORE 配额恢复后查、Dimensions 获批后 200 DOI
  样本验证、逐篇脚注核实，以及 dblp/ScienceOpen
  等本批探针不可达候选在可达时再验，不降判据、
  不拿首/末位或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：抽样、API 查询、脚注正则
提取与计数均为确定性对照，提取结果逐篇人工核对
脚注原文与作者名单，无模型判断空间，派模型只会
增加往返成本。结论由上述实测数字直接得出。
