# UPSC Grader — Master Data Collection Inventory (`CSE 2027`)

This file tracks all raw materials collected across the internet for building, calibrating, and maintaining the UPSC CSE Mains Grader (`GEM-EN-01` first, then `GEM-HI-01`).

---

## 1. Collection Philosophy & Rules

1. **Two-Tier Warehouse Architecture:**
   - **`raw_data/`** is our unlimited raw-material warehouse (official PDFs, web research digests, multi-source topper copies, rubrics, and yearly data). Collect freely here.
   - **`gems/en-core-mains/kb/`** is the compiled, portable **10-file Knowledge Base** distilled from `raw_data/` so that it fits cleanly inside Gemini Gems (10-file cap), ChatGPT Custom GPTs (20-file cap), and Claude Projects.
2. **Coaching-Neutrality Rule:**
   - Never rely on a single coaching institute's format. Pull publicly released topper answer copies from at least 3–4 distinct repositories (`ForumIAS`, `VisionIAS`, `InsightsIAS`, `Vajiram & Ravi`, `Next IAS`) and strip all institute branding, headers, watermarks, and candidate names before compiling into `kb/`.
3. **Citation & Verification Rule:**
   - Every file in `raw_data/` must explicitly record its primary source URL/portal, exam cycle, and collection date. Never blend unverified commentary with official government/UPSC/Supreme Court/RBI/NITI Aayog figures.
4. **Held-Out Golden Test Rule:**
   - Files placed in `raw_data/06_golden_test_set/` are **NEVER** compiled into any `kb/` slot. They remain strictly held out for blind calibration testing against real human/topper scores.
5. **CSE 2027 Refresh Hook:**
   - Time-sensitive macroeconomic and policy files (`Bucket 05`) are anchored to the **UPSC CSE 2027** cycle and carry an explicit **February 2027 refresh hook** for the Economic Survey 2026–27 and Union Budget 2027–28.

---

## 2. Master Collection Inventory (`24 / 24` Collected)

