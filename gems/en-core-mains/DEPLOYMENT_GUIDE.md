# Deployment & Calibration Guide — `GEM-EN-01` (CSE 2027)

This guide walks you through launching **`GEM-EN-01` (UPSC CSE Mains Grader — English)** first on **Gemini Gem**, then porting the exact same package to **ChatGPT Custom GPT** and **Claude Project**, and calibrating it blindly against our held-out Golden Test Suite.

---

## 1. Exact Package Files to Upload

- **System Prompt:** [PROMPT.md](file:///c:/ai/Antigravity/UPSC%20Grader/gems/en-core-mains/PROMPT.md) *(Copy-paste its entire contents into the platform's Instructions box)*
- **Knowledge Base (Upload ALL 10 files from `gems/en-core-mains/kb/`):**
  1. `01_Syllabus_and_Question_Taxonomy.md`
  2. `02_Directive_Words_and_Scoring_Bands.md`
  3. `03_Rubrics_GS1_GS2_GS3.md`
  4. `04_Rubrics_Ethics_and_Essay.md`
  5. `05_Handwriting_Presentation_and_Batching.md`
  6. `06_Anchors_GS1_GS2.md`
  7. `07_Anchors_GS3_GS4.md`
  8. `08_Anchors_Essay.md`
  9. `09_Evergreen_Value_Additions.md`
  10. `10_Current_Affairs_Annual_Pack.md`

> **CRITICAL ISOLATION RULE:** NEVER upload anything from `raw_data/06_golden_test_set/` into your Gem, GPT, or Claude Project. That folder is strictly for blind testing.

---

## 2. Platform Setup Instructions

### A. Gemini Gem / Skills (Primary Launch Target — Live & Calibrated)
1. Open **Gemini** → **Skills** (`https://gemini.google.com/customize/skills` — note Gemini now hosts Gems under **Skills**).
2. **Name:** `UPSC CSE Mains Evaluator (EN - 2027)` *(normalized to `upsc-cse-mains-evaluator-en-2027`)*
3. **Instructions:** Paste the full contents of `PROMPT.md`.
4. **Knowledge:** Upload all **10 Markdown files** from `gems/en-core-mains/kb/` (10-file limit).
5. **Reliable Invocation Tip (Verified in Calibration):** Open a **New Chat**, type `@upsc-cse-mains-evaluator-en-2027`, select the Skill pill from the `@` menu, and paste your question/answer or attach handwritten scans. Verify the reply begins with `### 1. Classification & OCR Audit` (if Gemini ever falls back to a generic reply, retry once in a fresh chat with the `@` Skill pill selected).

### B. ChatGPT Custom GPT (Secondary Port)
1. Open **ChatGPT** → **Explore GPTs** → **+ Create** → **Configure** tab.
2. **Name:** `UPSC CSE Mains Evaluator (EN - 2027)`
3. **Instructions:** Paste the exact same `PROMPT.md` (verified strictly under ChatGPT's 8,000-character limit).
4. **Knowledge:** Upload the exact same **10 files** from `gems/en-core-mains/kb/` (ChatGPT supports up to 20 files).
5. **Capabilities:**
   - **Web Search:** Keep **OFF** during rubric calibration so the model relies strictly on your calibrated KB bands and verified 2026–27 data (turn ON later only if you explicitly ask it to check breaking news).
   - **Code Interpreter & Data Analysis:** Optional (OFF is fine for standard text/image grading; turn ON if uploading large multi-file PDF bundles).
6. **Conversation Starters (Suggested):**
   - `"Grade this single Mains answer (I'm pasting the question + my answer)."`
   - `"Grade this handwritten answer image and audit my presentation."`
   - `"Triage this full 20-question mock booklet PDF using the 3-Pass Protocol."`
   - `"[Mode: Quick Red-Pen] Grade this 10-marker fast."`

### C. Claude Project (Secondary Port)
1. Open **Claude** → **Projects** → **New Project**.
2. **Name:** `UPSC CSE Mains Evaluator (EN - 2027)`
3. **Project Instructions:** Paste the exact same `PROMPT.md`.
4. **Project Knowledge:** Upload all **10 files** from `gems/en-core-mains/kb/`.

---

## 3. Blind Calibration Procedure (Run Before Calling `v1.0` Production-Ready)

1. Open [golden_test_suite_typed.md](file:///c:/ai/Antigravity/UPSC%20Grader/raw_data/06_golden_test_set/golden_test_suite_typed.md).
2. In a **fresh chat** inside your Gemini Gem (and repeat for ChatGPT/Claude), paste `GT-01` through `GT-10` **one at a time** in separate turns (or fresh chats so prior scores don't bias later ones).
3. Compare each output against [golden_answer_key_benchmarks.md](file:///c:/ai/Antigravity/UPSC%20Grader/raw_data/06_golden_test_set/golden_answer_key_benchmarks.md).
   - **Pass Bar:** At least **8 / 10** tests within target tolerance AND **100% of mandatory guardrails** (`GT-01` `≤4.0/10` omitted sub-part cap, `GT-04` `[Stale Data]`, `GT-07` illegal leak penalty, `GT-08` `≤48/125` Essay bullet cap, `GT-09` `[Inferred]`, `GT-10` 3 factual catches).
4. Run the 4 multimodal checks in [HANDWRITTEN_TEST_CHECKLIST.md](file:///c:/ai/Antigravity/UPSC%20Grader/raw_data/06_golden_test_set/HANDWRITTEN_TEST_CHECKLIST.md) (`HW-01`–`HW-04`).
5. Record the results in [GEM_REGISTRY.md](file:///c:/ai/Antigravity/UPSC%20Grader/GEM_REGISTRY.md).

---

## 4. Mandatory February 2027 Refresh Checklist
In **February 2027**, after the **Economic Survey 2026–27** and **Union Budget 2027–28** are tabled:
1. Update `raw_data/05_current_affairs_2027/` with the new Survey/Budget figures and any late-2026/early-2027 SC Constitution Bench verdicts.
2. Recompile **only `gems/en-core-mains/kb/10_Current_Affairs_Annual_Pack.md`** (`Slots 01–09` stay untouched).
3. Re-upload just File `10` in Gemini Gem, ChatGPT Custom GPT, and Claude Project.
