# 07 — Scored Calibration Anchors: Paper II

## Anchor P2-A (15M): Routh-Hurwitz & Marginal Stability (`Control Systems`)
- **Question:** For unity feedback system $G(s) = \frac{K}{s(s+2)(s+4)}$, determine the range of $K > 0$ for stability and the frequency of sustained oscillations $\omega_{osc}$ at $K_{max}$.
- **Tier 1 (`3.0/15` — Guardrail #3, `Match=Yes`):** Forms open-loop $s(s+2)(s+4)=0$ instead of $1+G(s)=0$, or claims sign changes in first column mean stability.
- **Tier 3 (`8.0/15` — Late Algebra/Missing Sub-Part):** Correct $s^3 + 6s^2 + 8s + K = 0$ and Routh array finding $0 < K < 48$, but stops without solving auxiliary polynomial $6s^2 + 48 = 0$ for $\omega_{osc} = \sqrt{8} = 2\sqrt{2}\text{ rad/s}$ (or makes sign slip $\omega = \sqrt{48}$).
- **Tier 4 (`12.0/15` — Good):** Correct $0 < K < 48$ and $\omega_{osc} = 2\sqrt{2} \approx 2.828\text{ rad/s}$, omitting Bode/Nyquist phase-crossover cross-check ($\angle G(j\omega) = -180^\circ$ at $\omega = \sqrt{2\times 4} = \sqrt{8}$).
- **Tier 5 (`14.5/15` — Topper):** Forms $1+G(s)H(s)=0$, builds full Routh table, checks $s^1$ row $(48-K)/6 > 0 \implies 0 < K < 48$, evaluates auxiliary equation $A(s) = 6s^2 + 48 = 0 \implies s = \pm j 2\sqrt{2}\text{ rad/s}$ at $K_{max}=48$, and cross-checks via $\omega_{pc}=\sqrt{8}\text{ rad/s}$.

---

## Anchor P2-B (15M): Symmetrical & Single-Line-to-Ground Fault (`Power Systems`)
- **Question:** A $25\text{ MVA}$, $11\text{ kV}$, 3-phase generator (solidly grounded neutral) has $X_1 = X_2 = 0.2\text{ pu}$, $X_0 = 0.05\text{ pu}$. Calculate the fault current in Amperes for a solid SLG fault at its terminals (neglect pre-fault load current).
- **Tier 1 (`3.5/15` — Guardrail #3, `Match=Yes`):** Uses parallel connection of sequence networks (LLG formula) for SLG fault, or forgets factor $3$ in $I_f = 3 I_{a1}$.
- **Tier 3 (`8.5/15` — Line-Voltage $\sqrt{3}$ Base Slip):** Correctly finds $I_{a1} = \frac{1.0}{j(0.2+0.2+0.05)} = -j2.222\text{ pu}$ and $I_f = 3I_{a1} = 6.667\text{ pu}$, but computes $I_{base} = \frac{25\times 10^6}{11\times 10^3}$ (forgetting $\sqrt{3}$!). Capped `<=9.5/15`.
- **Tier 4 (`12.0/15` — Good):** Exact $I_f = 6.667\text{ pu}$, $I_{base} = \frac{25\times 10^6}{\sqrt{3}\times 11\times 10^3} = 1312.16\text{ A}$, $I_f = 8747.7\text{ A}$ ($8.75\text{ kA}$), omitting sequence network diagram and comparison with 3-phase fault ($5.0\text{ pu}$).
- **Tier 5 (`14.5/15` — Topper):** Draws series-connected $+/-/0$ sequence networks, derives $I_{a1}=I_{a2}=I_{a0}=1/(j0.45)$, $I_f = 3 I_{a1} = -j6.667\text{ pu}$, computes $I_{base} = 1312.16\text{ A}$, obtains $I_f = 8.75\text{ kA}$ ($\angle -90^\circ$), and notes $I_{f,SLG} > I_{f,3\phi} (5.0\text{ pu})$ because $X_0 < X_1$.

---

## Anchor P2-C (10M): Maxwell-Wien AC Bridge (`Measurement & Instrumentation`)
- **Question:** An AC bridge has arm $AB$: unknown $R_1$ in series with $L_1$; arm $BC$: non-inductive $R_2 = 1000\,\Omega$; arm $AD$: $R_3 = 500\,\Omega$; arm $CD$: parallel $R_4 = 2000\,\Omega$ and $C_4 = 0.5\,\mu\text{F}$. Derive balance equations and find $R_1, L_1$ and $Q$ at $f = 1\text{ kHz}$.
- **Tier 2 (`4.5/10` — Guardrail #2 Omitted Sub-Part):** Derives $R_1 = R_2 R_3 / R_4 = 250\,\Omega$ and $L_1 = R_2 R_3 C_4 = 0.25\text{ H}$, skipping $Q$-factor calculation and phasor/bridge diagram.
- **Tier 5 (`9.5/10` — Topper):** Draws Maxwell inductance-capacitance bridge, writes $Z_1 Z_4 = Z_2 Z_3$ via $Y_4 = 1/R_4 + j\omega C_4$, separates real & imaginary parts, finds $R_1 = 250\,\Omega$, $L_1 = 0.25\text{ H}$, $Q = \omega L_1 / R_1 = \omega C_4 R_4 = 2\pi(1000)(0.25)/250 = 2\pi \approx 6.283$ (confirming medium-$Q$ suitability $1 < Q < 10$).