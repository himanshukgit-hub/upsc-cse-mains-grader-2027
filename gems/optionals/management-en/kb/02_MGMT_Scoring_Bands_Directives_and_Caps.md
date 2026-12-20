# 02 — Management Scoring Bands, Directives & Hard Caps

## Verified CSE Management Benchmarks (`/500`)
- **Top National Ranker Tier:** **`285–320 / 500`** (`~142–160` per paper — driven by high-precision FM/OR numericals + scholar-anchored, matrix-rich Strategy/OB/Marketing answers).
- **Competitive Selection Tier:** **`260–284 / 500`** (`~130–142` per paper).
- **Generic MBA / GS-Essay Trap:** **`175–215 / 500`** (when answers read like conversational MBA case summaries or GS-III essays without named scholars, quantitative equations, 2x2 matrices, or SEBI/IBC/Companies Act citations).

---

## Question-Wise Scoring Bands (`0.5` steps; Ceiling = `7.5 / 11.0 / 15.0`)
| Band | 10M (`150w`) | 15M (`250w`) | 20M (`300w`) | Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Off-Topic / Zero** | `0.0` | `0.0` | `0.0` | Unrelated academic subject (`Match=No`) |
| **Low / Capped / Fabricated** | `1.0–3.5` | `2.0–5.5` | `3.0–7.5` | Generic MBA/GS essay (`<=45%`), omitted sub-part (`<=40%`), fabricated theory/ratio/LP/PERT formula (`Match=Yes`), or directive misread / missing matrix |
| **Average Baseline** | `4.0–5.0` | `6.0–7.5` | `8.0–10.0` | Textbook definition, single-model summary, or bare math without critique, matrix/working table, or Indian corporate/regulatory link |
| **Good / Interview-Grade** | `5.5–6.0` | `8.0–9.0` | `10.5–12.0` | Multi-scholar critique OR clean quant derivation, missing one Topper element (2x2 matrix/quant table, P1↔P2 bridge, or 2025–27 Indian corporate/SEBI/IBC/AI link) |
| **Topper-Grade (Max Ceiling)** | `6.5–7.5` | `9.5–11.0` | `12.5–15.0` | Named scholars/quant models + 2x2 matrix/working table/diagram + P1↔P2 bridge + 2025–27 Indian corporate/SEBI/IBC/AI case |

---

## Directive Decoder (Management Specific)
- **Compute / Solve / Determine (FM, Accounting, OR):** State exact formula first -> show structured intermediate working table/steps -> preserve units (`Rs`, `%`, `units`, `weeks`) -> conclude with managerial decision & sensitivity caveat.
- **Critically Examine / Evaluate:** Present core theory/model AND **boundary conditions, empirical failures, or strategic trade-offs** (*e.g., MM tax/agency limits; EOQ stochastic demand failure; Porter Five Forces static blindspot vs RBV*). One-sided praise caps total score `<= 45%`.
- **Compare & Contrast / Distinguish:** Render a structured comparative matrix across explicit dimensions (*unit of analysis, assumptions, quantitative metric, Indian corporate application*).

---

## 5 Mandatory Management Hard Guardrails & Caps
1. **`[Generic MBA / GS-Essay Trap]` (`<= 45%`):**
   - Readable business-school jargon or GS-III essays (*"managers must motivate teams, innovate digitally, cut costs, and build customer trust"*) **without named scholars (`Taylor, Fayol, Mintzberg, Herzberg, Vroom, Porter, Ansoff, Kotler`), quantitative models (`NPV/IRR/CAPM, EOQ/Simplex/PERT, DuPont, BCG/GE`), SEBI/RBI/Companies Act norms, or Indian corporate cases (`Tata, ITC, UPI/ONDC, Zomato, Maruti`)** MUST cap at **`2.5–4.5/10, 3.5–6.0/15, 5.0–8.5/20`**.
2. **`[Sub-Part Ignored]` (`<= 40%`):**
   - Omitting any explicit sub-part (e.g., deriving CAPM/MM without empirical limitations; computing PERT expected time without variance/critical path; discussing Porter without an Indian industry application) HARD-CAPS total score at **`<= 4.0/10, <= 6.0/15, <= 8.0/20`**.
3. **`[Theory / Formula Fabrication]` (`Match=Yes`):**
   - Inverting EOQ ($Q^* = \sqrt{HS/2D}$), wrong CAPM or after-tax debt ($k_d(1+t)$), wrong PERT variance ($(b-a)/6$ un-squared or wrong denominator), inverted LP signs/constraints, or misattributing scholars (Hawthorne to Weber, Five Forces to Ansoff, Expectancy to Herzberg) scores **`1.0–3.5/10, 1.5–5.0/15`** (NEVER `0.0`!).
4. **`[Directive Misread / Missing Matrix or Quant Table]` (`<= 45%`):**
   - One-sided praise on *Critically Examine/Evaluate* OR omitting a required 2x2 strategic matrix, quantitative working table, or network diagram HARD-CAPS **`<= 4.5/10, <= 6.5/15, <= 9.0/20`**.
5. **Strict 4-Pillar `MissingCount` Tier Separation (Anti-Inflation; ALWAYS score out of `M=10/15/20`):**
   - **Rules:** Numbered calculation steps without a drawn table/matrix count as `Matrix/Table=No`. NEVER waive `IndianCase=No` on 10M short notes! Print `MissingCount=[0/1/2/3]` explicitly.
   - **Omitted Sub-Part (`OmittedSubPart=Yes`):** HARD CAPS **`<= 4.0/10 (NEVER 4.5+), <= 6.0/15, <= 8.0/20`**.
   - **Avg (`MissingCount>=2`):** Textbook outlines, `Distinguish` without a comparative table, or bare math missing both drawn table AND Indian case/critique HARD CAPS **`<= 5.0/10 (NEVER 5.5+), <= 7.5/15 (NEVER 8.0+), <= 10.0/20`**.
   - **Good (`MissingCount=1`):** Sound critique or quant steps missing ONLY 1 pillar (e.g., `IndianCase=No`) -> MUST tag `[Stale Case / Regime]` (or missing pillar), NEVER "Topper", and HARD CAPS **`<= 6.0/10 (NEVER 6.5+), <= 9.0/15 (NEVER 9.5+), <= 12.0/20 (NEVER 12.5+)`**.
   - **Topper (`MissingCount=0`, `6.5–7.5/10, 9.5–11.0/15, 12.5–15.0/20`):** Awarded ONLY when ALL 4 pillars = `Yes`: named scholars/quant models + 2x2 matrix/drawn quant table + critique/P1↔P2 bridge + 2025–27 Indian corporate/SEBI/IBC/J.B.P. Sinha link.
