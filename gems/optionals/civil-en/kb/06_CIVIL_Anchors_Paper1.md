# 06 — Paper I Step-Marking Anchors (SOM, Structures, RCC, Steel & Geotech)

## Anchor A — 10M (`RCC Beam Limiting Moment — IS 456:2000`)
**Prompt:** *Determine $x_{u,\max}/d$ and $M_{u,\lim}$ for a rectangular beam ($b=300\text{ mm}, d=500\text{ mm}$) using M25 concrete and Fe 415 steel as per IS 456:2000.* (`10M`)
- **Tier 1 — Fabricated Constant (`2.0 / 10`, `Match=Yes`, Guardrail #3):** Addresses RCC beam per IS 456:2000 (`Match=Yes`, NEVER `0.0`), but fabricates $x_{u,\max}/d = 0.53$ (Fe 250 constant) and bogus $M_{u,\lim} = 0.36 f_{ck} b d^2 = 675\text{ kN-m}$.
- **Tier 3 — Unit/Clause Slip (`5.5 / 10`):** Uses $x_{u,\max}/d = 0.48$, computes $0.138 \times 25 \times 300 \times 500^2$, but misplaces $10^6$ conversion giving `25.88 kN-m` or omits `IS 456` Cl. 38.1 strain diagram note.
- **Tier 5 — Topper (`9.5 / 10`):** Sketches linear strain ($\varepsilon_{cu}=0.0035, \varepsilon_{st}=\frac{0.87 f_y}{E_s}+0.002$) & rectangular-parabolic stress block, derives $x_{u,\max}/d = \frac{0.0035}{0.0055 + 0.87(415)/(2\times 10^5)} = 0.479 \approx 0.48$, computes $M_{u,\lim} = 0.36(0.48)(1 - 0.42\times 0.48)(25)(300)(500^2) = 258.68\text{ kN-m}$ (`0.138 f_ck b d^2 = 258.75 kN-m`), and boxes exact answer with units.

---

## Anchor B — 15M (`RCC Singly Reinforced Beam Design — IS 456:2000`)
**Prompt:** *Design tension reinforcement $A_{st}$ for a beam ($b=300\text{ mm}, d=500\text{ mm}$, M25, Fe 415) subjected to $M_u = 220\text{ kN-m}$ per IS 456:2000.* (`15M`)
- **Tier 4 — Good (`11.5 / 15`):** Computes $M_{u,\lim} = 258.75\text{ kN-m} > 220\text{ kN-m}$ (singly reinforced), solves exact quadratic $A_{st} = 1452.9\text{ mm}^2$ (`5` nos. `20 mm` $\phi$ = `1570.8 mm^2`), checks $A_{st,\min} = 307.2\text{ mm}^2$ and $A_{st,\max} = 0.04 b D$, **but omits stress-block/FBD sketch and omits Cl. 23.2 serviceability deflection ($L/d$) & bar-spacing checks**.
- **Tier 5 — Topper (`14.5 / 15`):** Includes FBD + strain/stress block, exact $A_{st}$ & bar layout, $A_{st,\min}$/$A_{st,\max}$, clear horizontal bar spacing ($\ge \max(20\text{ mm}, h_{\text{agg}}+5)$), and `IS 456` Cl. 23.2.1 deflection check ($p_t = 1.05\% \implies k_t$).

---

## Anchor C — 15M (`Structural Analysis — Hardy Cross Moment Distribution`)
**Prompt:** *Analyze continuous beam ABC (`AB=4 m` fixed at A with UDL `24 kN/m`; `BC=6 m` simply supported at C with central `40 kN`; constant `EI`) by Moment Distribution.* (`15M`)
- **Tier 2 — Magic Jump (`6.5 / 15`):** States final moments directly without FEMs, modified stiffness `3EI/(4L)`, or distribution table.
- **Tier 5 — Topper (`14.5 / 15`):** Sketches loaded beam, uses modified stiffness $K_{BC} = \frac{3}{4}\frac{EI}{6} = \frac{EI}{8}$, $K_{BA} = \frac{EI}{4}$, computes `DF_BA = 2/3, DF_BC = 1/3`, FEMs `M_FAB=-32, M_FBA=+32, M_FBC=-30, M_FCB=+30`, releases `C` (`M'_FBC = -45 kN-m`), balances `B` in 1 step (`-13 -> +8.67, +4.33`) + carry-over `+4.33` to `A`, yielding exact `M_AB = -27.67, M_BA = +40.67, M_BC = -40.67, M_CB = 0 kN-m`, verifies $\sum M_B = 0$, and draws BMD.

---

## Anchor D — 10M (`Geotech — Terzaghi Bearing Capacity`)
**Prompt:** *Compute $q_u$ and net safe bearing capacity $q_{ns}$ (`FOS = 3.0`) for a `2 m × 2 m` square footing at $D_f = 1.5\text{ m}$ ($c=15\text{ kPa}, \gamma=18\text{ kN/m}^3, N_c=25, N_q=12, N_\gamma=10$).* (`10M`)
- **Tier 3 — Gross/Net Slip (`5.5 / 10`):** Computes $q_u = 1.3(15)(25) + 18(1.5)(12) + 0.4(18)(2)(10) = 487.5 + 324 + 144 = 955.5\text{ kPa}$, then computes $q_{ns} = 955.5/3 = 318.5\text{ kPa}$ (forgetting to subtract $\gamma D_f = 27\text{ kPa}$!) and omits water table note.
- **Tier 5 — Topper (`9.5 / 10`):** Draws footing FBD, computes $q_u = 955.5\text{ kPa}$, $q_{nu} = 955.5 - 18(1.5) = 928.5\text{ kPa}$, $q_{ns} = 928.5/3 = 309.5\text{ kPa}$ (gross safe $q_s = 336.5\text{ kPa}$), notes water table assumption ($D_w > D_f + B$), and boxes answers.
