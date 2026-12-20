# 06 — Paper I Graded Anchor Exemplars (`CHEM-P1`)

## Anchor 1 (`10M`, Electrochemistry — Tier 1 Fabrication Guard `2.0 / 10`)
- **Question:** Write the Nernst equation for $\text{Zn(s)}|\text{Zn}^{2+}(0.01\text{ M})\parallel \text{Cu}^{2+}(0.1\text{ M})|\text{Cu(s)}$ at $298\text{ K}$ ($E^\circ_{\text{cell}} = +1.10\text{ V}$), compute $E_{\text{cell}}$, and find $\Delta G^\circ$.
- **Weak/Fabricated Script:** Claims $E = E^\circ + \frac{RT}{nF}\ln\left(\frac{[\text{Zn}^{2+}]}{[\text{Cu}^{2+}]}\right) = 1.10 + 0.0591\log(0.1) = 1.041\text{ V}$ (plus sign error AND missing $n=2$ divisor), and writes $\Delta G^\circ = +nFE^\circ = +212.3\text{ kJ mol}^{-1}$.
- **Grading Decision:** `Match = Yes` (addresses the asked galvanic cell & Nernst equation—NEVER `0.0`!). Scored under **Guardrail #3**: `1.0` for identifying cell redox reaction + `1.0` for recognizing Nernst variables, heavily penalized for inverted sign, missing $n=2$, and inverted $\Delta G^\circ$ sign -> **`2.0 / 10` (Tier 1)**.

---

## Anchor 2 (`10M`, Quantum Chemistry — Tier 2 Omitted Sub-Part `5.0 / 10`)
- **Question:** (a) Derive $E_n$ for a particle in a 1D box of length $L$ with boundary conditions. (b) Compute $\Delta E$ (in $\text{eV}$) and photon $\lambda$ (in $\text{nm}$) for $n=1\to 2$ for an electron in a $1.0\text{ nm}$ box.
- **Candidate Script:** Accurately solves $-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} = E\psi$, applies $\psi(0)=\psi(L)=0$ to get $k = n\pi/L$ and $E_n = \frac{n^2 h^2}{8mL^2}$, normalizes $\psi_n = \sqrt{2/L}\sin(n\pi x/L)$, and stops completely without doing Part (b).
- **Grading Decision:** Guardrail #2 (`[Omitted Sub-Part]`, STEM `<=5.0/10`): Part (a) earns full `5.0/5.0`, Part (b) `0.0/5.0` -> **`5.0 / 10`** (NEVER `6.5+`!).

---

## Anchor 3 (`10M`, Buffer Electrochemistry — Tier 3 Late Sign/Ratio Slip `5.5 / 10`)
- **Question:** Calculate pH of a buffer with $0.20\text{ M }\text{CH}_3\text{COOH}$ and $0.10\text{ M }\text{CH}_3\text{COONa}$ ($K_a = 1.8\times 10^{-5}$) and explain the effect of 2-fold dilution.
- **Candidate Script (`~75w`):** States Henderson-Hasselbalch $\text{pH} = pK_a + \log([\text{A}^-]/[\text{HA}])$ and $pK_a = 4.74$, then accidentally plugs $+\log(0.20/0.10) = +0.30$ to report $\text{pH} = 5.04$ (instead of $4.44$), and gives a one-liner that dilution leaves pH unchanged without ionic strength/activity note.
- **Grading Decision:** Guardrail #5 (`[Sign / Unit / Arithmetic Slip]`): Valid formula & $pK_a$ setup (`4.5M`), wrong ratio inversion & thin dilution note (`+1.0M`) -> **`5.5 / 10`** (`<=6.5/10`).

---

## Anchor 4 (`15M`, Coordination Chemistry — Tier 4 Good Rigor `12.0 / 15`)
- **Question:** Apply CFT to explain geometry, CFSE (in $\Delta_o, P$), $\mu_{\text{eff}}$ (spin-only), and Jahn-Teller distortion for $[\text{Fe(CN)}_6]^{4-}$, $[\text{Fe(H}_2\text{O)}_6]^{2+}$, and $[\text{Cu(H}_2\text{O)}_6]^{2+}$.
- **Candidate Script:** Correctly assigns $d^6$ LS ($t_{2g}^6 e_g^0$, $\text{CFSE} = -2.4\Delta_o + 2P$, $\mu = 0\text{ BM}$), $d^6$ HS ($t_{2g}^4 e_g^2$, $\text{CFSE} = -0.4\Delta_o$, $\mu = 4.90\text{ BM}$), and $d^9$ ($t_{2g}^6 e_g^3$, $\text{CFSE} = -0.6\Delta_o$, $\mu = 1.73\text{ BM}$ with strong $z$-out elongation from $e_g$ degeneracy). Misses two Topper elements: (i) $\pi$-acceptor backbonding reason why $\text{CN}^-$ produces large $\Delta_o$, and (ii) weak dynamic J-T distortion in $t_{2g}^4 e_g^2$ ($d^6$ HS).
- **Grading Decision:** Exact core derivations & values missing 2 Topper elements -> **`12.0 / 15` (Tier 4 Good)**.

---

## Anchor 5 (`10M`, Phase Equilibria — Tier 5 Topper Full Rigor `9.5–10.0 / 10`)
- **Question:** Derive the integrated Clausius-Clapeyron equation from phase equilibrium $\mu_l = \mu_g$ and calculate the vapor pressure of water at $363.15\text{ K}$ ($90^\circ\text{C}$) given $P_1 = 101.325\text{ kPa}$ at $373.15\text{ K}$ and $\Delta H_{\text{vap}} = 40.66\text{ kJ mol}^{-1}$.
- **Topper Script:** Derives $dP/dT = \Delta H_{\text{vap}}/(T\Delta V)$ cleanly from $d\mu_l = d\mu_g$, explicitly lists all 3 assumptions ($V_g \gg V_l$, ideal vapor $V_g = RT/P$, constant $\Delta H_{\text{vap}}$ over $363\text{–}373\text{ K}$), converts $\Delta H_{\text{vap}} = 40660\text{ J mol}^{-1}$, uses $R = 8.314\text{ J K}^{-1}\text{mol}^{-1}$, evaluates $\ln(P_2/101.325) = -(40660/8.314)(1/363.15 - 1/373.15) = -0.36095$, and boxes $P_2 = 70.62\text{ kPa}$ ($0.697\text{ atm}$).
- **Grading Decision:** Zero errors, explicit assumptions, verified units -> **`9.5–10.0 / 10` (Tier 5 Topper)**.
