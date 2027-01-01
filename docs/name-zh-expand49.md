# 中文名核查 Expand49 Batch A（2027-01-01）

基线 HEAD `747cc93`。口径全沿用 `docs/name-zh-expand48.md`：图内无中文名、不在任何 `data/name_zh*.csv`、未在历批中文名文档正文出现；姓氏为中文拼音集合，`paper_count>=3`，带中文名合著者的 coauthor edge weight 占比分档，排序 `paper_count` 降序 → 占比降序 → 姓名升序。本批核占比 `>=0.40` 档接下来 15 人。

方法：英文名+机构/合著者锚点检索、汉字变体定向检索，优先中文期刊双语著录、课题组/学院中文成员页与新闻、专利发明人、学位论文；中文名须有公开证据，并实际打开证据页核对机构、方向、合著圈三者对应；不猜、不自创；译名标 `transliteration`，本名标 `native`。

## 结果总览

- `>=0.40` 档队列 183 人（与 expand48 披露「余 183 人」一致），本批核 15 人，**填上 0 人，留空 15 人，译名 0 人**；核后该档余 168 人。
- expand43 顺延的 0.35–0.40 档仍待后续批次，未冒充已核。
- 输出 `data/name_zh_expand49_batchA.csv`（列 `name,name_zh,name_zh_type,evidence_url,evidence_note`），本批 0 填，仅表头。
- 15 人身份锚点（机构/方向/合著圈）多已确认，但公开页均只用英文名，汉字变体定向检索无一取得可打开核对的汉字证据页，按「无确证页即留空」全部留空；不凭拼音猜汉字（包括英文名与汉字对应看似唯一的情形）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 核查 15 人逐人结果（全部留空）

| # | name | 篇数 | 占比 | 身份锚点（已确认部分） | 留空原因 |
|---|---|---|---|---|---|
| 1 | Junyan Hao | 6 | 0.718 | University of Macau+Xidian University ISSCC 2023 两篇 ADC（澳门大学学者库）；合著 Shubin Liu、Zhangming Zhu、Chi-Hang Chan、Rui P. Martins、Yan Zhu | 汉字变体定向检索无命中，公开页无汉字 |
| 2 | Hanbo Sun | 6 | 0.690 | Tsinghua BNRist DATE 2023 PIM 论文；合著 Huazhong Yang、Yu Wang、Zhenhua Zhu、Guohao Dai；物理 altermagnet 同名者与 Hongbo Sun 均非本人 | 汉字变体定向检索无命中，公开页无汉字 |
| 3 | Qi Qin | 6 | 0.672 | Tsinghua 微电子 RRAM、现 associate researcher；合著 Bin Gao、He Qian、Huaqiang Wu、Jianshi Tang、Qingtian Zhang | 汉字变体定向检索无汉字命中 |
| 4 | Shenyu Wang | 6 | 0.652 | 多模态 SoC 论文 affiliation 为 College of Biomedical Engineering, Fudan University，合著圈清华集成电路学院（Hanjun Jiang、Nan Wu、Zhihua Wang、Yanshu Guo） | 汉字变体定向检索无命中 |
| 5 | Xintao Li | 6 | 0.650 | 清华 Ka 波段相控阵圈；合著 Baoyong Chi、Haikun Jia、Wei Deng | 汉字变体定向检索无命中（同名汉字为华北电力风电方向者） |
| 6 | Longge Deng | 6 | 0.603 | Xidian University School of Microelectronics GaN HEMT 论文群；合著 Bin Hou、Ling Yang、Xiaohua Ma、Yue Hao、Mei Wu；另有 HKUST p-GaN 同名论文疑同一人流动、未证实 | 汉字变体定向检索无命中 |
| 7 | Hongzhi Zhao | 6 | 0.600 | University of Macau ISSCC 2023/JSSC 2023 SAR ADC（澳门大学学者库）；合著 Minglei Zhang、Yan Zhu、Rui P. Martins、Chi-Hang Chan | 汉字变体定向检索只返回英文名记录，无汉字 |
| 8 | Haoyu Li | 6 | 0.590 | University of Macau 12.5-GS/s TI Pipelined ADC（CICC 2025/TCSI 2026，澳门大学学者库）；合著 Mingqiang Guo、Rui P. Martins、Sai-Weng Sin、Liang Qi | 汉字变体定向检索无本人命中（同名汉字为 NYCU 生理信号 SAR ADC 硕士生等，非本人）；英文名常见，严防同名 |
| 9 | Kai Liu | 6 | 0.587 | Xidian University 宽禁带半导体实验室 p-GaN HEMT（Semiconductor Science and Technology 2022）；合著 Xiaohua Ma、Yue Hao、Xuefeng Zheng | 汉字变体定向检索只返回英文名记录；无公开汉字证据页，不凭拼音填 |
| 10 | Fengen Yuan | 6 | 0.583 | University of Macau 模拟与混合信号超大集成电路国家重点实验室 VCO/低温 CMOS 圈（RFIC 2025、ISSCC 2026 Class-F VCO 与 Cryo-CMOS RF-DAC 发射机，澳门大学学者库及导师页）；合著 Jun Yin、Pui-In Mak、Rui P. Martins、Yatao Peng | 汉字变体定向检索无命中，公开页无汉字 |
| 11 | Zekai Yang | 6 | 0.579 | 图内 CDR/phase interpolator；合著 Shubin Liu、Xiaoteng Zhao、Zhangming Zhu | 英文名+合著者检索未直接命中本人公开页，汉字变体定向检索无命中；身份锚点未在公开页确证，更无汉字证据 |
| 12 | Danzhu Lu | 6 | 0.565 | Fudan University 微电子本硕博、现 Bright Power Semiconductor（聚芯半导体）Senior Design Manager (DC-DC BU)；合著 Zhiliang Hong、Jiawei Xu、Xiaoyang Zeng | 汉字变体定向检索无命中 |
| 13 | Yunfei En | 6 | 0.562 | CEPREI（中国电子产品可靠性与环境试验研究所）广州，与西电 Zhangming Zhu 合作磁探头/近场扫描论文（TCSII 2022） | 汉字变体定向检索只返回英文名记录，无汉字；恩姓罕见仍不猜 |
| 14 | Liukai Xu | 6 | 0.543 | Shanghai Jiao Tong University affiliation、SRAM/ReRAM CIM；合著 Weifeng He、Xueqing Li、Yanan Sun、Guanghui He | 汉字变体定向检索无本人命中（结果为交大手术机器人、计算机等同名近名者） |
| 15 | Qi Liu | 6 | 0.533 | 图内论文簇分散（spiking NN、ADC、ExG front-end、温度传感器）；合著 Ming Liu、Chixiao Chen、Xufeng Kou | 多个同名簇并存（Fudan University 忆阻器、中科院微电子所与 Ming Liu 合作的 NbOx Mott memristor、NUS/SCUT spiking NN 等），图内节点身份本身未核清是否多簇合并；英文名常见，证据标准从严，无可确证汉字证据页，留空 |

## Magpie 说明

未用 Magpie，token 用量 0。理由：汉字须逐页打开公开证据核实机构/方向/合著圈，模型线索不作证据。

## 自检

- 核 15 = 填 0 + 留空 15；CSV 仅表头与文档一致。
- 正文未列未核查者姓名作顺延提示。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
