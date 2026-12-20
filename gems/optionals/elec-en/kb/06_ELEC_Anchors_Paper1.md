# 06 — Scored Calibration Anchors: Paper I

## Anchor P1-A (10M): Thevenin Equivalent & Maximum Power Transfer (`Circuit Theory`)
- **Question:** Find the Thevenin equivalent across terminals $A\text{–}B$ for a $24\text{ V}$ source in series with $6\,\Omega$, connected to a $3\,\Omega$ shunt resistor and a $4\,\Omega$ series resistor to $A\text{–}B$, and determine $R_L$ for maximum power transfer and $P_{max}$.
- **Tier 1 (`2.0/10` — Guardrail #3, `Match=Yes`):** Keeps $24\text{ V}$ active when computing $R_{th}$ or adds parallel resistors directly ($R_{th}=6+3+4=13\,\Omega$), or writes $P_{max} = V_{th}^2 / R_{th}$ (missing factor of $4$).
- **Tier 2 (`4.5/10` — Guardrail #2 Omitted Sub-Part):** Correctly computes $V_{th} = 24 \times \frac{3}{6+3} = 8\text{ V}$ and $R_{th} = (6\parallel 3) + 4 = 2 + 4 = 6\,\Omega$, then stops without finding $R_L$ or $P_{max}$. Capped `<=5.0/10`.
- **Tier 3 (`5.5/10` — Late Arithmetic/Factor Slip):** Finds $V_{th}=8\text{ V}$, $R_{th}=6\,\Omega$, $R_L=6\,\Omega$, but computes $P_{max} = 8^2/(4\times 6) = 2.0\text{ W}$ (or drops factor $4$). Capped `<=6.5/10`.
- **Tier 4 (`7.5/10` — Good):** Full steps giving $V_{th}=8\text{ V}$, $R_{th}=6\,\Omega$, $R_L=6\,\Omega$, $P_{max} = 64/24 = 2.67\text{ W}$, but omits source-deactivation circuit diagram and efficiency note ($\eta=50\%$).
- **Tier 5 (`9.5/10` — Topper):** Draws deactivated $R_{th}$ schematic, proves open-circuit $V_{th}=8\text{ V}$, $R_{th}=6\,\Omega$, proves $dP_L/dR_L=0 \implies R_L=R_{th}=6\,\Omega$, computes $P_{max} = 8^2/(4\times 6) = 8/3 \approx 2.67\text{ W}$, notes $\eta=50\%$, boxes final units.

---

## Anchor P1-B (15M): 3-Phase Induction Motor Equivalent Circuit (`Electrical Machines`)
- **Question:** A $400\text{ V}$, $50\text{ Hz}$, 4-pole, 3-phase star-connected induction motor runs at $1440\text{ rpm}$ with air-gap power $P_{ag} = 30\text{ kW}$. Neglecting rotational losses, compute slip $s$, rotor copper loss $P_{cu,r}$, mechanical power developed $P_{mech}$, shaft torque $T_{sh}$, and rotor frequency $f_r$.
- **Tier 1 (`3.0/15` — Guardrail #3, `Match=Yes`):** Uses synchronous speed $N_s = 120f/P$ with wrong poles or uses $s = (N - N_s)/N$ giving negative slip for motoring, or claims $P_{cu,r} = (1-s)P_{ag}$.
- **Tier 3 (`8.0/15` — Late Unit/Rad Slip):** Finds $N_s = 1500\text{ rpm}$, $s = 0.04$, $P_{cu,r} = 1.2\text{ kW}$, $P_{mech} = 28.8\text{ kW}$, $f_r = 2\text{ Hz}$, but divides $P_{mech}$ by $N_r$ in rpm instead of $\omega_r = 2\pi N_r/60$ for torque. Capped `<=9.5/15`.
- **Tier 4 (`11.5/15` — Good):** Correct $s = 0.04$, $P_{cu,r} = 1200\text{ W}$, $P_{mech} = 28.8\text{ kW}$, $T_{sh} = 28800 / (2\pi \times 1440/60) = 190.99\text{ N}\cdot\text{m}$, $f_r = 2\text{ Hz}$, missing power-flow stage diagram / $R_2'/s$ split.
- **Tier 5 (`14.5/15` — Topper):** Draws per-phase equivalent circuit with $R_2'/s = R_2' + R_2'(1-s)/s$, derives $P_{ag}:P_{cu,r}:P_{mech} = 1:s:(1-s)$, computes all 5 exact quantities with units, verifies $T = P_{ag}/\omega_s = 30000/(50\pi) = 190.99\text{ N}\cdot\text{m}$ cross-check!

---

## Anchor P1-C (15M): Single-Phase Full-Bridge Controlled Rectifier (`Power Electronics`)
- **Question:** A 1-phase fully controlled bridge rectifier fed from $230\text{ V}$, $50\text{ Hz}$ supplies a highly inductive $RL$ load ($R = 10\,\Omega$, continuous ripple-free $I_0$) at firing angle $\alpha = 30^\circ$. Derive $V_0$, compute $I_0$, input power factor, and active power $P$.
- **Tier 2 (`6.0/15` — Guardrail #4 Missing Waveform/Sketch & Surface Jump):** Quotes $V_0 = (2V_m/\pi)\cos\alpha$ without integrating $\frac{1}{\pi}\int_\alpha^{\pi+\alpha} V_m\sin\omega t\,d(\omega t)$ and omits $v_0, i_s$ waveforms.
- **Tier 4 (`11.5/15` — Good):** Derives $V_0 = \frac{2\sqrt{2}(230)}{\pi}\cos 30^\circ = 179.33\text{ V}$, $I_0 = 17.93\text{ A}$, $\text{pf} = \frac{2\sqrt{2}}{\pi}\cos 30^\circ = 0.780$ lagging, $P = 3215.9\text{ W}$, omitting $\text{THD}_i$ / displacement factor $\text{DF}=\cos\alpha$ check.
- **Tier 5 (`14.5/15` — Topper):** Sketches circuit + $v_o, i_s$ waveforms, integrates $V_0$, computes $I_0$, proves $I_{s1} = \frac{2\sqrt{2}}{\pi}I_0$, derives $\text{pf} = \frac{I_{s1}}{I_s}\cos\alpha = \frac{2\sqrt{2}}{\pi}\cos 30^\circ = 0.780$, $P = V_0 I_0 = 3.216\text{ kW}$, and verifies $P = V_s I_s \text{pf}$.