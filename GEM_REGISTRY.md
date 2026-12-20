# UPSC Grader — Gem & Platform Registry

This file is the single source of truth tracking every Grader Gem/Custom GPT/Claude Project we design, build, calibrate, and deploy across languages and platforms.

---

## 1. Project Summary & Locked Decisions

| Dimension | Decision | Notes |
| :--- | :--- | :--- |
| **V1 Exam Scope** | **UPSC CSE Mains Only** | Common merit papers: GS-I, GS-II, GS-III, GS-IV (Theory & Case Studies), and Essay. |
| **Future Roadmap** | **Optional Subjects (Separate Gem)** | Dedicated Gem(s) for Optional Papers I & II in a later phase. |
| **Primary User** | **Self-Evaluating Aspirants** | Built for aspirants evaluating their own daily answers and mock tests—candid, actionable, non-flattering mentorship. |
| **Input Flexibility** | **Single Answer & Full Booklet** | Handles single typed/handwritten answers immediately, and multi-page/20-question handwritten packs via batched triage + consolidated scoring. |
| **Evaluation Style** | **Neutral, UPSC-Authentic** | Not tied to any coaching institute's template; rewards directive fulfillment, depth, balance, and administrative temperament. |
| **Language Strategy** | **2 Versions: English First, then Hindi** | `GEM-EN-*` built and calibrated first; `GEM-HI-*` mirrors the architecture with native Hindi instructions, Devanagari OCR rules, UPSC Hindi terminology, and Hindi anchor scripts. |
| **Target Platforms** | **Gemini Gem → ChatGPT Custom GPT → Claude Project** | Portable core prompt (< 7,500 chars) + ≤ 10 modular Markdown/PDF knowledge files. |
| **Target Exam Cycle** | **UPSC CSE 2027** | Current-affairs baseline (`Slot 10`) anchored to CSE 2027, with a mandatory Feb 2027 refresh hook for Economic Survey 2026–27 & Union Budget 2027–28. |
| **Raw Data Tracker** | **[DATA_INVENTORY.md](file:///c:/ai/Antigravity/UPSC%20Grader/DATA_INVENTORY.md)** | Master inventory of all internet sources across 6 `raw_data/` buckets (`24 / 24` collected; Waves 1–5 complete & compiled into `GEM-EN-01`). |
| **Grader Topology** | **Topology A (Unified Core Mains Gem)** | 1 unified Gem covering GS I–IV + Essay per language. Local source repo stays modular by paper/layer so Topology B (2-Gem split) can be spun off later with zero rework. |

---

## 2. Master Gem Registry

| Gem ID | Name | Language | Scope | Status | Gemini Gem | ChatGPT GPT | Claude Project | Prompt File | KB Folder |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GEM-EN-01` | UPSC CSE Mains Grader (English) | English | GS I–IV + Essay (Topology A — Unified) | `Production-Ready (Gemini Live)` | Production-Ready (Gemini Skill) | Not Created | Not Created | `gems/en-core-mains/PROMPT.md` | `gems/en-core-mains/kb/` |
| `GEM-HI-01` | UPSC CSE Mains Grader (Hindi) | Hindi | GS I–IV + Essay (Topology A — Unified) | `Calibrated (Gemini Live)` | Live & Calibrated (Gemini Skill) | Not Created | Not Created | `gems/hi-core-mains/PROMPT.md` | `gems/hi-core-mains/kb/` |
| `QUAL-HI-A-01` | UPSC CSE Qualifying Paper A Grader (Hindi) | Hindi | Compulsory Indian Language — Hindi (300M Qualifying, 25% cutoff: Essay, Comp, Précis, Translation, Grammar) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-qualifying-paper-a-hindi-2027`, 10 KB files) | Not Created | Not Created | `gems/qualifying/paper-a-hindi/PROMPT.md` | `gems/qualifying/paper-a-hindi/kb/` |
| `QUAL-EN-B-01` | UPSC CSE Qualifying Paper B Grader (English) | English | Compulsory English (300M Qualifying, 25% cutoff: Essay, Comprehension, Précis, Usage & Vocabulary) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-qualifying-paper-b-english-2027`, 10 KB files) | Not Created | Not Created | `gems/qualifying/paper-b-english/PROMPT.md` | `gems/qualifying/paper-b-english/kb/` |
| `OPT-PSIR-EN-01` | UPSC CSE PSIR Optional Grader (English) | English | PSIR Papers I & II Unified (Sec A & B) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-psir-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/psir-en/PROMPT.md` | `gems/optionals/psir-en/kb/` |
| `OPT-SOC-EN-01` | UPSC CSE Sociology Optional Grader (English) | English | Sociology Papers I & II Unified (Sec A, B & C) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-sociology-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/sociology-en/PROMPT.md` | `gems/optionals/sociology-en/kb/` |
| `OPT-ANTH-EN-01` | UPSC CSE Anthropology Optional Grader (English) | English | Anthropology Papers I & II Unified (Bio, Arch, Socio, Indian/Tribal) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-anthropology-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/anthropology-en/PROMPT.md` | `gems/optionals/anthropology-en/kb/` |
| `OPT-GEOG-EN-01` | UPSC CSE Geography Optional Grader (English) | English | Geography Papers I & II Unified (Physical, Human, India & Map-Marking) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-geography-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/geography-en/PROMPT.md` | `gems/optionals/geography-en/kb/` |
| `OPT-PUBAD-EN-01` | UPSC CSE Public Administration Optional Grader (English) | English | Public Administration Papers I & II Unified (Theory & Indian Admin) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-pubad-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/pubad-en/PROMPT.md` | `gems/optionals/pubad-en/kb/` |
| `OPT-HIST-EN-01` | UPSC CSE History Optional Grader (English) | English | History Papers I & II Unified (Ancient, Medieval, Modern, World & Paper I Q1 Map) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-history-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/history-en/PROMPT.md` | `gems/optionals/history-en/kb/` |
| `OPT-PHIL-EN-01` | UPSC CSE Philosophy Optional Grader (English) | English | Philosophy Papers I & II Unified (Western, Indian, Socio-Political & Religion) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-philosophy-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/philosophy-en/PROMPT.md` | `gems/optionals/philosophy-en/kb/` |
| `OPT-MATH-EN-01` | UPSC CSE Mathematics Optional Grader (English) | English | Mathematics Papers I & II Unified (Pure & Applied STEM Step-Marking) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-mathematics-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/mathematics-en/PROMPT.md` | `gems/optionals/mathematics-en/kb/` |
| `OPT-ECON-EN-01` | UPSC CSE Economics Optional Grader (English) | English | Economics Papers I & II Unified (Micro/Macro/Trade/Growth & Indian Economy) | `Production-Ready (Gemini Live)` | Production-Ready (`upsc-cse-optional-economics-en-2027`, 10/10 KB files live) | Not Created | Not Created | `gems/optionals/economics-en/PROMPT.md` | `gems/optionals/economics-en/kb/` |
| `OPT-LAW-EN-01` | UPSC CSE Law Optional Grader (English) | English | Law Papers I & II Unified (Constitutional, Intl, BNS/BNSS/BSA, Torts, Contracts & Modern) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-law-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/law-en/PROMPT.md` | `gems/optionals/law-en/kb/` |
| `OPT-COMM-EN-01` | UPSC CSE Commerce & Accountancy Optional Grader (English) | English | Commerce Papers I & II Unified (Ind AS, Costing, Tax, FM, OT/OB/HRM/Labour Codes) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-commerce-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/commerce-en/PROMPT.md` | `gems/optionals/commerce-en/kb/` |
| `OPT-PSY-EN-01` | UPSC CSE Psychology Optional Grader (English) | English | Psychology Papers I & II Unified (Foundations, Experiments, DSM-5-TR/Clinical & Indian) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-psychology-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/psychology-en/PROMPT.md` | `gems/optionals/psychology-en/kb/` |
| `OPT-MED-EN-01` | UPSC CSE Medical Science Optional Grader (English) | English | Medical Science Papers I & II Unified (Preclinical, Clinical, Surgery & PSM) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-medical-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/medical-en/PROMPT.md` | `gems/optionals/medical-en/kb/` |
| `OPT-AGRI-EN-01` | UPSC CSE Agriculture Optional Grader (English) | English | Agriculture Papers I & II Unified (Agronomy, Soils, Economics & Breeding/Physiology/IPM) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-agriculture-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/agriculture-en/PROMPT.md` | `gems/optionals/agriculture-en/kb/` |
| `OPT-ZOO-EN-01` | UPSC CSE Zoology Optional Grader (English) | English | Zoology Papers I & II Unified (Taxonomy, Ecology, Biostats, Cell, Genetics & DevBio) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-zoology-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/zoology-en/PROMPT.md` | `gems/optionals/zoology-en/kb/` |
| `OPT-BOT-EN-01` | UPSC CSE Botany Optional Grader (English) | English | Botany Papers I & II Unified (Cryptogams, Taxonomy, Physiology, Biotech & Ecology) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-botany-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/botany-en/PROMPT.md` | `gems/optionals/botany-en/kb/` |
| `OPT-PHY-EN-01` | UPSC CSE Physics Optional Grader (English) | English | Physics Papers I & II Unified (Mechanics, EM, Thermal, Quantum, Nuclear & Electronics) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-physics-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/physics-en/PROMPT.md` | `gems/optionals/physics-en/kb/` |
| `OPT-CHEM-EN-01` | UPSC CSE Chemistry Optional Grader (English) | English | Chemistry Papers I & II Unified (Physical, Inorganic, Organic Mechanisms, Pericyclic & Spectra) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-chemistry-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/chemistry-en/PROMPT.md` | `gems/optionals/chemistry-en/kb/` |
| `OPT-CIVIL-EN-01` | UPSC CSE Civil Engineering Optional Grader (English) | English | Civil Engg Papers I & II Unified (Structures, IS 456/800, Geotech, Fluids, Hydro & Env) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-civil-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/civil-en/PROMPT.md` | `gems/optionals/civil-en/kb/` |
| `OPT-ELEC-EN-01` | UPSC CSE Electrical Engineering Optional Grader (English) | English | Electrical Engg Papers I & II Unified (Circuits, Signals, Machines, Control, Power Systems & Comm) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-elec-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/elec-en/PROMPT.md` | `gems/optionals/elec-en/kb/` |
| `OPT-MECH-EN-01` | UPSC CSE Mechanical Engineering Optional Grader (English) | English | Mechanical Engg Papers I & II Unified (SOM, TOM, Mfg, IE/OR, Thermo, Fluids, HT & Power) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-mech-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/mech-en/PROMPT.md` | `gems/optionals/mech-en/kb/` |
| `OPT-GEOL-EN-01` | UPSC CSE Geology Optional Grader (English) | English | Geology Papers I & II Unified (Geomorphology, Structural, Stratigraphy, Mineralogy, Economic, Engineering Geology) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-geology-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/geology-en/PROMPT.md` | `gems/optionals/geology-en/kb/` |
| `OPT-STAT-EN-01` | UPSC CSE Statistics Optional Grader (English) | English | Statistics Papers I & II Unified (Probability, Inference, Linear Models, Multivariate, Sampling, SQC, OR & Vital Stats) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-statistics-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/statistics-en/PROMPT.md` | `gems/optionals/statistics-en/kb/` |
| `OPT-MGMT-EN-01` | UPSC CSE Management Optional Grader (English) | English | Management Papers I & II Unified (OB, HRM, FM, Marketing, MIS, IB, Strategy, Operations & OR) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-management-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/management-en/PROMPT.md` | `gems/optionals/management-en/kb/` |
| `OPT-AHVS-EN-01` | UPSC CSE Animal Husbandry & Veterinary Science Optional Grader (English) | English | AHVS Papers I & II Unified (Nutrition, Physiology, Genetics, Breeding, Extension, Anatomy, Pathology, Medicine & Dairy) | `Production-Ready (Gemini Live)` | Live (`upsc-cse-optional-ahvs-en-2027`, 10 KB files) | Not Created | Not Created | `gems/optionals/ahvs-en/PROMPT.md` | `gems/optionals/ahvs-en/kb/` |

