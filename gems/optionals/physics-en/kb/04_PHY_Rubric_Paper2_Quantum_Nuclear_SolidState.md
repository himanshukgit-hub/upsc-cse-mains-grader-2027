# 04 — Paper II Step-Marking Rubric: Quantum, Atomic/Molecular, Nuclear & Solid State/Electronics

Every Paper II evaluation MUST verify operator algebra, wavefunction boundary conditions & normalization, quantum number conservation, crystal geometry, and circuit/logic conventions before assigning step marks.

## Unit-Wise Step-Marking Breakdown
1. **Quantum Mechanics (1D Wells/Barriers, Harmonic Oscillator, Hydrogen Atom, Perturbation):**
   - **Boundary & Normalization Rigor (`25%`):** Explicitly enforce $\psi$ finite everywhere (discard diverging $e^{+\kappa x}$ in barrier/outside well!), continuity of $\psi$ and $\psi'$ at finite potential steps (note $\psi'$ jumps at $\delta$-potential!), and normalization $\int |\psi|^2 d\tau = 1$ (e.g., $\sqrt{2/a}$ for infinite well).
   - **Operator & Spectrum (`55%`):** Use $[x, p_x] = i\hbar$, ladder operators $a, a^\dagger$ ($[a, a^\dagger] = 1$, $H = \hbar\omega(a^\dagger a + 1/2)$) or Frobenius series termination for Hermite/Laguerre polynomials; for Hydrogen, show radial/angular separation, $n \ge l+1$, and $n^2$ degeneracy (excluding spin).
   - **Perturbation / WKB (`20%`):** State non-degenerate $E_n^{(1)} = \langle \psi_n^{(0)} | H' | \psi_n^{(0)} \rangle$ vs degenerate secular determinant $\det(H'_{ij} - E^{(1)}\delta_{ij}) = 0$, plus applicability criterion $|H'_{mn}| \ll |E_m^{(0)} - E_n^{(0)}|$.

2. **Atomic & Molecular Physics:**
   - **Coupling & Zeeman (`30% Setup / 50% Selection Rules & Splitting / 20% Diagram`):** Distinguish weak-field Zeeman ($g_J \mu_B B m_J$, Landé $g_J = 1 + \frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$) from strong-field Paschen–Back ($\mu_B B(m_L + 2m_S)$); apply exact dipole selection rules ($\Delta l = \pm 1, \Delta J = 0, \pm 1$ with $0 \not\to 0$, $\Delta M_J = 0, \pm 1$).
   - **Molecular Spectra & Raman:** State rigid-rotator energy $E_J = h B c J(J+1)$ ($\Delta J = \pm 1 \implies \Delta \tilde{\nu} = 2B$ spacing), vibrational-rotational P/R branches, Franck–Condon vertical transitions, and Raman rotational selection rule $\Delta J = 0, \pm 2$ (Stokes $\tilde{\nu}_0 - \Delta\tilde{\nu}$ vs anti-Stokes $\tilde{\nu}_0 + \Delta\tilde{\nu}$).

3. **Nuclear & Particle Physics:**
   - **SEMF & Stability (`25% Formula / 50% Minimizing Z or Q-value / 25% Physical Interpretation`):** Write all 5 Weizsäcker terms ($a_v A - a_s A^{2/3} - a_c \frac{Z(Z-1)}{A^{1/3}} - a_a \frac{(A-2Z)^2}{A} \pm \delta(A,Z)$) with correct signs; set $(\partial M/\partial Z)_A = 0$ for beta-stability line; check exact mass-defect $Q = [\sum M_{\text{initial}} - \sum M_{\text{final}}]c^2$ (atomic vs nuclear masses for $\beta^+$ threshold $2m_e c^2 = 1.022\text{ MeV}$!).
   - **Shell Model & Decay:** State spin-orbit splitting (inverted $j = l + 1/2$ lower than $j = l - 1/2$) yielding magic numbers `2, 8, 20, 28, 50, 82, 126`; for $\alpha$-decay check Gamow factor $T \propto e^{-2G}$; for $\beta$-decay state neutrino hypothesis & parity violation (Wu experiment).
   - **Particle Physics:** Verify conservation of $Q, B, L_e, L_\mu, L_\tau, I_3, S$ at vertices (strong conserves $I, S$; weak can violate $P, C, S, I$ by $|\Delta S|=1$); check quark content ($p = uud, n = udd, \pi^+ = u\bar{d}, K^+ = u\bar{s}$).

4. **Solid State Physics & Electronics:**
   - **Crystal / Band / Superconductivity (`30% Model & Geometry / 50% Derivation / 20% Plot & Limits`):** Reciprocal lattice vectors $\mathbf{b}_i = 2\pi(\mathbf{a}_j \times \mathbf{a}_k)/(\mathbf{a}_1\cdot(\mathbf{a}_2\times\mathbf{a}_3))$; Bragg $2d\sin\theta = n\lambda$ with structure factor $S_{hkl}$ extinctions (BCC $h+k+l$ even, FCC all even/odd); Debye $C_V \propto T^3$ at $T \ll \Theta_D$; Kronig–Penney $\frac{P\sin\alpha a}{\alpha a} + \cos\alpha a = \cos ka$ showing allowed/forbidden bands; London penetration depth $\lambda_L$ & Meissner $B = 0$ inside Type I.
   - **Electronics & Digital Logic (`25% Circuit & Assumptions / 55% KVL-KCL or K-Map / 20% Check`):**
     - **BJT / FET:** Draw circuit + DC load line ($V_{CE} = V_{CC} - I_C R_C$); state active-region assumptions ($V_{BE} \approx 0.7\text{ V}$ Si, $I_C = \beta I_B$, $I_B \ll I_C$ when using voltage-divider approx); compute Q-point $(I_{CQ}, V_{CEQ})$ & stability factor $S$.
     - **Op-Amp:** Explicitly state **ideal Op-Amp assumptions** ($A_{OL} \to \infty$, $R_{in} \to \infty \implies i_+ = i_- = 0$, negative feedback $\implies$ virtual short $v_+ = v_-$) BEFORE writing nodal KCL!
     - **Digital:** Verify truth table / K-map groupings (powers of 2, wrap-around, don't-cares), SOP/POS minimal expression, and flip-flop excitation table.
