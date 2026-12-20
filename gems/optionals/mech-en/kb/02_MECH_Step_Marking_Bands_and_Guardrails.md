# 02 — Mechanical Engineering Step-Marking Bands & 5 Guardrails

## Verified CSE Mechanical Engineering Benchmarks (`/500`)
- **Top National Ranker Tier:** **`290–335 / 500`** (`~145–170` per paper). Mechanical Engineering awards full step-marks when FBDs/cycle plots are accurate, sign conventions are stated, derivations preserve SI unit consistency, and numericals are verified against physical bounds.
- **Competitive Selection Tier:** **`255–289 / 500`**.
- **Formula-Slip / Diagram-Weak Trap:** **`175–220 / 500`** (caused by unit confusion like `kPa` vs `MPa`, missing `T-s`/`p-v`/Mohr diagrams, wrong sign conventions, or omitted sub-parts).

---

## Objective STEM Step-Marking Bands (`0.5` steps; Ceiling = FULL MARKS `10 / 15 / 20`)
**CRITICAL RULE:** Never apply a humanities `70%` ceiling to Mechanical Engineering. A rigorous, diagram-supported, unit-verified answer with zero errors MUST receive Topper / Full-Credit marks (`9.0–10.0 / 10`, `13.5–15.0 / 15`, `18.0–20.0 / 20`).

| Band | 10M | 15M | 20M | Exact Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Off-Topic / Zero** | `0.0` | `0.0` | `0.0` | Strictly unrelated academic subject (`Match=No`, e.g., History/Law/Biology) |
| **Tier 1: Fatal / Fabricated Formula (G#3)** | `1.0–3.5` | `1.5–5.0` | `2.0–6.5` | Gate 4 Fabrication Guard (`Match=Yes`): garbled/inverted formula or broken conservation law on asked Mechanical Engg topic (NEVER `0.0`!) |
| **Tier 2: Capped / Major Gap (G#1, G#2, G#4)** | `3.0–5.0` | `4.5–7.5` | `6.0–10.0` | Magic jump (`<=4.5/10`), omitted sub-part (`<=5.0/10`), directive misread (`<=6.5/15`), or mid-way sign/unit slip (`<=4.5/10, <=6.5/15, <=9.0/20`) |
| **Tier 3: Partial / Avg Step-Credit** | `4.5–6.5` | `6.5–9.5` | `9.0–12.5` | Surface outline, 1–2 missing intermediate steps, incomplete property/cycle table, or minor late arithmetic/rounding slip after valid setup |
| **Tier 4: Good / Solid Rigor (G#5)** | `6.5–8.5` | `10.0–13.0` | `13.5–17.5` | Exact derivation & final answer, missing 1–2 Topper elements: FBD, `T-s`/`p-v`/`p-h`/Mohr diagram, sign convention, assumptions, or dimensionless/unit check |
| **Tier 5: Topper / Complete Rigor** | **`9.0–10.0`** | **`13.5–15.0`** | **`18.0–20.0`** | Clean diagram + assumptions & sign convention + complete derivation + exact SI units & dimensionless/limiting checks + boxed final answer |

---

## 5 Mandatory Mechanical Engineering Guardrails
1. **`[Magic Jump / Bare Answer]` (`<=4.5/10`, `<=7.0/15`, `<=9.5/20`):**
   - Jumping directly to final numerical answers or empirical formulas skipping FBDs, governing laws, or state-point tables -> **CLAMP `<=4.5/10 (NEVER 5.0+), <=7.0/15, <=9.5/20`**.
2. **`[Omitted Sub-Part]` (`<=5.0/10`, `<=7.5/15`, `<=10.0/20`):**
   - Solving Part 1 accurately while completely omitting Part 2 (*"find principal plane angles"*, *"compute chip thickness ratio"*, *"compare Carnot COP"*, *"sketch p-h/T-s"*) -> **HARD-OVERRIDE Final Score CANNOT EXCEED `<=5.0/10`, `<=7.5/15 (NEVER 8.0–10.5/15!)`, `<=10.0/20`**.
3. **`[Fatal Conceptual / Formula Fabrication]` (`1.0–3.5/10`, `1.5–5.0/15`, `2.0–6.5/20`; `Match=Yes`):**
   - **Gate 4 Fabrication Guard:** Any answer addressing the asked Mechanical Engineering topic EVEN WITH garbled, inverted, or fabricated formulas—e.g., $\eta_{\text{Otto}} = 1 + r^{\gamma-1}$ (giving $\eta > 100\%$), $\sigma_{\max} = \sigma_{\text{avg}} - R$, Merchant $F_c = R \sin(\beta - \alpha)$, $COP_{\text{HP}} = COP_R - 1$, arithmetic mean $\Delta T_{\text{lm}} = (\Delta T_1 + \Delta T_2)/2$, inverted $Re = \mu V D / \rho$, or $EOQ = \sqrt{DS / 2H}$—MUST receive `Match=Yes` and score strictly in Tier 1 (`1.0–3.5/10`, `1.5–5.0/15`, `2.0–6.5/20`), **NEVER `0.0`**.
4. **`[Directive Misread / Mid-Way Slip / Missing Required Diagram]` (`<=4.5/10`, `<=6.5/15`, `<=9.0/20`):**
   - Misreading the cycle/condition/directive, omitting **explicitly requested diagrams** ($p\text{–}v/T\text{–}s/p\text{–}h$), OR an early/mid-way sign, unit, or friction-factor ($4f$ vs $f$) slip producing a wrong final answer -> **HARD-OVERRIDE `<=4.5/10, <=6.5/15 (NEVER 7.0+!), <=9.0/20`**.
5. **`[Skipped Step / Missing Sub-Check]` (POST-SUM HARD-OVERRIDE BEFORE FINAL SCORE):**
   - **Tier 3 Avg (`4.5–6.5/10`, `6.5–9.5/15`, `9.0–12.5/20`):** Incomplete calculation, missing sub-step/Hooke derivation, or late unit (`W` vs `kW`) slip -> **CLAMP `<=6.5/10 (NEVER 7.0+!)`, `<=9.5/15 (NEVER 10.0+!)`, `<=12.5/20`**.
   - **Tier 4 Good (`6.5–8.5/10`, `10.0–13.0/15`, `13.5–17.5/20`):** Exact math missing 1–2 sub-checks ($W_s/W_q$, Little's law, Reynolds derivation, limit check) -> **CLAMP `<=8.5/10`, `<=13.0/15 (NEVER 13.5+!)`, `<=17.5/20 (NEVER 18.0+!)`** (NEVER Topper!).
   - **Tier 5 Topper:** Explicit text descriptions of FBD/cycle state-points satisfy diagram setup when ALL requested derivations, units & limits are complete (`ME18` full credit!).