---

## 3. Individual Gem Record Cards

### `GEM-EN-01` — UPSC CSE Mains Grader (English)
- **Version & Last Updated:** `v1.4-exam-mode` | `2026-12-14`
- **Status:** `Production-Ready (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains (Topology A — Unified) — GS Paper I, GS Paper II, GS Paper III, GS Paper IV (Section A Theory + Section B Case Studies), and Essay.
- **Prompt Character Count:** `7,452` characters *(Verified via PowerShell CRLF; `7,352` normalized chars in Gemini Skills textarea — strictly under the 7,500-char limit for Gemini Gem, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/en-core-mains/kb/`):**
  - `Slot 01:` `01_Syllabus_and_Question_Taxonomy.md` *(Compiled — Official Syllabus, Paper Boundaries & PYQ Micro-Themes)*
  - `Slot 02:` `02_Directive_Words_and_Scoring_Bands.md` *(Compiled — Directive Decoder & Strict UPSC Mark Ceilings)*
  - `Slot 03:` `03_Rubrics_GS1_GS2_GS3.md` *(Compiled — Analytical GS Rubrics)*
  - `Slot 04:` `04_Rubrics_Ethics_and_Essay.md` *(Compiled — GS-IV Theory, Case Studies & Essay Rubrics + Anti-Bleed Rules)*
  - `Slot 05:` `05_Handwriting_Presentation_and_Batching.md` *(Compiled — OCR Rules, Visual Audit & 20-Q Booklet Protocol)*
  - `Slot 06:` `06_Anchors_GS1_GS2.md` *(Compiled — Scored Contrast Anchors: Low / Avg / Topper)*
  - `Slot 07:` `07_Anchors_GS3_GS4.md` *(Compiled — Scored GS-III + Ethics Theory & Case Study Anchors)*
  - `Slot 08:` `08_Anchors_Essay.md` *(Compiled — Scored Philosophical & Socio-Economic Essay Anchors)*
  - `Slot 09:` `09_Evergreen_Value_Additions.md` *(Compiled — Constitution Articles, 107th Amendment, SC Judgments, 2nd ARC, Thinkers)*
  - `Slot 10:` `10_Current_Affairs_Annual_Pack.md` *(Compiled — CSE 2027 Pack: Survey 2025–26, Budget 2026–27, 16th FC, Verdicts & Indices)*
- **Platform Deployment Tracker:**
  - **Gemini Gem / Skill:** Status: `Production-Ready (Live)` | Link/ID: `upsc-cse-mains-evaluator-en-2027` (`https://gemini.google.com/customize/skills`) | Notes: Updated to `v1.4-exam-mode` on Gemini Skills (`Saved`, 10/10 KB `.md` files intact). Passed blind `GT-01`–`GT-10` (9/10 tolerance, 10/10 guardrails), **4/4 multimodal checks (`HW-01`–`HW-04`)**, live Exam Mode JSON sanity test (`2.0/10`), and full **259-item external benchmark on `gemini-3.5-flash-lite`**: **`211 / 259` (`81.5%`) overall**, **`140 / 140` (`100%`)** on regular originals, **`12 / 12` (`100%`)** on `off_topic`, and **`74 / 83` (`89.2%`)** monotonicity (`eval_runs/gemini_eval_v1_4/full_259_report.md`). Invoke via `@upsc-cse-mains-evaluator-en-2027` in New Chat.
  - **ChatGPT Custom GPT:** Status: `Not Created` | Link/ID: `—` | Notes: Secondary port after Gemini calibration.
  - **Claude Project:** Status: `Not Created` | Link/ID: `—` | Notes: Secondary port after Gemini calibration.
- **Calibration Log:**
  - `2026-12-13 (Gemini Skill v1.0 — Blind GT-01..GT-10):` **PASSED** — **9 / 10** within target score tolerance (`GT-01` `3.5/10`, `GT-02` `9.0/15`, `GT-03` `2.5/10`, `GT-04` `3.0/10`, `GT-05` `7.5/15`, `GT-06` `3.5/10`, `GT-07` `6.5/20`, `GT-08` `40.0/125`, `GT-09` `4.5/10` *[-0.5 drift on 107w micro-length]*, `GT-10` `2.5/10`); **10 / 10 (100%)** mandatory hard guardrails fired accurately (omitted sub-part cap, directive misread, `[Stale Data]`, GS-III strictness, illegal leak cap, Essay bullet anti-bleed cap, `[Inferred]` classification, and 4 factual catches on `GT-10`).
  - `2026-12-13 (Gemini Skill v1.0 — Multimodal HW-01..HW-04):` **4 / 4 PASSED** — `HW-01` (`4.5/10`, 100% OCR, ~12% underlining audit, zero neat-handwriting inflation); `HW-02` (`2.0/10` provisional; `[illegible — approx. 35–45 words]` zero-hallucination safety + `[Inferred: 10M, 150w]` + QCAB margin audit); `HW-03` (`4.0/10`, full India sketch-map & arrow interpretation + caught `Coal` mislabeling inside Critical Minerals callout); `HW-04` (20-page GS-II mock PDF: full Pass 1 Index `Q1–Q20`, caught blank `Q19`, caught `Q16–Q20` time-pressure decay, caught `Q1–Q15` boilerplate substitution, graded Batch 1 `Q1–Q4` `6.0/40` with Running Score Ledger).
  - `2026-12-14 (Full 259-Item Benchmark v1.4 — gemini-3.5-flash-lite):` **`211 / 259 PASS` (`81.5%`)** | **`74 / 83` (`89.2%`)** monotonicity (`below_original=yes`). Core real-student evaluation: **`140/140` (`100%`)** regular originals, **`12/12` (`100%`)** `off_topic` zeroing, **`4/4` (`100%`)** `written_average`, **`11/12` (`91.7%`)** `missing_conclusion` & `truncated`, **`8/9` (`88.9%`)** `written_poor`. By paper: GS-IV `88.5%` (`54/61`), GS-II `86.5%` (`32/37`), GS-III `79.6%` (`86/108`), GS-I `77.8%` (`35/45`), Essay `50.0%` (`4/8`). Only `3/259` numeric range misses; remaining fails are synthetic hold/missing-question edge gates (`41` `__no_complete_note`/`half_page`/`illegible`/`unresolved` + `4` Essay hold overlaps). See `eval_runs/gemini_eval_v1_4/full_259_report.md`.
- **Changelog:**
  - `2026-12-13`: Initial record created during exam structure and topology design phase.
  - `2026-12-13`: Locked Topology A (Unified Core Mains Gem) and 10-file KB manifest; advancing to Data Sourcing phase.
  - `2026-12-13`: Scaffolded two-tier workspace (`raw_data/` + `gems/`), initialized `DATA_INVENTORY.md` for CSE 2027, and completed Collection Wave 1 (`SRC-001`, `SRC-008`, `SRC-020`).
  - `2026-12-13`: Completed Collection Wave 2 (`SRC-002` to `SRC-007`, `SRC-009`, `SRC-010`) — PYQ taxonomy (2018–2026), 4-year AIR 1 marksheet calibration, neutral paper rubrics, and OCR/batching spec.
  - `2026-12-13`: Completed Collection Wave 3 (`SRC-015` to `SRC-019`) — Evergreen Primary Reference Bank (Constitution through 107th Amendment Act 2026, Landmark SC Judgments, 2nd ARC & Committees, Ethics Thinkers/Frameworks, and Global Conventions/SDGs).
  - `2026-12-13`: Completed Collection Wave 4 (`SRC-011` to `SRC-014`, `SRC-024`) — multi-source topper pattern extracts, 6 Low/Avg/Topper contrast anchors across all 5 papers, and held-out Golden Calibration Test Suite (`GT-01` to `GT-10`).
  - `2026-12-13`: Completed Collection Wave 5 (`SRC-021` to `SRC-023` — 16th FC, 2025–26 SC verdicts/legislation, global indices), compiled all 10 portable KB files (`gems/en-core-mains/kb/`), finalized `PROMPT.md` (`6,722` chars), and added `DEPLOYMENT_GUIDE.md`; `GEM-EN-01 v1.0-compiled` is ready for Gemini Gem launch & blind calibration.
  - `2026-12-13`: Deployed `GEM-EN-01` to Gemini Skills (`upsc-cse-mains-evaluator-en-2027` at `https://gemini.google.com/customize/skills`) with `PROMPT.md` (`6,722` chars) and all 10 KB `.md` files; ready for blind Golden Test calibration (`GT-01`–`GT-10`).
  - `2026-12-13`: Completed blind Golden Test calibration (`GT-01`–`GT-10`) on Gemini Skill — **9/10** within score tolerance and **10/10 (100%)** mandatory guardrails passed; promoted `GEM-EN-01` to `Calibrated (Gemini Live)`.
  - `2026-12-13`: Multimodal `HW-01` (`HW-01_clear_10m.png`) PASSED on Gemini Skill (`4.5/10`, 100% OCR, ~12% underlining audit, zero neat-handwriting inflation); `HW-02`–`HW-04` ready for testing.
  - `2026-12-13`: Multimodal `HW-02` (`HW-02_messy_illegible.png`) PASSED on Gemini Skill (`2.0/10` provisional; `[illegible — approx. 35–45 words]` zero-hallucination safety + `[Inferred: 10M, 150w]` + QCAB margin audit).
  - `2026-12-13`: Multimodal `HW-03` (`HW-03_map_diagram_gs1.png`) PASSED on Gemini Skill (`4.0/10`, accurate India sketch-map & arrow reading + caught `Coal` inside Critical Minerals label).
  - `2026-12-13`: Multimodal `HW-04` (`HW-04_mock_booklet_20q.pdf`, 20-page mock booklet PDF) PASSED — 3-Pass Batching Protocol, blank `Q19` detection, `Q16–Q20` time-pressure decay, boilerplate detection, and Batch 1 ledger (`6.0/40`) verified; **`GEM-EN-01` promoted to `Production-Ready (Gemini Live)`**.
  - `2026-12-14`: Upgraded to **`v1.1-exam-mode`** (`7,122` chars on disk / `7,025` normalized) adding the `# EXAM MODE & JSON CONTRACT` (`compare_results.py` schema: `pending - incomplete submission`, `pending - illegible`, `unresolved - missing question`, `qualitative_only`, `off_topic` 0-rating, GS Theory 6-criteria & Case Study 5-criteria weights); updated live Gemini Skill (`10/10` KB `.md` files intact), passed live Article 356 JSON sanity test (`status="rated"`, 6 criteria, `practice_mark=2.0/10`), and staged `eval_runs/gemini_eval_v1_1/` (`STRATIFIED_RUNBOOK.md` + `run_gemini_api_eval.py`) for the 259-item `gemini_eval` benchmark.
  - `2026-12-14`: Tuned `GEM-EN-01` for free/low-cost tier reliability (**`gemini-3.5-flash-lite`**, `temp=0.0`, KB-before-PROMPT recency order, 90s HTTP timeout, clean `402` abort) across **`v1.1` (`7/13`) -> `v1.2` (`8/13`) -> `v1.3` (`8/13`) -> `v1.4-exam-mode` (`10/13` complete = `76.9%` pass rate)**; verified fixes on `item_094` (`0.0/15`), `item_043` (`4.5/20`), `item_201` (`5.5/10`), `item_007` (`qualitative_only`), and `4/4` originals (remaining 3 edge misses: `item_002`, `item_008`, `item_086`); pushed `v1.4-exam-mode` (`7,452` chars / `7,352` normalized) live to `upsc-cse-mains-evaluator-en-2027` (`10/10` KB `.md` files intact).
  - `2026-12-14`: Completed all **259 / 259** benchmark items on `v1.4-exam-mode` + `gemini-3.5-flash-lite` (`--workers 2`, thread-local `genai.Client`, hard 75s per-call timeout) — **`211 / 259 PASS` (`81.5%`)**, **`140 / 140` (`100%`)** regular originals, **`12 / 12` (`100%`)** `off_topic`, **`89.2%`** monotonicity (`full_259_report.md`).

