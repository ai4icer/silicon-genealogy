# Advisor verification — Phase 3c Batch C (2026-12-30)

Scope: (1) He Qian （钱鹤， Tsinghua) and IMECAS （中科院微电子所） advisors' graduates;
(2) Wooley / Laskar / Tentzeris / Rebeiz remainders (deduped against
`data/advisor_edges.csv`, 2103 edges); (3) Kaiyuan Yang and Peter Kinget's own
advisor edges. Batch files only — not merged into main tables, not pushed.

Result: **7 new edges, 3 new Chinese names, 8 field tags.** All edges L1/verified,
each from a public page opened and read this batch.

## New edges (7)

### Peter Kinget's own advisor (1)
- **Peter R. Kinget → Michiel Steyaert**, phd, Katholieke Universiteit Leuven, 1996.
  Kinget's own CV (Jan 2022): "Sept. 1991 - May 1996 Ph.D. … Katholieke
  Universiteit Leuven … Advisor Prof. M. Steyaert; Jury: Profs Aernoudt,
  **Sansen**, Vandewalle, De Man, and Jespers". The advisor is Steyaert, **not**
  Willy Sansen (jury member only) — this corrects the common assumption.
  Full name "Michiel Steyaert" per KU Leuven MICAS official page. No Steyaert
  node existed in the graph before this batch.

### IMECAS / Ming Liu （刘明） graduates (2)
- **Xumeng Zhang （张续猛） → Ming Liu （刘明）**, phd, IMECAS, 2020. UCAS news:
  "微电子所张续猛博士获2021年度'中国科学院百篇优秀博士学位论文奖'，导师刘明院士获
  '中国科学院优秀研究生指导教师奖'". Fudan page confirms 2015.09–2020.06 IMECAS
  doctorate and English bylines Xumeng Zhang / Ming Liu.
- **Ming Wang （王明） → Ming Liu （刘明）**, phd, IMECAS, 2015. Fudan official page:
  "2015年于中科院微电子所取得博士学位，师从刘明院士". Same page: 2013–2014 joint
  training at Michigan under Wei D. Lu — degree institution is IMECAS, so only
  the Liu edge is entered; a co-advised Lu edge is left as a lead for a later
  batch. "Ming Wang" is a common name; the name_zh entry is scoped to this
  Fudan/IMECAS person in its note.

### Rebeiz remainders (3)
All UCSD dissertation title pages, "Committee in charge: Professor Gabriel M.
Rebeiz, Chair" (eScholarship PDFs opened):
- **Zhaoxin Hu → Gabriel Rebeiz**, 2023.
- **Kevin Kai Wei Low → Gabriel Rebeiz**, 2021.
- **Gökhan Gültepe → Gabriel Rebeiz**, 2021 (metadata author "Gultepe, Gokhan";
  title-page spelling used).

### Tentzeris remainder (1)
- **Terence Wu → Manos M. Tentzeris**, phd, Georgia Tech, 2011. Tentzeris CV
  (Nov 2025) "Graduated Ph.D. Students" #12: "T.Wu … Period Advised: Fall
  2006-Spring 2011, GRADUATED: 4/2011". Full name from the GT dissertation
  record (2011, handle 1853/41098) and IEEE TAP 2010 author bio.

## Chinese names added (3)
Xumeng Zhang=张续猛， Ming Wang=王明， Ming Liu=刘明 — all `native`, each with a
Chinese official page (Fudan/UCAS) tying the characters to the English byline.
He Qian=钱鹤 already in `name_zh.csv`, not repeated. Zhaoxin Hu, Kevin Kai Wei
Low, Terence Wu: no character evidence found, left blank (no guessing).

## Zero-edge targets and why

### He Qian （钱鹤） — 0
Searched: `site:thurid.lib.tsinghua.edu.cn 钱鹤 导师 学位论文` (only surfaces
Wu Huaqiang's scholar page listing Qian, He as co-author; no Qian He
dissertation-supervision list located), `"导师：钱鹤" 清华 博士论文`,
`"导师钱鹤" OR "师从钱鹤"` (only hit: an undergraduate research-assistant CV
line "导师：钱鹤教授" 2012–2014, not a degree advisor), Tsinghua outstanding
doctoral dissertation lists (no Qian entry). Known group members （章文强 etc.)
still appear only as team/corresponding-author, never with a 导师 field.
Background: PhD Xi'an Jiaotong 1990; IMECAS 1990.12–2006.05 (director
2001.09–2006.05); Tsinghua from 2009.01.

