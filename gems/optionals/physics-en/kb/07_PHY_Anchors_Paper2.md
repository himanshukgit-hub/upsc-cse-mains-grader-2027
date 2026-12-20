# 07 — Paper II Step-Marking Anchors (Quantum, Atomic/Molecular, Nuclear & Electronics)

## Exemplar Anchor A — 10M Question (`Quantum Mechanics — 1D Infinite Square Well`)
**Prompt:** *Solve the time-independent Schrödinger equation for a particle of mass $m$ in a 1D infinite potential well ($V=0$ for $0 < x < a$, $V=\infty$ otherwise) to obtain normalized eigenfunctions and energy eigenvalues.* (`10M`)

- **Magic Jump (`4.0 / 10`, Tier 2 — Capped `<= 4.5/10`):** Writes $-\frac{\hbar^2}{2m}\psi'' = E\psi$ and jumps straight to $\psi_n(x) = \sqrt{2/a}\sin(n\pi x/a)$ and $E_n = \frac{n^2\pi^2\hbar^2}{2ma^2}$ without applying $\psi(0)=0, \psi(a)=0$, excluding $n=0$, or computing the normalization integral $\int_0^a \sin^2(n\pi x/a)\,dx = a/2$.
- **Good — Missing Normalization / $n=0$ Check (`7.5 / 10`, Tier 4 — Capped `<= 8.0/10`):** Solves ODE cleanly, applies $\psi(0)=\psi(a)=0$ to get $k = n\pi/a$ and exact $E_n = \frac{n^2\pi^2\hbar^2}{2ma^2}$, **omits explicit normalization integral** (writing $A = \sqrt{2/a}$ without derivation or skipping why $n=0$ gives trivial $\psi \equiv 0$).
- **Topper (`9.5 / 10`):** Sketches potential well + first three $\psi_n$ wavefunctions, sets $k^2 = 2mE/\hbar^2$ ($E > 0$ justified since $V=0$), applies $\psi(0)=0 \implies B=0$ and $\psi(a)=0 \implies \sin(ka)=0 \implies k_n = n\pi/a$ ($n=1,2,3,\dots$; $n=0 \implies \psi\equiv 0$ disallowed; negative $n$ linearly dependent), computes $\int_0^a A^2 \sin^2(n\pi x/a)\,dx = 1 \implies A = \sqrt{2/a}$, checks $[E_n] = \text{J}$, and boxes both $\psi_n(x)$ and $E_n$.

---

## Exemplar Anchor B — 15M Question (`Atomic & Nuclear — SEMF / Alpha-Beta / Zeeman`)
**Prompt:** *Using the Semi-Empirical Mass Formula, derive the atomic number $Z_0$ of the most stable isobar for a given odd mass number $A$, and compute $Z_0$ for $A = 125$ ($a_c = 0.72\text{ MeV}$, $a_a = 23.2\text{ MeV}$).* (`15M`)

- **Fatal Conceptual (`2.5 / 15`, Tier 1 — `Match=Yes`):** Reverses Coulomb sign ($+a_c Z(Z-1)/A^{1/3}$) or treats symmetry term as $(A+2Z)^2/A$, leading to unphysical $Z_0$ outside $1 \le Z \le A$.
- **Mid-Way Arithmetic Slip (`9.0 / 15`, Tier 2/3 — Capped `<= 9.5/15`):** Derives exact formula $Z_0 = \frac{A}{2 + (a_c / 2a_a) A^{2/3}}$ cleanly via $(\partial M/\partial Z)_A = 0$, but miscomputes $125^{2/3} = 25$ (writes $5$ or miscalculates denominator), giving wrong $Z_0$.
- **Topper (`14.5 / 15`):** Writes full Weizsäcker $M(A,Z)$ formula (explaining why pairing $\delta = 0$ for odd $A$), differentiates wrt $Z$ at constant $A$ noting $(m_n - m_H - m_e)c^2 \approx 0.782\text{ MeV}$ (or standard $M \approx Z M_H + N m_n - B/c^2$ form, clearly stating neglect of $(m_n - M_H)c^2$ if used), obtains $Z_0 = \frac{A}{2 + 0.0155\,A^{2/3}} \approx \frac{125}{2 + 0.388} \approx 52.3 \implies Z_0 = 52$ ($^{125}_{52}\text{Te}$, stable!), and boxes answer.

---

## Exemplar Anchor C — 20M Question (`Solid State & Electronics — BJT Voltage-Divider Bias / Kronig–Penney`)
**Prompt:** *Draw a silicon NPN BJT voltage-divider bias circuit ($V_{CC}=12\text{ V}$, $R_1=40\text{ k}\Omega$, $R_2=10\text{ k}\Omega$, $R_C=2\text{ k}\Omega$, $R_E=1\text{ k}\Omega$, $\beta=100$, $V_{BE}=0.7\text{ V}$). Determine the Q-point $(I_{CQ}, V_{CEQ})$ using Thevenin analysis and plot the DC load line.* (`20M`)

- **Good — Missing Circuit/Load-Line or Approx Check (`15.5 / 20`, Tier 4 — Capped `<= 16.5/20`):** Computes $V_{TH} = 2.4\text{ V}$, $R_{TH} = 8\text{ k}\Omega$, $I_B = \frac{2.4-0.7}{8 + 101(1)} = 15.6\ \mu\text{A}$, $I_{CQ} = 1.56\text{ mA}$, $I_E = 1.576\text{ mA}$, $V_{CEQ} = 12 - 1.56(2) - 1.576(1) = 7.30\text{ V}$ accurately, **but omits the schematic circuit diagram OR omits the DC load-line plot ($I_C$-intercept $4\text{ mA}$, $V_{CE}$-intercept $12\text{ V}$)**.
- **Topper (`19.5 / 20`):** Draws full labeled voltage-divider circuit + Thevenin base equivalent, explicitly checks active-region condition ($V_{CEQ} = 7.30\text{ V} > V_{CE,\text{sat}} \approx 0.2\text{ V}$), verifies exact vs approximate voltage-divider validity ($\beta R_E = 100\text{ k}\Omega \ge 10 R_2$), plots DC load line ($I_C = \frac{V_{CC}-V_{CE}}{R_C+R_E}$ with intercepts $(12\text{ V}, 0)$ and $(0, 4\text{ mA})$ and marked Q-point $(7.30\text{ V}, 1.56\text{ mA})$), and boxes final Q-point.
