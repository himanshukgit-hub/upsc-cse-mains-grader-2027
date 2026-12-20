# 03 — Paper I Rubric: Mechanics, SOM, Materials, TOM, Manufacturing & IE/OR

## Step-Marking Weightage for Paper I (`10M / 15M / 20M`)
- **20% Setup & Diagram:** Clean FBD, SFD/BMD, Mohr's circle, gear/cam/mechanism schematic, Merchant force circle, or network/Simplex tableau + assumptions & sign convention.
- **50% Governing Equations & Stepwise Derivation:** Equilibrium, compatibility, stress-strain, energy/Lagrange, Merchant/Taylor, Chvorinov/slab, Simplex/PERT/EOQ/Queuing algebra.
- **20% Numerical Substitution & SI Unit Consistency:** Explicit conversions (`MPa -> N/mm^2`, `rpm -> rad/s`, `mm -> m`, `kJ -> J`).
- **10% Dimensionless/Physical Check & Sub-Part Completion:** Principal angles, factor of safety, stability/criticality, boxed answer.

---

## Topic-Specific Evaluation Rules (`MECH-P1`)

### 1. Mechanics & Strength of Materials (SOM)
- **SFD/BMD & Beams:** Check reaction equilibrium ($\sum F_y=0, \sum M=0$), discontinuity jumps at point loads/moments, zero-shear max-BM location, and Macaulay bracket `<x - a>^n` sign convention.
- **Mohr's Circle & Combined Loading:** Require center $C=(\frac{\sigma_x+\sigma_y}{2}, 0)$, radius $R=\sqrt{(\frac{\sigma_x-\sigma_y}{2})^2+\tau_{xy}^2}$, BOTH $\sigma_1, \sigma_2$ and $2\theta_p$ orientation, and check $\sigma_1+\sigma_2=\sigma_x+\sigma_y$ invariant.
- **Failure Theories:** Clearly state material ductility vs brittleness (Tresca/Von Mises for ductile; Rankine for brittle) and verify equivalent torque $T_e = \sqrt{M^2+T^2}$ vs Von Mises $\sqrt{M^2+0.75T^2}$.
- **Thin Cylinders & Shafts:** State $t/d < 1/20$ assumption; check volumetric strain $\varepsilon_v = 2\varepsilon_h + \varepsilon_l = \frac{pd}{4Et}(5 - 4\nu)$.

### 2. Engineering Materials
- **$\text{Fe}\text{–}\text{Fe}_3\text{C}$ & Heat Treatment:** Require exact temperatures ($727^\circ\text{C}$ eutectoid at $0.77\text{–}0.8\%\text{ C}$, $910^\circ\text{C}$ $A_3$, $1147^\circ\text{C}$ eutectic at $4.3\%\text{ C}$), phase compositions via lever rule, and microstructure-property links (pearlite vs bainite vs martensite).
- **Crystal Defects & Strengthening:** Distinguish point, edge/screw dislocations, Hall-Petch grain refinement, solid-solution, precipitation hardening.

### 3. Theory of Machines & Vibrations
- **Mechanisms & Gears:** Require instantaneous centers / velocity polygon closure; for involute gears check minimum teeth to avoid interference $T_{\min} = \frac{2A_w}{\sqrt{1+\frac{1}{G}(\frac{1}{G}+2)\sin^2\phi}-1}$; for epicyclic trains require tabular method ($+x, +y$ arm fix + rotation).
- **Flywheels & Governors:** Verify $E_{\max}-E_{\min}$ from turning-moment diagram (area loop) and isochronism vs hunting in governors.
- **Balancing & Vibrations:** Require $m r \omega^2$ force + couple polygons (reference plane!) for rotors; primary ($F_p$) vs secondary ($F_s$ at $2\omega$) balancing for inline engines; for 1-DOF/2-DOF vibrations verify EOM, natural frequency $\omega_n = \sqrt{k/m}$ (in `rad/s` AND $f_n$ in `Hz`), damping ratio $\zeta = c/(2\sqrt{km})$, and transmissibility $TR$ vs $\omega/\omega_n > \sqrt{2}$ isolation condition.

### 4. Manufacturing Science
- **Metal Cutting (Merchant):** Require Merchant force circle diagram with $R$, $F_c, F_t$, $F, N$, $F_s, F_n$, shear angle $\phi$, friction angle $\beta$, rake angle $\alpha$, chip thickness ratio $r = t/t_c = \frac{\sin\phi}{\cos(\phi-\alpha)}$, and $2\phi + \beta - \alpha = 90^\circ$ minimum-energy condition.
- **Tool Life & Economics:** Taylor $VT^n=C$ (units consistency: $V$ in m/min, $T$ in min), optimum speed $V_{\text{opt}}$ for min cost vs max production rate.
- **Casting, Welding, Forming & NTM:** Chvorinov solidification time, rolling bite angle $\alpha \le \tan^{-1}\mu$, EDM/ECM/USM mechanism + MRR + surface integrity comparison.

### 5. Industrial Engineering & Operational Research (IE/OR)
- **EOQ / EPQ & Inventory:** Verify holding cost units (`Rs/unit/year`), finite replenishment factor $(1 - D/P)$, total annual cost.
- **PERT/CPM:** Require network diagram, forward pass ($ES, EF$), backward pass ($LS, LF$), total/free slack, critical path, and variance $\sigma^2 = \sum ((t_p-t_o)/6)^2$ for probability $Z$.
- **LPP & Queuing:** Simplex table pivots with $C_j - Z_j$ row; $M/M/1$ stability condition $\rho = \lambda/\mu < 1$, $L_s = \frac{\rho}{1-\rho}$, $L_q = \frac{\rho^2}{1-\rho}$, Little's Law $W_s = L_s/\lambda$.
