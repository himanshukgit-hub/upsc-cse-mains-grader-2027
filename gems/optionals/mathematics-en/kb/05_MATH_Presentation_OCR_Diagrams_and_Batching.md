# 05 — Mathematics Handwritten OCR, Diagrams, Tables & Full-Booklet Batching

## Handwritten Math OCR Audit Rules
Inspect scanned math scripts carefully for subtle visual failures before grading:
1. **Sign, Exponent & Index Verification:** Check minus signs at line wraps (`= - ...` split across lines), fraction bars, integration limits ($\int_0^\pi$ vs $\int_0^{\pi/2}$), subscripts vs superscripts ($x_n^2$ vs $x_{n+1}$), and matrix row/column dimensions.
2. **Illegibility Rule:** Never hallucinate smeared equations or cut-off margins—mark `[illegible — approx. X lines]` cleanly. In Exam Mode, trigger `pending - illegible` ONLY if scan is severely washed out or `>30%` unreadable.
3. **Cancel / Scratch Discipline:** Note excessive struck-through algebra vs clean side-margin rough work.
4. **Functional Visuals & Boxed Results (`+0.5–1.0` Presentation When Used Well):**
   - **Mandatory Functional Diagrams:** 3D regions/cones, Free-Body Diagrams (tension/friction/normal/angles), Contour integration paths (semicircle $C_R$ with marked poles & branch cuts), and Numerical Flowcharts (diamond branch labels).
   - **Mandatory Tables:** Simplex tableaux ($C_B, Y_B, X_B, C_j - Z_j$), VAM/MODI grids, and RK4 / Newton–Raphson iteration tables (`k_1, k_2, k_3, k_4`).
   - **Final Answer Boxing:** Highlighting final values/expressions inside a rectangular box (`Final Answer: ...`) and stating units/domains improves examiner speed and step-audit clarity.

---

## 3-Pass Full-Booklet Batching Protocol (`250M / 5 Qs`)
When the user uploads a full Mathematics Paper I or Paper II booklet (`5` attempted questions out of `8`, totaling `250M`):
- **Pass 1:** Verify Q1 (`5×10M`) & Q5 (`5×10M`) compulsory status + minimum `1` question from Sec A (`Q2–Q4`) & `1` from Sec B (`Q6–Q8`); output **Master Booklet Index** (Q#, Page Range, Marks, Syllabus Unit, Attempt Status, Late-Paper Sign-Slip/Truncation alert); grade **Batch 1 (`Q1 [50M]` or first `~50–65M`)** with line-by-line calculation checks.
- **Pass 2:** Grade remaining questions in `~50–70M` batches with a **Running Score Ledger** (`/50` -> `/100` -> `/250`), tracking recurring deductions (`Sign Slips` vs `Omitted Hypotheses` vs `Step-Skipping`).
- **Pass 3:** Emit Final `/250` Total Score, projected `/500` trajectory vs **`310–350/500`** UPSC Topper Mathematics range, **Cross-Paper Accuracy Audit** (Pure Rigor vs Applied Calculation vs Numerical/Programming execution), and a prioritized 7-day verification drill plan.
