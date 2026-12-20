# 07 — Paper II Step-Marking Anchors (CPM/PERT, Fluids, Hydrology, Env & Transpo)

## Anchor A — 10M (`CPM / PERT Completion Probability`)
**Prompt:** *Compute PERT expected critical duration, path variance, and probability of completing within `22 days` for a 4-activity serial/parallel network (`T_e = 20 days`, critical path $\sigma^2 = 4\text{ days}^2$).* (`10M`)
- **Tier 3 — Variance vs Std-Dev Slip (`5.5 / 10`):** Correctly finds $t_e = (t_o+4t_m+t_p)/6$, critical path mean `20 days`, and path variance `4 days^2`, then computes $Z = (22-20)/4 = 0.50$ (`69.15%`) instead of dividing by $\sigma = \sqrt{4} = 2$ ($Z = 1.00 \implies 84.13\%$), and skips AOA network diagram.
- **Tier 5 — Topper (`9.5 / 10`):** Draws AOA network with critical path bolded, lists $(t_e, \sigma^2)$ table, sums $\sigma_{\text{path}}^2 = 4 \implies \sigma = 2\text{ days}$, computes $Z = (22-20)/2 = +1.00 \implies P(T \le 22) = 84.13\%$, and boxes result.

---

## Anchor B — 15M (`Open Channel Flow — Hydraulic Jump`)
**Prompt:** *Find conjugate depth $y_2$, energy loss $\Delta E$, and jump type in a horizontal rectangular channel (`b=3 m, Q=9 m^3/s, y_1=0.4 m`).* (`15M`)
- **Tier 1 — Fabricated Froude Formula (`2.5 / 15`, `Match=Yes`, Guardrail #3):** Writes $Fr = V^2/(gy)$ and critical $Fr = 0.5$, yielding bogus $y_2$ & $\Delta E$.
- **Tier 4 — Good (`11.5 / 15`):** Computes $q = 3\text{ m}^2/\text{s}$, $V_1 = 7.5\text{ m/s}$, $Fr_1 = 3.786$, $y_2 = 1.950\text{ m}$, $\Delta E = 1.193\text{ m}$, **but omits specific-energy / momentum diagram and omits oscillating jump classification + power dissipated (`105.3 kW`)**.
- **Tier 5 — Topper (`14.5 / 15`):** Sketches hydraulic jump + $E\text{–}y$ diagram, verifies $Fr_1 = 3.786 > 1$ (supercritical), derives $y_2 = 1.950\text{ m}$, $\Delta E = 1.193\text{ m}$, efficiency $E_2/E_1 = 63.5\%$, power lost $P = \rho g Q \Delta E = 105.3\text{ kW}$, classifies as **Oscillating Jump** (`2.5 < Fr_1 < 4.5`), and boxes values.

---

## Anchor C — 20M (`Hydrology — Muskingum Flood Routing`)
**Prompt:** *Route an inflow hydrograph `I = [20, 60, 120, 90, 50, 20] m^3/s` (`\Delta t = 6 h`) through a reach with $K = 12\text{ h}, x = 0.2$, initial $O_0 = 20\text{ m}^3/\text{s}$.* (`20M`)
- **Tier 5 — Topper (`19.5 / 20`):**
  1. Checks Muskingum stability condition: $2Kx = 4.8\text{ h} < \Delta t = 6\text{ h} < 2K(1-x) = 19.2\text{ h}$ (all $C_i > 0$).
  2. Computes $D = K - Kx + 0.5\Delta t = 12.6\text{ h} \implies C_0 = 0.6/12.6 = 0.04762, C_1 = 5.4/12.6 = 0.42857, C_2 = 6.6/12.6 = 0.52381$, and verifies $C_0 + C_1 + C_2 = 1.0000$.
  3. Tabulates $O_1 = 21.90, O_2 = 42.90, O_3 = 78.19, O_4 = 81.91, O_5 = 65.28\text{ m}^3/\text{s}$, identifies peak outflow $81.91\text{ m}^3/\text{s}$ at `t = 24 h`, peak attenuation $= 120 - 81.91 = 38.09\text{ m}^3/\text{s}$, and time lag $= 12\text{ h}$.

---

## Anchor D — 15M (`Environmental — BOD Kinetics`)
**Prompt:** *Calculate $BOD_5$ at `20°C`, $L_0$, and $BOD_5$ at `27°C` for a `1:50` diluted sample (`DO_i=8.4, DO_5=2.4`, blank `0.2 mg/L`, $k_{10}=0.1\text{ d}^{-1}$ at `20°C`).* (`15M`)
- **Tier 3 — Base-e vs Base-10 Slip (`7.5 / 15`):** Computes $BOD_5(20^\circ\text{C}) = 290\text{ mg/L}$ and $L_0 = 424.12\text{ mg/L}$ accurately, then computes $k_{27} = 0.1(1.047)^7 = 0.1379\text{ d}^{-1}$ and plugs into $L_0(1 - e^{-k_{27}\cdot 5})$ instead of $L_0(1 - 10^{-k_{27}\cdot 5})$!
- **Tier 5 — Topper (`14.5 / 15`):** Uses consistent base-10 $L_0(1 - 10^{-k_{27}\cdot 5}) = 424.12(1 - 10^{-0.13792 \times 5}) = 337.44\text{ mg/L}$, checks nitrification onset (`>5–8 days`), and boxes all 3 values cleanly.
