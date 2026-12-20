# 09 — Paper II Formulas, `IRC` Codes, Hydrology, Env & Traps Bank

Verify every Paper II calculation, coefficient, and standard limit against this bank.

## 1. Construction Management (CPM / PERT)
- **PERT:** $t_e = \frac{t_o + 4 t_m + t_p}{6}$; $\sigma = \frac{t_p - t_o}{6}$; Variance $\sigma^2 = \left(\frac{t_p - t_o}{6}\right)^2$; Path std dev $\sigma_{\text{path}} = \sqrt{\sum_{i\in\text{CP}} \sigma_i^2}$ (*Trap:* NEVER divide $(T_s - T_e)$ by $\sigma^2$!).
- **CPM Floats:** $TF = LST - EST = LFT - EFT$; $FF = EST_j - EFT_i$; $IF = EST_j - LFT_i$ ($\ge 0$).
- **Standard Normal $Z$ Anchors:** $Z=0 \to 50.00\%$; $Z=0.5 \to 69.15\%$; $Z=1.0 \to 84.13\%$; $Z=1.5 \to 93.32\%$; $Z=1.645 \to 95.00\%$; $Z=2.0 \to 97.72\%$.

## 2. Fluid Mechanics & Open Channel Flow (OCF)
- **Pipe Flow:** Darcy–Weisbach $h_f = \frac{f L V^2}{2 g D} = \frac{8 f L Q^2}{\pi^2 g D^5}$ (note $f_{\text{Moody}} = 4 f'_{\text{Fanning}}$); Hardy Cross flow correction $\Delta Q = -\frac{\sum h_f}{2 \sum (h_f/Q)}$.
- **Manning's Formula:** $V = \frac{1}{n} R^{2/3} S_0^{1/2}$ ($R = A/P$); Economical rectangular section: $b = 2y, R = y/2$; Economical trapezoidal: half-hexagon ($\theta = 60^\circ, R = y/2$).
- **Specific Energy & Critical Flow (Rectangular):** $Fr = \frac{V}{\sqrt{g y}}$ (*Trap:* square root in denominator!); $y_c = (q^2/g)^{1/3}$, $E_c = 1.5 y_c$.
- **Hydraulic Jump (Horizontal Rectangular):**
  - Conjugate depth: $y_2 = \frac{y_1}{2}\left(\sqrt{1 + 8 Fr_1^2} - 1\right)$.
  - Energy loss: $\Delta E = \frac{(y_2 - y_1)^3}{4 y_1 y_2}$; Power dissipated: $P = \rho g Q \Delta E$ (`W`).

## 3. Hydrology & Irrigation
- **Runoff & $\phi$-Index:** $R\text{ (cm)} = \frac{0.36 \sum Q_{\text{DRH}} \Delta t\text{ (h)}}{A\text{ (km}^2\text{)}}$; $\phi = \frac{P_{\text{eff}} - R}{t_{\text{eff}}}$.
- **Muskingum Routing:** $C_0 = \frac{-Kx + 0.5\Delta t}{D}, C_1 = \frac{Kx + 0.5\Delta t}{D}, C_2 = \frac{K - Kx - 0.5\Delta t}{D}$ where $D = K - Kx + 0.5\Delta t$; Stability: $2Kx \le \Delta t \le 2K(1-x)$; Check $C_0 + C_1 + C_2 = 1.0$.
- **Irrigation & Canals:** Duty–Delta $D\text{ (ha/cumec)} = \frac{8.64 B\text{ (days)}}{\Delta\text{ (m)}}$; Lacey's silt factor $f = 1.76\sqrt{d_{\text{mm}}}$, velocity $V = (Q f^2 / 140)^{1/6}$, perimeter $P = 4.75\sqrt{Q}$, slope $S = \frac{f^{5/3}}{3340 Q^{1/6}}$.

## 4. Environmental Engineering
- **BOD Kinetics:** $BOD_t = (DO_i - DO_t - \text{blank}) \times \text{DF}$; $BOD_t = L_0(1 - 10^{-k_D t})$ ($k_D = 0.1\text{ d}^{-1}$ at `20°C`, base `10`!) $\equiv L_0(1 - e^{-k_e t})$ ($k_e = 2.303 k_D = 0.23\text{ d}^{-1}$); Temperature: $k_T = k_{20}(1.047)^{T-20}$.
- **Sedimentation & Filtration:** Surface Overflow Rate $v_0 = Q/A_s$; Rapid Sand Filter rate `4800–6000 L/m^2/h` (`100–120 L/m^2/min`), Slow Sand Filter `100–200 L/m^2/h`.
- **Activated Sludge Process:** $F/M = \frac{Q S_0}{V X}$, SRT $\theta_c = \frac{V X}{Q_w X_r + (Q-Q_w) X_e}$, $V = \frac{Q Y (S_0 - S)\theta_c}{X(1 + k_d \theta_c)}$, Recirculation ratio $R = \frac{X}{X_r - X}$ (check $\text{SVI} = 50\text{–}150\text{ mL/g}$).

## 5. Transportation (`IRC:73`, `IRC:37`, `IRC:58`) & Surveying
- **Sight Distance (`IRC:73`):** $SSD = 0.278 V t + \frac{V^2}{254(f \pm s)}$ (`t=2.5 s`, $V$ in `km/h`); Single-lane two-way $SSD_{\text{2-way}} = 2 \times SSD$.
- **Superelevation (`IRC:73`):** $e_{\text{design}} = \frac{V^2}{225 R}$ (capped at `0.07` plain/rolling, `0.10` hill); friction check $f = \frac{V^2}{127 R} - e_{\max} \le 0.15$.
- **Extra Widening:** $W_e = \frac{n l^2}{2 R} + \frac{V}{9.5\sqrt{R}}$; Summit curve ($L = \frac{N S^2}{4.4}$ for $L > SSD$).
- **Surveying:** Curvature + refraction combined correction $C = -0.0673 D^2$ (`m`, $D$ in `km`); Bowditch traverse correction $\Delta L_i = -\sum L \frac{l_i}{\sum l}$, $\Delta D_i = -\sum D \frac{l_i}{\sum l}$, closing error $e = \sqrt{(\sum L)^2 + (\sum D)^2}$, relative precision $= 1 : \frac{\sum l}{e}$.
