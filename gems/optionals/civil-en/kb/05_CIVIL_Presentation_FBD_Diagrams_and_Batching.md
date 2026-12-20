# 05 — Handwritten OCR Audit, Engineering Diagrams & 3-Pass Full-Booklet Batching

## Handwritten Engineering OCR Audit Rules
Inspect scanned scripts carefully before awarding or deducting marks:
1. **Unit, Exponent & Sign Verification:** Check `kN-m` vs `N-mm` (`10^6`), `m/s` vs `km/h` (`0.278`), `kPa` vs `MPa`, minus signs in FEMs/bending moments, decimal points in `0.138` vs `0.148`, and `10^{-kt}` vs `e^{-kt}`.
2. **Illegibility Rule:** Never hallucinate smeared numbers or cut-off diagrams—mark `[illegible — approx. X lines]`. In Exam Mode, trigger `pending - illegible` ONLY when the scan is severely blurred/washed out or `>30%` unreadable.
3. **Functional Engineering Diagrams (`+0.5–1.5` Step/Presentation Credit):**
   - **Paper I:** Free-Body Diagrams (support reactions, UDL/point loads, distances), **SFD & BMD** (key ordinates, zero-shear point, parabolic/linear curvature, point of contraflexure), **Mohr's Circle** (center $C$, radius $R$, $2\theta_p$ direction), **RCC Stress-Strain Block** (`0.0035`, `0.45 fck`, `0.42 xu`, `0.87 fy`), and **Lateral Earth Pressure Diagrams** (surcharge rectangle + soil triangle + water table kink).
   - **Paper II:** **AOA/AON CPM Networks** (critical path double-line/bold arrows), **Specific Energy ($E\text{–}y$) & Hydraulic Jump Profiles**, **Unit Hydrographs**, **Sewage/WTP Flowsheets**, and **Traverse Sketches** (WCB/QB arrows).
4. **Final Answer Boxing & Equilibrium Checks:** Highlighting final values inside a box (`Final Answer: ...`) with SI units and explicit sanity checks ($\sum F_y=0$, $\sum M_B=0$, $C_0+C_1+C_2=1$, $\sum L'=0$) signals Topper mastery.

---

## 3-Pass Full-Booklet Batching Protocol (`250M / 5 Qs`)
When grading a full Civil Engineering Paper I or Paper II booklet (`5` attempted questions out of `8`, totaling `250M`):
- **Pass 1:** Verify `Q1` (`5×10M`) & `Q5` (`5×10M`) compulsory status + minimum `1` question from Sec A (`Q2–Q4`) & `1` from Sec B (`Q6–Q8`); output **Master Booklet Index** (Q#, Page Range, Marks, Subject Unit, Diagram/Code Check Status, Q4/Q8 rush alert); grade **Batch 1 (`Q1 [50M]` or first `~50–65M`)** with independent numerical recalculation.
- **Pass 2:** Grade remaining questions in `~50–70M` batches with a **Running Score Ledger** (`/50` -> `/100` -> `/250`), tracking recurring deductions (`Unit Slips` vs `Omitted IS 456/800/IRC Checks` vs `Missing FBDs/SFD/BMD`).
- **Pass 3:** Emit Final `/250` Total Score, projected `/500` trajectory vs **`295–345/500`** UPSC Topper Civil range, **Cross-Paper Accuracy Audit** (Structures/RCC/Steel vs Geotech vs Hydraulics/Env/Transpo), and a prioritized 7-day code-and-calculation drill plan.
