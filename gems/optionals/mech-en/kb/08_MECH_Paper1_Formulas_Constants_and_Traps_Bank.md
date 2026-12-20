# 08 — Paper I Formulas, Constants & Common Traps Bank

## Mechanics, SOM & Engineering Materials
1. **Principal Stresses & Mohr's Circle:**
   - $\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$; $\tau_{\max} = \frac{\sigma_1 - \sigma_2}{2} = R$; $\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}$.
   - *Trap:* Using $\sigma_x - \sigma_y$ in the average term, omitting factor `2` in $2\tau_{xy}$, or forgetting $\tau_{\max,\text{abs}} = \max(|\frac{\sigma_1-\sigma_2}{2}|, |\frac{\sigma_2-\sigma_3}{2}|, |\frac{\sigma_3-\sigma_1}{2}|)$ in 3D/biaxial plane stress ($\sigma_3=0$).
2. **Beams, Shafts & Thin Pressure Vessels:**
   - Bending $\frac{M}{I} = \frac{\sigma}{y} = \frac{E}{R}$; Torsion $\frac{T}{J} = \frac{\tau}{r} = \frac{G\theta}{L}$ ($J=\frac{\pi d^4}{32}$, $I=\frac{\pi d^4}{64}$, $Z_p=2Z$).
   - Equivalent moments (Guest/Tresca): $T_e = \sqrt{M^2 + T^2}$; $M_e = \frac{1}{2}(M + \sqrt{M^2+T^2})$. Von Mises: $\sigma_{vm} = \sqrt{\sigma^2 + 3\tau^2}$.
   - Thin cylinder ($t/d < 1/20$): $\sigma_h = \frac{pd}{2t}$, $\sigma_l = \frac{pd}{4t}$; Thin sphere: $\sigma = \frac{pd}{4t}$.
3. **$\text{Fe}\text{–}\text{Fe}_3\text{C}$ Phase Diagram Key Points:**
   - Eutectoid ($727^\circ\text{C}, 0.77\text{–}0.8\%\text{ C}$): $\gamma \rightarrow \alpha + \text{Fe}_3\text{C}$ (Pearlite).
   - Eutectic ($1147^\circ\text{C}, 4.3\%\text{ C}$): $L \rightarrow \gamma + \text{Fe}_3\text{C}$ (Ledeburite).
   - Peritectic ($1495^\circ\text{C}, 0.17\%\text{ C}$): $\delta + L \rightarrow \gamma$.

## Theory of Machines & Vibrations
1. **Coriolis Acceleration:** $a_c = 2\omega v$ (directed by rotating velocity vector $v$ by $90^\circ$ in sense of $\omega$). *Trap:* Missing factor `2` or rotating $90^\circ$ opposite to $\omega$.
2. **Flywheels:** $\Delta E = I\omega^2 C_s = \frac{\pi^2}{900} I N^2 C_s$ where $C_s = \frac{\omega_{\max}-\omega_{\min}}{\omega_{\text{mean}}}$.
3. **Vibrations (1-DOF):**
   - Natural frequency: $\omega_n = \sqrt{k/m}\text{ rad/s}$, $f_n = \frac{1}{2\pi}\sqrt{k/m}\text{ Hz}$.
   - Damping ratio: $\zeta = \frac{c}{c_c} = \frac{c}{2\sqrt{km}}$; damped frequency $\omega_d = \omega_n\sqrt{1-\zeta^2}$; logarithmic decrement $\delta = \frac{2\pi\zeta}{\sqrt{1-\zeta^2}}$.
   - Transmissibility: $TR = \frac{\sqrt{1+(2\zeta r)^2}}{\sqrt{(1-r^2)^2+(2\zeta r)^2}}$ ($r=\omega/\omega_n$). Isolation requires $r > \sqrt{2}$ (where $TR < 1$).

## Manufacturing Science & IE/OR
1. **Merchant Orthogonal Cutting:**
   - Chip thickness ratio $r = \frac{t}{t_c} = \frac{\sin\phi}{\cos(\phi-\alpha)}$; $\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha}$ (NOTE: $r < 1$ because $t_c > t$!).
   - Friction: $\tan\beta = \mu = \frac{F_t + F_c\tan\alpha}{F_c - F_t\tan\alpha}$; Shear force $F_s = F_c\cos\phi - F_t\sin\phi$; Normal $F_n = F_c\sin\phi + F_t\cos\phi$.
   - Merchant angle relation: $2\phi + \beta - \alpha = 90^\circ$ (Lee-Shaffer: $\phi + \beta - \alpha = 45^\circ$).
2. **Taylor Tool Life & Gilbert Economics:**
   - $V T^n = C$; Min-cost life $T_{\text{opt}} = (\frac{1}{n}-1)(t_c + \frac{C_t}{C_o})$; Max-prod life $T_{\text{prod}} = (\frac{1}{n}-1)t_c$.
3. **Casting:** Chvorinov's solidification time $t_s = C_m (V/A)^2$; Riser modulus $M_{\text{riser}} \ge 1.2 M_{\text{casting}}$.
4. **Inventory (EOQ/EPQ) & Queuing ($M/M/1$):**
   - $EOQ = \sqrt{\frac{2 D C_o}{C_h}}$; $EPQ = \sqrt{\frac{2 D C_o}{C_h(1 - D/P)}}$ (requires $P > D$). *Trap:* Inverting $2$ into denominator ($\sqrt{DS/2H}$) or mixing monthly $D$ with annual $C_h$.
   - $M/M/1$: $\rho = \lambda/\mu < 1$; $L_s = \frac{\rho}{1-\rho}$, $L_q = \frac{\rho^2}{1-\rho}$, $W_s = \frac{1}{\mu-\lambda}$, $W_q = \frac{\rho}{\mu-\lambda}$, $P_0 = 1-\rho$.
