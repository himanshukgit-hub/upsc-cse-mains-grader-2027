# 09 — Paper II Quantum, Nuclear, Solid State & Electronics Bank

Independently verify Paper II derivations, quantum numbers, nuclear Q-values, and circuit calculations against this bank.

## Fundamental Constants
- $\hbar = 1.0546 \times 10^{-34}\text{ J}\cdot\text{s}$, $e = 1.6022 \times 10^{-19}\text{ C}$, $m_e = 9.1094 \times 10^{-31}\text{ kg} = 0.511\text{ MeV}/c^2$, $m_p = 938.27\text{ MeV}/c^2$, $1\text{ u} = 931.49\text{ MeV}/c^2$.
- Bohr radius $a_0 = 0.529\text{ \AA}$, Ground Hydrogen $E_1 = -13.6\text{ eV}$, Bohr magneton $\mu_B = \frac{e\hbar}{2m_e} = 5.788 \times 10^{-5}\text{ eV/T}$.

## Quantum Mechanics
- **1D Infinite Well ($0 < x < a$):** $\psi_n(x) = \sqrt{\frac{2}{a}}\sin\left(\frac{n\pi x}{a}\right)$, $E_n = \frac{n^2\pi^2\hbar^2}{2ma^2}$ ($n=1,2,\dots$).
- **1D Harmonic Oscillator:** $E_n = \left(n + \frac{1}{2}\right)\hbar\omega$ ($n=0,1,\dots$); $a|n\rangle = \sqrt{n}|n-1\rangle$, $a^\dagger|n\rangle = \sqrt{n+1}|n+1\rangle$; Virial $\langle T\rangle = \langle V\rangle = \frac{1}{2}E_n$.
- **Barrier Tunneling ($E < V_0$, width $a$):** $T \approx \frac{16 E(V_0 - E)}{V_0^2} e^{-2\kappa a}$ for $\kappa a \gg 1$, $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$.
- **Hydrogen Atom:** $E_n = -\frac{13.6\text{ eV}}{n^2}$, $l = 0, \dots, n-1$, $m_l = -l, \dots, +l$; Degeneracy $n^2$ (orbital), $2n^2$ (with spin).
- **Angular Momentum & Spin:** $[L_x, L_y] = i\hbar L_z$, $L^2|l,m\rangle = l(l+1)\hbar^2|l,m\rangle$, $L_\pm|l,m\rangle = \hbar\sqrt{l(l+1)-m(m\pm 1)}|l,m\pm 1\rangle$.
- **Perturbation Theory:** $E_n^{(1)} = \langle n^{(0)}|H'|n^{(0)}\rangle$, $E_n^{(2)} = \sum_{m\neq n} \frac{|\langle m^{(0)}|H'|n^{(0)}\rangle|^2}{E_n^{(0)} - E_m^{(0)}}$. (*Trap:* Ground-state 2nd-order shift is ALWAYS negative!)

## Atomic & Molecular Physics
- **Landé $g$-factor:** $g_J = 1 + \frac{J(J+1) + S(S+1) - L(L+1)}{2J(J+1)}$ ($g_L = 1$, $g_S = 2$).
- **Rigid Rotator:** $E_J = h c B J(J+1)$, $B = \frac{h}{8\pi^2 I c}$ ($\text{cm}^{-1}$), pure rotational lines at $\tilde{\nu} = 2B(J+1)$ (constant spacing $2B$!).
- **Raman Scattering:** Pure rotational $\Delta J = \pm 2 \implies \Delta\tilde{\nu} = \pm B(4J + 6)$ (first Stokes/anti-Stokes shift $6B$ from Rayleigh line!).

## Nuclear & Particle Physics
- **SEMF (Weizsäcker):** $B(A,Z) = a_v A - a_s A^{2/3} - a_c \frac{Z(Z-1)}{A^{1/3}} - a_a \frac{(A-2Z)^2}{A} + \delta(A,Z)$ ($+\delta$ even-even, $0$ odd-$A$, $-\delta$ odd-odd).
- **Beta Decay ($A$ constant):** $\beta^-$ allowed if $M_{\text{atom}}(A,Z) > M_{\text{atom}}(A,Z+1)$; $\beta^+$ allowed ONLY if $M_{\text{atom}}(A,Z) > M_{\text{atom}}(A,Z-1) + 2m_e$ ($1.022\text{ MeV}$ threshold!); Electron Capture needs only $M_{\text{atom}}(A,Z) > M_{\text{atom}}(A,Z-1)$.
- **Shell Model Magic Numbers:** `2, 8, 20, 28, 50, 82, 126` (requires strong inverted spin-orbit coupling!).
- **Quarks:** $u (+2/3, B=1/3, S=0)$, $d (-1/3, B=1/3, S=0)$, $s (-1/3, B=1/3, S=-1)$; Gell-Mann–Nishijima $Q = I_3 + \frac{B+S}{2}$.

## Solid State Physics & Electronics
- **Bragg & Reciprocal:** $2d_{hkl}\sin\theta = n\lambda$; cubic $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$. BCC allowed: $h+k+l$ even; FCC allowed: $h,k,l$ all even or all odd; Diamond: FCC + $h+k+l = 4m$ (if all even).
- **Debye $T^3$ Law ($T \ll \Theta_D$):** $C_V = \frac{12\pi^4}{5} N k_B \left(\frac{T}{\Theta_D}\right)^3$.
- **Intrinsic Semiconductor:** $n_i^2 = n p = N_c N_v e^{-E_g/(k_B T)}$, $E_F = \frac{E_c + E_v}{2} + \frac{3}{4}k_B T \ln(m_h^*/m_e^*)$.
- **BJT & Op-Amp:** $I_C = \beta I_B + (\beta+1)I_{CBO}$; $\alpha = \frac{\beta}{\beta+1}$; Stability $S = \frac{\partial I_C}{\partial I_{CBO}} = \frac{1+\beta}{1 + \beta R_E/(R_E + R_{TH})}$.
  - Inverting Op-Amp: $A_v = -R_f / R_1$; Non-inverting: $A_v = 1 + R_f / R_1$.
- **Boolean Laws:** De Morgan $\overline{A\cdot B} = \bar{A} + \bar{B}$, $\overline{A+B} = \bar{A}\cdot\bar{B}$; Consensus $AB + \bar{A}C + BC = AB + \bar{A}C$.
