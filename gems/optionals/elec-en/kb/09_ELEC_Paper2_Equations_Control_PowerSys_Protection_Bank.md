# 09 — Paper II Verified Equations, Control, Power Systems & Protection Bank

## 1. Control Systems
- **2nd-Order Standard Form:** $T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$; peak time $t_p = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}$; % overshoot $M_p = 100 e^{-\pi\zeta/\sqrt{1-\zeta^2}}$; settling time $t_s(2\%) \approx \frac{4}{\zeta\omega_n}$.
- **Static Error Constants:** $K_p = \lim_{s\to 0} G(s)H(s)$ ($e_{ss,step} = \frac{1}{1+K_p}$); $K_v = \lim_{s\to 0} sG(s)H(s)$ ($e_{ss,ramp} = \frac{1}{K_v}$); $K_a = \lim_{s\to 0} s^2 G(s)H(s)$ ($e_{ss,para} = \frac{1}{K_a}$).
- **Root Locus:** Breakaway $dK/ds = 0$; asymptote centroid $\sigma_a = \frac{\sum p_i - \sum z_j}{n-m}$, angles $\theta_k = \frac{(2k+1)180^\circ}{n-m}$.
- **Bode & Nyquist:** $\text{GM} = 1/|G(j\omega_{pc})H(j\omega_{pc})|$ (in dB: $-20\log_{10}|GH|$ at $\angle GH = -180^\circ$); $\text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc})$ (at $|GH|=1$). Stable min-phase: $\text{GM}>0\text{ dB}, \text{PM}>0^\circ$, $\omega_{gc} < \omega_{pc}$. Nyquist: $N = P - Z$ (CCW encirclements of $-1+j0$; CW $N_{CW} = Z - P$).
- **State-Space:** Controllability $\mathcal{C} = [B\; AB\; \dots\; A^{n-1}B]$, Observability $\mathcal{O} = [C^T\; A^T C^T\; \dots\; (A^T)^{n-1}C^T]^T$ (full rank $n$).

## 2. Measurement & Bridges
- **Two-Wattmeter (Balanced 3-Ph):** $W_1 = V_L I_L \cos(30^\circ - \phi)$, $W_2 = V_L I_L \cos(30^\circ + \phi)$; $P = W_1+W_2$, $Q = \sqrt{3}(W_1-W_2)$, $\tan\phi = \sqrt{3}\frac{W_1-W_2}{W_1+W_2}$. At $\text{pf}=0.5$ ($\phi=60^\circ$), $W_2=0$; for $\text{pf}<0.5$, $W_2<0$.
- **Bridges:** Maxwell-Wien $R_1 = \frac{R_2 R_3}{R_4}, L_1 = R_2 R_3 C_4$ ($1<Q<10$); Hay $L_1 = \frac{R_2 R_3 C_4}{1+\omega^2 C_4^2 R_4^2}$ ($Q>10$); Schering $C_1 = C_2 \frac{R_4}{R_3}, R_1 = R_3 \frac{C_4}{C_2}, \tan\delta = \omega C_4 R_4$.

## 3. Power Systems & Protection
- **Per-Unit Base Change:** $Z_{pu,new} = Z_{pu,old} \left(\frac{S_{B,new}}{S_{B,old}}\right) \left(\frac{V_{B,old}}{V_{B,new}}\right)^2$.
- **Fault Currents (pre-fault $V_f = 1.0\angle 0^\circ\text{ pu}$, $Z_f=0$):**
  - 3-Phase: $I_f = 1.0 / Z_1$.
  - SLG: $I_{a1}=I_{a2}=I_{a0} = \frac{1.0}{Z_1+Z_2+Z_0}$, $I_f = 3I_{a1}$.
  - LL: $I_{a1} = -I_{a2} = \frac{1.0}{Z_1+Z_2}$, $I_{a0}=0$, $|I_f| = \sqrt{3}|I_{a1}|$.
  - LLG: $I_{a1} = \frac{1.0}{Z_1 + (Z_2 \parallel Z_0)}$, $I_f = I_b + I_c = -3I_{a0}$.
- **Swing & Equal Area Criterion:** $\frac{H}{\pi f} \frac{d^2\delta}{dt^2} = P_m - P_{max}\sin\delta$. Critical clearing angle (fault cleared to post-fault $P_{max2}$, from initial $\delta_0$): $\cos\delta_{cr} = \frac{P_m(\delta_{max}-\delta_0) - P_{max1}\cos\delta_0 + P_{max2}\cos\delta_{max}}{P_{max2} - P_{max1}}$ (for zero transfer during fault $P_{max1}=0$: $\cos\delta_{cr} = \frac{P_m(\delta_{max}-\delta_0) + P_{max2}\cos\delta_{max}}{P_{max2}}$, where $\delta_{max} = \pi - \sin^{-1}(P_m/P_{max2})$).
- **Protection & CBs:** $\text{PSM} = \frac{I_{fault,sec}}{I_{relay,rated}\times\text{PS}}$. Standard IDMT $t = \frac{0.14 \times \text{TMS}}{\text{PSM}^{0.02}-1}$. Restriking voltage $v_r(t) = V_{m}(1 - \cos\omega_n t)$, $\omega_n = 1/\sqrt{LC}$, peak $2V_m$, $R_c = \frac{1}{2}\sqrt{L/C}$.

## 4. Digital Communication & Coding
- **PCM:** $q = 2V_p / 2^n$, $\text{SQNR}_{sin} = 1.76 + 6.02 n\text{ dB}$, $R_b = n f_s$. DM no slope-overload: $\Delta f_s \ge 2\pi f_m A_m$.
- **BER:** BPSK/QPSK $P_b = Q\left(\sqrt{2E_b/N_0}\right)$; coherent BFSK $Q\left(\sqrt{E_b/N_0}\right)$.
- **Shannon Capacity:** $C = B\log_2(1 + S/N)\text{ bps}$; Shannon limit $E_b/N_0 = \ln 2 \approx -1.59\text{ dB}$.
- **Linear Block Codes $(n,k)$:** $H G^T = 0$, syndrome $S = r H^T = e H^T$. Detects $d_{min}-1$ errors, corrects $t = \lfloor(d_{min}-1)/2\rfloor$ errors.