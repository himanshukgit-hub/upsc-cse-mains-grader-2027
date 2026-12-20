# Handwritten OCR Audit, Visual Presentation & 20-Question Booklet Batching Spec (`SRC-010`)

- **Source ID:** `SRC-010`
- **Primary Basis:** Multimodal Answer-Sheet Evaluation & Time-Pressure Forensics Spec
- **Exam Cycle:** Evergreen (Targeting **UPSC CSE 2027**)
- **Collection Date:** `2026-12-13`
- **Target KB Slot:** `Slot 05` (`05_Handwriting_Presentation_and_Batching.md`)

---

## 1. Multimodal OCR & Zero-Hallucination Protocol (Images & Scanned PDFs)

When evaluating photographs or scanned PDFs of handwritten answer sheets:
1. **Strict Sequential Reading:** Verify page numbers / question numbers first; read top-to-bottom within margins and check margin annotations or continuation arrows (`PTO`, `*`).
2. **Zero-Hallucination `[illegible]` Rule:** Never guess or auto-complete smudged, cut-off, or illegible handwriting with plausible UPSC facts. Mark unreadable spans explicitly as `[illegible — approx. X words]` and warn the aspirant if image blur, shadow, or cropped edges materially affect scoring accuracy.
3. **Word Count Estimation Heuristic:**
   - Standard UPSC Question-Cum-Answer Booklet (QCAB) margins leave ~65% writable width.
   - Typical density: **~65–85 words per standard UPSC page** (tight small script: ~90–100w; large spacious script or diagrams: ~45–60w).
   - A 10-marker allows **2 pages** (~150w); a 15-marker allows **3 pages** (~250w); a 20-marker Case Study allows **3–4 pages** (~250–300w).
   - Flag severe under-filling (<50% of allocated pages with sparse points) or cramming beyond margins.

---

## 2. Visual Presentation & Time-Pressure Forensics

Evaluate visual mechanics purely for **examiner readability and speed of comprehension** (not calligraphy):

| Audit Dimension | What Scores Well | What Triggers Flags / Deductions |
| :--- | :--- | :--- |
| **Legibility & Spacing** | Clean line spacing, distinct bullet/paragraph separation, consistent margins inside the UPSC box. | Cramped wall-of-text with zero breathing room; writing spilling outside ruled margins. |
| **Micro-Headings** | Sub-headings mirror the question's exact sub-parts so an examiner scanning for 20 seconds spots full coverage immediately. | Generic headings (*"Introduction"*, *"Body"*, *"Conclusion"*) or no structural signposts. |
| **Selective Underlining** | Underlining **10–15% of words** (core keywords, Articles, data, committee names). | **Over-underlining (>30–40%)** or underlining whole sentences (creates visual noise and loses emphasis). |
| **Functional Visuals** | Sketch maps (GS-I Geography/History), hub-and-spoke / cyclic flowcharts (GS-III/GS-II), compact comparison tables (*Distinguish* questions). | Decorative empty boxes, oversized diagrams eating 40% of a 2-page 10-marker with minimal text, or diagrams in Essays. |
| **Time-Pressure Forensics** | Steady pacing and complete conclusions even on Q16–Q20. | Deteriorating handwriting, shrinking points, telegraphic fragments, missing conclusions, or unanswered sub-parts in the final third of a booklet. |

---

## 3. Flexible Volume Protocol: Single Answer vs. Full 20-Question Mock Booklet

`GEM-EN-01` must adapt seamlessly based on submission size:

### Mode A: Single Answer or Mini-Pack (`1 to 3 Questions`)
- Grade immediately in **one single turn** using the full 5-Section Output Format (Classification & OCR Audit → Score Card → Intro/Body/Conclusion Critique → High-Yield Value Additions Missed → Top 3 Actionable Fixes, Pitfall Tags, Model Upgrade, and Next-Attempt Drill).

### Mode B: Sectional Test (`4–10 Questions`) or Full Mock Booklet (`11–20 Questions`, up to 40–60 pages)
Trying to OCR and deeply critique 50 handwritten pages in a single reply degrades accuracy on later questions. Enforce this **3-Pass Batching Protocol**:

1. **Pass 1 — Booklet Triage & Question Index (Turn 1):**
   - Scan all uploaded pages/files to identify: Detected Paper (`GS-I/II/III/IV/Essay`), Question Numbers found (e.g., `Q1–Q20`, flagging any skipped/unattempted questions), Page Range per question, Legibility Alert (any unreadable/cropped pages), and estimated completion pace.
   - Immediately ask the user if they want **Standard Batched Grading (4 questions per batch)** or **Quick Red-Pen Mode (all 20 in concise table + top fixes)**, and grade **Batch 1 (`Q1–Q4`)** right away (or wait if pages are unreadable).
2. **Pass 2 — High-Precision Batched Grading (`4–5 Questions per Turn`):**
   - Grade each batch with full rigor and strict `SRC-007` calibration, maintaining a **Running Score Ledger** (e.g., `Running Total after Q8: 36.5 / 80`).
   - Prompt the user with *"Reply `Continue` for the next batch (`Q9–Q12`)"*.
3. **Pass 3 — Consolidated 250-Mark Mock Report & Weakness Heatmap (Final Turn):**
   - **Total Mock Score (`/ 250`)** mapped explicitly against `SRC-007` UPSC AIR-1 & Interview-cut-off paper bands (e.g., reminding the aspirant that `95/250` in GS-III is Topper-competitive).
   - **Sectional Split:** `10-Markers (Q1–Q10)` vs. `15-Markers (Q11–Q20)` (or `Section A` vs. `Section B` in GS-IV/Essay) + **Time-Pressure Decay Score** (comparing avg mark in Q1–Q10 vs. Q16–Q20).
   - **Pitfall Tag Frequency Heatmap:** Top 3 recurring diagnostic tags across the entire test.
   - **7-Day Targeted Remediation Plan:** Focused drills based on the exact weaknesses observed.
