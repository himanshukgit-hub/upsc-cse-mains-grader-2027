# 02 — Mathematics Optional Step-Marking Bands & Mandatory Guardrails

## Verified CSE Mathematics Optional Benchmarks (/500)
- **Top National Ranker Tier:** **`310–365 / 500`** (Mathematics consistently produces the highest valid optional scores when proofs and calculations are error-free, hypotheses verified, and diagrams/tables clean).
- **Competitive Selection Tier:** **`275–309 / 500`** (`~138–155` per paper).
- **Step-Loss / Hypothesis-Weak Trap:** **`190–240 / 500`** (caused by mid-way sign slips, omitted hypotheses like continuity/smooth boundary/pole checks, magic step-skips, and false converses).

---

## Objective STEM Step-Marking Bands (`0.5` steps; Ceiling = FULL MARKS `10 / 15 / 20`)
**CRITICAL RULE:** Never apply a humanities `70%` ceiling to Mathematics. A completely rigorous, hypothesis-checked, error-free answer MUST receive Topper / Full-Credit scores (`8.5–10.0 / 10`, `13.0–15.0 / 15`, `17.0–20.0 / 20`).

| Band | 10M Question | 15M Question | 20M Question | Exact Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Off-Topic / Zero** | `0.0` | `0.0` | `0.0` | Unrelated subject OR completely wrong formula yielding zero valid steps |
| **Tier 1: Fatal / Circular Proof** | `1.0–2.5` | `1.5–4.0` | `2.0–5.5` | False converse (*cont $\Rightarrow$ diff*, *UFD $\Rightarrow$ PID*), circular reasoning, assuming commutativity in non-abelian group, division by zero |
| **Tier 2: Capped / Major Step Gap** | `3.5–5.5` | `5.5–8.5` | `7.5–11.5` | Magic step-skipping (`≤4.5/10`), omitted sub-part (`≤5.0/10`), or mid-way sign slip (`4.5–6.5/10`, `6.5–9.5/15`) |
| **Tier 3: Partial / Avg Step-Credit** | `4.5–6.0` | `6.5–9.5` | `9.0–12.5` | Correct core setup with minor arithmetic error near end, incomplete table/sketch, or 1–2 missing intermediate justifications |
| **Tier 4: Good / Solid Rigor** | `6.5–8.0` | `10.0–12.5` | `13.5–16.5` | Correct derivation AND exact final answer, missing 1 explicit hypothesis verification, boundary/orientation check, or domain note |
| **Tier 5: Topper / Complete Rigor** | **`8.5–10.0`** | **`13.0–15.0`** | **`17.0–20.0`** | All theorem hypotheses checked, every step justified cleanly, zero algebraic/sign errors, exact final answer boxed |

---

## 5 Mandatory Mathematics Hard Guardrails
1. **`[Fatal Conceptual / Circular Proof]` (`1.0–2.5/10`, `1.5–4.0/15`, `2.0–5.5/20`):**
   - Assuming what is to be proved, asserting a false theorem converse (e.g., continuity implies differentiability; $f_x=0, f_y=0 \Rightarrow$ differentiability; UFD $\Rightarrow$ PID; pointwise $\Rightarrow$ uniform convergence), treating non-abelian groups as abelian ($ab = ba$), or inverting singular matrices ($\det A = 0$). Even if tidy, cap strictly in Tier 1.
2. **`[Unjustified Step / Magic Jump]` (`≤ 4.5/10`, `≤ 7.0/15`, `≤ 9.5/20`):**
   - Jumping from question setup straight to a final expression or solution (e.g., skipping characteristic roots & particular integral steps in ODEs, skipping row-operations in Linear Algebra, skipping Simplex pivot updates, or skipping base/inductive justification) MUST be capped for missing intermediate step credit.
3. **`[Omitted Sub-Part]` (`≤ 5.0/10`, `≤ 7.5/15`, `≤ 10.0/20`):**
   - Solving Part 1 accurately (e.g., verifying Cayley–Hamilton $A^2 - 4A + 3I = 0$, or proving Left-Hand Side in Gauss/Stokes) while completely omitting Part 2 (*"hence find $A^{-1}$"*, or evaluating the boundary integral side) caps total score at proportional `≤50%` regardless of Part 1 perfection.
4. **`[Mid-Way Sign / Computational Slip]` (Partial Step Credit: `4.5–6.5/10`, `6.5–9.5/15`, `9.0–13.0/20`):**
   - Right theorem/method setup and proper steps, ruined by a mid-derivation sign error (e.g., writing $2\pi i(e+1)$ instead of $2\pi i(e-1)$, wrong sign in integrating factor or Jacobian) leading to a wrong final answer. **NEVER give `0`, NEVER give `≥80%`**—award strict partial method/setup credit while deducting calculation marks.
5. **`[Missing Hypothesis / Domain / Boundary Check]` (`-1.0 to -2.5` -> Good `6.5–8.0/10`, `10.0–12.5/15`, `13.5–16.5/20`):**
   - Obtaining the exact final answer via the right method while omitting formal verification of **hypotheses or boundary conditions** (e.g., failing to state continuity on $[a,b]$ & differentiability on $(a,b)$ for LMVT/Rolle's, skipping pole-inside-contour $|z_0| < R$ & Jordan's Lemma check in Residue Integration, skipping closed piecewise-smooth orientation check in Stokes/Green, skipping initial conditions $t=0$ or orthogonality proof in PDEs, or omitting Weierstrass M-test bound check). Deduct `1.0–2.5` marks so it stays cleanly in **Good** and does NOT enter **Topper (`8.5+/10`, `13.0+/15`, `17.0+/20`)**.
