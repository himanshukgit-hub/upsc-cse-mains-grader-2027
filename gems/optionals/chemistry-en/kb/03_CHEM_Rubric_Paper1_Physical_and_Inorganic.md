# 03 — Paper I Rubric: Physical & Inorganic Chemistry (`CHEM-P1`)

## Section-Wise Step-Marking Allocation (`10M / 15M / 20M`)

### 1. Atomic Structure & Quantum Chemistry
- **Full-Marks Step Split (`10M`):** Hamiltonian & boundary conditions (`2M`) -> general solution $\psi_n(x) = A\sin(kx)+B\cos(kx)$ (`2M`) -> quantization $k = n\pi/L$, $E_n = n^2 h^2 / (8mL^2)$ & normalization $A=\sqrt{2/L}$ (`3M`) -> numerical substitution with SI unit check ($h, m_e, \text{J}\to\text{eV}/\text{nm}$) & boxed answer (`3M`).
- **Common Deductions:** Omitting $\psi(0)=\psi(L)=0$ or normalization (`-1.5M`); dropping $10^{-9}\text{ m}$ conversion (`-2.0M`); omitting second numerical sub-part (`<=5.0/10` Guardrail #2).

### 2. Chemical Bonding & Solid State
- **Bonding (`10M/15M`):** MO energy ordering (noting $s$-$p$ mixing crossover between $\text{N}_2$ and $\text{O}_2$), bond order $= \frac{1}{2}(N_b - N_a)$, magnetic character (unpaired $e^-$ in $\pi^*_{2p}$), and Walsh correlation diagram for bent vs linear triatomics.
- **Solid State (`10M`):** Geometric derivation of path difference $2d\sin\theta = n\lambda$ (`3–4M`) -> $d_{hkl} = a/\sqrt{h^2+k^2+l^2}$ (`2M`) -> lattice constant $a$ & packing/density numerical with $\text{\AA}/\text{pm}$ conversion (`4M`). Skipping derivation or $\sqrt{h^2+k^2+l^2}$ caps in Tier 3 (`4.0–6.0/10`).

### 3. Thermodynamics, Statistical Thermo & Phase Equilibria
- **Thermodynamics (`10M/15M`):** Explicit system definition (ideal gas, isothermal $dT=0 \Rightarrow \Delta U = 0$) -> path-independent state functions ($\Delta S_{\text{sys}} = nR\ln(V_2/V_1)$, $\Delta G = -nRT\ln(V_2/V_1)$) vs path-dependent $q, w$ ($w_{\text{rev}} = -nRT\ln(V_2/V_1)$ vs $w_{\text{irr}} = -P_{\text{ext}}\Delta V$) -> $\Delta S_{\text{surr}} = -q_{\text{sys}}/T$ & $\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$ -> unit check ($1\text{ L atm} = 101.325\text{ J}$).
- **Phase Equilibria (`10M`):** Derivation of Clausius-Clapeyron from $\mu_\alpha(T,P) = \mu_\beta(T,P)$ -> $dP/dT = \Delta H_{\text{vap}} / (T\Delta V)$ -> explicit assumptions ($V_g \gg V_l$, ideal vapor $V_g = RT/P$, constant $\Delta H_{\text{vap}}$) -> integrated form $\ln(P_2/P_1) = -(\Delta H_{\text{vap}}/R)(1/T_2 - 1/T_1)$ -> numerical with $\Delta H_{\text{vap}}$ in $\text{J mol}^{-1}$ & $T$ in $\text{K}$.

### 4. Electrochemistry & Chemical Kinetics
- **Electrochemistry (`10M/15M`):** Balanced half-cells & electron count $n$ -> Nernst $E = E^\circ - (RT/nF)\ln Q$ (watch **minus sign**!) -> $\Delta G^\circ = -nFE^\circ = -RT\ln K$ -> Henderson-Hasselbalch $\text{pH} = pK_a + \log([\text{A}^-]/[\text{HA}])$ (watch salt/acid ratio!) -> activity/dilution boundary note.
- **Kinetics (`10M/15M`):** Differential rate law (`-d[A]/dt = k[A]^2` or `-1/2 d[A]/dt`) -> variable separation & definite integration from $[A]_0$ to $[A]_t$ -> half-life $t_{1/2}$ derivation -> SSA ($d[ES]/dt = 0$) for Michaelis-Menten $v = V_{\max}[S]/(K_M + [S])$, limiting cases ($[S] \ll K_M$, $[S] \gg K_M$), Lineweaver-Burk plot & $k_{\text{cat}}/K_M$ units.

### 5. Coordination, Organometallics, f-Block & Bio-Inorganic
- **CFT & MO (`15M`):** $d^n$ count & oxidation state -> $t_{2g}/e_g$ splitting diagram -> strong-field ($\pi$-acceptor $\text{CN}^-$, $\Delta_o > P$) vs weak-field ($\text{H}_2\text{O}$, $\Delta_o < P$) justification -> exact CFSE formula ($-0.4 n_{t2g} + 0.6 n_{eg})\Delta_o + n_{\text{pair}} P$ -> spin-only $\mu_{\text{eff}} = \sqrt{n(n+2)}\text{ BM}$ -> Jahn-Teller distortion (strong in $e_g$ asymmetry e.g. $d^9$, weak in $t_{2g}$ asymmetry e.g. $d^6$ HS).
- **Bio-Inorganic & 18e (`10M/15M`):** Active-site metal, oxidation/spin state, geometry, cooperative Hill/Bohr mechanism or catalytic cycle (Wilkinson/Wacker), and exact 18e valence tally.

---

## Paper I Pitfall Tags
`[Reaction / Formula Fabrication]`, `[Magic Jump / Skipped Steps]`, `[Omitted Sub-Part]`, `[Directive Misread]`, `[Sign / Unit / Arithmetic Slip]`, `[Missing BC / Assumption Check]`, `[Missing Diagram / Splitting Plot]`, `[Wrong Electron / CFSE Count]`, `[Surface Prose / Zero Derivation]`, `[Time-Pressure Truncation]`.
