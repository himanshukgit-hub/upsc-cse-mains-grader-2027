# 04 — Paper II Detailed Grading Rubric (CPM/PERT, Fluids, Hydrology, Environmental & Transportation)

## 1. Construction Management (CPM / PERT & Concrete Tech)
- **CPM / PERT Step Allocation:**
  - Activity-on-Arrow (AOA) / Activity-on-Node (AON) network with dummy arrows (`15–20%`).
  - PERT stats: $t_e = (t_o + 4t_m + t_p)/6$, variance $\sigma^2 = [(t_p - t_o)/6]^2$; CPM forward pass ($EST, EFT$) & backward pass ($LST, LFT$), Total/Free/Independent float (`45%`).
  - Critical path identification & path variance $\sigma_{\text{path}} = \sqrt{\sum \sigma_i^2}$ -> $Z = (T_s - T_e)/\sigma_{\text{path}}$ & normal probability lookup (`25%`).
  - Crashing / time-cost trade-off table & boxed summary (`10%`).
- **Trap Check:** Confusing $\sigma^2$ with $\sigma$ inside $Z = (T_s - T_e)/\sigma$ drops answer into Tier 3!

## 2. Fluid Mechanics, Open Channel Flow (OCF) & Hydraulics
- **OCF & Hydraulic Jump Rubric:**
  - Discharge per unit width $q = Q/b$, velocity $V = q/y$, Froude number $Fr = V/\sqrt{g y}$ (check $Fr_1 > 1$ supercritical before jump!) (`20%`).
  - Critical depth $y_c = (q^2/g)^{1/3}$, $E_c = 1.5 y_c$; Belanger conjugate depth $y_2 = \frac{y_1}{2}\left(\sqrt{1 + 8 Fr_1^2} - 1\right)$ (`35%`).
  - Energy loss $\Delta E = \frac{(y_2 - y_1)^3}{4 y_1 y_2}$, power dissipated $P = \rho g Q \Delta E$ (`W` / `kW`), efficiency $E_2/E_1$, and jump classification (`1–1.7` undular, `1.7–2.5` weak, `2.5–4.5` oscillating, `4.5–9` steady, `>9` strong) (`30%`).
  - Specific energy ($E\text{–}y$) or momentum ($M\text{–}y$) profile sketch + SI units (`15%`).
- **Pipe Flow & Turbines:** Check Darcy–Weisbach $4f L V^2/(2gD)$ (Fanning $f'$) vs $f L V^2/(2gD)$ (Moody $f$), NPSH & Thoma cavitation $\sigma$, and velocity triangles for Pelton/Francis.

## 3. Hydrology & Water Resources Engineering
- **Unit Hydrograph & Storm Runoff:** Baseflow separation -> Direct Runoff Hydrograph (DRH) -> Runoff depth $R = \frac{0.36 \sum Q_{\text{DRH}} \Delta t}{A_{\text{km}^2}}$ (cm) -> $n$-hr UH ordinates $U_i = Q_{\text{DRH},i}/R$ -> $\phi$-index check against rainfall pulses (excluding pulses $< \phi$).
- **Muskingum Flood Routing:**
  - Stability check: $2Kx \le \Delta t \le 2K(1-x)$ (`15%`).
  - Routing coefficients $C_0 = \frac{-Kx + 0.5\Delta t}{K - Kx + 0.5\Delta t}$, $C_1 = \frac{Kx + 0.5\Delta t}{K - Kx + 0.5\Delta t}$, $C_2 = \frac{K - Kx - 0.5\Delta t}{K - Kx + 0.5\Delta t}$, and explicit check $C_0 + C_1 + C_2 = 1.000$ (`25%`).
  - Step-by-step routing table $O_{j+1} = C_0 I_{j+1} + C_1 I_j + C_2 O_j$ (`40%`).
  - Peak outflow, peak attenuation ($I_{\max} - O_{\max}$), time lag, and hydrograph sketch (`20%`).

## 4. Environmental Engineering (Water & Wastewater)
- **BOD Kinetics:** $BOD_t = (DO_i - DO_t - \text{blank}) \times \text{DF}$; $BOD_t = L_0(1 - 10^{-k_D t})$ (strictly **base 10** when $k_D = 0.1\text{ d}^{-1}$ at `20°C`, OR base $e$ only if $k_e = 0.23\text{ d}^{-1}$!); temperature correction $k_T = k_{20}(1.047)^{T-20}$; seeding & nitrification notes.
- **Activated Sludge Process (ASP) / Filters:**
  - Flow $Q$ (`MLD` & `m^3/d`), BOD removed $(S_0 - S)$, aeration tank volume $V = \frac{Q Y (S_0 - S) \theta_c}{X (1 + k_d \theta_c)}$ or via $F/M = \frac{Q S_0}{V X}$, HRT $\theta = V/Q$ (`4–8 h`), volumetric loading `0.3–0.6 kg BOD/m^3-d`, recirculation ratio $R = \frac{X}{X_r - X}$, and CPHEEO / `IS 10500` compliance check.

## 5. Transportation Engineering & Surveying (Geomatics)
- **Highway Geometric Design (`IRC:73`):**
  - Reaction time $t = 2.5\text{ s}$, longitudinal friction $f = 0.35\text{–}0.40$; one-way $SSD = 0.278 V t + \frac{V^2}{254(f \pm s)}$, **single-lane two-way $SSD = 2 \times SSD$**!
  - Superelevation: Design for 75% design speed $e = \frac{(0.75 V)^2}{127 R} = \frac{V^2}{225 R}$; cap $e_{\max} = 0.07$ (plain/rolling), `0.10` (hill, snow-free); if $e_{\text{calc}} > e_{\max}$, set $e = e_{\max}$ and check $f_{\text{req}} = \frac{V^2}{127 R} - e_{\max} \le 0.15$; else restrict speed $V_a = \sqrt{127 R (e_{\max} + 0.15)}$.
- **Surveying (Traverse Adjustment):**
  - Interior/exterior angle check $(2n \mp 4)\times 90^\circ$; Latitudes ($L \cos\theta$) & Departures ($L \sin\theta$); Closing error $e = \sqrt{(\sum L)^2 + (\sum D)^2}$, bearing $\tan\alpha = |\sum D / \sum L|$ with quadrant sign; Relative precision $1 : P/e$; Bowditch correction $\Delta L_i = -\sum L \frac{l_i}{\sum l}$ (assumes equal angular & linear precision vs Transit rule) & balanced coordinates check ($\sum L' = 0, \sum D' = 0$).
