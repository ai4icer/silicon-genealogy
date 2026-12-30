# 芯谱二期第一批 批次D 核查日志（中国模拟/RF：复旦、清华、西安电子科技大学、电子科技大学、东南大学、上海交大）

日期：2026-12-30。基线 `data/advisor_edges.csv` 492 边（493 行含表头）、
`data/name_zh.csv` 339 条（340 行含表头），已先 grep 已有中国边/中文名查重。
产出：`data/advisor_edges_phase2_batchD.csv` **32 边**（与基线逐对查重 0 重复、批内 0 重复）、
`data/name_zh_phase2_batchD.csv` **25 条**（与基线中文名 0 重复）。未改动基线文件，未 commit/push，待协调者合并。

## 入边构成（按校/导师）

| 学校 | 边数 | 明细 |
|---|---|---|
| 清华大学 | 7 | Bowen Wang→Yugen Li (phd, 2024)；Xueyi Yu→Zhihua Wang / Yugen Li / Woogeun Rhee (co-advised×3, 2009)；Meng Ni→Rhee (co, 2022)；Bo Zhou→Rhee (co, 2012)；Mingtao Zhan→Nan Sun (phd, 2024) |
| 复旦大学 | 9 | Tianxiang Qu→Jiawei Xu (phd)；Lei Lu→Hao Min / Zhangwen Tang (co×2)；Qinjing Pan→Jiawei Xu / Zhiliang Hong (co×2)；Dan Li→Zhiliang Hong (phd)；Tianwang Li→Zhiliang Hong / Pushan Tang (co×2, 1998)；Junjie Gu→Na Yan (phd, 在读) |
| 电子科技大学 | 9 | Jingzhi Zhang→Kai Kang、Yiming Yu→Kai Kang (2017)、Yiyang Shu / Bingzheng Yang / Zhixian Deng→Xun Luo (phd×5)；Huizhen Jenny Qian→Xun Luo / Bo Zhang (co×2)；Jiaxin Liu→Guangjun Wen (phd, 2018)；Yuhan Ding→Zheng Wang (phd, 在读) |
| 西安电子科技大学 | 4 | Qiang Wu / Xin Zhao / Ling Wang→Zhangming Zhu (phd×3)；Feng Bu→Ruixue Ding (phd) |
| 东南大学 | 1 | Chao Chen→Jianhui Wu (phd) |
| 上海交通大学 | 2 | Yuekang Guo→Jianjun Zhou (phd, 2023)；Hanie Ghaedrahmati→Jianjun Zhou (phd, 2018) |

relation_type：phd 19 / co-advised 13。field：rf 18 / analog 14。
confidence 全 L1，status 全 verified。年份有据 13 边（1998×2、2009×3、2012、2017、2018×2、2022、2023、2024×2），
无据留空 19 边（含在读博士生，年份不推算）。

## 源与措辞口径

- **整表源优先**：清华 Rhee 学生名单 PDF（Group Alumni 博士整表 + `* co-advising students` 脚注）、
  清华 THURID 池保勇指导学位论文整表（博士仅已入 5 人，其余硕士，无新增）、
  上交 CARFIC 团队页学生整表（多导师共页，只取明文归属者）、陕西省教育厅优博公示整表、
  国家图书馆学位论文记录（导师字段）、复旦博士学位论文题名页（指导教师字段）。
- **Silkroad/SSCS 名单汇总页**（eet-china）：对博士生明列「博士生导师为X」者入 phd；
  明列「指导老师：X、Y」者按 co-advised 入并在 evidence_note 原样引措辞（弱于学位导师表述，已披露）。
- **机构新闻/个人页**：电子科大、西电、复旦 RFiCAE、上交电院答辩公告等，明文
  「师从/导师为/指导的博士研究生/导师：」且学位层级为博士者入边；在读博士生按既往口径入 phd、年份留空。
- **合著不作证据**；中文名全部有机构中文页/名单原文证据，未猜汉字；
  Hanie Ghaedrahmati 无中文名证据，不填。
- 东南 Chao Chen 源 PDF 直取失败，措辞经搜索索引原文核对，已在 CSV note 与本日志披露，合并前建议复开原 PDF。

## 未入 / 留待下批（原因）

- **Rhee 名单无星号校友不凭整表入边**：Jiahao Zhao、Haixin Song、Yining Zhang、Dang Liu、
  Xican Chen、Ni Xu 等为课题组校友，学位导师可能另有其人（Bowen Wang 学位导师实为李宇根、
  Fei Chen 已有边为王志华即为反例）；未找到明确学位导师措辞前不入。星号 co-advising 者
  （Xueyi Yu、Meng Ni、Bo Zhou；Yuanfeng Sun 已有边）方入 Rhee 边。
- **硕士生不入**（主库 relation_type 无硕士类）：池保勇名单其余硕士、郭开喆、刘海珠（师从朱樟明，硕士）、
  郭瑞峰（2025 硕士）等。
- **拟报导师/层级不明不入**：白春风（拟报吴建辉）、许建飞（导师闫娜，层级未确认）、
  张先哲、罗毅（层级未确认）。
- **方向不符不入**：李照希师从杨银堂，方向为压电器件与传感器系统，非模拟/RF 电路主线。
- **定向核未找到明确博士生导师措辞、暂无边**：东南黄风义、李智群、王志功；
  上交金晶、莫亭亭（CARFIC 整表学生多导师共页，不能整表归一导师）；复旦许俊、叶凡待下批答辩公告/学位库深挖。
- 本批为公开源可逐条核措辞者，非六校模拟/RF 全量；知网学位论文导师字段公开页多需登录，
  本批以学校学位库/图书馆记录/课题组与机构页替代，未登录抓取。