| Source ID | Bucket | Title / Content | Origin / Portal | Cycle / Year | Status | Local Path | Target KB Slot(s) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SRC-001` | `01_official_upsc` | Official UPSC CSE Mains Syllabus & Paper Structure | `upsc.gov.in` | Evergreen / 2027 | `Collected` | `raw_data/01_official_upsc/cse_mains_official_syllabus.md` | `Slot 01` |
| `SRC-002` | `01_official_upsc` | UPSC CSE Mains PYQs — GS Paper I (2018–2026) | `upsc.gov.in/examinations/previous-question-papers` | 2018–2026 | `Collected` | `raw_data/01_official_upsc/pyq_gs1_2018_2026.md` | `Slot 01` |
| `SRC-003` | `01_official_upsc` | UPSC CSE Mains PYQs — GS Paper II (2018–2026) | `upsc.gov.in/examinations/previous-question-papers` | 2018–2026 | `Collected` | `raw_data/01_official_upsc/pyq_gs2_2018_2026.md` | `Slot 01` |
| `SRC-004` | `01_official_upsc` | UPSC CSE Mains PYQs — GS Paper III (2018–2026) | `upsc.gov.in/examinations/previous-question-papers` | 2018–2026 | `Collected` | `raw_data/01_official_upsc/pyq_gs3_2018_2026.md` | `Slot 01` |
| `SRC-005` | `01_official_upsc` | UPSC CSE Mains PYQs — GS Paper IV Ethics & Case Studies (2018–2026) | `upsc.gov.in/examinations/previous-question-papers` | 2018–2026 | `Collected` | `raw_data/01_official_upsc/pyq_gs4_2018_2026.md` | `Slot 01` |
| `SRC-006` | `01_official_upsc` | UPSC CSE Mains PYQs — Essay Paper (2018–2026) | `upsc.gov.in/examinations/previous-question-papers` | 2018–2026 | `Collected` | `raw_data/01_official_upsc/pyq_essay_2018_2026.md` | `Slot 01` |
| `SRC-007` | `01_official_upsc` | Official UPSC CSE Mains Topper Marksheets & Score Distributions | `upsc.gov.in` | 2022–2025 cycles | `Collected` | `raw_data/01_official_upsc/topper_marksheet_distributions.md` | `Slot 02` |
| `SRC-008` | `02_rubrics_and_directives` | UPSC Mains Directive Words Taxonomy (18 Tail Words) & Strict Mark-Band Calibrations | Standardized UPSC Evaluation Framework | Evergreen | `Collected` | `raw_data/02_rubrics_and_directives/upsc_directive_words_and_mark_bands.md` | `Slot 02` |
| `SRC-009` | `02_rubrics_and_directives` | Coaching-Neutral Paper-Specific Evaluation Criteria (GS I–IV + Essay + Anti-Bleed Rules) | Multi-source Synthesis | Evergreen | `Collected` | `raw_data/02_rubrics_and_directives/paper_specific_rubrics_and_anti_bleed.md` | `Slots 03, 04` |
| `SRC-010` | `02_rubrics_and_directives` | Handwritten OCR Audit, Visual Aids & 20-Question Booklet Batching Spec | Multimodal Evaluation Spec | Evergreen | `Collected` | `raw_data/02_rubrics_and_directives/handwriting_ocr_and_batching_spec.md` | `Slot 05` |
| `SRC-011` | `03_topper_and_mock_scripts` | Public Topper Answer Copies — ForumIAS Repository | `forumias.com` | 2022–2025 | `Collected` | `raw_data/03_topper_and_mock_scripts/forumias_topper_extracts.md` | `Slots 06–08` |
| `SRC-012` | `03_topper_and_mock_scripts` | Public Topper Answer Copies — VisionIAS Toppers Corner | `visionias.in` | 2022–2025 | `Collected` | `raw_data/03_topper_and_mock_scripts/visionias_topper_extracts.md` | `Slots 06–08` |
| `SRC-013` | `03_topper_and_mock_scripts` | Public Topper Answer Copies — InsightsIAS, Vajiram & Ravi, Next IAS | `insightsonindia.com`, `vajiramandravi.com`, `nextias.com` | 2022–2025 | `Collected` | `raw_data/03_topper_and_mock_scripts/multi_portal_topper_extracts.md` | `Slots 06–08` |
| `SRC-014` | `03_topper_and_mock_scripts` | Controlled Multi-Band Contrast Anchors (Low / Average / Topper on same PYQ) | Curated Calibration Set | Evergreen | `Collected` | `raw_data/03_topper_and_mock_scripts/contrast_band_anchors.md` | `Slots 06–08` |
| `SRC-015` | `04_evergreen_references` | Constitution of India High-Yield Articles, Schedules & Landmark Amendments | `legislative.gov.in` | Evergreen | `Collected` | `raw_data/04_evergreen_references/constitution_articles_and_amendments.md` | `Slot 09` |
| `SRC-016` | `04_evergreen_references` | Landmark Supreme Court Judgments Compendium (Polity, Rights, Federalism, Environment) | `sci.gov.in` | Evergreen | `Collected` | `raw_data/04_evergreen_references/landmark_sc_judgments.md` | `Slot 09` |
| `SRC-017` | `04_evergreen_references` | Major Commissions & Committees Digest (2nd ARC, Sarkaria, Punchhi, Law Commission, Kasturirangan, etc.) | Official Commission Reports | Evergreen | `Collected` | `raw_data/04_evergreen_references/commissions_and_committees.md` | `Slot 09` |
| `SRC-018` | `04_evergreen_references` | Ethics Thinkers, Administrative Frameworks (Nolan, Gandhian Talisman), Quotes & Case-Study Precedents | Primary Philosophical & Administrative Texts | Evergreen | `Collected` | `raw_data/04_evergreen_references/ethics_thinkers_and_frameworks.md` | `Slot 09` |
| `SRC-019` | `04_evergreen_references` | Global Conventions, SDGs, Treaties & Institutional Frameworks (Climate, Trade, IR, Disaster) | UN / Multilateral Portals | Evergreen | `Collected` | `raw_data/04_evergreen_references/global_conventions_and_sdgs.md` | `Slot 09` |
| `SRC-020` | `05_current_affairs_2027` | Economic Survey 2025–26 & Union Budget 2026–27 Primary Highlights *(Refresh Hook: Feb 2027)* | `indiabudget.gov.in`, `pib.gov.in`, `prsindia.org` | 2025–27 / CSE 2027 | `Collected` | `raw_data/05_current_affairs_2027/economic_survey_2025_26_and_budget_2026_27.md` | `Slot 10` |
| `SRC-021` | `05_current_affairs_2027` | Recent Supreme Court Constitutional Bench Verdicts & Major Legislation (2025–2026) | `sci.gov.in`, `prsindia.org` | 2025–2026 / CSE 2027 | `Collected` | `raw_data/05_current_affairs_2027/recent_sc_verdicts_and_bills_2025_2026.md` | `Slot 10` |
| `SRC-022` | `05_current_affairs_2027` | NITI Aayog, RBI & PIB Year-End Flagship Schemes / Sectoral Data (2025–2026) | `niti.gov.in`, `rbi.org.in`, `pib.gov.in` | 2025–2026 / CSE 2027 | `Collected` | `raw_data/05_current_affairs_2027/niti_rbi_pib_sectoral_data_2025_2026.md` | `Slot 10` |
| `SRC-023` | `05_current_affairs_2027` | Major Global Indices & Rankings for India (2025–2026: HDI, GII, MPI, CCPI, Logistics, etc.) | UNDP / World Bank / WEF / Primary Releases | 2025–2026 / CSE 2027 | `Collected` | `raw_data/05_current_affairs_2027/global_indices_india_2025_2026.md` | `Slot 10` |
| `SRC-024` | `06_golden_test_set` | Held-Out Calibration Test Suite (10–15 real typed + handwritten answers with benchmark scores) | Multi-source Real Mock & Topper Samples | Held-Out | `Collected` | `raw_data/06_golden_test_set/` | `Held-Out (Not in KB)` |

---

## 3. Collection Wave Roadmap

| Wave | Focus | Items Covered | Goal |
| :--- | :--- | :--- | :--- |
| **Wave 1** *(Complete)* | Structural Foundations & Macro Baseline | `SRC-001`, `SRC-008`, `SRC-020` | Establish official syllabus boundaries, 18 directive words, realistic mark bands, and verified FY26/FY27 Economic Survey + Budget baseline. |
| **Wave 2** *(Complete)* | PYQs, Topper Marksheets & Evaluation Rubrics | `SRC-002`–`SRC-007`, `SRC-009`, `SRC-010` | Collect 2018–2026 Mains PYQs across GS I–IV & Essay, real UPSC marksheet distributions, paper-specific neutral rubrics, and OCR/batching specs. |
| **Wave 3** *(Complete)* | Evergreen Value-Addition Bank | `SRC-015`–`SRC-019` | Build verified Constitutional Articles, SC judgments, 2nd ARC/committees, ethical thinkers, and global conventions/SDGs. |
| **Wave 4** *(Complete)* | Multi-Source Anchor Scripts & Golden Test Set | `SRC-011`–`SRC-014`, `SRC-024` | Curate sanitized Low/Average/Topper contrast anchors across all 5 papers + separate held-out Golden Test Set (including handwritten photos). |
| **Wave 5** *(Complete)* | CSE 2027 Current-Affairs Pack | `SRC-021`–`SRC-023` | Pull latest 2025–2026 SC verdicts, legislation, NITI/RBI/PIB metrics, and global indices (with Feb 2027 refresh schedule). |
| **Compilation** *(Complete)* | Distill into Portable 10-File KB & Prompt | `gems/en-core-mains/kb/` + `PROMPT.md` | Compiled `raw_data/` into 10 tagged Markdown files (`Slots 01–10`) + `6,722`-char portable `PROMPT.md`; ready to deploy `GEM-EN-01` and calibrate against `SRC-024`. |
