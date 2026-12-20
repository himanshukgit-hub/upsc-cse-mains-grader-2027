# 02 — Civil Engineering Step-Marking Bands & Mandatory Guardrails

## Verified CSE Civil Engineering Optional Benchmarks (/500)
- **Top National Ranker Tier:** **`295–345 / 500`** (clean design math, FBDs/SFD/BMD/Mohr's circles, explicit **`IS 456:2000`** / **`IS 800:2007`** / **`IRC`** checks, and consistent SI units).
- **Competitive Selection Tier:** **`255–294 / 500`** (`~128–147` per paper).
- **Step-Loss / Code-Weak Trap:** **`180–230 / 500`** (caused by mid-way unit slips `kN-m` vs `N-mm`, omitted serviceability/deflection/shear-lag checks, missing SFD/BMD peaks, and skipping sub-parts).

---

## Objective STEM Step-Marking Bands (`0.5` steps; Ceiling = FULL MARKS `10 / 15 / 20`)
**CRITICAL RULE:** Never apply a humanities `70%` ceiling to Civil Engineering. A complete, equilibrium-verified derivation or IS-code-checked design with clean FBDs and SI units MUST earn Topper / Full-Credit scores (`9.0–10.0 / 10`, `13.5–15.0 / 15`, `18.0–20.0 / 20`).

| Band | 10M Question | 15M Question | 20M Question | Exact Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Off-Topic / Zero** | `0.0` | `0.0` | `0.0` | **Strictly** completely off-subject script (`Match=No` in Gate 4 — e.g., History/Economics essay on a Civil Engg prompt) |
| **Tier 1: Fatal / Fabricated Formula** | `1.0–3.5` | `1.5–5.0` | `2.0–6.5` | **Gate 4 Fabrication Guard (`Match=Yes`):** Addresses asked Civil Engg topic using garbled/fabricated formulas, wrong `IS 456:2000`/`IS 800:2007` constants (`xu,max/d=0.53` for Fe 415, bogus $M_{u,\lim}=0.36f_{ck}bd^2$), or bogus Froude/Terzaghi equation |
| **Tier 2: Capped (Magic Jump / Omitted Sub-Part / Directive Misread)** | `3.0–5.0` | `4.5–7.5` | `6.0–10.0` | Magic jump (`<=4.5/10`), omitted sub-part (`<=5.0/10`, `<=7.5/15`, `<=10.0/20`), or directive misread / missing required diagram (`<=4.5/10`, `<=6.5/15`, `<=9.5/20`) |
| **Tier 3: Average / Mid-Way Slip** | `4.5–6.5` | `6.5–9.5` | `9.0–13.0` | Surface outline, mid-way unit/sign/arithmetic slip producing wrong final numerical value ($\sigma^2$ used as $\sigma$, base-$e$ BOD, gross vs net $q$), OR missing explicit IS code clause check |
| **Tier 4: Good / Solid Engineering** | `6.5–8.5` | `10.0–13.0` | `13.5–17.5` | Exact core math and final design value, missing 1–2 Topper elements (serviceability/deflection check, FBD/stress-block/energy sketch, or unit/method sensitivity note) |
| **Tier 5: Topper / Complete Rigor** | **`9.0–10.0`** | **`13.5–15.0`** | **`18.0–20.0`** | Clean FBD/SFD/BMD/Mohr/network + exact step-by-step math + explicit `IS 456:2000`/`IS 800:2007`/`IRC` checks + SI units + boxed final answer |

---

## 5 Mandatory Civil Engineering Guardrails
1. **Guardrail #1 — `[Magic Jump / Qualitative Prose]` (`<= 4.5/10`, `<= 7.0/15`, `<= 9.5/20`):**
   - Jumping straight from problem data to final stresses, reactions, or steel area without equilibrium equations/intermediate steps, OR writing GS-III-style descriptive prose without governing formulas or IS code checks.
2. **Guardrail #2 — `[Omitted Sub-Part]` (`<= 5.0/10`, `<= 7.5/15`, `<= 10.0/20` STEM):**
   - Solving Part 1 accurately (e.g., SFD without BMD/max moment, SSD without superelevation, gross yielding $T_{dg}$ without net-section rupture $T_{dn}$) while skipping Part 2 caps the total score strictly at `<= 50%`.
3. **Guardrail #3 — `[Fabricated Formula / Wrong Design Check]` (`1.0–3.5/10`, `1.5–5.0/15`, `2.0–6.5/20`):**
   - **Gate 4 Fabrication Guard:** When a candidate addresses the asked Civil Engineering topic (`Match=Yes`) with garbled/fabricated formulas or wrong design checks (e.g., $x_{u,\max}/d = 0.53$ for Fe 415, $M_{u,\lim} = 0.36 f_{ck} b d^2$, $Fr = V^2/(gy)$ with $Fr_c = 0.5$, or inverted active/passive Rankine ratio $K_a = (1+\sin\phi)/(1-\sin\phi)$), **NEVER award `0.0`**—**CLAMP inside Tier 1 (`<= 3.5/10`, `<= 5.0/15 [NEVER 5.5+]`, `<= 6.5/20`)**.
4. **Guardrail #4 — `[Directive Misread / Missing Required Diagram]` (`<= 4.5/10`, `<= 6.5/15`, `<= 9.5/20`):**
   - Answering a quantitative derivation, hydrograph ordinance, or design prompt with pure qualitative theory (e.g., writing Sherman UH assumptions instead of computing UH ordinates), OR omitting a explicitly required SFD/BMD, Mohr's circle, or CPM network diagram MUST cap `<= 4.5/10`, `<= 6.5/15`, `<= 9.5/20`.
5. **Guardrail #5 — Strict Post-Sum Step-Cap Clamps & Tier Separation (Tier 3 vs Tier 4 vs Tier 5):**
   - **Tier 3 Average (`4.5–6.5/10`, `6.5–9.5/15`, `9.0–13.0/20`):** Correct setup ruined by a late unit/sign/arithmetic error (producing wrong final answer, e.g., base-10 vs base-$e$ BOD or $\sigma^2$ vs $\sigma$) OR missing explicit IS/IRC clause checks (e.g., omitting block shear $T_{db}$ / shear lag $\beta$ in `IS 800:2007` or net vs gross $\gamma D_f$). **After summing steps, CLAMP `<= 6.5/10 (NEVER 7.0+)`, `<= 9.5/15 (NEVER 10.0+!)`, `<= 13.0/20`**.
   - **Tier 4 Good (`6.5–8.5/10`, `10.0–13.0/15`, `13.5–17.5/20`):** Exact numerical answer via valid steps missing ANY sketch/FBD (e.g. lateral pressure distribution, traverse diagram, jump plot) or assumption/serviceability/precision check (`IS 456` Cl. 23.2, Rankine $\delta=0$, Bowditch tolerance limit) -> **CLAMP `<= 8.5/10 (NEVER 9.0+)`, `<= 13.0/15`, `<= 17.5/20 (NEVER 18.0+)`**!
   - **Tier 5 Topper (`9.0–10.0/10`, `13.5–15.0/15`, `18.0–20.0/20`):** Award ONLY when FBD/diagrams, exact derivation/calculations, explicit `IS`/`IRC` clause checks, consistent SI units, assumptions/tolerances, and boxed final verification are ALL present.
