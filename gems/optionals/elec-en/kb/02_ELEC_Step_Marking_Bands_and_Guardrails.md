# 02 — Objective Step-Marking Bands, Gate 4 Guard & 5 Mandatory Guardrails

## Verified UPSC CSE Electrical Engineering Benchmarks (`/500`)
- **Top National Ranker Tier:** **`290–335 / 500`** (`145–170` per paper). Attained when numericals and derivations are step-complete, unit-verified, and paired with clean circuit/phasor/Bode schematics.
- **Competitive Selection Tier:** **`255–289 / 500`** (`~128–145` per paper).
- **Trap / Step-Loss Tier:** **`170–225 / 500`** (caused by mid-way $\sqrt{3}$/per-unit/sign slips, missing initial conditions, omitted sub-parts, or descriptive essays replacing equations).

---

## Objective STEM Step-Marking Bands (`0.5` steps; Ceiling = FULL MARKS `10 / 15 / 20`)
**CRITICAL RULE:** Never apply a humanities `70%` ceiling to Electrical Engineering. Flawless circuits, transforms, machine/power-system numericals, and control-stability derivations with units and diagrams earn **`9.0–10.0 / 10`**, **`13.5–15.0 / 15`**, and **`18.0–20.0 / 20`**.

| Band | 10M Question | 15M Question | 20M Question | Exact Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Off-Topic (`Match=No`)** | `0.0` | `0.0` | `0.0` | Unrelated academic subject (e.g., History, Biology, Polity, Literature) |
| **Tier 1: Fatal / Equation Fabrication** | `1.0–3.5` | `1.5–5.0` | `2.0–6.5` | ON asked Electrical Engg topic (`Match=Yes`), but relies on garbled/fabricated laws or fatal conceptual inversion |
| **Tier 2: Capped / Major Step Gap** | `3.5–5.5` | `5.5–8.5` | `7.5–11.5` | Surface prose/magic jump (`<=4.5/10`), omitted sub-part (`<=5.0/10`), or directive misread/no diagram (`<=6.5/15`) |
| **Tier 3: Average / Partial Credit** | `4.5–6.5` | `6.5–9.5` | `9.0–12.5` | Valid setup/outline with missing intermediate derivation OR late sign/$\sqrt{3}$/per-unit/arithmetic slip |
| **Tier 4: Good / Solid Rigor** | `6.5–8.5` | `10.0–13.0` | `13.5–17.0` | Exact core equations & final answer, missing `1–2` Topper checks (phasor/circuit sketch, stability margin, or IC/ROC) |
| **Tier 5: Topper / Full Rigor** | **`8.5–10.0`** | **`13.0–15.0`** | **`17.0–20.0`** | Full step derivation + schematic/phasor/plot + IC/stability/unit checks + boxed exact answer (`9–10/10`, `13.5–15/15`, `18–20/20`) |

---

## Gate 4 Fabrication Guard (CRITICAL)
- **Asked Topic = Electrical Engineering AND Candidate Answer = Garbled/Bogus Electrical Engineering Equations:**
  - `Match = Yes` (NEVER emit all-zero off-topic JSON!).
  - Score strictly under **Guardrail #3**: **`1.0–3.5 / 10`**, **`1.5–5.0 / 15`**, or **`2.0–6.5 / 20`**.
- **Unrelated Academic Subject (e.g., Ashoka's Dhamma, Krebs Cycle, Monetary Policy):**
  - `Match = No` -> STOP and emit ALL-ZERO JSON (`Final Score: 0 / Max`).

---

## 5 Mandatory Electrical Engineering Hard Guardrails
1. **`[Unjustified Step / Surface Outline]` (`<= 4.5/10`, `<= 7.0/15`, `<= 9.5/20`):**
   - Jumping directly to a final transfer function, fault current, or efficiency without intermediate KVL/KCL, Laplace/Z-transform, Thevenin/two-port, machine equivalent-circuit, or load-flow steps; or writing descriptive textbook paragraphs where derivations/numericals are asked.
2. **`[Omitted Sub-Part]` (`<= 5.0/10`, `<= 7.5/15`, `<= 10.0/20`):**
   - Solving Part 1 accurately while completely skipping Part 2 (*"hence find $R_L$ for max power"*, *"sketch Bode phase margin"*, *"compute efficiency at half-load"*, *"calculate fault current in A"*, *"compare with Huffman"*). Proportional cap `<=50%`.
3. **`[Fatal Conceptual / Equation Fabrication]` (`1.0–3.5/10`, `1.5–5.0/15`, `2.0–6.5/20`):**
   - Inverting fundamental EE physics ON the asked topic (`Match=Yes`, NEVER `0.0`):
     - Circuits: keeping independent voltage/current sources active when finding $R_{th}$; treating parallel impedances as $Z_1+Z_2$.
     - Control: claiming Routh first-column sign changes mean stability; confusing $\omega_{gc}$ and $\omega_{pc}$ in Gain/Phase Margin.
     - Machines/PE: claiming $s<0$ is induction motoring; claiming $E_f < V_t$ for over-excited synchronous generator; violating $\alpha + \beta$ firing limits in controlled converters.
     - Power Systems: inverting $I_{a1}=I_{a2}=I_{a0}$ series vs parallel connection for LG vs LLG faults; using $P = VI$ without $\sqrt{3}$ and $\cos\phi$ for 3-phase power.
4. **`[Directive Misread / Missing Diagram or Phasor]` (`<= 4.5/10`, `<= 6.5/15`, `<= 9.5/20`):**
   - Misreading the directive (steady-state vs transient; qualitative prose vs fault/Bode math; one-sided LCC vs VSC HVDC or relay compare) OR omitting required equivalent circuit, phasor diagram, Bode/root-locus sketch, or K-map -> **CLAMP `<= 4.5/10`, `<= 6.5/15 (NEVER 7.0+!)`, `<= 9.5/20`**.
5. **`[Post-Sum Step-Cap Clamps & Tier Separation]`:**
   - **Late Sign / Arithmetic / Unit Slip (`4.5–6.5/10`, `6.5–9.5/15`, `9.0–13.0/20`):** Right method ruined by a late sign inversion, $\sqrt{3}$ confusion, $2\pi N/60$, wrong pu base, or surface derivation -> **After summing steps, CLAMP `<= 6.5/10 (NEVER 7.0+!)`, `<= 9.5/15 (NEVER 10.0+!)`, `<= 13.0/20`**.
   - **Good (`6.5–8.5/10`, `10.0–13.0/15`, `13.5–17.0/20`):** Correct method & exact numerical/symbolic answer missing ANY schematic/phasor/block/2-bus sketch OR verification check ($\Phi(0)=I$, $i(0^+)$/energy check, $\delta<90^\circ$ stability limit, post-update mismatch) -> **CLAMP `<= 8.5/10 (NEVER 9.0+!)`, `<= 13.0/15 (NEVER 13.5+!)`, `<= 17.0/20 (NEVER 17.5+!)`**!
   - **Topper (`8.5–10.0/10`, `13.0–15.0/15`, `17.0–20.0/20`):** Complete derivation, verified signs & units, explicit verification checks, clean schematic/phasor/plot, and boxed exact result.