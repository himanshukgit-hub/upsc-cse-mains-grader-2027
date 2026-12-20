# 03 — Paper I Step-Marking Rubric: Mechanics, Relativity, Optics, EM & Thermal Physics

Every Paper I evaluation MUST begin with **independent verification** of coordinate frames, vector signs, approximations, SI units, and limiting cases before assigning step marks.

## Unit-Wise Step-Marking Breakdown
1. **Classical Mechanics & Special Relativity:**
   - **Lagrangian / Hamiltonian (`20% Setup / 60% Derivation / 20% Conservation & Limits`):** State constraints (holonomic/scleronomic), define generalized coordinates $q_i$, write exact $T$ and $V$ (never forget rotational $\frac{1}{2}I\dot{\theta}^2$ or moving-support terms!), compute $L = T - V$, derive Euler–Lagrange equations cleanly, identify cyclic coordinates / conserved conjugate momenta $p_i = \partial L/\partial \dot{q}_i$, and verify small-angle/classical limits.
   - **Central Force & Non-Inertial Frames:** Sketch effective potential $V_{\text{eff}}(r) = V(r) + \frac{L^2}{2mr^2}$ or rotating-frame FBD; check exact Coriolis sign $-2m(\boldsymbol{\omega}\times \mathbf{v}')$ and centrifugal sign $-m\boldsymbol{\omega}\times(\boldsymbol{\omega}\times \mathbf{r}')$.
   - **Special Relativity:** Define primed/unprimed inertial frames ($S, S'$) explicitly, verify Lorentz factor $\gamma = (1 - v^2/c^2)^{-1/2} \ge 1$, preserve invariant interval $s^2 = c^2t^2 - r^2$ and energy-momentum invariant $E^2 - p^2c^2 = m_0^2c^4$, and check non-relativistic limit $v \ll c$.

2. **Waves & Optics (Interference, Diffraction, Polarization, Lasers):**
   - **Interference & Diffraction (`25% Diagram & Path Diff / 55% Integration or Phasor / 20% Minima-Maxima & Resolving Power`):** Mandatory ray geometry diagram showing path difference ($\Delta = 2\mu t \cos r \pm \lambda/2$ with Stokes reflection phase shift $\pi$!). For diffraction, explicitly separate single-slit envelope $\left(\frac{\sin \alpha}{\alpha}\right)^2$ from $N$-slit interference $\left(\frac{\sin N\beta}{\sin \beta}\right)^2$, and derive **missing orders** ($d/a = m/n$) cleanly.
   - **Lasers & Polarization:** Derive Einstein $A_{21}/B_{21}$ ratio via thermal equilibrium + Planck's law; show Jones/Mueller or $E_x, E_y$ phase shift $\delta = \frac{2\pi}{\lambda}(n_e - n_o)d$ for quarter/half-wave plates.

3. **Electricity, Magnetism & EM Waves:**
   - **Electrostatics / Magnetostatics (`25% Symmetry & Gaussian/Amperian Surface / 55% Integral & Boundary / 20% Limits`):** Explicitly state symmetry & draw Gaussian surface / Amperian loop; check boundary continuity ($\Phi_1 = \Phi_2$, $D_{1\perp} - D_{2\perp} = \sigma_f$, $E_{1\parallel} = E_{2\parallel}$, $B_{1\perp} = B_{2\perp}$, $H_{1\parallel} - H_{2\parallel} = K_f$). For multipole/dipole, state $r \gg d$ binomial expansion explicitly.
   - **Maxwell & Poynting / Waveguides:** Include displacement current $\mu_0\varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}$ cleanly; derive Poynting theorem $\nabla \cdot \mathbf{S} + \frac{\partial u}{\partial t} = -\mathbf{J}\cdot\mathbf{E}$ using $\nabla\cdot(\mathbf{E}\times\mathbf{H}) = \mathbf{H}\cdot(\nabla\times\mathbf{E}) - \mathbf{E}\cdot(\nabla\times\mathbf{H})$; for waveguides, solve Helmholtz equation with conducting wall BCs ($E_{\text{tan}} = 0$) to get cutoff frequency $f_{mn}$.

4. **Thermal & Statistical Physics:**
   - **Thermodynamics:** State reversible/quasi-static assumption; derive Maxwell relations via exact differentials ($dU, dH, dF, dG$); verify Clausius–Clapeyron slope $dP/dT = L/(T\Delta V)$ and Joule–Thomson coefficient $\mu_{JT} = (\partial T/\partial P)_H$.
   - **Statistical Mechanics:** Compute microstates $\Omega$ or canonical partition function $Z = \sum e^{-\beta E_i}$ cleanly (with Gibbs $1/N!$ factor for indistinguishable particles!), derive $F = -k_B T \ln Z$, check thermodynamic limits (Dulong–Petit $3R$, Wien/Rayleigh–Jeans limits of Planck, Bose–Einstein $T < T_c$ condensation, Fermi–Dirac $T \to 0$ step function & $E_F(0)$).

---

## 10 Diagnostic Physics Pitfall Tags
1. `[Fatal Conceptual / Fabricated Law]`
2. `[Unjustified Step / Magic Jump]`
3. `[Omitted Sub-Part]`
4. `[Sign / Dimensional / Arithmetic Slip]`
5. `[Missing Boundary / Approximation Check]`
6. `[Normalization / Continuity Omitted]`
7. `[Wrong Coordinate / Reference Frame]`
8. `[Missing Diagram / FBD / Circuit]`
9. `[Wrong Limit / Conservation Violation]`
10. `[Time-Pressure Truncation]`