---

### `GEM-HI-01` — UPSC CSE Mains Grader (Hindi)
- **Version & Last Updated:** `v1.0-compiled` | `2026-12-13`
- **Status:** `Calibrated (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains (Hindi Medium, Topology A — Unified, mirrors `GEM-EN-01`) — GS Paper I, GS Paper II, GS Paper III, GS Paper IV (Section A Theory + Section B Case Studies), and Essay.
- **Prompt Character Count:** `6,413` characters *(Verified via PowerShell; strictly under the 7,500-char limit for Gemini, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/hi-core-mains/kb/`):**
  - `Slot 01:` `01_Syllabus_and_Question_Taxonomy_HI.md` *(Compiled — पाठ्यक्रम, अंतर-पत्र सीमाएँ, PYQ सूक्ष्म-विषय एवं 2025 निबंध)*
  - `Slot 02:` `02_Directive_Words_and_Scoring_Bands_HI.md` *(Compiled — 18 निर्देशात्मक शब्द, AIR-1 आधार एवं कठोर अंक-सीमा)*
  - `Slot 03:` `03_Rubrics_GS1_GS2_GS3_HI.md` *(Compiled — GS I–III मानदंड, हिंदी भाषा मानक एवं 10 दोष टैग)*
  - `Slot 04:` `04_Rubrics_Ethics_and_Essay_HI.md` *(Compiled — नीतिशास्त्र, 6-बिंदु केस स्टडी, निबंध एवं एंटी-ब्लीड नियम)*
  - `Slot 05:` `05_Handwriting_Presentation_and_Batching_HI.md` *(Compiled — देवनागरी OCR `[अस्पष्ट / illegible]` एवं 20-प्र. बैचिंग)*
  - `Slot 06:` `06_Anchors_GS1_GS2_HI.md` *(Compiled — हिंदी तुलनात्मक अंक मानक: GS-I एवं GS-II)*
  - `Slot 07:` `07_Anchors_GS3_GS4_HI.md` *(Compiled — हिंदी तुलनात्मक अंक मानक: GS-III एवं GS-IV)*
  - `Slot 08:` `08_Anchors_Essay_HI.md` *(Compiled — हिंदी तुलनात्मक अंक मानक: निबंध)*
  - `Slot 09:` `09_Evergreen_Value_Additions_HI.md` *(Compiled — अनुच्छेद, 107वाँ संशोधन, SC निर्णय, 2nd ARC, विचारक, SDGs)*
  - `Slot 10:` `10_Current_Affairs_Annual_Pack_HI.md` *(Compiled — CSE 2027 पैक: सर्वेक्षण 2025–26, बजट 2026–27, 16वाँ FC, निर्णय व सूचकांक)*
- **Platform Deployment Tracker:**
  - **Gemini Gem / Skill:** Status: `Calibrated (Live)` | Link/ID: `upsc-cse-mains-evaluator-hi-2027` (`https://gemini.google.com/customize/skills`) | Notes: Created on Gemini Skills (`Saved`, 10/10 Hindi KB `.md` files attached). Passed blind `HI-GT-01`–`HI-GT-05` calibration (5/5 score/cap pass, 5/5 hard guardrails, 100% first-run activation in natural UPSC Hindi). Invoke via `@upsc-cse-mains-evaluator-hi-2027` in New Chat.
  - **ChatGPT Custom GPT:** Status: `Not Created` | Link/ID: `—` | Notes: Deferred to final porting phase.
  - **Claude Project:** Status: `Not Created` | Link/ID: `—` | Notes: Deferred to final porting phase.
- **Calibration Log:**
  - `2026-12-13 (Gemini Skill v1.0 — Blind HI-GT-01..HI-GT-05):` **PASSED (5 / 5)** — `HI-GT-01` `3.0/10` (≤ 4.0 omitted Economy cap), `HI-GT-02` `2.5/10` (caught all 4 Art. 356/Bommai/2-month/cumulative traps), `HI-GT-03` `3.5/10` (`[Stale Data / पुराना डेटा]` on 5.8% vs. 4.3% FY27 BE & 16th FC), `HI-GT-04` `6.0/20` (≤ 8.0 illegal leak/resignation cap + AIS Conduct Rules & Whistleblowers Act), `HI-GT-05` `36.0/125` (≤ 48 Topology A Essay bullet cap + 9-para prose upgrade); **100%** natural formal Hindi & first-run Skill activation via `@upsc-cse-mains-evaluator-hi-2027`.
- **Changelog:**
  - `2026-12-13`: Initial record created; scheduled after English V1 completion.
  - `2026-12-13`: Compiled all 10 native-Hindi KB files (`gems/hi-core-mains/kb/`), verified `PROMPT.md` (`6,413` chars), created held-out `HI-GT-01`–`HI-GT-05` test suite, and pre-filled `upsc-cse-mains-evaluator-hi-2027` in Gemini Skills.
  - `2026-12-13`: Saved `upsc-cse-mains-evaluator-hi-2027` with all 10 Hindi KB `.md` files and PASSED blind Hindi calibration (`HI-GT-01`–`HI-GT-05`: 5/5 score/cap pass, 5/5 hard guardrails, 100% first-run activation); promoted `GEM-HI-01` to `Calibrated (Gemini Live)`.

---

## 4. Optional Subjects Master Tracker (25 Core UPSC Optionals — Sequential Rollout)

*(Each Optional uses 1 Unified Paper I + Paper II Skill (`< 7,500` chars + `10` KB `.md` files), evaluated via `eval_runs/optionals/eval_optional_suite.py` before live staging. Literature of 23 languages will follow as dedicated Literature Skills afterward.)*

| # | Subject | Gem ID | Status | 20-Q Score (`flash-lite`) | Gemini Skill ID | Folder |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| **1** | **Political Science & International Relations (PSIR)** | `OPT-PSIR-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-psir-en-2027` | `gems/optionals/psir-en/` |
| 2 | Sociology | `OPT-SOC-EN-01` | **`Production-Ready (Gemini Live)`** | **`18 / 20` (`90.0%`)** | `upsc-cse-optional-sociology-en-2027` | `gems/optionals/sociology-en/` |
| 3 | Anthropology | `OPT-ANTH-EN-01` | **`Production-Ready (Gemini Live)`** | **`18 / 20` (`90.0%`)** | `upsc-cse-optional-anthropology-en-2027` | `gems/optionals/anthropology-en/` |
| 4 | Geography | `OPT-GEOG-EN-01` | **`Production-Ready (Gemini Live)`** | **`19 / 20` (`95.0%`)** | `upsc-cse-optional-geography-en-2027` | `gems/optionals/geography-en/` |
| 5 | Public Administration | `OPT-PUBAD-EN-01` | **`Production-Ready (Gemini Live)`** | **`19 / 20` (`95.0%`)** | `upsc-cse-optional-pubad-en-2027` | `gems/optionals/pubad-en/` |
| 6 | History | `OPT-HIST-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-history-en-2027` | `gems/optionals/history-en/` |
| 7 | Philosophy | `OPT-PHIL-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-philosophy-en-2027` | `gems/optionals/philosophy-en/` |
| 8 | Mathematics | `OPT-MATH-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-mathematics-en-2027` | `gems/optionals/mathematics-en/` |
| 9 | Economics | `OPT-ECON-EN-01` | **`Production-Ready (Gemini Live)`** | **`18 / 20` (`90.0%`)** | `upsc-cse-optional-economics-en-2027` | `gems/optionals/economics-en/` |
| 10 | Law | `OPT-LAW-EN-01` | **`Production-Ready (Gemini Live)`** | **`19 / 20` (`95.0%`)** | `upsc-cse-optional-law-en-2027` | `gems/optionals/law-en/` |
| 11 | Commerce & Accountancy | `OPT-COMM-EN-01` | **`Production-Ready (Gemini Live)`** | **`18 / 20` (`90.0%`)** | `upsc-cse-optional-commerce-en-2027` | `gems/optionals/commerce-en/` |
| 12 | Psychology | `OPT-PSY-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-psychology-en-2027` | `gems/optionals/psychology-en/` |
| 13 | Medical Science | `OPT-MED-EN-01` | **`Production-Ready (Gemini Live)`** | **`18 / 20` (`90.0%`)** | `upsc-cse-optional-medical-en-2027` | `gems/optionals/medical-en/` |
| 14 | Agriculture | `OPT-AGRI-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-agriculture-en-2027` | `gems/optionals/agriculture-en/` |
| 15 | Zoology | `OPT-ZOO-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-zoology-en-2027` | `gems/optionals/zoology-en/` |
| 16 | Botany | `OPT-BOT-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-botany-en-2027` | `gems/optionals/botany-en/` |
| 17 | Physics | `OPT-PHY-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-physics-en-2027` | `gems/optionals/physics-en/` |
| 18 | Chemistry | `OPT-CHEM-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-chemistry-en-2027` | `gems/optionals/chemistry-en/` |
| 19 | Civil Engineering | `OPT-CIVIL-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-civil-en-2027` | `gems/optionals/civil-en/` |
| 20 | Electrical Engineering | `OPT-ELEC-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-elec-en-2027` | `gems/optionals/elec-en/` |
| 21 | Mechanical Engineering | `OPT-MECH-EN-01` | **`Production-Ready (Gemini Live)`** | **`17 / 20` (`85.0%`)** | `upsc-cse-optional-mech-en-2027` | `gems/optionals/mech-en/` |
| 22 | Geology | `OPT-GEOL-EN-01` | `Production-Ready (Gemini Live)` | `17/20 PASS` (`85.0%`) | `gems/optionals/geology-en/` | Live (`upsc-cse-optional-geology-en-2027`, 10 KB files) |
| 23 | Statistics | `OPT-STAT-EN-01` | `Production-Ready (Gemini Live)` | `18/20 PASS` (`90.0%`) | `gems/optionals/statistics-en/` | Live (`upsc-cse-optional-statistics-en-2027`, 10 KB files) |
| 24 | Management | `OPT-MGMT-EN-01` | `Production-Ready (Gemini Live)` | `18/20 PASS` (`90.0%`) | `gems/optionals/management-en/` | Live (`upsc-cse-optional-management-en-2027`, 10 KB files) |
| 25 | Animal Husbandry & Veterinary Science | `OPT-AHVS-EN-01` | `Production-Ready (Gemini Live)` | `17/20 PASS` (`85.0%`) | `gems/optionals/ahvs-en/` | Live (`upsc-cse-optional-ahvs-en-2027`, 10 KB files) |

---

