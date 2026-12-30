# 重名消歧审计（15 组）

方法：只用 `data/graph.json`（论文/机构/合著簇/师承边）+ `bios.csv`；合著簇=论文间共享任一合著者连通。明细见 `data/homonym_audit.csv`。本审计不改图谱、不 commit。

结论：**single 9 / multiple 4 / uncertain 2**（共 15 组）。

## multiple（须拆，4）
- **Wei Wang**：3 篇 3 簇零共享合著者（An-Yeu Wu 圈 / Nan Sun 圈 / UCSD-Rebeiz 圈各 1 篇）；Buckwalter/UCSD 师承只属第三簇。
- **Qiang Li**：8 篇 3 簇（Mak/Yin 振荡器 5、Nan Sun ADC 2、Hao Min 1），均与 bio 身份（HKU/弗吉尼亚理工电力电子，14 条师承边）不符；bio 身份在图内 0 篇匹配，8 篇不得记到他名下。
- **Jun Yin**：澳门大学 RF/PLL 本体 71 篇（含 ORCID 节点 1 篇、早期 Luong 2 篇）；KU Leuven/Verhelst 数字加速器簇 6 篇为另一人，拆出。
- **Jiaxin Liu**：Nan Sun 圈 ADC 10 篇（2021–24）与 UESTC/Shiheng Yang 圈 5 篇（2023–26）时间重叠、零共享合著者，拆两节点；Nan Sun 师承边机构记 UESTC 系混并产物。

## uncertain（存疑不混计，2）
- **Hao Xu**：复旦本体 39 篇（含 Broadcom 期 2019 ISSCC，bio 吻合）；2022 TCAS-I PAM-4（清华 Zhihua Wang 圈）1 篇疑另一人，核实单位前不计入。
- **Na Yan**：复旦本体 48 篇；2025 ISSCC RC 振荡器（Shiheng Yang 圈）1 篇无法由图内证据排除同名，核实前不计入。

## single（9，其中 3 组为多节点同人须合并）
- 合并：**Yi Zhang**（28+1，ORCID 节点唯一论文为 2024 ISSCC 的 JSSC 版、作者表相同；其 Sanders/Berkeley 师承边属另一 Yi Zhang，须删）、**Wei Deng**（136+2，同 bio/清华/合著圈）、**Wei-Han Yu**（41+0 篇 stub，师承 Mak/Martins 澳门）。
- 单节点无混人：**Yang Jiang**（34，Mak 34/34）、**Zheng Li**（35，Okada 35/35）、**Yun Wang**（14，Okada 圈）、**Zheng Wang**（9，2026 ISSCC 以 Shiheng Yang 桥接 UESTC 与澳门圈；Asif Khan 师承边属他人须删）、**Hua Wang**（83，小簇均为 PA/VCO 议题一致）、**Chun Wang**（26，2025 RFIC THz PLL 1 篇疑毕业后转 NTHU 合作，计入前核单位）。

## 落地建议（待批准后执行）
1. multiple 4 组按 CSV `proposed_nodes` 的机构/合著圈后缀拆分，论文按簇归属；uncertain 2 组的各 1 篇离群论文先挂起不计排名。
2. single 合并 3 组并删除污染师承边（Yi Zhang–Sanders、Zheng Wang–Asif Khan、Jiaxin Liu–Nan Sun@UESTC）。
