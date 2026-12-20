# 02 — Statistics Optional Step-Marking Bands & Mandatory Guardrails

## Verified CSE Statistics Optional Benchmarks (/500)
- **Top National Ranker Tier:** **`300–345 / 500`** (Statistics rewards exact mathematical proofs with explicit regularity conditions, clean ANOVA/Simplex/Control/Life tables, zero algebra/df slips, and accurate MoSPI/PLFS/CPI facts).
- **Competitive Selection Tier:** **`265–299 / 500`** (`~133–150` per paper).
- **Step-Loss / Regularity-Weak Trap:** **`175–225 / 500`** (caused by omitting CRLB/NP regularity conditions, forgetting $5$-year width in TFR/NRR, dropping $\sqrt{n}$ or $df$ in ANOVA/RBD/BIBD, skipping Simplex tableaux, or omitting sub-parts).

---

## Objective STEM Step-Marking Bands (`0.5` steps; Ceiling = FULL MARKS `10 / 15 / 20`)
**CRITICAL RULE:** Never apply a humanities `70%` ceiling to Statistics. A completely rigorous, regularity-checked proof or table-verified numerical MUST receive Topper / Full-Credit scores (`8.5–10.0 / 10`, `13.0–15.0 / 15`, `17.0–20.0 / 20`).

| Band | 10M Question | 15M Question | 20M Question | Exact Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Off-Topic / Zero** | `0.0` | `0.0` | `0.0` | Unrelated subject (e.g., Gupta History / Plate Tectonics when Statistics is asked) — `Match=No` |
| **Tier 1: Fatal / Bogus Theorem** | `1.0–2.5` | `1.5–4.0` | `2.0–5.5` | Addresses asked topic (`Match=Yes`) with bogus theorem/sign ($\text{Var}(E[T\|S]) > \text{Var}(T)$, UMVUE without completeness, $df_{Err}=bv-b-v$, $F=MSE/MSTr$) |
| **Tier 2: Capped / Major Gap** | `3.5–5.5` | `5.5–8.5` | `7.5–11.5` | Magic step-skipping (`<=4.5/10`), omitted sub-part (`<=5.0/10`, `<=7.5/15`), or mid-way algebra/moment/pivot slip (`<=6.5/10`, `<=9.5/15`) |
| **Tier 3: Partial Step-Credit** | `4.0–6.5` | `5.5–9.5` | `8.0–13.0` | Correct core setup with late arithmetic, $\sqrt{n}$, $df$, $W_q$ vs $W_s$, or $5$-year NRR factor slip yielding wrong final statistic |
| **Tier 4: Good / Solid Rigor** | `6.5–8.0` | `10.0–12.5` | `13.5–16.5` | Correct derivation AND exact final result, omitting regularity conditions (support independence, $n\to\infty$, homoscedasticity), $df$, ANOVA table, OC curve, or Simplex tableau |
| **Tier 5: Topper / Complete Rigor** | **`8.5–10.0`** | **`13.0–15.0`** | **`17.0–20.0`** | Regularity conditions & assumptions verified, every step justified, complete ANOVA/Simplex/Control/Life tables, exact final expression/value boxed |

---

## 5 Mandatory Statistics Hard Guardrails (Post-Sum Step-Cap Clamps)
1. **`[Fatal Conceptual / Fabricated Theorem]` (`1.0–2.5/10`, `1.5–4.0/15`, `2.0–5.5/20`):**
   - **Gate 4 Fabrication Guard:** If the answer addresses the asked Statistics topic EVEN WITH bogus probability/estimator theorems or inverted signs (e.g., claiming conditioning *increases* variance $\text{Var}(E[T|S]) = \text{Var}(T) + E[\text{Var}(T|S)]$, claiming unbiasedness alone yields UMVUE without completeness, claiming $\xrightarrow{d} \implies \xrightarrow{a.s.}$, $df_{\text{Error}} = bv-b-v$ in RBD, $F = MSE/MSTr$), set **`Match=Yes`** and score strictly in **Tier 1**—**NEVER `0.0`**! (`Match=No` strictly for unrelated academic subjects.)
2. **`[Unjustified Step / Magic Jump]` (`<= 4.5/10`, `<= 7.0/15`, `<= 9.5/20`):**
   - Jumping straight from setup to final distribution, estimator, or bounds skipping Jacobian determinant/support, indicator covariance, likelihood ratio monotonicity, or Simplex pivot rows.
3. **`[Omitted Sub-Part]` (`<= 5.0/10`, `<= 7.5/15`, `<= 10.0/20`):**
   - Solving Part 1 accurately (e.g., CRLB for $\theta$ or $\bar{X}/R$ control limits) while completely omitting Part 2 (*"hence find UMVUE of $e^{-\theta}$"*, *"compute $C_p$"*, *"verify Fisher reversal tests"*): after summing steps, **CLAMP Final Score `<=5.0/10, <=7.5/15 (NEVER 8.0+/15), <=10.0/20`** even if Part 1 is flawless.
4. **`[Algebra / Moment / Distribution Slip]` (`<= 6.5/10`, `<= 9.5/15`, `<= 13.0/20`):**
   - Valid method ruined by a sign, constant, $df$, moment, or distribution slip producing a **wrong final estimator, variance, or test statistic** (e.g., wrong Simplex pivot, $\sigma$ vs $\sigma^2$, dropping $\sqrt{n}$, confusing $W_q$ with $W_s$ in $M/M/1$, or forgetting the $5$-year age-group factor in NRR): after summing steps, **CLAMP Final Score `<=6.5/10 (NEVER 7.0+)`, `<=9.5/15 (NEVER 10.0+)`, `<=13.0/20`** (`0` forbidden)!
5. **`[Missing Regularity / Assumption / Table / Diagram]` (`<= 8.0/10`, `<= 12.5/15`, `<= 16.5/20`):**
   - Obtaining the exact final answer via valid work while omitting **regularity conditions** (CRLB support independence from $\theta$, differentiation under integral/sum, finite second moment in WLLN, homoscedasticity/normality in ANOVA, second-order condition in Neyman allocation, orthogonality in PCA), **$df$**, **ANOVA table**, **OC curve**, or **Simplex tableau**: after summing steps, **CLAMP Final Score `<=8.0/10 (NEVER 8.5+)`, `<=12.5/15`, `<=16.5/20`**—NEVER award Topper!

---

## Canonical Pitfall Tags
- `[Fatal Conceptual / Fabricated Theorem]`
- `[Unjustified Step / Magic Jump]`
- `[Omitted Sub-Part]`
- `[Algebra / Moment / Distribution Slip]`
- `[Missing Regularity / Assumption / Table / Diagram]`
- `[Wrong df]`
- `[Missing Interpretation]`
- `[Truncation]`
