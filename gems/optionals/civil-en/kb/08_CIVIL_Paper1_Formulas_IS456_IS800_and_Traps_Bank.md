# 08 — Paper I Formulas, `IS 456:2000`, `IS 800:2007` & Catch-Traps Bank

Verify every Paper I derivation, unit, and code clause independently against this bank.

## 1. Strength of Materials & Structural Analysis
- **Elastic Constants:** $E = 2G(1+\nu) = 3K(1-2\nu) = \frac{9KG}{3K+G}$.
- **Compound Stress & Mohr's Circle:**
  - $\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$, $\tau_{\max} = R = \frac{\sigma_1 - \sigma_2}{2}$.
  - Orientation: $\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}$ (*Trap:* principal planes are $90^\circ$ apart; max shear planes are at $45^\circ$ to principal planes and carry normal stress $\sigma_{\text{avg}} = \frac{\sigma_x+\sigma_y}{2}$!).
- **Bending & Shear Stress:** $\sigma_{\max} = \frac{M y_{\max}}{I} = \frac{M}{Z}$ ($Z_{\text{rect}} = \frac{bd^2}{6}$); $\tau_{\text{rect,max}} = \frac{3}{2}\tau_{\text{avg}}$, $\tau_{\text{circ,max}} = \frac{4}{3}\tau_{\text{avg}}$.
- **Columns:** Euler $P_E = \frac{\pi^2 E I}{L_e^2}$ ($L_e = L$ pinned-pinned, $2L$ fixed-free, $0.5L$ fixed-fixed, $L/\sqrt{2}$ fixed-pinned); Rankine $\frac{1}{P_R} = \frac{1}{P_c} + \frac{1}{P_E}$.
- **Moment Distribution FEMs (Hogging/CCW `-` at left, CW `+` at right):**
  - Full UDL $w$ on span $L$: $\mp \frac{wL^2}{12}$; Central point load $W$: $\mp \frac{WL}{8}$; Eccentric point load $W$ at $a,b$: $M_{FAB} = -\frac{Wab^2}{L^2}, M_{FBA} = +\frac{Wa^2 b}{L^2}$.
  - *Modified stiffness:* Far end hinged/roller $\implies K' = \frac{3}{4}\frac{EI}{L}$ (and release hinged end first with COF `0.5` to interior joint!).
- **Plastic Analysis:** Shape factor $S = Z_p/Z_e$: Rectangular `1.50`, Circular `1.70`, Diamond `2.00`, I-section `1.12–1.18`.

## 2. Reinforced Concrete Design (`IS 456:2000` Limit State)
- **Partial Safety Factors:** $\gamma_c = 1.50$, $\gamma_s = 1.15$; Design concrete stress block peak $= 0.446 f_{ck} \approx 0.45 f_{ck}$, total compression $C = 0.36 f_{ck} b x_u$ acting at $0.42 x_u$ from extreme compression fiber.
- **Limiting Neutral Axis $x_{u,\max}/d$ (Cl. 38.1):**
  - Fe 250: **`0.53`** $\implies M_{u,\lim} = 0.149 f_{ck} b d^2$
  - Fe 415: **`0.48`** $\implies M_{u,\lim} = 0.138 f_{ck} b d^2$ (*Trap:* NEVER use `0.53` for Fe 415!)
  - Fe 500: **`0.46`** $\implies M_{u,\lim} = 0.133 f_{ck} b d^2$
- **Tension Steel Area (Singly Reinforced, Annex G):** $M_u = 0.87 f_y A_{st} d \left(1 - \frac{A_{st} f_y}{b d f_{ck}}\right)$.
- **Min/Max Steel & Serviceability:**
  - $A_{st,\min} = \frac{0.85 b d}{f_y}$ (Cl. 26.5.1.1); $A_{st,\max} = 0.04 b D$.
  - Basic $L/d$ (Cl. 23.2.1): Cantilever `7`, Simply Supported `20`, Continuous `26` (modified by $k_t, k_c, k_f$).
  - Shear: $\tau_v = V_u/(bd) \le \tau_{c,\max}$ (Table 20); if $\tau_v > \tau_c$ (Table 19), design stirrups for $V_{us} = V_u - \tau_c b d$.

## 3. Structural Steel Design (`IS 800:2007` Limit State)
- **Partial Safety Factors (Table 5):** $\gamma_{m0} = 1.10$, $\gamma_{m1} = 1.25$, $\gamma_{mb} = 1.25$, $\gamma_{mw} = 1.25\text{ (shop)} / 1.50\text{ (field)}$.
- **Bolt Hole Diameter $d_0$:** $d + 1\text{ mm}$ ($12, 14$), $d + 2\text{ mm}$ ($16\text{–}24$), $d + 3\text{ mm}$ ($>24$).
- **Tension Member (Cl. 6):**
  - Yielding: $T_{dg} = A_g f_y / \gamma_{m0}$.
  - Rupture (single angle connected by 1 leg, Cl. 6.3.3): $T_{dn} = \frac{0.9 A_{nc} f_u}{\gamma_{m1}} + \frac{\beta A_{go} f_y}{\gamma_{m0}}$, where $\beta = 1.4 - 0.076\left(\frac{w}{t}\right)\left(\frac{f_y}{f_u}\right)\left(\frac{b_s}{L_c}\right)$ bounded by $0.7 \le \beta \le \frac{f_u \gamma_{m0}}{f_y \gamma_{m1}}$.
  - Block Shear (Cl. 6.4.1): $T_{db} = \min\left(\frac{A_{vg} f_y}{\sqrt{3}\gamma_{m0}} + \frac{0.9 A_{tn} f_u}{\gamma_{m1}},\ \frac{0.9 A_{vn} f_u}{\sqrt{3}\gamma_{m1}} + \frac{A_{tg} f_y}{\gamma_{m0}}\right)$.

## 4. Soil Mechanics & Foundation Engineering
- **Phase & Seepage:** $S e = w G_s$; $\gamma_{\text{sat}} = \frac{(G_s+e)\gamma_w}{1+e}$; $i_c = \frac{G_s - 1}{1 + e}$; Flow net seepage $q = k H \frac{N_f}{N_d}$.
- **Consolidation:** $T_v = \frac{c_v t}{d^2}$ ($T_v = \frac{\pi}{4}U^2$ for $U \le 60\%$; $T_v = 1.781 - 0.933\log_{10}(100-U\%)$ for $U > 60\%$); $\Delta H = \frac{C_c H_0}{1+e_0}\log_{10}\left(\frac{\sigma_0' + \Delta\sigma'}{\sigma_0'}\right)$.
- **Rankine Earth Pressure:** $K_a = \frac{1-\sin\phi}{1+\sin\phi}$, $K_p = \frac{1+\sin\phi}{1-\sin\phi}$; Cohesive active stress $\sigma_a = K_a\gamma z - 2c\sqrt{K_a}$; Tension crack depth $z_c = \frac{2c}{\gamma\sqrt{K_a}}$.
- **Terzaghi Bearing Capacity:** $q_u = s_c c N_c + \gamma D_f N_q + s_\gamma (0.5 \gamma B N_\gamma)$ (Strip: $s_c=1.0, s_\gamma=1.0$; Square: $s_c=1.3, s_\gamma=0.8$ giving $0.4 \gamma B N_\gamma$; Circular: $s_c=1.3, s_\gamma=0.6$ giving $0.3 \gamma B N_\gamma$). *Trap:* Always subtract $\gamma D_f$ for $q_{nu} = q_u - \gamma D_f$ before dividing by $\text{FOS}$ to get $q_{ns}$!
