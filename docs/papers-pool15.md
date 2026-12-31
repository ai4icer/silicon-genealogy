# 芯谱论文覆盖第十五圈（续第十四圈未查 17 位 + 机构补召回 1 项）

日期：2026-12-31。本批只写 `data/papers_pool15.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool15-raw/`（不进公开仓）。

## 选人（续查，非新选）

第十四圈因 Crossref 429 只查了首位学者主查询，余 17 位未查、首位学者机构限定补召回未查。本圈先续这 17 位（主查询 + 机构限定补召回），再补首位学者 Gabriele Atzeni 的机构限定补召回，共 18 位、35 个请求，全部 200，**无 429，未查 0 位**。下表补前篇数为第十四圈选人时口径（Gabriele Atzeni 主查询净增 8 篇已入图，其补召回本圈净增 0）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Gabriele Atzeni（仅机构补召回） | analog/pll/rf/rfic | ETH Zürich | 11 | 0 |
| Can Livanelioglu | analog/pll | ETH Zürich | 5 | 5 |
| Stefano Gallucci | analog/pll | Politecnico di Milano | 11 | 0 |
| Sayan Kumar | analog/pll/rf/rfic | University College Dublin | 10 | 4 |
| Arjan Breeschoten | analog/rf/rfic | imec Eindhoven | 9 | 0 |
| Mario Konijnenburg | analog/digital/rf/rfic | imec-Netherlands | 12 | 11 |
| Christian Bachmann | analog/digital/pll/rf/rfic/trx | imec Eindhoven | 16 | 0 |
| Seungheun Song | adc | University of Michigan | 13 | 0 |
| Jahyun Koo | adc/analog/pll | POSTECH（图内锚；入选篇署名 Sejong University，见消歧） | 7 | 1 |
| Qianxian Liao | power/rf/rfic/trx | Tsinghua University | 8 | 0 |
| Byeong-Taek Moon | pll/power/rf/rfic | KAIST（入选篇署名 Samsung Electronics，见消歧） | 4 | 3 |
| Zhiqiang Huang | pll/rf/serdes/trx | HKUST (Guangzhou) | 9 | 2 |
| Jaehong Jung | pll/rf/serdes | MIT / Samsung Electronics | 10 | 6 |
| Donghyeon Han | analog/digital/pll/rf | MIT（入选篇含 KAIST/Chung-Ang 署名，ORCID 一致，见消歧） | 7 | 44 |
| Hyogyoung An | digital/eda/pll | UNIST | 6 | 0 |
| Zhen Li | analog/rf/rfic/rfid | Northwestern Polytechnical University | 6 | 8 |
| Tong Zhang | analog/device/pll | Shanghai Jiao Tong University | 4 | 4 |
| Omar A. B. Abdelatty | analog/rf/rfic/trx | University of Michigan | 5 | 0 |