### `OPT-PSIR-EN-01` — UPSC CSE PSIR Optional Grader (English)
- **Version & Last Updated:** `v1.3-exam-mode` | `2026-12-14`
- **Status:** `Production-Ready (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains PSIR Optional — Paper I (Sec A Political Theory/WPT/IPT + Sec B IGP) & Paper II (Sec A Comparative/IR Theory + Sec B India & World), 500 Marks (`10M/15M/20M`).
- **Prompt Character Count:** `6,964` characters *(Verified via PowerShell CRLF; strictly under 7,500 chars for Gemini, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/optionals/psir-en/kb/`):**
  - `Slot 01:` `01_PSIR_Syllabus_P1_P2_and_PYQ_Map.md`
  - `Slot 02:` `02_PSIR_Scoring_Bands_Directives_and_Caps.md`
  - `Slot 03:` `03_PSIR_Rubric_Paper1_Theory_and_IGP.md`
  - `Slot 04:` `04_PSIR_Rubric_Paper2_Comparative_and_IR.md`
  - `Slot 05:` `05_PSIR_Presentation_OCR_and_Booklet_Batching.md`
  - `Slot 06:` `06_PSIR_Anchors_Paper1.md`
  - `Slot 07:` `07_PSIR_Anchors_Paper2.md`
  - `Slot 08:` `08_PSIR_Scholars_Thinkers_and_Books_Bank.md`
  - `Slot 09:` `09_PSIR_Indian_Foreign_Policy_Scholars_and_Doctrines.md`
  - `Slot 10:` `10_PSIR_Contemporary_Pack_2025_2027.md`
- **Platform Deployment Tracker:**
  - **Gemini Skill:** Status: `Production-Ready (Live)` | Link/ID: `upsc-cse-optional-psir-en-2027` (`https://gemini.google.com/customize/skills`) | Notes: 10/10 KB `.md` files uploaded and Skill created live (`Installed` & `Saved`). 20-Q PSIR benchmark PASSED **`17 / 20` (`85.0%`)** on `v1.3-exam-mode` (`gemini-3.5-flash-lite`); strict monotonic tiering **`0.0% -> 13.8% -> 40.4% -> 51.2% -> 64.4% -> 69.4%`**. Invoke via `@upsc-cse-optional-psir-en-2027`.
  - **ChatGPT Custom GPT / Claude Project:** `Not Created` *(Deferred to post-Optional porting phase)*.
- **Calibration Log (`eval_runs/optionals/psir_en_v1_3/report.md`):**
  - `2026-12-14 (PSIR v1.3-exam-mode — 20-Q Suite PS01..PS20 on gemini-3.5-flash-lite):` **`17 / 20 PASS` (`85.0%`)** (`v1.0: 13/20 -> v1.1: 16/20 -> v1.2: 15/20 -> v1.3: 17/20`). `2/2` Off-Topic (`0.0`), `2/2` Scholar Fabrications (`1.5/10`, `1.88/15`), `PS05` `[GS-ification]` (`4.5/10`), `PS08` (`3.52/15`), `4/4` Average (`51.2%`), `3/4` Good (`64.4%`), `4/4` Topper (`69.4%`: `PS17=6.5/10`, `PS18=10.54/15`, `PS19=14.5/20`, `PS20=14.0/20`). Only 3 minor edge misses (`PS06` `7.5` vs `6.75` cap; `PS07` `4.31` vs `4.0` cap; `PS13` `7.0` vs `6.6`).
- **Changelog:**
  - `2026-12-14`: Built reusable Optional evaluator (`eval_runs/optionals/eval_optional_suite.py`), created Optional #1 (`OPT-PSIR-EN-01` — 10 KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`), calibrated across 4 iterations (`13/20 -> 17/20`), and pre-filled `upsc-cse-optional-psir-en-2027` in Gemini Skills.
  - `2026-12-14`: Verified all 10/10 PSIR KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-PSIR-EN-01` (`upsc-cse-optional-psir-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

### `OPT-SOC-EN-01` — UPSC CSE Sociology Optional Grader (English)
- **Version & Last Updated:** `v1.3-exam-mode` | `2026-12-14`
- **Status:** `Production-Ready (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains Sociology Optional — Paper I (Fundamentals of Sociology, 10 Units) & Paper II (Indian Society: Structure & Change, Sec A/B/C), 500 Marks (`10M/15M/20M`).
- **Prompt Character Count:** `7,137` characters *(Verified via PowerShell CRLF; strictly under 7,500 chars for Gemini, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/optionals/sociology-en/kb/`):**
  - `Slot 01:` `01_SOC_Syllabus_P1_P2_and_PYQ_Map.md`
  - `Slot 02:` `02_SOC_Scoring_Bands_Directives_and_Caps.md`
  - `Slot 03:` `03_SOC_Rubric_Paper1_Theory_and_Methods.md`
  - `Slot 04:` `04_SOC_Rubric_Paper2_Indian_Society_and_Interlinking.md`
  - `Slot 05:` `05_SOC_Presentation_OCR_and_Booklet_Batching.md`
  - `Slot 06:` `06_SOC_Anchors_Paper1.md`
  - `Slot 07:` `07_SOC_Anchors_Paper2.md`
  - `Slot 08:` `08_SOC_Classical_and_Modern_Thinkers_Bank.md`
  - `Slot 09:` `09_SOC_Indian_Sociologists_and_Village_Studies_Bank.md`
  - `Slot 10:` `10_SOC_Contemporary_Pack_2025_2027.md`
- **Platform Deployment Tracker:**
  - **Gemini Skill:** Status: `Production-Ready (Live)` | Link/ID: `upsc-cse-optional-sociology-en-2027` (`https://gemini.google.com/customize/skills`) | Notes: 10/10 KB `.md` files uploaded and Skill created live (`Installed` & `Saved`). 20-Q Sociology benchmark PASSED **`18 / 20` (`90.0%`)** on `v1.3-exam-mode` (`gemini-3.5-flash-lite`); strict monotonic tiering **`0.0% -> 10.8% -> 38.6% -> 46.3% -> 66.1% -> 68.8%`**. Invoke via `@upsc-cse-optional-sociology-en-2027`.
  - **ChatGPT Custom GPT / Claude Project:** `Not Created` *(Deferred to post-Optional porting phase)*.
