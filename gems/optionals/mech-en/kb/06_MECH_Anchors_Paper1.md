# 06 — Paper I Scored Calibration Anchors (`MECH-P1`)

## Anchor 1 (`10M`, SOM — Principal Stresses & Mohr's Circle)
**Question:** At a point in a strained body, $\sigma_x = 80\text{ MPa}$, $\sigma_y = 20\text{ MPa}$, $\tau_{xy} = 40\text{ MPa}$. Find principal stresses, maximum shear stress, and orientation of principal planes.
- **Tier 1 (`2.0/10`, Guardrail #3, `Match=Yes`):** Writes $\sigma_{1,2} = \frac{\sigma_x-\sigma_y}{2} \pm \sqrt{(\frac{\sigma_x+\sigma_y}{2})^2 - \tau_{xy}^2}$ (garbled signs/radius), yielding invalid complex/inverted principal stresses. Score `2.0/10` (NEVER `0.0`).
- **Tier 2 (`4.5/10`, Guardrail #2 Omitted Sub-Part):** Computes $\sigma_1 = 100\text{ MPa}, \sigma_2 = 0\text{ MPa}$ and $\tau_{\max} = 50\text{ MPa}$ cleanly, but omits principal plane orientation $2\theta_p$ completely. Capped `<=5.0/10`.
- **Tier 3 (`5.5/10`, Avg):** Uses right formulas, computes $R = \sqrt{30^2+40^2} = 50$, gets $\sigma_1 = 100, \sigma_2 = 0$, but misreads $\tan 2\theta_p = 2\tau_{xy}/(\sigma_x-\sigma_y) = 80/60$ or omits $\tau_{\max}$ check.
- **Tier 4 (`7.5/10`, Good — Guardrail #5):** Computes $\sigma_1 = 100\text{ MPa}, \sigma_2 = 0\text{ MPa}, \tau_{\max} = 50\text{ MPa}$ and $\theta_{p1} = 26.57^\circ, \theta_{p2} = 116.57^\circ$, but omits Mohr's circle sketch and stress-invariant check ($\sigma_1+\sigma_2 = \sigma_x+\sigma_y = 100\text{ MPa}$).
- **Tier 5 (`9.5/10`, Topper):** Draws labeled Mohr's circle ($C=(50,0), R=50$), states CW/CCW $\tau$ sign convention, derives $\sigma_1=100\text{ MPa}, \sigma_2=0, \tau_{\max}=50\text{ MPa}, \theta_p=26.57^\circ$ (CCW from $x$-plane), verifies $\sigma_1+\sigma_2=100\text{ MPa}$, boxes result with `MPa` units.

---

## Anchor 2 (`15M`, Manufacturing — Merchant's Orthogonal Cutting Analysis)
**Question:** In orthogonal turning of steel ($\alpha = 10^\circ$, uncut thickness $t = 0.25\text{ mm}$, width $b = 2\text{ mm}$, $F_c = 1200\text{ N}$, $F_t = 480\text{ N}$, chip thickness $t_c = 0.50\text{ mm}$), determine shear angle $\phi$, friction angle $\beta$, shear force $F_s$, and shear stress $\tau_s$.
- **Tier 1 (`2.5/15`, Guardrail #3):** Fabricates $r = t_c/t = 2$ or $F_s = F_c \sin\phi + F_t \cos\phi$ (wrong signs), producing physically impossible $\phi > 45^\circ$ or negative friction angle.
- **Tier 2 (`6.0/15`, Guardrail #4 Mid-Way Slip):** Derives $r=0.50, \phi=28.33^\circ$ correctly, then flips sign in $F = F_c\sin\alpha - F_t\cos\alpha$ (should be $+$) or mixes `mm` with `m` in $A_s = bt/\sin\phi$ giving $\tau_s$ off by $10^6$. Capped `<=6.5/15`.
- **Tier 3 (`8.0/15`, Avg):** Correct $\phi = 28.33^\circ, \mu = 0.620, F_s = 828.4\text{ N}$, minor rounding drift in $\tau_s$ (`~780` vs `786.4 MPa`), missing Merchant's circle diagram.
- **Tier 4 (`11.5/15`, Good):** Exact $\phi = 28.33^\circ, \beta = 31.80^\circ, F_s = 828.4\text{ N}, \tau_s = 786.4\text{ MPa}$, missing Merchant force circle sketch or explicit $2\phi + \beta - \alpha$ Merchant-theory check ($2(28.33)+31.80-10 = 78.47^\circ \neq 90^\circ$, showing real cutting deviates from minimum-energy ideal).
- **Tier 5 (`14.5/15`, Topper):** Draws clean Merchant's circle showing $R, F_c, F_t, F, N, F_s, F_n$, shows step-by-step trig, verifies $R = \sqrt{F_c^2+F_t^2} = \sqrt{F_s^2+F_n^2} = 1292.4\text{ N}$, checks Lee-Shaffer/Merchant comparison, boxes all answers with SI units (`deg`, `N`, `MPa`).

---

## Anchor 3 (`20M`, TOM & Vibrations / OR — 1-DOF Damped Forced Vibration or Queuing)
- **Tier 4 (`15.5/20`, Good):** Derives $\omega_n = \sqrt{k/m}$, $\zeta$, steady-state amplitude $X$, and transmissibility $TR$, with exact numericals (`mm`, `rad/s`), missing FBD of mass $m$ and phase-angle $\phi$ / isolation criterion $\omega/\omega_n > \sqrt{2}$ check.
- **Tier 5 (`19.0/20`, Topper):** Full FBD ($m\ddot{x} + c\dot{x} + kx = F_0\sin\omega t$), homogeneous + particular solution, dimensionless frequency ratio $r = \omega/\omega_n$, resonance/isolation discussion ($\omega/\omega_n > \sqrt{2}$), exact numericals & phase lag $\phi$, boxed answers.