合计净增 **88 篇**（唯一 DOI，逐人合计同为 88，本批目标学者间无合著重复）。Donghyeon Han 44 篇为其 KAIST（Hoi-Jun Yoo 组）→ MIT → Chung-Ang University 轨迹的数字加速器产出，Crossref 作者 ORCID 跨机构一致（见消歧），非同名合并；Stefano Gallucci、Arjan Breeschoten、Christian Bachmann、Seungheun Song、Qianxian Liao、Hyogyoung An、Omar A. B. Abdelatty 与 Gabriele Atzeni 补召回已查净增 0（venue 候选 9/9/11/14/8/6/5/15 篇全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（Gabriele Atzeni 本圈仅补召回，均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：17 人 × 2 + 1 = 35 请求，全部 200，无 429、无 500，未重试、未绕行。
- venue 口径同第十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十四圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI）。本批另剔除 1 篇 BioCAS 会议论文（container 为 IEEE Biomedical Circuits and Systems Conference，属专题会 T5，不计 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 1 篇：Jahyun Koo 的 TVLSI 2023 Corrections 条目）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：88 篇中机构署名与上表锚一致 44 篇、无署名但图内合著圈命中 3 篇、其余 41 篇逐类核对保留——Can Livanelioglu 1 篇 TCAS-I 2021 无署名无合著圈命中，但作者 ORCID 与图内本人 ORCID 一致；Sayan Kumar 1 篇 ESSCIRC 2025 署名简写「University College, Dublin」且合著圈命中 3 人；Jahyun Koo 1 篇 TVLSI 2026 署名 Sejong University，合著 Cheonhoo Jeon 在图内合著圈（其图内论文即 Sejong/UCSB 署名的 Jae-Yoon Sim 组温度传感/RC 振荡器簇，POSTECH 为早期锚）；Byeong-Taek Moon 3 篇署名 Samsung Electronics/无署名，合著圈命中 6–7 人（KAIST→Samsung 轨迹）；Donghyeon Han 29 篇署名 KAIST/Chung-Ang University、7 篇无署名，合著以 Hoi-Jun Yoo/Kyuho Jason Lee 组为核心，带 ORCID 的篇目 ORCID 全为同一值且与 MIT 署名篇一致，图内已有其 MIT 期 MEGA.mini 与 Chandrakasan 合著篇，判定同一人跨机构轨迹后保留。同名/存疑剔除 19 篇：Sayan Kumar 的 NUS 署名 VLSI 2023 1 篇；Jahyun Koo 的 DGIST（Jaeha Kung 组）与 UCSB/Sejong Ising（Bongjin Kim 组）两簇 8 篇（两簇 ORCID 与保留篇均不同、与图内 Sim 组零合著重合，存疑不收）；Zhiqiang Huang 的 Zhejiang University of Technology 署名 TCSS 2024 与无署名 TGRS 2022 共 2 篇；Zhen Li 的 Chang'an University / Nanjing University of Aeronautics and Astronautics / Xi'an University of Science and Technology / Minsheng Fintech 署名 4 篇；Tong Zhang 的 Harbin Institute of Technology / Shandong University 署名及无署名 TCOM/TGRS 共 4 篇。拼音同名风险较高者（Zhen Li、Tong Zhang、Zhiqiang Huang、Sayan Kumar）入选篇署名或 ORCID 逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–14 各批次）+ `data/graph.json` papers：DOI 集合 6,542、归一标题 6,608（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 246 篇，其中已有 137 篇剔除（DOI 命中 136、仅标题命中 1）、非研究/venue 口径剔除 2 篇、同名存疑剔除 19 篇，净增 88 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.75）命中 1 篇，为 Tong Zhang BASS-PLL 的 JSSC 2026 期刊版与图内 CICC 2025 会议版同题不同 DOI/venue，属会议→期刊扩展版，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie：本圈为续查既定名单、无选人环节，未调用 Magpie；事实以 Crossref 公开元数据人工核对为准，模型线索不作证据。

## 分布

- venue：JSSC 22、ISSCC 12、ESSCIRC 8、ISCAS 8、TCAS-II 6、VLSI 6、A-SSCC 5、TCAS-I 4、TCSI 3、CICC 2、RFIC 2、SSCL 2、TBioCAS 2、TVLSI 2、DAC 1、IEEE Sensors Journal 1、OJ-SSCS 1、TCAD 1。
- 年份：2026 23、2025 19、2024 14、2023 11、2022 11、2021 10。
- topic：digital/EDA 46、VCO/oscillator 10、PLL 7、transceiver/RF 7、sensor/reference 6、analog/mixed-signal 6、power 6。

## 复核与漏检披露

- **无 429，未查 0 位**；第十四圈 17 位未查 + Gabriele Atzeni 机构补召回至此全部续查完毕。
- 逐 DOI 复核：本批未做抽样复核；88 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。Mario Konijnenburg 的 DAC 2022 篇 Crossref 标题仅注册为「VWR2A」，按注册库原样录入，合并时可核出版社页补全题名。
- 主查询精确匹配末位位置：Can Livanelioglu 30、Stefano Gallucci 362、Sayan Kumar 908、Arjan Breeschoten 945、Mario Konijnenburg 77、Christian Bachmann 965、Seungheun Song 25、Jahyun Koo 574、Qianxian Liao 14、Byeong-Taek Moon 986、Zhiqiang Huang 879、Jaehong Jung 808、Donghyeon Han 868、Hyogyoung An 10、Zhen Li 996、Tong Zhang 1000、Omar A. B. Abdelatty 20。Sayan Kumar、Arjan Breeschoten、Christian Bachmann、Byeong-Taek Moon、Zhiqiang Huang、Jaehong Jung、Donghyeon Han、Zhen Li、Tong Zhang 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Tong Zhang 末位恰为 1000，截断风险最高。
- 低净增者（Jahyun Koo 1、Zhiqiang Huang 2、Byeong-Taek Moon 3、Sayan Kumar 4、Tong Zhang 4）为同名存疑剔除较多或已入图占比较高，不代表无论文。
- 2026 年入选 23 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
