# Advisor verification — Phase 3c batch B

Date: 2026-12-30. Base: public repo commit `a3213e9` (2,103 advisor edges, 471 Chinese-name records).
This batch only adds data files; the main tables were not merged and nothing was pushed.

Scope and rules: PhD / co-advised PhD only (MS and postdoc excluded). Every edge was checked by
opening the public source page (dissertation approval page / Advisor-Chair field, official alumni
or theses-awarded list, official news, or the student's own page) and quoting its wording in
`evidence_note`. Co-authorship, same-lab membership, corresponding authorship, or acknowledgments
alone were not treated as evidence. Disputed or unverifiable cases were left out and recorded below.
New edges were deduplicated against `data/advisor_edges.csv` on normalized (student, advisor):
zero duplicates. Chinese names were only to be filled with public evidence; none qualified (see §6).

Result: **30 new edges** — Ken Yang 3, Saibal Mukhopadhyay 8, Sudhakar Yalamanchili 10,
Tomás Palacios 3, Gerhard Klimeck 6. Chinese-name additions: **0**. Field tags: **33**
(3 advisors + 30 students; Palacios and Klimeck already had `device` tags).

## 1. UCLA — Chih-Kong Ken Yang (main table: 0 → +3)

No maintained alumni list exists; the group people page lists only the professor and current
students. Coverage below is a dissertation-record subset, not the full graduate roster.

| Student | Year | Evidence |
|---|---|---|
| Mozhgan Mansuri | 2003 | UCLA dissertation, "Chih-Kong Ken Yang, Committee Chair" (PDF hosted on a Texas A&M course page) |
| Tamer A. Mohammed Ali | 2012 | UCLA eScholarship dissertation, "Professor Chih-Kong Ken Yang, Chair" |
| Mahmoud M Rashad Ibrahim Elhebeary | 2021 | UCLA 2021 Doctoral Celebration Program, PhD section, "…Electrical & Computer Engineering/ Chih-Kong Ken Yang" (program/advisor format verified against surrounding entries; publishes as Mahmoud Elhebeary) |

Not included: Aida Varzaghani (PhD candidate c.2001, co-authorship only, no graduation/Chair
record found); Li-Yang Chen (PhD candidate in 2021, graduation not verified); Ashutosh Devendra
Shiledar 2018 (MS thesis, Chair Yang — MS out of scope). Dissertations where Yang was only a
committee member under another Chair (e.g. Tyagi 2024/Razavi, Esmaeelzadeh 2019/Pamarti,
Dihang Yang 2019/Abidi) were excluded. Yang's Chinese name 楊志剛 is already in the main
`name_zh.csv`, so it is not repeated here.

## 2. Georgia Tech — Saibal Mukhopadhyay (main table: 0 → +8)

No GREEN Lab alumni list found. Georgia Tech reported in 2018 that Mukhopadhyay had graduated
15 PhD and 7 MS students, so the 8 below are a verified subset, not full coverage. Sung Kyu Lim
(35 edges already in the main table) was not repeated.

Dissertation Advisor field (Georgia Tech repository), Doctor of Philosophy:
Francesco Barale 2010; Borislav P. Alexandrov 2015 (news: Boris Alexandrov); Denny Lie 2015;
Mohammad Faisal Amir 2018; Arvind Singh 2019; Yun Long 2019.

Other official/personal records: Hemant Kumawat 2025 (own homepage: PhD Georgia Tech with
Mukhopadhyay, completed 2025 — noted as weaker evidence); Minki Cho, year left blank
(Georgia Tech ECE news, 2014-06-20: "Minki Cho, Mukhopadhyay's Ph.D. graduate"; graduation
year not verified).

Not included: Burhan Ahmad Mudassar (2015 degree is MS with Advisor Mukhopadhyay; a 2021 PhD
thesis record exists but its advisor was not verified in a primary source); Subho Chatterjee and
Mitchelle Rasquinha (news names them jointly under Mukhopadhyay/Yalamanchili without assigning
advisors; Rasquinha is MS 2011); Minah Lee 2019 and Beomseok Kang 2022 (MS); Sudarshan Sharma
2025 (master's thesis despite "my Ph.D. advisor" acknowledgment); current students.
Acknowledgment lists in the dissertations above name further GREEN Lab PhD graduates
(e.g. Amit Trivedi, Monodeep Kar, Jaeha Kung, Duckhwan Kim, Taesik Na) — used only as leads,
not entered without per-person Advisor verification.

## 3. Georgia Tech — Sudhakar Yalamanchili (main table: 0 → +10)

No complete alumni list found. Georgia Tech ECE's memorial page states he graduated 22 PhD
students (died 2019-03-23), so the 10 below are a verified subset. The CASL people page mixes
graduates with current/MS students and was used only where it states direction and graduation.

| Student | Year | Evidence |
|---|---|---|
| Gregory Diamos | 2011 | CASL page: PhD graduate "studied under the direction of Professor Sudhakar Yalamanchili", graduated 2011 |
| Jeffrey Young | 2013 | Own page: defended PhD Aug 2013 "working under Dr. Sudhakar Yalamanchili" |
| William J. Song | 2015 | Dissertation Advisor field |
| Haicheng Wu | 2015 | Dissertation Advisor field (third-party mirror of the dissertation, disclosed) |
| Indrani Paul | 2015 | Repository record "Directed by Dr. Sudhakar Yalamanchili" |
| Eric Anger | 2016 | Dissertation Advisor field |
| Syed Minhaj Hassan | 2016 | Dissertation Advisor field |
| Suk Chan Kang | 2019 | Dissertation Advisor field; acknowledgments note advisor change from Jongman Kim |
| Bahar Asgari | 2021 | co-advised: "my late advisor Dr. Sudhakar Yalamanchili", completed under Hyesoon Kim |
| Blaise-Pascal Tine | 2024 | co-advised: "my late advisor, Dr. Sudhakar Yalamanchili", advisor Hyesoon Kim |

Not included: Nawaf Almoosa 2013 and Andrew Kerr 2012 (CASL graduation noted, advisor not
stated in a primary source); Chad Kersey and Nikhil Sathe (jointly attributed to
Mukhopadhyay/Yalamanchili in news, individual advisor unverified); Naila Farooqui (supervised
by Schwan and Yalamanchili, graduation unverified); Rajaram Krishnamurthy 2003 / Craig Ulmer
2002 (Mathematics Genealogy only); Subramanian Ramaswamy 2008 (unverified secondary listing);
CASL MS graduates (Rasquinha 2011, Meghana Gupta 2016, Ifrah Saeed 2014, etc.) and current
students.

## 4. MIT — Tomás Palacios gap fill (main table: 25 → +3)

The Palacios alumni page could only be retrieved through the A–C segment, so MTL Theses Awarded
lists were used instead. MTL 2021 PH.D. section contains no Palacios graduate.

| Student | Year | Evidence |
|---|---|---|
| Daniel Piedra | 2018 | MTL Annual Report 2018, Theses Awarded PH.D.: "Daniel Piedra (t. palacios)"; year is report year |
| Yiyue Luo | 2024 | co-advised: MTL 2024 PH.D. "Yiyue (Alyssa) Luo (t. palacios)"; UW bio "advised by Professor Wojciech Matusik and Professor Tomas Palacios" |
| Pao-Chuan Shih | 2023 | MTL 2024 PH.D. "Pao-Chuan Shih (t. palacios)"; thesis/profile year 2023, so degree_year=2023 with the discrepancy disclosed |

Not included: Jinwook Chung 2011 (MIT PhD thesis record and MTL "J. W. Chung (t. palacios)"
exist, but no single primary source yet ties full name + PhD + Palacios as advisor; co-authorship
alone not used); Gillian Micale (advisor wording not verified); Christian Lopez Angeles (still
PhD student; 2025 S.M. only); Jung-Han (Sharon) Hsia and Pradyot Yadav (MTL 2024 S.M.).
Remaining gaps: alumni D–Z segment and MTL 2022 PH.D. section not fully retrieved.

## 5. Purdue — Gerhard Klimeck gap fill (main table: 28 → +6)

Klimeck's CV (Jan 2023) states 43 graduated PhD students; the previous list reached only 2017.
The 6 below are Purdue dissertation records (Committee Chair / Co-Chair fields). After this batch
34 of 43 are covered; about 9 remain unidentified, mainly 2019–2023, for which no public list
was found.

Pengyu Long 2017 (Chair); Tarek A. Ameen Beshari 2018 (Chair, "Major Professor: Gerhard
Klimeck"; journals: Tarek A. Ameen); Daniel Valencia 2018 (Chair); Daniel Felipe Mejia Padilla
2018 (co-advised, Chair Klimeck / Co-Chair Tillmann Kubis; commonly Daniel Mejia);
Rifat Ferdous 2018 (Chair); Harshad Sahasrabudhe 2018 (co-advised, Physics, Co-Chair Klimeck
under Michael Manfra).

Not included: James A. Charles 2016 (MS); Samik Mukherjee (master's segment of alumni page, no
PhD record); David Saenz, Srikant Srinivasan, Abu Naser Zainuddin ("Former Ph.D. Students",
graduation unclear); one unnamed alumni entry "Co-advised w/ Mark Lundstrom" (identity unknown).

## 6. Chinese names and field tags

Chinese-name additions: **0** — `name_zh_phase3c_batchB.csv` contains only the header.
No public evidence was found for Chinese names of this batch's Chinese-origin students
(Yun Long, Haicheng Wu, Yiyue Luo, Pao-Chuan Shih, Pengyu Long, etc.); none were guessed from
pinyin. Ken Yang's 楊志剛 already exists in the main table.

Field tags (`field_tags_phase3c_batchB.csv`, 33 rows, deduplicated against the main table):
Ken Yang, Mukhopadhyay, Yalamanchili and their 21 students → `digital`; Palacios's and
Klimeck's 9 new students → `device` (both advisors already tagged `device` in the main table).
