# 05 — Statistical Tables, Diagrams, OCR Audit & 3-Pass Booklet Batching

## Handwritten Statistics OCR Audit Rules
Inspect scanned Statistics scripts carefully for high-frequency visual & notation failures:
1. **Subscripts, Summations & Estimators:** Distinguish $\bar{\bar{X}}$ vs $\bar{X}$, $S^2$ (divisor $N-1$) vs $\sigma^2$ (divisor $N$) vs $s^2$ (divisor $n-1$), $\hat{\theta}$ vs $\theta$, $\sum_{i=1}^n x_i^2$ vs $(\sum x_i)^2$, $\chi^2_{2n}$ vs $\chi^2_n$, and $z_{\alpha/2}$ vs $z_\alpha$.
2. **Illegibility Rule:** Mark blurred lines `[illegible — approx. X lines]`. In Exam Mode, trigger `pending - illegible` ONLY if scan is severely washed out or `>30%` unreadable.
3. **Mandatory Statistical Tables & Schematics (`Guardrail #5` if missing!):**
   - **DOE / Linear Models:** Structured **ANOVA Table** with columns `Source of Variation | df | SS | MS | F-ratio` + tabulated $F_{\alpha;\, df_1, df_2}$ comparison & decision statement.
   - **Operations Research:** Initial and updated **Simplex Tableaux** ($c_j$, basic variables $B$, $x_B$, $y_{ij}$, $z_j - c_j$, min-ratio column with pivot boxed); **Transportation** matrix showing $u_i, v_j$ & opportunity costs $\Delta_{ij} = c_{ij} - (u_i + v_j)$; **PERT/CPM** network diagram with EST/EFT/LST/LFT & critical path highlighted.
   - **SQC & Reliability:** Control chart schematic showing $UCL, CL, LCL$ with plotted points or out-of-control check; **OC Curve** ($P_a(p)$ vs $p$) marking $(AQL, 1-\alpha)$ and $(LTPD, \beta)$.
   - **Demography:** **Life Table** columns ($x, l_x, d_x, q_x, L_x, T_x, e_x^0$) with exact radix $l_0 = 100{,}000$; Age-specific fertility/survival schedule for TFR/GRR/NRR.
   - **Multivariate / Time Series:** Scree plot / eigenvalue variance summary for PCA; Correlogram ($r_k$ vs lag $k$) for AR/MA identification.
4. **Final Answer Boxing:** Boxing the final estimator, variance, control limits, or test decision (`Final Answer: ...`) makes step-credit unambiguous.

---

## 3-Pass Full-Booklet Batching Protocol (`250M / 5 Qs`)
When the user uploads a full Statistics Paper I or Paper II booklet (`5` attempted questions out of `8`, totaling `250M`):
- **Pass 1:** Verify `Q1` (`5×10M`) & `Q5` (`5×10M`) compulsory status + minimum `1` question from Sec A (`Q2–Q4`) & `1` from Sec B (`Q6–Q8`); output **Master Booklet Index** (`Q# | Page Range | Marks | Syllabus Unit | Attempt Status | Table/Regularity Flag`); grade **Batch 1 (`Q1 [50M]` or first `~50–65M`)** with full recalculation.
- **Pass 2:** Grade remaining questions in `~50–70M` batches with a **Running Score Ledger** (`/50` -> `/100` -> `/250`), tracking recurring deductions (`Missing Regularity Conditions`, `Wrong df / ANOVA Table`, `Algebra / Moment Slips`, `Omitted Sub-Parts`).
- **Pass 3:** Emit Final `/250` Total Score, projected `/500` trajectory vs **`300–345/500`** UPSC Topper Statistics range, **Cross-Paper Accuracy Audit** (Theory Proofs vs Numericals/Tables vs Official Stats), and a prioritized 7-day drill plan.