### Other IMECAS advisors — 0 beyond Liu Ming
朱慧珑 / 叶甜春 / 韩郑生 / 刘新宇 etc.: still no graduate list with an advisor
field on a public official page. Leads **not** entered (third-party mirrors
only, or unclear degree attribution — 争议即隐藏）:
- 徐彦楠 → 刘明 and 王渊 → 罗庆： 2025 CAS outstanding-dissertation preliminary
  list via third-party docx mirror; XMU faculty page for 徐彦楠 confirms
  IMECAS 硕博连读 2017–2022 but names no advisor.
- 张颖 → 刘明： 2024 Beijing outstanding-dissertation recommendation list via
  third-party mirrors; USTC news calls her 微电子所博士研究生 with 刘明 as
  corresponding author — no advisor wording.
- 袁鹏 → 刘明： "从硕士到博士" joint-training wording, but doctoral degree
  institution/year unclear (also appears in Lanzhou Univ. 2015 doctoral roster).

### Wooley — 0 new (13 already in graph)
SearchWorks surfaces only existing students plus Luan Ray Nguyen (2012) and
Alireza Dastgheib (2013), whose primary advisor is Murmann (Wooley committee
only) — excluded. Hyunsik Park rechecked: group page "Faculty: Bruce Wooley /
Student: Hyunsik Park" + PhD 2008 still conflicts with 2009/IEEE-bio clues;
kept out per hard discipline. Earlier missing names (Tabatabaei, Thompson,
Pan, Vleugels, Shirvani Mahdavi, Kaviani, Barkin, Nathawad, Nam, Limotyrakis,
Kulchycki, Kavousian, Abusleme) still lack advisor wording.

### Laskar — 0 new (15 already in graph)
GT repository hits are all existing students. Early graduates (Anh-Vu Pham,
Perumana, Sarkar, Yoo, Sutono, Matinpour, Staiculescu, Liang, Chen, Arvind
Raghavan, Gebara, Davis, Chun, Maeng, Yunseo Park, Banerjee, Bien,
Mukhopadhyay, Mi-Young Ahn, Chandramouli, An, Oh-Hyeon Lee) still only have
Academic Tree "Unverified" clues, no advisor wording. MS theses excluded
(PhD-only scope).

### Tentzeris other remainders — not entered
- I.-K. Kim (Yonsei, co-advisor J.-G. Yook, graduated Apr 2006 per Tentzeris
  CV): full name not verified — initials only, kept out.
- Anya N. Traille doctorate (LAAS-CNRS, co-advisor H. Aubert, graduated Fall
  2014 per CV): degree-granting institution unverified (LAAS is a lab); her MS
  2009 edge already in graph. Kept out.
- H. Lee (2013): still no source text.
- Ali Alreshaid dual-advisor conflict (existing single edge vs GT record
  including Sharawi): existing edge untouched.

### Rebeiz other remainders — not entered
Ramadan A. Alhalabi (2010) and Carson R. White (2008) still only third-party
mirrors (opac.uc.edu.ph / scispace). Yusuf Atesal, Ozgur Inac, Sang-Young Kim,
Woorim Shin: no advisor wording. Bon-Hyun Ku postdoc, Steven Mollenkopf MS
secondhand — out of scope. Po Chun Chen (2024): chair is Shadi A. Dayeh,
Rebeiz committee only.

### Kaiyuan Yang — 0 (retrieval path)
- Dissertation-title search: only Michigan ECE PhD Defenses 2017 page
  (defense 2017-05-11, no advisor named).
- Deep Blue: no Kaiyuan Yang dissertation record (the IoT-systems dissertation
  that surfaces is another author's).
- Michigan ECE "Alumni in Academia" (opened): entry reads "Kaiyuan Yang (PHD
  2017; Dennis Sylvester)" — unlike most entries it omits the "Advisor:" label,
  and no Chair/advisor wording was found anywhere else; consistent with the
  previous batch's call, kept at 0 rather than inferring from page layout.
- Rice SIMS page: degrees only (MS 2014 / PhD 2017 Michigan, BS Tsinghua 2012),
  no advisor wording.

## Files
- `data/advisor_edges_phase3c_batchC.csv` — 7 edges
- `data/name_zh_phase3c_batchC.csv` — 3 names
- `data/field_tags_phase3c_batchC.csv` — 8 tags (Steyaert analog; Zhang/Wang/Liu
  device; Hu/Low/Gültepe/Wu rf)
- This log. Not merged, not pushed.
