# 08 — Paper I Verified Equations, Constants & Traps Bank

## 1. Circuits & Two-Port Networks
- **Resonance (Series RLC):** $\omega_0 = 1/\sqrt{LC}$, $Q_0 = \frac{1}{R}\sqrt{\frac{L}{C}}$, $\text{BW} = \omega_0/Q_0 = R/L\text{ rad/s}$.
- **Maximum Power Transfer:** DC: $R_L = R_{th}$, $P_{max} = V_{th}^2/(4R_{th})$. AC (both $R_L, X_L$ variable): $Z_L = Z_{th}^*$; ($R_L$ alone variable): $R_L = |Z_{th}| = \sqrt{R_{th}^2 + X_{th}^2}$.
- **Two-Port Parameters:** Reciprocity: $Z_{12}=Z_{21}$, $Y_{12}=Y_{21}$, $h_{12}=-h_{21}$, $AD-BC=1$. Symmetry: $Z_{11}=Z_{22}$, $Y_{11}=Y_{22}$, $A=D$, $\Delta h=1$.
- **Trap:** Never remove **dependent** sources when computing $R_{th}$ or $Z_{th}$; apply test $V_t/I_t$.

## 2. Signals & Systems
- **Laplace:** $\mathcal{L}\{f''(t)\} = s^2 F(s) - s f(0^-) - f'(0^-)$. Final Value Theorem $\lim_{t\to\infty} f(t) = \lim_{s\to 0} s F(s)$ valid ONLY if all poles of $sF(s)$ lie in open LHP ($\text{Re}(s)<0$).
- **Z-Transform:** Causal LTI stability requires all poles strictly inside unit circle ($|z| < 1$); ROC must include unit circle $|z|=1$ for stability.
- **Sampling:** $f_s \ge 2 f_{max}$ (Nyquist rate).

## 3. E.M. Theory & Transmission Lines
- **Propagation Constant:** $\gamma = \alpha + j\beta = \sqrt{(R+j\omega L)(G+j\omega C)}$; lossless: $\beta = \omega\sqrt{LC}$, $Z_0 = \sqrt{L/C}$.
- **Skin Depth (Good Conductor $\sigma \gg \omega\varepsilon$):** $\delta = 1/\sqrt{\pi f \mu \sigma}$.
- **Reflection & VSWR:** $\Gamma_L = \frac{Z_L - Z_0}{Z_L + Z_0}$, $\text{VSWR} = \frac{1+|\Gamma_L|}{1-|\Gamma_L|}$. Input impedance: $Z_{in}(l) = Z_0 \frac{Z_L + j Z_0 \tan(\beta l)}{Z_0 + j Z_L \tan(\beta l)}$. Quarter-wave ($l=\lambda/4$): $Z_{in} = Z_0^2 / Z_L$.

## 4. Analog & Digital Electronics
- **BJT / MOSFET:** $I_C = \beta I_B$, $g_m = I_C / V_T$ ($V_T \approx 25\text{–}26\text{ mV}$ at $300\text{ K}$); MOSFET saturation: $I_D = \frac{1}{2}\mu_n C_{ox}\frac{W}{L}(V_{GS}-V_{th})^2$, $V_{DS} \ge V_{GS}-V_{th}$.
- **Op-Amp & Oscillators:** RC Phase Shift (3-stage): $f_0 = \frac{1}{2\pi R C \sqrt{6}}$, $|A_v| \ge 29$; Wien Bridge: $f_0 = \frac{1}{2\pi R C}$, $R_f/R_1 \ge 2$ (non-inverting gain $1 + R_f/R_1 \ge 3$).
- **555 Astable:** $T_{high} = 0.693(R_A+R_B)C$, $T_{low} = 0.693 R_B C$, $f = \frac{1.44}{(R_A + 2R_B)C}$.
- **ADC:** $N$-bit Flash needs $2^N - 1$ comparators; SAR needs $N$ clock cycles; Resolution $= V_{ref}/2^N$.

## 5. Electrical Machines
- **Transformer:** Max efficiency when $P_{cu}(x) = x^2 P_{cu,fl} = P_i \implies x = \sqrt{P_i / P_{cu,fl}}$. Voltage regulation $\approx \frac{I_2(R_{eq2}\cos\phi \pm X_{eq2}\sin\phi)}{V_2}$ ($+$ lag, $-$ lead).
- **3-Phase Induction Motor:** $N_s = \frac{120f}{P}$, $s = \frac{N_s - N_r}{N_s}$, $P_{ag}:P_{cu,r}:P_{mech} = 1:s:(1-s)$, $T = \frac{3}{\omega_s}\frac{V_{ph}^2 (R_2'/s)}{(R_1+R_2'/s)^2 + (X_1+X_2')^2}$, $s_{mT} = \frac{R_2'}{\sqrt{R_1^2+(X_1+X_2')^2}}$.
- **Synchronous Machine:** Cylindrical $P = \frac{E_f V_t}{X_s}\sin\delta$; Salient $P = \frac{E_f V_t}{X_d}\sin\delta + \frac{V_t^2}{2}\left(\frac{1}{X_q}-\frac{1}{X_d}\right)\sin 2\delta$.

## 6. Power Electronics & Analog Comm
- **1-Ph Controlled Rectifier ($RL$, CCM):** Half-controlled $V_0 = \frac{V_m}{\pi}(1+\cos\alpha)$; Full-controlled $V_0 = \frac{2V_m}{\pi}\cos\alpha$ (3-phase full bridge: $V_0 = \frac{3 V_{mL}}{\pi}\cos\alpha$).
- **DC-DC Choppers (CCM):** Buck $V_o = D V_s$; Boost $V_o = \frac{V_s}{1-D}$; Buck-Boost $V_o = -\frac{D}{1-D}V_s$.
- **1-Ph / 3-Ph VSI:** 1-ph full-bridge fundamental RMS $V_{1} = \frac{4 V_s}{\pi\sqrt{2}} \approx 0.90 V_s$; 3-ph $180^\circ$-mode line-to-line RMS $V_{L1} = \frac{\sqrt{6}}{\pi} V_s \approx 0.78 V_s$.
- **AM / FM:** $P_{AM} = P_c(1 + \mu^2/2)$, $\text{BW}_{AM} = 2 f_m$; $\text{BW}_{FM} = 2(\beta + 1)f_m$ (Carson's rule).