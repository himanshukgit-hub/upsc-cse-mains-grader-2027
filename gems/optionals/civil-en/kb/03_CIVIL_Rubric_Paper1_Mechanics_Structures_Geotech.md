# 03 — Paper I Detailed Grading Rubric (Mechanics, SOM, Structures, RCC, Steel & Geotech)

## 1. Engineering Mechanics & Strength of Materials (SOM)
- **Step Allocation (10M / 15M):**
  - Clean FBD + sign convention + support reactions (`20–25%`).
  - Governing equations: $\sum F_x=0, \sum F_y=0, \sum M=0$; SFD/BMD equations & peak locations (`dM/dx = V = 0`); Mohr's circle center $C=(\frac{\sigma_x+\sigma_y}{2},0)$, radius $R=\sqrt{(\frac{\sigma_x-\sigma_y}{2})^2+\tau_{xy}^2}$, orientation $\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x-\sigma_y}$ (`40–45%`).
  - Stress/deflection/torsion evaluation with consistent `N`, `mm`, `MPa`, `kN-m` units + stress profile sketch (`25–30%`).
  - Equilibrium/sanity check & boxed final result (`10%`).
- **Common Deductions:** Mixing `kN-m` with `N-mm` (`10^6` factor error -> Tier 3 cap); omitting stress-profile or Mohr's circle labels (`-1.5` to `-2.0`); omitting $2\theta_p$ quadrant check (`-1.0`).

## 2. Structural Analysis (Determinate & Indeterminate)
- **Step Allocation (10M / 15M / 20M):**
  - Degree of static/kinematic indeterminacy ($D_s, D_k$) & modified stiffness check ($\frac{3EI}{4L}$ for far-end pinned/simply supported) (`20%`).
  - Fixed-End Moments (FEMs) with consistent sign convention (clockwise `+` or hogging `-`, stated explicitly) + Distribution Factors ($\sum DF = 1.0$ at every joint) (`25%`).
  - Iterative Moment Distribution / Slope-Deflection / Castigliano table to convergence + carry-over check (`35%`).
  - Final moments verification ($\sum M_{\text{joint}} = 0$), reactions, BMD sketch & boxed answers (`20%`).

## 3. RCC Design (`IS 456:2000` Limit State Method)
- **Mandatory Code Checks for Topper (`9–10/10`, `13.5–15/15`, `18–20/20`):**
  1. Factored load & moment ($1.5\times DL + LL$) or clear given $M_u, V_u$.
  2. Limiting neutral axis $x_{u,\max}/d$: **`0.53`** (Fe 250), **`0.48`** (Fe 415), **`0.46`** (Fe 500) -> $M_{u,\lim} = 0.36 \frac{x_{u,\max}}{d}\left(1 - 0.42\frac{x_{u,\max}}{d}\right) f_{ck} b d^2$ (`0.138 f_ck b d^2` for Fe 415).
  3. Under-reinforced check ($M_u < M_{u,\lim}$ -> singly reinforced; else doubly reinforced) + exact $A_{st}$ quadratic or lever arm + bar detailing (`n` bars of `\phi` mm).
  4. Minimum & Maximum tension steel: $A_{st,\min}/(bd) = 0.85/f_y$ (Cl. 26.5.1.1) and $A_{st,\max} = 0.04 b D$.
  5. **Serviceability & Shear/Bond (Topper Differentiator):** Deflection check via basic $L/d$ (`20` SS, `26` continuous, `7` cantilever) $\times k_t$ (Cl. 23.2.1), shear check $\tau_v$ vs $\tau_c$ (Table 19) & $\tau_{c,\max}$ (Table 20), development length $L_d$ (Cl. 26.2.1), and stress-block/FBD sketch.
- **Deduction Matrix:** Missing serviceability/deflection check or stress-block sketch (`Tier 4 Good`, `-1.5` to `-2.0`); missing $A_{st,\min}$ or using wrong $x_{u,\max}/d$ (`Tier 3` or `Tier 1` Fabrication Guard).

## 4. Structural Steel Design (`IS 800:2007` Limit State)
- **Mandatory Code Checks:**
  1. Partial safety factors: $\gamma_{m0} = 1.10$ (yielding/buckling), $\gamma_{m1} = 1.25$ (ultimate/rupture), $\gamma_{mb} = 1.25$ (bolts).
  2. Tension member checks (Cl. 6): Yielding $T_{dg} = A_g f_y / \gamma_{m0}$, Rupture of critical section $T_{dn} = 0.9 A_{nc} f_u / \gamma_{m1} + \beta A_{go} f_y / \gamma_{m0}$ with exact shear lag $\beta = 1.4 - 0.076(w/t)(f_y/f_u)(b_s/L_c) \in [0.7, \frac{f_u \gamma_{m0}}{f_y \gamma_{m1}}]$, and Block Shear $T_{db} = \min(T_{db1}, T_{db2})$ (Cl. 6.4).
  3. Compression member checks (Cl. 7): Effective length $KL$, slenderness $\lambda = KL/r_{\min} \le 180$ (dead/live), buckling class (`a, b, c, d`), $\chi$ & $f_{cd}$, lacing/battening checks.

## 5. Soil Mechanics & Foundation Engineering
- **Step Allocation:**
  - Phase/permeability/consolidation setup (`20%`): Check $e, S, \gamma'$ (`G=2.65–2.75`), drainage path $d = H/2$ (double drainage) vs $H$ (single drainage).
  - Governing equations (`45%`): Terzaghi bearing capacity ($q_u = c N_c s_c + \gamma D_f N_q + 0.5 \gamma B N_\gamma s_\gamma$; `1.3, 0.4` for square; `1.3, 0.3` for circular), Rankine $K_a = \frac{1-\sin\phi}{1+\sin\phi}$, Consolidation $T_v = \frac{c_v t}{d^2}$.
  - Groundwater / net vs gross / tension-crack checks (`25%`): $q_{nu} = q_u - \gamma D_f$, $q_{ns} = q_{nu}/\text{FOS}$, $q_s = q_{ns} + \gamma D_f$; $R_w$ water table reduction factors; $z_c = \frac{2c}{\gamma\sqrt{K_a}}$.
  - Pressure distribution FBD / soil profile sketch + SI units (`10%`).