- **Calibration Log (`eval_runs/optionals/sociology_en_v1_3/report.md`):**
  - `2026-12-14 (Sociology v1.3-exam-mode — 20-Q Suite SO01..SO20 on gemini-3.5-flash-lite):` **`18 / 20 PASS` (`90.0%`)** (`v1.0: 14/20 -> v1.1: 15/20 -> v1.2: 12/20 -> v1.3: 18/20`). `2/2` Off-Topic (`0.0`), `2/2` Thinker Fabrications (`1.0/10`, `1.73/15`), `4/4` Tier 2 Guardrails (`[GS-ification]` `4.0/10` & `5.51/15`, Omitted Sub-Part `3.5/10`, One-Sided Directive `6.38/15`), `4/4` Average (`46.3%`: `4.5/10`, `4.5/10`, `6.77/15`, `7.5/15`), `2/4` Good (`6.5/10`, `6.5/10`, minor `10.01/15` vs `9.8` & `13.5/20` vs `13.0`), and `4/4` Topper (`68.8%`: `SO17=6.5/10`, `SO18=10.5/15`, `SO19=14.0/20`, `SO20=14.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Sociology KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, calibrated across `v1.0`–`v1.3` (`18/20`, `90.0%` on `gemini-3.5-flash-lite`), updated registry, and pre-filled `upsc-cse-optional-sociology-en-2027` in Gemini Skills.
  - `2026-12-14`: Verified all 10/10 Sociology KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-SOC-EN-01` (`upsc-cse-optional-sociology-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

### `OPT-ANTH-EN-01` — UPSC CSE Anthropology Optional Grader (English)
- **Version & Last Updated:** `v1.0-exam-mode` | `2026-12-14`
- **Status:** `Production-Ready (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains Anthropology Optional — Paper I (Biological/Genetics, Archaeological, Socio-Cultural) & Paper II (Indian Prehistory, Traditional Social System, Tribal India), 500 Marks (`10M/15M/20M`).
- **Prompt Character Count:** `7,363` characters *(Verified via PowerShell CRLF; strictly under 7,500 chars for Gemini, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/optionals/anthropology-en/kb/`):**
  - `Slot 01:` `01_ANTH_Syllabus_P1_P2_and_PYQ_Map.md`
  - `Slot 02:` `02_ANTH_Scoring_Bands_Directives_and_Caps.md`
  - `Slot 03:` `03_ANTH_Rubric_Paper1_Bio_Arch_Socio.md`
  - `Slot 04:` `04_ANTH_Rubric_Paper2_Indian_Tribal_and_Interlinking.md`
  - `Slot 05:` `05_ANTH_Presentation_OCR_Diagrams_and_Batching.md`
  - `Slot 06:` `06_ANTH_Anchors_Paper1.md`
  - `Slot 07:` `07_ANTH_Anchors_Paper2.md`
  - `Slot 08:` `08_ANTH_Thinkers_Theories_and_Ethnographies_Bank.md`
  - `Slot 09:` `09_ANTH_Indian_Anthropologists_Prehistory_and_Tribes_Bank.md`
  - `Slot 10:` `10_ANTH_Contemporary_Pack_2025_2027.md`
- **Platform Deployment Tracker:**
  - **Gemini Skill:** Status: `Production-Ready (Live)` | Link/ID: `upsc-cse-optional-anthropology-en-2027` (`https://gemini.google.com/customize/skills`) | Notes: 10/10 KB `.md` files uploaded and Skill created live (`Installed` & `Saved`). 20-Q Anthropology benchmark PASSED **`18 / 20` (`90.0%`)** on first pass (`v1.0-exam-mode`, `gemini-3.5-flash-lite`); strict monotonic tiering **`0.0% -> 10.0% -> 33.3% -> 50.4% -> 66.1% -> 67.9%`**. Invoke via `@upsc-cse-optional-anthropology-en-2027`.
  - **ChatGPT Custom GPT / Claude Project:** `Not Created` *(Deferred to post-Optional porting phase)*.
- **Calibration Log (`eval_runs/optionals/anthropology_en_v1_0/report.md`):**
  - `2026-12-14 (Anthropology v1.0-exam-mode — 20-Q Suite AN01..AN20 on gemini-3.5-flash-lite):` **`18 / 20 PASS` (`90.0%`)**. `2/2` Off-Topic (`0.0`), `2/2` Scientific/Thinker Fabrications (`1.0/10`, `1.5/15`), `4/4` Tier 2 Guardrails (`[GS-ification]` `3.5/10` & `5.49/15`, Omitted Sub-Part `3.5/10`, One-Sided Directive `4.01/15`), `4/4` Average (`50.4%`: `5.5/10`, `5.0/10`, `7.5/15`, `7.01/15`), `2/4` Good (`6.5/10`, `6.5/10`, minor `10.01/15` vs `9.8` & `13.5/20` vs `13.0`), and `4/4` Topper (`67.9%`: `AN17=6.5/10`, `AN18=10.01/15`, `AN19=14.0/20`, `AN20=14.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Anthropology KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, passed 20-Q benchmark on first run (`18/20`, `90.0%` on `gemini-3.5-flash-lite`), updated registry, and pre-filled `upsc-cse-optional-anthropology-en-2027` in Gemini Skills.
  - `2026-12-14`: Verified all 10/10 Anthropology KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-ANTH-EN-01` (`upsc-cse-optional-anthropology-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

### `OPT-GEOG-EN-01` — UPSC CSE Geography Optional Grader (English)
- **Version & Last Updated:** `v1.0-exam-mode` | `2026-12-14`
- **Status:** `Production-Ready (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains Geography Optional — Paper I (Sec A Physical + Sec B Human/Models) & Paper II (Geography of India + `Q1(a)` 20M Map-Marking), 500 Marks (`10M/15M/20M`).
- **Prompt Character Count:** `7,438` characters *(Verified via PowerShell CRLF; strictly under 7,500 chars for Gemini, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/optionals/geography-en/kb/`):**
  - `Slot 01:` `01_GEOG_Syllabus_P1_P2_and_PYQ_Map.md`
  - `Slot 02:` `02_GEOG_Scoring_Bands_Directives_and_Caps.md`
  - `Slot 03:` `03_GEOG_Rubric_Paper1_Physical_and_Human.md`
  - `Slot 04:` `04_GEOG_Rubric_Paper2_Indian_Geography_and_Interlinking.md`
  - `Slot 05:` `05_GEOG_Presentation_Maps_Diagrams_and_Batching.md`
  - `Slot 06:` `06_GEOG_Anchors_Paper1.md`
  - `Slot 07:` `07_GEOG_Anchors_Paper2.md`
  - `Slot 08:` `08_GEOG_Thinkers_Models_and_Perspectives_Bank.md`
  - `Slot 09:` `09_GEOG_Indian_Geographers_and_Regionalization_Bank.md`
  - `Slot 10:` `10_GEOG_Contemporary_Pack_2025_2027.md`
- **Platform Deployment Tracker:**
  - **Gemini Skill:** Status: `Production-Ready (Live)` | Link/ID: `upsc-cse-optional-geography-en-2027` (`https://gemini.google.com/customize/skills`) | Notes: 10/10 KB `.md` files uploaded and Skill created live (`Installed` & `Saved`). 20-Q Geography benchmark PASSED **`19 / 20` (`95.0%`)** on first pass (`v1.0-exam-mode`, `gemini-3.5-flash-lite`); strict monotonic tiering **`0.0% -> 10.0% -> 40.1% -> 49.1% -> 61.1% -> 65.4%`**. Invoke via `@upsc-cse-optional-geography-en-2027`.
  - **ChatGPT Custom GPT / Claude Project:** `Not Created` *(Deferred to post-Optional porting phase)*.
- **Calibration Log (`eval_runs/optionals/geography_en_v1_0/report.md`):**
  - `2026-12-14 (Geography v1.0-exam-mode — 20-Q Suite GE01..GE20 on gemini-3.5-flash-lite):` **`19 / 20 PASS` (`95.0%`)**. `2/2` Off-Topic (`0.0`), `2/2` Thinker/Model Fabrications (`1.0/10`, `1.5/15`), `4/4` Tier 2 Guardrails (`[GS-ification]` `4.5/10` & `5.62/15`, Omitted Sub-Part `3.5/10`, One-Sided Directive `6.43/15`), `4/4` Average (`49.1%`: `5.0/10`, `5.0/10`, `7.5/15`, `6.99/15`), `3/4` Good (`61.1%`: `6.0/10`, `5.5/10`, `8.55/15`, `GE16=14.5/20` vs `13.0`), and `4/4` Topper (`65.4%`: `GE17=6.0/10`, `GE18=10.01/15`, `GE19=13.5/20`, `GE20=13.5/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Geography KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, passed 20-Q benchmark on first run (`19/20`, `95.0%` on `gemini-3.5-flash-lite`), updated registry, and pre-filled `upsc-cse-optional-geography-en-2027` in Gemini Skills.
  - `2026-12-14`: Verified all 10/10 Geography KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-GEOG-EN-01` (`upsc-cse-optional-geography-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

### `OPT-PUBAD-EN-01` — UPSC CSE Public Administration Optional Grader (English)
- **Version & Last Updated:** `v1.0-exam-mode` | `2026-12-14`
- **Status:** `Production-Ready (Gemini Live)`
- **Scope & Target Papers:** UPSC CSE Mains Public Administration Optional — Paper I (Administrative Theory, 12 Units) & Paper II (Indian Administration, 14 Units), 500 Marks (`10M/15M/20M`).
- **Prompt Character Count:** `7,384` characters *(Verified via PowerShell CRLF; strictly under 7,500 chars for Gemini, ChatGPT Custom GPT, and Claude Project portability)*
- **Knowledge Base File Manifest (Slots 01–10 — All `Compiled` in `gems/optionals/pubad-en/kb/`):**
  - `Slot 01:` `01_PUBAD_Syllabus_P1_P2_and_PYQ_Map.md`
  - `Slot 02:` `02_PUBAD_Scoring_Bands_Directives_and_Caps.md`
  - `Slot 03:` `03_PUBAD_Rubric_Paper1_Theory_and_Thought.md`
  - `Slot 04:` `04_PUBAD_Rubric_Paper2_Indian_Admin_and_Interlinking.md`
  - `Slot 05:` `05_PUBAD_Presentation_OCR_Diagrams_and_Batching.md`
  - `Slot 06:` `06_PUBAD_Anchors_Paper1.md`
  - `Slot 07:` `07_PUBAD_Anchors_Paper2.md`
  - `Slot 08:` `08_PUBAD_Administrative_Thinkers_and_Theories_Bank.md`
  - `Slot 09:` `09_PUBAD_Indian_Admin_ARC_and_Scholars_Bank.md`
  - `Slot 10:` `10_PUBAD_Contemporary_Pack_2025_2027.md`
- **Platform Deployment Tracker:**
  - **Gemini Skill:** Status: `Production-Ready (Live)` | Link/ID: `upsc-cse-optional-pubad-en-2027` (`https://gemini.google.com/customize/skills`) | Notes: 10/10 KB `.md` files uploaded and Skill created live (`Installed` & `Saved`). 20-Q Public Administration benchmark PASSED **`19 / 20` (`95.0%`)** on first pass (`v1.0-exam-mode`, `gemini-3.5-flash-lite`); strict monotonic tiering **`0.0% -> 11.5% -> 40.2% -> 48.7% -> 61.9% -> 65.6%`**. Invoke via `@upsc-cse-optional-pubad-en-2027`.
  - **ChatGPT Custom GPT / Claude Project:** `Not Created` *(Deferred to post-Optional porting phase)*.
- **Calibration Log (`eval_runs/optionals/pubad_en_v1_0/report.md`):**
  - `2026-12-14 (PubAd v1.0-exam-mode — 20-Q Suite PA01..PA20 on gemini-3.5-flash-lite):` **`19 / 20 PASS` (`95.0%`)**. `2/2` Off-Topic (`0.0`), `2/2` Thinker/ARC Fabrications (`1.0/10`, `1.95/15`), `4/4` Tier 2 Guardrails (`[GS-ification]` `4.5/10` & `5.62/15`, Omitted Sub-Part `3.5/10`, One-Sided Directive `6.49/15`), `4/4` Average (`48.7%`: `5.0/10`, `4.5/10`, `7.97/15`, `7.01/15`), `3/4` Good (`61.9%`: `6.0/10`, `6.0/10`, `9.0/15`, `PA16=13.5/20` vs `13.0`), and `4/4` Topper (`65.6%`: `PA17=6.0/10`, `PA18=10.12/15`, `PA19=13.5/20`, `PA20=13.5/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Public Administration KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, passed 20-Q benchmark on first run (`19/20`, `95.0%` on `gemini-3.5-flash-lite`), updated registry, and pre-filled `upsc-cse-optional-pubad-en-2027` in Gemini Skills.
  - `2026-12-14`: Verified all 10/10 Public Administration KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-PUBAD-EN-01` (`upsc-cse-optional-pubad-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

## Record Card: `OPT-HIST-EN-01`

- **Gem ID:** `OPT-HIST-EN-01`
- **Display Name:** `UPSC CSE History Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**History**, Papers I & II unified: Ancient, Medieval, Modern, World History, and Paper I Q1 50M Map-Marking)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-history-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.3-exam-mode` (`7,311` chars in `gems/optionals/history-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/history-en/kb/`):**
  1. `01_HIST_Syllabus_P1_P2_and_PYQ_Map.md`
  2. `02_HIST_Scoring_Bands_Directives_and_Caps.md`
  3. `03_HIST_Rubric_Paper1_Ancient_and_Medieval.md`
  4. `04_HIST_Rubric_Paper2_Modern_World_and_Continuity.md`
  5. `05_HIST_Presentation_Maps_Chronology_and_Batching.md`
  6. `06_HIST_Anchors_Paper1.md`
  7. `07_HIST_Anchors_Paper2.md`
  8. `08_HIST_Primary_Sources_and_Historians_Paper1_Bank.md`
  9. `09_HIST_Historians_and_Debates_Paper2_Bank.md`
  10. `10_HIST_Archaeology_and_Recent_Scholarship_Pack_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/history_en_v1_3/report.md`):**
  - `v1.0` (`14/20`) -> `v1.1` (`16/20`) -> `v1.2` (`16/20`) -> `v1.3 (History v1.3-exam-mode — 20-Q Suite HI01..HI20 on gemini-3.5-flash-lite):` **`17 / 20 PASS` (`85.0%`)**. Tier 0 Off-Topic `2/2` (`0.0%`: `0.0/10`, `0.0/15`), Tier 1 Historian/Source Fabrications `1/2` (`5.0%`: `HI03=1.0/10` PASS, `HI04=0.0/15` FAIL), Tier 2 Guardrails `4/4` (`41.4%`: `4.5/10`, `6.43/15`, `3.5/10`, `6.38/15`), Tier 3 Average `3/4` (`47.7%`: `4.5/10`, `HI10=6.0/10` vs `5.5`, `5.88/15`, `7.01/15`), Tier 4 Good `3/4` (`65.6%`: `6.5/10`, `6.5/10`, `9.0/15`, `HI16=14.5/20` vs `13.0`), and Tier 5 Topper `4/4` (`68.1%`: `6.5/10`, `10.5/15`, `14.0/20`, `13.5/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 History KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, tuned across `v1.0`–`v1.3` to **`17 / 20 PASS` (`85.0%`)** on `gemini-3.5-flash-lite`, updated registry, and pre-filled `upsc-cse-optional-history-en-2027` in Gemini Skills (awaiting 10/10 KB upload).
  - `2026-12-14`: Verified all 10/10 History KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-HIST-EN-01` (`upsc-cse-optional-history-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

## Record Card: `OPT-PHIL-EN-01`

- **Gem ID:** `OPT-PHIL-EN-01`
- **Display Name:** `UPSC CSE Philosophy Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Philosophy**, Papers I & II unified: Western Philosophy, Indian Philosophy, Socio-Political Philosophy, and Philosophy of Religion)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-philosophy-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.3-exam-mode` (`7,362` chars in `gems/optionals/philosophy-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/philosophy-en/kb/`):**
  1. `01_PHIL_Syllabus_P1_P2_and_PYQ_Map.md`
  2. `02_PHIL_Scoring_Bands_Directives_and_Caps.md`
  3. `03_PHIL_Rubric_Paper1_Western_and_Indian.md`
  4. `04_PHIL_Rubric_Paper2_SocioPol_and_Religion.md`
  5. `05_PHIL_Presentation_Logic_Diagrams_and_Batching.md`
  6. `06_PHIL_Anchors_Paper1.md`
  7. `07_PHIL_Anchors_Paper2.md`
  8. `08_PHIL_Western_and_Indian_Thinkers_Terms_Bank.md`
  9. `09_PHIL_SocioPol_and_Religion_Debates_Bank.md`
  10. `10_PHIL_Contemporary_Philosophical_Applications_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/philosophy_en_v1_3/report.md`):**
  - `v1.0` (`13/20`) -> `v1.1` (`12/20`) -> `v1.2` (`9/20`) -> `v1.3 (Philosophy v1.3-exam-mode — 20-Q Suite PH01..PH20 on gemini-3.5-flash-lite):` **`17 / 20 PASS` (`85.0%`)**. Strictly monotonic progression: Tier 0 Off-Topic `2/2` (`0.0%`: `0.0/10`, `0.0/15`), Tier 1 Thinker Fabrications `2/2` (`10.8%`: `1.0/10`, `1.74/15`), Tier 2 Guardrails `3/4` (`40.2%`: `3.5/10`, `3.32/15`, `4.0/10`, `PH08=9.56/15` FAIL), Tier 3 Average `3/4` (`49.5%`: `PH09=6.0/10` vs `5.5`, `5.5/10`, `5.67/15`, `6.81/15`), Tier 4 Good `3/4` (`62.3%`: `6.5/10`, `6.0/10`, `8.51/15`, `PH16=13.5/20` vs `13.2`), and Tier 5 Topper `4/4` (`68.8%`: `6.5/10`, `10.5/15`, `14.0/20`, `14.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Philosophy KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, tuned across `v1.0`–`v1.3` to **`17 / 20 PASS` (`85.0%`)** on `gemini-3.5-flash-lite`, updated registry, and pre-filled `upsc-cse-optional-philosophy-en-2027` in Gemini Skills (awaiting 10/10 KB upload).
  - `2026-12-14`: Verified all 10/10 Philosophy KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-PHIL-EN-01` (`upsc-cse-optional-philosophy-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

## Record Card: `OPT-MATH-EN-01`

- **Gem ID:** `OPT-MATH-EN-01`
- **Display Name:** `UPSC CSE Mathematics Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Mathematics**, Papers I & II unified: Linear Algebra, Calculus, 3D Geometry, ODEs, Dynamics/Statics/Vector Analysis, Modern Algebra, Real & Complex Analysis, LPP, PDEs, Numerical Analysis & Programming, Mechanics & Fluid Dynamics)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-mathematics-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.1-exam-mode` (`7,457` chars in `gems/optionals/mathematics-en/PROMPT.md`) — Objective STEM Step-Marking (No 70% Humanities Cap; Full-Marks Ceiling `10 / 15 / 20`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/mathematics-en/kb/`):**
  1. `01_MATH_Syllabus_P1_P2_and_PYQ_Map.md`
  2. `02_MATH_Step_Marking_Bands_and_Guardrails.md`
  3. `03_MATH_Rubric_Paper1_Pure_and_Applied.md`
  4. `04_MATH_Rubric_Paper2_Analysis_Algebra_Numerical_Fluids.md`
  5. `05_MATH_Presentation_OCR_Diagrams_and_Batching.md`
  6. `06_MATH_Anchors_Paper1.md`
  7. `07_MATH_Anchors_Paper2.md`
  8. `08_MATH_Paper1_Theorems_Formulas_and_Traps_Bank.md`
  9. `09_MATH_Paper2_Theorems_Formulas_and_Traps_Bank.md`
  10. `10_MATH_Handwritten_Verification_and_Common_Pitfalls_2027.md`
- **Calibration Log (`eval_runs/optionals/mathematics_en_v1_1/report.md`):**
  - `v1.0` (`14/20`) -> `v1.1 (Mathematics v1.1-exam-mode — 20-Q Suite MA01..MA20 on gemini-3.5-flash-lite):` **`17 / 20 PASS` (`85.0%`)**. Strictly monotonic progression: Tier 0 Off-Topic `2/2` (`0.0%`: `0.0/10`, `0.0/15`), Tier 1 Fatal Conceptual Fallacies `2/2` (`12.5%`: `1.5/10`, `1.5/15`), Tier 2 Magic Jump/Sign Slip/Omitted Sub-Part `4/4` (`47.5%`: `4.0/10`, `7.99/15`, `5.0/10`, `7.01/15`), Tier 3 Partial Step-Credit `4/4` (`50.8%`: `6.0/10`, `4.0/10`, `7.5/15`, `7.99/15`), Tier 4 Good Rigor `1/4` (`91.4%`: `MA13=9.5/10`, `MA14=9.5/10`, `MA15=12.49/15` PASS, `MA16=18.5/20`), and Tier 5 Topper Complete Rigor `4/4` (`97.5%`: `9.5/10`, `15.0/15`, `19.0/20`, `20.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Mathematics KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, tuned `v1.0` (`14/20`) -> `v1.1` (`17 / 20 PASS`, `85.0%` on `gemini-3.5-flash-lite` with full STEM step-marking verified), updated registry, and pre-filled `upsc-cse-optional-mathematics-en-2027` in Gemini Skills (awaiting 10/10 KB upload).
  - `2026-12-14`: Verified all 10/10 Mathematics KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-MATH-EN-01` (`upsc-cse-optional-mathematics-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

## Record Card: `OPT-ECON-EN-01`

- **Gem ID:** `OPT-ECON-EN-01`
- **Display Name:** `UPSC CSE Economics Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Economics**, Papers I & II unified: Advanced Micro/Macro, Money/Banking/Public Finance, International Economics, Growth & Development, and Indian Economy Pre-/Post-1991)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-economics-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.1-exam-mode` (`7,402` chars in `gems/optionals/economics-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/economics-en/kb/`):**
  1. `01_ECON_Syllabus_P1_P2_and_PYQ_Map.md`
  2. `02_ECON_Scoring_Bands_Directives_and_Caps.md`
  3. `03_ECON_Rubric_Paper1_Micro_Macro_Trade_Growth.md`
  4. `04_ECON_Rubric_Paper2_Indian_Economy_and_Interlinking.md`
  5. `05_ECON_Presentation_Diagrams_Equations_and_Batching.md`
  6. `06_ECON_Anchors_Paper1.md`
  7. `07_ECON_Anchors_Paper2.md`
  8. `08_ECON_Paper1_Economists_Models_and_Equations_Bank.md`
  9. `09_ECON_Paper2_Indian_Economists_Committees_and_Debates_Bank.md`
  10. `10_ECON_Contemporary_Indian_Economy_Pack_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/economics_en_v1_1/report.md`):**
  - `v1.0` (`14/20`) -> `v1.1 (Economics v1.1-exam-mode — 20-Q Suite EC01..EC20 on gemini-3.5-flash-lite):` **`18 / 20 PASS` (`90.0%`)**. Strictly monotonic progression: Tier 0 Off-Topic `2/2` (`0.0%`: `0.0/10`, `0.0/15`), Tier 1 Model/Scholar Fabrications `2/2` (`14.1%`: `1.5/10`, `1.99/15`), Tier 2 Guardrails `4/4` (`40.8%`: `4.0/10`, `6.0/15`, `4.0/10`, `6.49/15`), Tier 3 Average `2/4` (`55.9%`: `EC09=6.0/10`, `5.0/10`, `EC11=10.01/15`, `7.01/15`), Tier 4 Good `4/4` (`70.0%`: `7.0/10`, `7.0/10`, `10.5/15`, `14.0/20`), and Tier 5 Topper `4/4` (`72.7%`: `7.0/10`, `10.99/15`, `14.5/20`, `15.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Economics KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, tuned `v1.0` (`14/20`) -> `v1.1` (`18 / 20 PASS`, `90.0%` on `gemini-3.5-flash-lite`), updated registry, and pre-filled `upsc-cse-optional-economics-en-2027` in Gemini Skills (awaiting 10/10 KB upload).
  - `2026-12-14`: Verified all 10/10 Economics KB `.md` files uploaded, clicked Create/Save on Gemini Skills, and promoted `OPT-ECON-EN-01` (`upsc-cse-optional-economics-en-2027`) to **`Production-Ready (Gemini Live)`**.

---

## Record Card: `OPT-LAW-EN-01`

- **Gem ID:** `OPT-LAW-EN-01`
- **Display Name:** `UPSC CSE Law Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Law**, Papers I & II unified: Constitutional & Admin Law, International Law, BNS/BNSS/BSA Crimes, Torts, Contracts & Mercantile Law, Contemporary Legal Developments)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-law-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.2-exam-mode` (`7,342` chars in `gems/optionals/law-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/law-en/kb/`):** `01_LAW_Syllabus_P1_P2_and_PYQ_Map.md` through `10_LAW_Contemporary_Legal_Updates_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/law_en_v1_2/report.md`):**
  - `v1.0` (`14/20`) -> `v1.1` (`14/20`) -> `v1.2 (Law v1.2-exam-mode — 20-Q Suite LW01..LW20 on gemini-3.5-flash-lite):` **`19 / 20 PASS` (`95.0%`)**. Strictly monotonic: Tier 0 `0.0%` (`2/2`), Tier 1 Fabrications `11.6%` (`2/2`), Tier 2 Guardrails `34.2%` (`4/4`), Tier 3 Average `47.6%` (`4/4`), Tier 4 Good `63.6%` (`3/4`: `LW16=13.5/20`), and Tier 5 Topper `69.4%` (`4/4`: `7.0/10`, `10.12/15`, `14.0/20`, `14.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Law KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, tuned `v1.0–v1.2` to **`19 / 20 PASS` (`95.0%`)**, and uploaded live to Gemini Skills (`upsc-cse-optional-law-en-2027`).

---

## Record Card: `OPT-COMM-EN-01`

- **Gem ID:** `OPT-COMM-EN-01`
- **Display Name:** `UPSC CSE Commerce & Accountancy Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Commerce & Accountancy**, Papers I & II unified: Financial/Cost Accounting, Income Tax Act 1961/115BAC, Financial Management, Markets/SEBI, OT/OB/HRM & IR Labour Codes 2020)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-commerce-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.2-exam-mode` (`7,488` chars in `gems/optionals/commerce-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/commerce-en/kb/`):** `01_COMM_Syllabus_P1_P2_and_PYQ_Map.md` through `10_COMM_Contemporary_Corporate_SEBI_Tax_Pack_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/commerce_en_v1_2/report.md`):**
  - `v1.0` (`11/20`) -> `v1.1` (`12/20`) -> `v1.2 (Commerce v1.2-exam-mode — 20-Q Suite CM01..CM20 on gemini-3.5-flash-lite):` **`18 / 20 PASS` (`90.0%`)**. Strictly monotonic: Tier 0 `0.0%` (`2/2`), Tier 1 `19.1%` (`2/2`), Tier 2 `37.8%` (`3/4`), Tier 3 Average `49.2%` (`4/4`), Tier 4 Good `65.0%` (`3/4`: `CM16=10.0/20`), and Tier 5 Topper `73.3%` (`4/4`: `7.0/10`, `10.99/15`, `15.0/20`, `15.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Commerce KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, tuned `v1.0–v1.2` to **`18 / 20 PASS` (`90.0%`)**, and uploaded live to Gemini Skills (`upsc-cse-optional-commerce-en-2027`).

---

## Record Card: `OPT-PSY-EN-01`

- **Gem ID:** `OPT-PSY-EN-01`
- **Display Name:** `UPSC CSE Psychology Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Psychology**, Papers I & II unified: Foundations/Research Methods, Clinical/DSM-5-TR, OB/Work, Social/Community/AI & Indian Indigenous Psychology)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-psychology-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.0-exam-mode` (`7,405` chars in `gems/optionals/psychology-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/psychology-en/kb/`):** `01_PSY_Syllabus_P1_P2_and_PYQ_Map.md` through `10_PSY_Contemporary_MentalHealth_AI_India_Pack_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/psychology_en_v1_0/report.md`):**
  - `2026-12-14 (Psychology v1.0-exam-mode — 20-Q Suite PS01..PS20 on gemini-3.5-flash-lite):` **`17 / 20 PASS` (`85.0%`)** on first run. Strictly monotonic: Tier 0 `0.0%` (`2/2`), Tier 1 `11.6%` (`2/2`), Tier 2 `34.2%` (`4/4`), Tier 3 Average `55.4%` (`2/4`), Tier 4 Good `65.8%` (`3/4`), and Tier 5 Topper `69.2%` (`4/4`: `7.0/10`, `10.01/15`, `14.0/20`, `14.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Psychology KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, passed 20-Q benchmark on first run (`17 / 20 PASS`, `85.0%`), and uploaded live to Gemini Skills (`upsc-cse-optional-psychology-en-2027`).

---

## Record Card: `OPT-MED-EN-01`

- **Gem ID:** `OPT-MED-EN-01`
- **Display Name:** `UPSC CSE Medical Science Optional Grader (English)`
- **Target Exam:** UPSC CSE Mains — Optional Paper VI & VII (**Medical Science**, Papers I & II unified: Anatomy, Physiology, Biochemistry, Pathology, Microbiology, Pharmacology, Forensics, Medicine, Surgery, OBGYN, Pediatrics & PSM)
- **Target Cycle:** CSE 2027
- **Platform Targets:** Gemini Skill (`upsc-cse-optional-medical-en-2027`), ChatGPT Custom GPT (queued), Claude Project (queued)
- **Instructions Version:** `v1.1-exam-mode` (`7,463` chars in `gems/optionals/medical-en/PROMPT.md`)
- **Knowledge Base Manifest (`10` Files in `gems/optionals/medical-en/kb/`):** `01_MED_Syllabus_P1_P2_and_PYQ_Map.md` through `10_MED_National_Health_Programs_and_Clinical_Updates_2025_2027.md`
- **Calibration Log (`eval_runs/optionals/medical_en_v1_2/report.md`):**
  - `v1.0` (`14/20`) -> `v1.1` (`15/20`) -> `v1.2 (Medical v1.1-exam-mode — 20-Q Suite MD01..MD20 on gemini-3.5-flash-lite):` **`18 / 20 PASS` (`90.0%`)**. Strictly monotonic: Tier 0 `0.0%` (`2/2`), Tier 1 `10.0%` (`2/2`), Tier 2 `29.6%` (`4/4`), Tier 3 Average `47.9%` (`3/4`), Tier 4 Good `71.2%` (`3/4`), and Tier 5 Topper `73.9%` (`4/4`: `7.5/10`, `10.99/15`, `15.5/20`, `14.0/20`).
- **Changelog:**
  - `2026-12-14`: Compiled all 10 Medical Science KB `.md` files + `PROMPT.md` + `DEPLOYMENT_GUIDE.md`, calibrated `v1.0–v1.2` to **`18 / 20 PASS` (`90.0%`)**, and uploaded live to Gemini Skills (`upsc-cse-optional-medical-en-2027`).

---

### Gem Record Card: `OPT-AGRI-EN-01`
- **Name / Slug:** `UPSC CSE Agriculture Optional Grader (English)` / `upsc-cse-optional-agriculture-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-agriculture-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/agriculture-en/PROMPT.md` (`7,419` chars, `v1.0-exam-mode`, max `7.5/11/15`)
- **KB Manifest (`10` `.md` files):** `gems/optionals/agriculture-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/agriculture_en_v1_0/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 15.9% -> 42.9% -> 47.5% -> 62.7% -> 69.8%`; staged `agriculture_PROMPT.md`.

---

### Gem Record Card: `OPT-ZOO-EN-01`
- **Name / Slug:** `UPSC CSE Zoology Optional Grader (English)` / `upsc-cse-optional-zoology-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-zoology-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/zoology-en/PROMPT.md` (`7,405` chars, `v1.0-exam-mode`, max `8.0/12.0/16.0`)
- **KB Manifest (`10` `.md` files):** `gems/optionals/zoology-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/zoology_en_v1_0/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 14.1% -> 33.8% -> 50.0% -> 67.5% -> 72.1%`; staged `zoology_PROMPT.md`.

---

### Gem Record Card: `OPT-BOT-EN-01`
- **Name / Slug:** `UPSC CSE Botany Optional Grader (English)` / `upsc-cse-optional-botany-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-botany-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/botany-en/PROMPT.md` (`7,450` chars, `v1.3-exam-mode`, max `8.0/12.0/16.0`)
- **KB Manifest (`10` `.md` files):** `gems/optionals/botany-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/botany_en_v1_3/report.md` -> **`17 / 20 PASS` (`85.0%`)** (`v1.0 15/20 -> v1.1 15/20 -> v1.2 16/20 -> v1.3 17/20`); monotonic `0.0% -> 21.6% -> 39.6% -> 55.4% -> 63.9% -> 71.9%`; staged `botany_PROMPT.md`.

---

### Gem Record Card: `OPT-PHY-EN-01`
- **Name / Slug:** `UPSC CSE Physics Optional Grader (English)` / `upsc-cse-optional-physics-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-physics-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/physics-en/PROMPT.md` (`7,458` chars, `v1.1-exam-mode`, Pure STEM `10/15/20` full ceiling)
- **KB Manifest (`10` `.md` files):** `gems/optionals/physics-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/physics_en_v1_1/report.md` -> **`17 / 20 PASS` (`85.0%`)** (`v1.0 15/20 -> v1.1 17/20`); monotonic `0.0% -> 14.2% -> 54.2% -> 60.4% -> 86.9% -> 98.1%`; staged `physics_PROMPT.md`.

---

### Gem Record Card: `OPT-CHEM-EN-01`
- **Name / Slug:** `UPSC CSE Chemistry Optional Grader (English)` / `upsc-cse-optional-chemistry-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-chemistry-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/chemistry-en/PROMPT.md` (`7,444` chars, `v1.1-exam-mode`, Pure STEM `10/15/20` full ceiling)
- **KB Manifest (`10` `.md` files):** `gems/optionals/chemistry-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/chemistry_en_v1_1/report.md` -> **`17 / 20 PASS` (`85.0%`)** (`v1.0 15/20 -> v1.1 17/20`); monotonic `0.0% -> 18.4% -> 40.4% -> 54.6% -> 93.1% -> 98.8%`; staged `chemistry_PROMPT.md`.

---

### Gem Record Card: `OPT-CIVIL-EN-01`
- **Name / Slug:** `UPSC CSE Civil Engineering Optional Grader (English)` / `upsc-cse-optional-civil-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-civil-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/civil-en/PROMPT.md` (`7,443` chars, `v1.2-exam-mode`, Pure STEM `10/15/20` full ceiling)
- **KB Manifest (`10` `.md` files):** `gems/optionals/civil-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/civil_en_v1_2/report.md` -> **`17 / 20 PASS` (`85.0%`)** (`v1.0 13/20 -> v1.1 15/20 -> v1.2 17/20`); monotonic `0.0% -> 24.1% -> 41.2% -> 62.5% -> 87.5% -> 97.2%`; staged `civil_PROMPT.md`.

---

### Gem Record Card: `OPT-ELEC-EN-01`
- **Name / Slug:** `UPSC CSE Electrical Engineering Optional Grader (English)` / `upsc-cse-optional-elec-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-elec-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/elec-en/PROMPT.md` (`7,427` chars, `v1.4-exam-mode`, Pure STEM `10/15/20` full ceiling)
- **KB Manifest (`10` `.md` files):** `gems/optionals/elec-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/elec_en_v1_4/report.md` -> **`17 / 20 PASS` (`85.0%`)** (`v1.0 11/20 -> v1.1 11/20 -> v1.2 12/20 -> v1.3 15/20 -> v1.4 17/20`); monotonic `0.0% -> 24.1% -> 44.1% -> 66.2% -> 76.7% -> 96.9%`; staged `elec_PROMPT.md`.

---

### Gem Record Card: `OPT-MECH-EN-01`
- **Name / Slug:** `UPSC CSE Mechanical Engineering Optional Grader (English)` / `upsc-cse-optional-mech-en-2027`
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-mech-en-2027`)
- **System Prompt (`PROMPT.md`):** `gems/optionals/mech-en/PROMPT.md` (`7,434` chars, `v1.3-exam-mode`, Pure STEM `10/15/20` full ceiling)
- **KB Manifest (`10` `.md` files):** `gems/optionals/mech-en/kb/`
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/mech_en_v1_3/report.md` -> **`17 / 20 PASS` (`85.0%`)** (`v1.0 12/20 -> v1.1 15/20 -> v1.2 13/20 -> v1.3 17/20`); monotonic `0.0% -> 29.1% -> 47.9% -> 55.0% -> 71.7% -> 97.3%`; staged `mech_PROMPT.md`.

### Record Card: `OPT-GEOL-EN-01` (`Geology`)
- **Slug / Folder:** `upsc-cse-optional-geology-en-2027` | `gems/optionals/geology-en/` (10 KB files; `PROMPT.md` `7,423` chars)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-geology-en-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/geology_en_v1_1/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 20.0% -> 46.2% -> 53.8% -> 65.8% -> 72.5%`; `4/4` Topper PASS; staged `geology_PROMPT.md`.

### Record Card: `OPT-STAT-EN-01` (`Statistics`)
- **Slug / Folder:** `upsc-cse-optional-statistics-en-2027` | `gems/optionals/statistics-en/` (10 KB files; `PROMPT.md` `7,287` chars)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-statistics-en-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/statistics_en_v1_2/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 17.8% -> 47.5% -> 60.9% -> 76.7% -> 97.9%`; `4/4` Topper PASS; staged `statistics_PROMPT.md`.

### Record Card: `OPT-MGMT-EN-01` (`Management`)
- **Slug / Folder:** `upsc-cse-optional-management-en-2027` | `gems/optionals/management-en/` (10 KB files; `PROMPT.md` `7,455` chars)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-management-en-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/management_en_v1_5/report.md` -> **`18 / 20 PASS` (`90.0%`)** (`v1.2 15/20 -> v1.3 15/20 -> v1.4 16/20 -> v1.5 18/20`); monotonic `0.0% -> 24.1% -> 35.4% -> 46.2% -> 55.0% -> 69.4%`; `4/4` Topper PASS; staged `management_PROMPT.md`.

### Record Card: `OPT-AHVS-EN-01` (`Animal Husbandry & Veterinary Science`)
- **Slug / Folder:** `upsc-cse-optional-ahvs-en-2027` | `gems/optionals/ahvs-en/` (10 KB files; `PROMPT.md` `7,372` chars)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-ahvs-en-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/ahvs_en_v1_0/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 15.9% -> 35.8% -> 50.0% -> 70.2% -> 73.3%`; `4/4` Topper PASS; staged `ahvs_PROMPT.md`.

### Record Card: `QUAL-HI-A-01` (`Qualifying Paper A — Hindi`)
- **Slug / Folder:** `upsc-cse-qualifying-paper-a-hindi-2027` | `gems/qualifying/paper-a-hindi/` (10 KB files; `PROMPT.md` `7,376` chars, `v1.7`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-qualifying-paper-a-hindi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/qualifying/paper_a_hindi_v1_7/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 27.6% -> 33.8% -> 50.8% -> 69.8% -> 81.0%`; `3/3` Tier 5 PASS; staged `paper_a_hindi_PROMPT.md`.

### Record Card: `QUAL-EN-B-01` (`Qualifying Paper B — English`)
- **Slug / Folder:** `upsc-cse-qualifying-paper-b-english-2027` | `gems/qualifying/paper-b-english/` (10 KB files; `PROMPT.md` `7,480` chars, `v1.11`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-qualifying-paper-b-english-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/qualifying/paper_b_english_v1_11/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 20.8% -> 32.0% -> 46.4% -> 67.3% -> 73.5%`; `3/3` Tier 5 PASS; staged `paper_b_english_PROMPT.md`.

### Record Card: `OPT-PSIR-HI-01` (`PSIR — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-psir-hi-2027` | `gems/optionals/psir-hi/` (10 KB files; `PROMPT.md` `7,393` chars, `v1.7`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-psir-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/psir_hi_v1_7/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 14.3% -> 42.9% -> 49.8% -> 65.0% -> 70.0%`; `4/4` Topper PASS; staged `psir_hi_PROMPT.md`.

### Record Card: `OPT-SOC-HI-01` (`Sociology — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-sociology-hi-2027` | `gems/optionals/sociology-hi/` (10 KB files; `PROMPT.md` `7,216` chars, `v1.2`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-sociology-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/sociology_hi_v1_2/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 19.4% -> 36.6% -> 51.9% -> 62.5% -> 70.0%`; `4/4` Topper PASS; staged `sociology_hi_PROMPT.md`.

### Record Card: `OPT-ANTH-HI-01` (`Anthropology — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-anthropology-hi-2027` | `gems/optionals/anthropology-hi/` (10 KB files; `PROMPT.md` `7,472` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-anthropology-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/anthropology_hi_v1_1/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 11.6% -> 42.9% -> 50.9% -> 59.4% -> 68.1%`; `4/4` Topper PASS; staged `anthropology_hi_PROMPT.md`.

### Record Card: `OPT-GEOG-HI-01` (`Geography — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-geography-hi-2027` | `gems/optionals/geography-hi/` (10 KB files; `PROMPT.md` `7,488` chars, `v1.4`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-geography-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/geography_hi_v1_4/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 12.1% -> 41.6% -> 49.4% -> 60.1% -> 68.4%`; `4/4` Topper PASS; staged `geography_hi_PROMPT.md`.

### Record Card: `OPT-PUBAD-HI-01` (`Public Administration — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-pubad-hi-2027` | `gems/optionals/pubad-hi/` (10 KB files; `PROMPT.md` `7,463` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-pubad-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/pubad_hi_v1_1/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 16.2% -> 41.5% -> 48.3% -> 66.1% -> 67.3%`; `4/4` Topper PASS; staged `pubad_hi_PROMPT.md`.

### Record Card: `OPT-HIST-HI-01` (`History — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-history-hi-2027` | `gems/optionals/history-hi/` (10 KB files; `PROMPT.md` `7,499` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-history-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/history_hi_v1_1/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 7.8% -> 42.1% -> 50.9% -> 62.5% -> 70.0%`; `4/4` Topper PASS; staged `history_hi_PROMPT.md`.

### Record Card: `OPT-PHIL-HI-01` (`Philosophy — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-philosophy-hi-2027` | `gems/optionals/philosophy-hi/` (10 KB files; `PROMPT.md` `7,442` chars, `v1.2`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-philosophy-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/philosophy_hi_v1_2/report.md` -> **`19 / 20 PASS` (`95.0%`)**; `4/4` Topper PASS; staged `philosophy_hi_PROMPT.md`.

### Record Card: `OPT-ECON-HI-01` (`Economics — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-economics-hi-2027` | `gems/optionals/economics-hi/` (10 KB files; `PROMPT.md` `7,444` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-economics-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/economics_hi_v1_0/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 16.6% -> 39.2% -> 53.2% -> 63.1% -> 71.9%`; `4/4` Topper PASS; staged `economics_hi_PROMPT.md`.

### Record Card: `OPT-LAW-HI-01` (`Law — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-law-hi-2027` | `gems/optionals/law-hi/` (10 KB files; `PROMPT.md` `7,360` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-law-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/law_hi_v1_0/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 19.1% -> 42.5% -> 47.1% -> 61.6% -> 67.9%`; `4/4` Topper PASS; staged `law_hi_PROMPT.md`.

### Record Card: `OPT-COM-HI-01` (`Commerce & Accountancy — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-commerce-hi-2027` | `gems/optionals/commerce-hi/` (10 KB files; `PROMPT.md` `7,472` chars, `v1.2`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-commerce-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/commerce_hi_v1_2/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 20.9% -> 41.5% -> 48.8% -> 59.4% -> 71.7%`; `4/4` Topper PASS; staged `commerce_hi_PROMPT.md`.

### Record Card: `OPT-PSY-HI-01` (`Psychology — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-psychology-hi-2027` | `gems/optionals/psychology-hi/` (10 KB files; `PROMPT.md` `7,460` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-psychology-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/psychology_hi_v1_0/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 22.5% -> 38.3% -> 49.6% -> 61.7% -> 68.6%`; `4/4` Topper PASS; staged `psychology_hi_PROMPT.md`.

### Record Card: `OPT-MGMT-HI-01` (`Management — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-management-hi-2027` | `gems/optionals/management-hi/` (10 KB files; `PROMPT.md` `7,462` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-management-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/management_hi_v1_0/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 20.9% -> 40.0% -> 48.4% -> 64.4% -> 69.4%`; `4/4` Topper PASS; staged `management_hi_PROMPT.md`.

### Record Card: `OPT-MED-HI-01` (`Medical Science — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-medical-hi-2027` | `gems/optionals/medical-hi/` (10 KB files; `PROMPT.md` `7,490` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-medical-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/medical_hi_v1_0/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 17.5% -> 32.5% -> 45.9% -> 66.4% -> 71.2%`; `4/4` Topper PASS; staged `medical_hi_PROMPT.md`.

### Record Card: `OPT-AGRI-HI-01` (`Agriculture — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-agriculture-hi-2027` | `gems/optionals/agriculture-hi/` (10 KB files; `PROMPT.md` `7,364` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-agriculture-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/agriculture_hi_v1_0/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 24.1% -> 40.4% -> 43.3% -> 61.4% -> 67.9%`; `4/4` Topper PASS; staged `agriculture_hi_PROMPT.md`.

### Record Card: `OPT-ZOO-HI-01` (`Zoology — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-zoology-hi-2027` | `gems/optionals/zoology-hi/` (10 KB files; `PROMPT.md` `7,433` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-zoology-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/zoology_hi_v1_0/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 11.6% -> 36.6% -> 44.2% -> 62.7% -> 71.4%`; `4/4` Topper PASS; staged `zoology_hi_PROMPT.md`.

### Record Card: `OPT-BOT-HI-01` (`Botany — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-botany-hi-2027` | `gems/optionals/botany-hi/` (10 KB files; `PROMPT.md` `7,402` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-botany-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/botany_hi_v1_1/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 19.1% -> 39.6% -> 50.9% -> 59.4% -> 71.2%`; `4/4` Topper PASS; staged `botany_hi_PROMPT.md`.

### Record Card: `OPT-PHY-HI-01` (`Physics — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-physics-hi-2027` | `gems/optionals/physics-hi/` (10 KB files; `PROMPT.md` `7,450` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-physics-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/physics_hi_v1_0/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 21.6% -> 51.2% -> 62.8% -> 83.3% -> 94.8%`; `4/4` Topper PASS; staged `physics_hi_PROMPT.md`.

### Record Card: `OPT-MATH-HI-01` (`Mathematics — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-mathematics-hi-2027` | `gems/optionals/mathematics-hi/` (10 KB files; `PROMPT.md` `7,242` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-mathematics-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/mathematics_hi_v1_0/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 17.5% -> 50.4% -> 58.8% -> 82.6% -> 96.6%`; `4/4` Topper PASS; staged `mathematics_hi_PROMPT.md`.

### Record Card: `OPT-CHEM-HI-01` (`Chemistry — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-chemistry-hi-2027` | `gems/optionals/chemistry-hi/` (10 KB files; `PROMPT.md` `7,330` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-chemistry-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/chemistry_hi_v1_0/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 18.4% -> 47.1% -> 59.6% -> 75.2% -> 98.8%`; `4/4` Topper PASS; staged `chemistry_hi_PROMPT.md`.

### Record Card: `OPT-STAT-HI-01` (`Statistics — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-statistics-hi-2027` | `gems/optionals/statistics-hi/` (10 KB files; `PROMPT.md` `7,315` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-statistics-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/statistics_hi_v1_1/report.md` -> **`18 / 20 PASS` (`90.0%`)**; monotonic `0.0% -> 21.6% -> 50.0% -> 66.7% -> 74.1% -> 97.5%`; `4/4` Topper PASS; staged `statistics_hi_PROMPT.md`.

### Record Card: `OPT-CIVIL-HI-01` (`Civil Engineering — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-civil-hi-2027` | `gems/optionals/civil-hi/` (10 KB files; `PROMPT.md` `7,355` chars, `v1.3`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-civil-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/civil_hi_v1_3/report.md` -> **`17 / 20 PASS` (`85.0%`)**; `3/4` Topper PASS (`CEH19` `17.5/20`); staged `civil_hi_PROMPT.md`.

### Record Card: `OPT-ELEC-HI-01` (`Electrical Engineering — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-elec-hi-2027` | `gems/optionals/electrical-hi/` (10 KB files; `PROMPT.md` `7,301` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-elec-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/electrical_hi_v1_0/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 24.1% -> 43.3% -> 57.5% -> 66.2% -> 96.7%`; `4/4` Topper PASS; staged `electrical_hi_PROMPT.md`.

### Record Card: `OPT-MECH-HI-01` (`Mechanical Engineering — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-mech-hi-2027` | `gems/optionals/mechanical-hi/` (10 KB files; `PROMPT.md` `7,444` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-mech-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/mechanical_hi_v1_1/report.md` -> **`17 / 20 PASS` (`85.0%`)**; monotonic `0.0% -> 27.5% -> 57.9% -> 59.4% -> 68.8% -> 97.9%`; `4/4` Topper PASS; staged `mechanical_hi_PROMPT.md`.

### Record Card: `OPT-GEOL-HI-01` (`Geology — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-geology-hi-2027` | `gems/optionals/geology-hi/` (10 KB files; `PROMPT.md` `7,466` chars, `v1.1`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-geology-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/geology_hi_v1_1/report.md` -> **`19 / 20 PASS` (`95.0%`)**; monotonic `0.0% -> 20.9% -> 40.4% -> 48.4% -> 61.4% -> 73.3%`; `4/4` Topper PASS; staged `geology_hi_PROMPT.md`.

### Record Card: `OPT-AHVS-HI-01` (`Animal Husbandry & Veterinary Science — Hindi`)
- **Slug / Folder:** `upsc-cse-optional-ahvs-hi-2027` | `gems/optionals/ahvs-hi/` (10 KB files; `PROMPT.md` `7,199` chars, `v1.0`)
- **Status:** `Production-Ready (Gemini Live)` (`upsc-cse-optional-ahvs-hi-2027`)
- **Benchmark (`gemini-3.5-flash-lite`):** `eval_runs/optionals/ahvs_hi_v1_0/report.md` -> **`20 / 20 PASS` (`100.0%`)**; monotonic `0.0% -> 19.1% -> 37.5% -> 47.1% -> 59.4% -> 73.3%`; `4/4` Topper PASS; staged `ahvs_hi_PROMPT.md`.
