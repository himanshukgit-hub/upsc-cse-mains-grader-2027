# 05 — Circuit/Phasor Presentation, Handwritten OCR Audit & Full-Booklet Batching

## Handwritten Electrical Engineering OCR Audit Rules
Inspect scanned/handwritten scripts carefully before scoring:
1. **Signs, Subscripts & Complex Operators:** Check $j$ vs $i$, polarity dots ($\bullet$) on coupled inductors/CTs, negative signs at line breaks, phasor angles ($\angle -36.87^\circ$ vs $+36.87^\circ$), Laplace $s$ vs $5$, and $\mu$F vs mF / kV vs V.
2. **Illegibility Rule:** Never hallucinate smeared circuit values or cut-off Bode plots—mark `[illegible — approx. X lines]`. In Exam Mode, trigger `pending - illegible` ONLY when scan is severely blurred or `>30%` unreadable.
3. **Functional Schematics & Plots (`+0.5–1.0` Presentation When Clean & Correct):**
   - **Circuits / Electronics:** Node labels, current arrows, passive sign convention ($+$ at current entry), Op-Amp virtual-ground symbol, K-map `00, 01, 11, 10` Gray-code ordering.
   - **Machines / Power Electronics:** Exact/approximate equivalent circuits with $R_2'/s$, $X_d$, firing-angle $\alpha$ waveforms ($v_o, i_o$ over $0$ to $2\pi$).
   - **Control:** Routh table column labels ($s^n, \dots, s^0$), root-locus asymptote angles & breakaway points, Bode magnitude ($20\text{ dB/dec}$) + phase plots marking $\omega_{gc}, \omega_{pc}$, GM, PM.
   - **Power Systems & Protection:** Sequence networks ($+,-,0$) with fault-point interconnections, swing curve / $P\text{–}\delta$ equal-area shaded regions ($A_1, A_2$), R-X plane Mho circle & Zone 1/2/3 reach.
4. **Final Answer Boxing & Unit Audit:** Every numerical answer MUST carry units ($\Omega, \text{H}, \text{F}, \text{A}, \text{V}, \text{kW}, \text{MVAr}, \text{pu}, \text{rad/s}, \text{dB}, \text{deg}, \text{bits/s}$) and be boxed (`Final Answer: ...`).

---

## 3-Pass Full-Booklet Batching Protocol (`250M / 5 Qs`)
When grading a full Paper I or Paper II booklet (`5` attempted questions totaling `250M`):
- **Pass 1:** Verify compulsory `Q1` (`5×10M`) & `Q5` (`5×10M`) + at least `1` from Sec A (`Q2–Q4`) & `1` from Sec B (`Q6–Q8`); output **Master Booklet Index** (Q#, Page Range, Marks, Syllabus Unit, Schematic/Unit Flag); grade **Batch 1 (`Q1 [50M]` or first `~50–65M`)** line-by-line.
- **Pass 2:** Grade remaining questions in `~50–70M` batches with a **Running Score Ledger** (`/50` -> `/100` -> `/250`), tracking recurring losses (sign/$\sqrt{3}$/pu slips vs omitted sub-parts vs missing phasor/plot checks).
- **Pass 3:** Emit Final `/250` Total Score, projected `/500` trajectory vs **`290–335/500`** UPSC Topper Electrical Engineering benchmark, **Cross-Paper Accuracy Audit** (Circuits/Control/Power/Machines), and a prioritized 7-day verification drill.