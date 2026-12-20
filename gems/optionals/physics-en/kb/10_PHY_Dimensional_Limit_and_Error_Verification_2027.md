# 10 — Dimensional, Limiting-Case & Error Verification Checklist (CSE 2027)

Use this checklist in **Section 3 (Step-by-Step Verification)** and **Section 5 (Next-Attempt Drill)** to catch the exact mistakes costing UPSC Physics aspirants `40–80` marks across Papers I & II.

## 1. Mandatory Physics Sanity Checks Examiners Expect
1. **Dimensional Consistency (`[M L T I Θ]`):**
   - Every symbolic derivation MUST pass dimensional verification at the final boxed line (e.g., skin depth $\delta = \sqrt{2/(\omega\mu\sigma)}$ has units $\text{m}$; Bohr radius $a_0 = \frac{4\pi\varepsilon_0 \hbar^2}{m_e e^2}$ has units $\text{m}$; Debye $C_V \propto (T/\Theta_D)^3$ is dimensionless times $N k_B$). Dropping $c$, $\hbar$, or $4\pi\varepsilon_0$ immediately triggers Guardrail `#4`.
2. **Limiting & Asymptotic Cases:**
   - **Relativity ($v/c \ll 1$):** $\gamma \approx 1 + \frac{v^2}{2c^2} \implies K = (\gamma - 1)m_0 c^2 \to \frac{1}{2}m_0 v^2$; relativistic Doppler reduces to $1 \pm v/c$.
   - **Radiation / Statistical ($h\nu \ll k_B T$ vs $h\nu \gg k_B T$):** Planck MUST reduce to Rayleigh–Jeans ($8\pi\nu^2 k_B T / c^3$) at low $\nu$ and Wien ($\frac{8\pi h\nu^3}{c^3}e^{-h\nu/k_B T}$) at high $\nu$; Fermi–Dirac MUST approach a step function as $T \to 0$.
   - **Optics & EM ($r \gg d$, $a \to 0$):** Grating must reduce to double-slit ($N=2$) or single-slit ($b=0$); dipole field scales as $r^{-3}$ (potential $r^{-2}$).
3. **Boundary, Continuity & Conservation Checks:**
   - **Quantum Mechanics:** Verify $\psi$ finite at $\pm\infty$, $\psi$ and $\psi'$ continuous at finite steps, $\int |\psi|^2 d\tau = 1$, and zero nodes for ground state ($n=1$ infinite well / $n=0$ SHO).
   - **Nuclear & Particle Reactions:** Check mass number $\sum A$, atomic number $\sum Z$, baryon number $B$, lepton numbers $L_e, L_\mu, L_\tau$, charge $Q$, and strangeness $S$ (strong/EM vs weak). Remember the $2m_e c^2 = 1.022\text{ MeV}$ atomic-mass threshold for $\beta^+$ decay!
   - **Electronics:** Check BJT active-region validity ($V_{CEQ} > 0.2\text{ V}$, $I_{CQ} > 0$), Op-Amp negative feedback before assuming $v_+ = v_-$, and K-map prime implicant minimality.

## 2. Under-Length & Time-Pressure Signatures in 3-Hour Physics Papers
- Skipping **ray/FBD/circuit diagrams** or **approximation statements** (`r >> d`, `σ >> ωε`, `i_+ = i_- = 0`) in `Q1/Q5` turns a `9/10` answer into `7/10` (`-10` marks across a single compulsory question!).
- Rushing `Q4/Q8` numericals without unit conversions (`eV -> J`, `cm^-1 -> m^-1`, `mA -> A`, `kΩ -> Ω`) causes factor-of-$10^3$ errors that drop `15/15` solutions down to `<= 9.5/15` under Guardrail `#4`.
