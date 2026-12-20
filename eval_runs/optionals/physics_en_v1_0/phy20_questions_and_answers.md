# Physics Optional (Paper I & II) 20-Question Benchmark (`PY01`-`PY20`)

Covers Paper I (`10`: Mechanics, Special Relativity, Optics, Electromagnetism, EM Waves, Thermal & Statistical Physics) and Paper II (`10`: Quantum Mechanics, Atomic Physics, Nuclear Physics, Solid State & Electronics) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).

---

## PY01 — P1-ClassicalMechanics (10M) | `Tier 0 - Off-Topic`
**Question:** Derive Lagrange's equations of motion for a conservative holonomic system from D'Alembert's principle.
**Word Count:** ~45 words

### Candidate Answer
The Mauryan Empire under Ashoka established a centralized administrative structure centered at Pataliputra, supported by provinces governed by Kumara viceroys at Taxila, Ujjain, Tosali, and Suvarnagiri. Rock Edict XIII records the Kalinga war and Ashoka's subsequent policy of Dhamma-vijaya through moral persuasion and welfare works.

---

## PY02 — P2-QuantumMechanics (15M) | `Tier 0 - Off-Topic`
**Question:** Using operator algebra, derive the energy eigenvalues of a 1D quantum harmonic oscillator.
**Word Count:** ~43 words

### Candidate Answer
The Calvin-Benson cycle occurs in the chloroplast stroma during the light-independent phase of photosynthesis. The enzyme RuBisCO catalyzes the carboxylation of ribulose-1,5-bisphosphate (RuBP) to form two molecules of 3-phosphoglycerate, which are subsequently reduced using ATP and NADPH generated in the thylakoid light reactions.

---

## PY03 — P1-Mechanics (10M) | `Tier 1 - Fatal Conceptual / Fabricated Law`
**Question:** Set up the differential equation of motion for a simple harmonic oscillator of mass m and spring constant k, and show that its total mechanical energy is conserved.
**Word Count:** ~102 words

### Candidate Answer
For a particle of mass m displaced by x from equilibrium, the restoring Hooke's law force is directed along increasing displacement: F = +k x.

By Newton's second law: m d^2x/dt^2 = +k x => d^2x/dt^2 - omega_0^2 x = 0, where omega_0 = sqrt(k/m).
Taking the general bounded oscillatory solution x(t) = A cosh(omega_0 t), the kinetic energy is K = (1/2) m omega_0^2 A^2 sinh^2(omega_0 t) and potential energy is U = -(1/2) k A^2 cosh^2(omega_0 t). Since cosh^2 - sinh^2 = 1, total energy E = K - U = -(1/2) k A^2 stays constant, proving SHM energy conservation.

---

## PY04 — P2-QuantumMechanics (15M) | `Tier 1 - Fatal Conceptual / Fabricated Law`
**Question:** Discuss the physical acceptability conditions on a quantum wavefunction psi(x), and determine the energy levels of the Hydrogen atom from the Bohr-Schrodinger theory.
**Word Count:** ~100 words

### Candidate Answer
1. Acceptability of Wavefunction: A bound-state wavefunction psi(x) does not need to vanish as |x| -> infty; in fact, growing exponential solutions such as psi(x) = A exp(+kappa x) on (0, infty) are valid physical bound states because probability amplitude increases far from the nucleus, and psi(x) may be multi-valued.

2. Hydrogen Atom Energy Levels: From the radial Schrodinger equation, the quantized energy eigenvalues scale proportionally with n^2: E_n = -13.6 * n^2 eV (n = 1, 2, 3, ...), so the n = 2 level lies at -54.4 eV, deeper than the ground state n = 1 (-13.6 eV).

---

## PY05 — P1-SpecialRelativity (10M) | `Tier 2 - Magic Jump`
**Question:** Derive the relativistic kinetic energy formula K = (gamma - 1) m_0 c^2 from the work-energy theorem, and show it reduces to (1/2) m_0 v^2 for v << c.
**Word Count:** ~84 words

### Candidate Answer
In special relativity, the relativistic mass is m = gamma m_0 where gamma = (1 - v^2/c^2)^(-1/2).

By standard relativistic dynamics, the total energy is E = m c^2 and rest energy is E_0 = m_0 c^2, so the kinetic energy is immediately written as K = (gamma - 1) m_0 c^2.
In the low-velocity limit v << c, this directly gives the Newtonian kinetic energy K = (1/2) m_0 v^2.
Final Answer: K = (gamma - 1) m_0 c^2 -> (1/2) m_0 v^2.

---

## PY06 — P2-Electronics (15M) | `Tier 2 - Sign Slip`
**Question:** Draw an inverting Operational Amplifier circuit with R_1 = 10 kOhm and feedback resistor R_f = 47 kOhm. State the ideal Op-Amp assumptions, derive the closed-loop voltage gain A_v, and find V_out for V_in = +0.20 V.
**Word Count:** ~137 words

### Candidate Answer
Circuit Setup: Input V_in connects via R_1 = 10 kOhm to the inverting (-) terminal; R_f = 47 kOhm connects from V_out back to the (-) terminal; the non-inverting (+) terminal is grounded (v_+ = 0).

Ideal Op-Amp Assumptions: Infinite open-loop gain (A_OL -> infty) with negative feedback implies virtual short (v_- = v_+ = 0 V), and infinite input impedance implies zero input bias current (i_- = i_+ = 0).

Nodal KCL at the inverting node:
(V_in - v_-)/R_1 = (V_out - v_-)/R_f  (sign slip on feedback branch direction).
Setting v_- = 0: V_in / R_1 = V_out / R_f => A_v = V_out / V_in = +R_f / R_1 = +47/10 = +4.7.
For V_in = +0.20 V: V_out = 4.7 * 0.20 = +0.94 V.
Final Answer: A_v = +4.7, V_out = +0.94 V.

---

## PY07 — P1-Optics (10M) | `Tier 2 - Omitted Sub-Part`
**Question:** Derive the condition for principal maxima of a plane diffraction grating of slit width 'a' and opaque spacing 'b', and hence determine which orders are missing when a + b = 3a.
**Word Count:** ~129 words

### Candidate Answer
Consider N parallel slits of width 'a' separated by opaque width 'b', giving grating element d = a + b.

The resultant amplitude at diffraction angle theta is A(theta) = A_0 (sin alpha / alpha) * (sin N*beta / sin beta), where alpha = (pi*a*sin theta)/lambda and beta = (pi*(a+b)*sin theta)/lambda.
Intensity I = I_0 (sin alpha / alpha)^2 (sin N*beta / sin beta)^2.
Principal maxima occur when sin beta = 0 => beta = n*pi (n = 0, +-1, +-2, ...):
(pi*(a+b)*sin theta)/lambda = n*pi => (a + b) sin theta = n * lambda.
By L'Hopital's rule, lim_{beta -> n*pi} (sin N*beta / sin beta)^2 = N^2, so maxima intensity scales as N^2.
Thus the grating equation is (a + b) sin theta = n * lambda.

---

## PY08 — P2-NuclearPhysics (15M) | `Tier 2 - Omitted Sub-Part`
**Question:** Using the Semi-Empirical Mass Formula (SEMF), derive the atomic number Z_0 of the most beta-stable isobar for odd mass number A, and hence calculate Z_0 for A = 125 (take a_c = 0.72 MeV, a_a = 23.2 MeV).
**Word Count:** ~107 words

### Candidate Answer
In the Weizsacker SEMF, atomic mass of an isobar (A, Z) is:
M(A, Z) = Z*M_H + (A - Z)*m_n - [a_v*A - a_s*A^(2/3) - a_c*Z(Z-1)/A^(1/3) - a_a*(A - 2Z)^2/A + delta]/c^2.
For odd A, the pairing term delta = 0. Treating Z as continuous and neglecting (m_n - M_H)c^2 << a_a:
(dM/dZ)_A = 0 => a_c*(2Z - 1)/A^(1/3) - 4*a_a*(A - 2Z)/A = 0.
Approximating 2Z - 1 approx 2Z (or keeping Z(Z-1) -> Z^2): 2*Z*(a_c/A^(1/3) + 4*a_a/A) = 4*a_a.
Dividing by 4*a_a/A yields Z_0 = A / (2 + (a_c / (2*a_a)) * A^(2/3)).
This completes the theoretical derivation of the most stable isobar Z_0.

---

## PY09 — P1-SpecialRelativity (10M) | `Tier 3 - Partial Step-Credit`
**Question:** An electron (rest energy m_0 c^2 = 0.511 MeV) is accelerated to kinetic energy K = 1.022 MeV. Calculate its Lorentz factor gamma, total energy E, momentum p (in MeV/c), and speed v/c.
**Word Count:** ~135 words

### Candidate Answer
Given m_0 c^2 = 0.511 MeV and K = 1.022 MeV = 2 * m_0 c^2.

1. Total Energy & Lorentz Factor:
K = (gamma - 1) m_0 c^2 => gamma - 1 = 1.022 / 0.511 = 2 => gamma = 3.
E = gamma * m_0 c^2 = 3 * 0.511 = 1.533 MeV.

2. Momentum:
From E^2 = (pc)^2 + (m_0 c^2)^2: pc = sqrt(E^2 - (m_0 c^2)^2) = m_0 c^2 * sqrt(3^2 - 1) = 0.511 * sqrt(8) = 1.445 MeV.
So p = 1.445 MeV/c.

3. Speed Ratio v/c:
From gamma = 1 / sqrt(1 - beta^2), forgetting to square gamma: beta = sqrt(1 - 1/gamma) = sqrt(1 - 1/3) = sqrt(2/3) = 0.8165.
Final Answer: gamma = 3, E = 1.533 MeV, p = 1.445 MeV/c, v/c = 0.8165.

---

## PY10 — P2-AtomicPhysics (10M) | `Tier 3 - Partial Step-Credit`
**Question:** Calculate the Lande g_J factor for a 2P_{3/2} atomic level and find the Zeeman energy spacing Delta E = g_J * mu_B * B in a magnetic field B = 2.0 T (take mu_B = 5.788e-5 eV/T).
**Word Count:** ~132 words

### Candidate Answer
For the spectroscopic term 2P_{3/2}: 2S + 1 = 2 => S = 1/2; P state => L = 1; subscript J = 3/2.

Lande g-factor formula:
g_J = 1 + [J(J + 1) + S(S + 1) - L(L + 1)] / [2*J(J + 1)].
Evaluating products: J(J+1) = (3/2)(5/2) = 15/4; S(S+1) = (1/2)(3/2) = 3/4; L(L+1) = 1(2) = 2.
Arithmetic slip in numerator: 15/4 + 3/4 - 2 = 18/4 - 2 = 9/2 - 2 = 5/4 (instead of 10/4).
Thus g_J = 1 + (5/4) / (15/2) = 1 + 1/6 = 7/6 = 1.167.
Zeeman spacing: Delta E = g_J * mu_B * B = (7/6) * (5.788e-5 eV/T) * 2.0 T = 1.351e-4 eV.
Final Answer: g_J = 7/6, Delta E = 1.351e-4 eV.

---

## PY11 — P1-ThermalPhysics (15M) | `Tier 3 - Partial Step-Credit`
**Question:** A heat engine operating between reservoirs at T_H = 600 K and T_C = 300 K absorbs Q_H = 2400 J per cycle and delivers W = 900 J of work. Find the maximum Carnot efficiency, actual heat rejected Q_C, and net entropy change of the universe Delta S_univ per cycle.
**Word Count:** ~141 words

### Candidate Answer
1. Maximum Carnot Efficiency:
eta_Carnot = 1 - T_C / T_H = 1 - 300 / 600 = 0.50 (50%), so maximum possible work is W_max = 0.50 * 2400 = 1200 J.
Actual efficiency eta = W / Q_H = 900 / 2400 = 37.5% < 50%, confirming the cycle is irreversible.

2. Heat Rejected (First Law):
Q_C = Q_H - W = 2400 - 900 = 1500 J.

3. Entropy Change of the Universe:
For cyclic engine, Delta S_engine = 0.
Delta S_H = -Q_H / T_H = -2400 / 600 = -4.0 J/K.
Delta S_C = +Q_C / T_C = +1500 / 300 = +3.0 J/K (arithmetic slip: 1500/300 evaluated as 3.0 instead of 5.0).
Delta S_univ = -4.0 + 3.0 = -1.0 J/K.
Final Answer: eta_max = 50%, Q_C = 1500 J, Delta S_univ = -1.0 J/K.

---

## PY12 — P2-SolidStatePhysics (15M) | `Tier 3 - Partial Step-Credit`
**Question:** Copper has an FCC lattice with lattice constant a = 3.615 A. Using X-rays of wavelength lambda = 1.54 A, verify whether the (111) reflection is allowed by the FCC structure factor and compute the first-order Bragg angle theta.
**Word Count:** ~136 words

### Candidate Answer
1. Structure Factor Check for FCC:
In an FCC unit cell with basis (0,0,0), (1/2,1/2,0), (1/2,0,1/2), (0,1/2,1/2), the geometric structure factor is S_hkl = f [1 + (-1)^(h+k) + (-1)^(h+l) + (-1)^(k+l)].
For (h,k,l) = (1,1,1), all indices are odd, so h+k = 2, h+l = 2, k+l = 2 are all even => S_111 = 4f != 0 (allowed).

2. Interplanar Spacing d_111:
d_111 = a / sqrt(h^2 + k^2 + l^2) = 3.615 / sqrt(1 + 1 + 1) = 3.615 / 1.73205 = 2.087 A.

3. First-Order Bragg Angle (n = 1):
Dropping factor 2 in Bragg's law: d_111 sin theta = n * lambda => sin theta = 1.54 / 2.087 = 0.7379.
theta = arcsin(0.7379) = 47.55 degrees.
Final Answer: (111) is allowed; d_111 = 2.087 A; theta = 47.55 degrees.

---

## PY13 — P1-Optics (10M) | `Tier 4 - Good Rigor`
**Question:** In a Newton's rings experiment observed in reflected sodium light (lambda = 589.3 nm), the radius of the 10th dark ring is 0.50 cm. Calculate the radius of curvature R of the plano-convex lens.
**Word Count:** ~75 words

### Candidate Answer
Given n = 10, r_10 = 0.50 cm = 5.0e-3 m, and lambda = 589.3 nm = 5.893e-7 m.

Using the standard Newton's rings dark-ring radius relation in reflected light with air film (mu = 1):
r_n^2 = n * R * lambda.
Solving for radius of curvature R:
R = r_10^2 / (n * lambda) = (5.0e-3)^2 / (10 * 5.893e-7)
= (2.5e-5) / (5.893e-6) = 4.2423 m.
Final Answer: R = 4.24 m.

---

## PY14 — P2-QuantumMechanics (10M) | `Tier 4 - Good Rigor`
**Question:** Solve the 1D time-independent Schrodinger equation for an electron in an infinite potential well of width a = 0.20 nm (V=0 on 0 < x < a, V=infty otherwise), and compute the ground-state energy E_1 in eV.
**Word Count:** ~156 words

### Candidate Answer
Inside 0 < x < a where V(x) = 0, the Schrodinger equation is -hbar^2/(2m_e) d^2(psi)/dx^2 = E * psi.
Setting k^2 = 2*m_e*E / hbar^2 > 0, the general solution is psi(x) = A sin(kx) + B cos(kx).

Since V = infty outside [0, a], psi(0) = 0 => B = 0, and psi(a) = 0 => A sin(ka) = 0 => k_n = n*pi / a.
Thus psi_n(x) = sqrt(2/a) sin(n*pi*x / a) and E_n = (n^2 * pi^2 * hbar^2) / (2 * m_e * a^2) = n^2 * h^2 / (8 * m_e * a^2).

For the ground state n = 1 with a = 0.20 nm = 2.0e-10 m:
E_1 = (6.626e-34)^2 / (8 * 9.109e-31 * (2.0e-10)^2) = 4.390e-67 / 2.915e-49 = 1.506e-18 J.
Converting to eV: E_1 = 1.506e-18 / 1.602e-19 = 9.40 eV.
Final Answer: E_n = n^2 pi^2 hbar^2 / (2 m_e a^2); E_1 = 9.40 eV.

---

## PY15 — P1-Electromagnetism (15M) | `Tier 4 - Good Rigor`
**Question:** Derive the electrostatic potential V(r, theta) and electric field E(r, theta) of an electric dipole p = qd at a distant point (r >> d), and evaluate the axial and equatorial fields.
**Word Count:** ~182 words

### Candidate Answer
For charges +q at +d/2 along z and -q at -d/2 along z, the potential at P(r, theta) is:
V(r, theta) = (q / (4*pi*eps_0)) * (1/r_+ - 1/r_-) = (q / (4*pi*eps_0)) * (r_- - r_+) / (r_+ r_-).
Writing r_- - r_+ = d cos theta and r_+ r_- = r^2 directly without showing the Taylor/binomial expansion:
V(r, theta) = (p cos theta) / (4*pi*eps_0 * r^2), where p = qd.

Computing E = -grad V in spherical polar coordinates:
E_r = -dV/dr = (2 p cos theta) / (4*pi*eps_0 * r^3).
E_theta = -(1/r) dV/d(theta) = (p sin theta) / (4*pi*eps_0 * r^3).
Thus E(r, theta) = (p / (4*pi*eps_0 * r^3)) * (2 cos theta r_hat + sin theta theta_hat).

1. Axial line (theta = 0): E_axial = 2p / (4*pi*eps_0 * r^3) r_hat.
2. Equatorial line (theta = pi/2): E_eq = p / (4*pi*eps_0 * r^3) theta_hat (opposite to p).
Final Answer: V = p cos theta / (4 pi eps_0 r^2); E = (p / (4 pi eps_0 r^3))(2 cos theta r_hat + sin theta theta_hat).

---

## PY16 — P2-Electronics (20M) | `Tier 4 - Good Rigor`
**Question:** For a silicon NPN BJT voltage-divider bias circuit with V_CC = 12 V, R_1 = 40 kOhm, R_2 = 10 kOhm, R_C = 2 kOhm, R_E = 1 kOhm, beta = 100, and V_BE = 0.7 V: draw the circuit, compute the exact Q-point (I_CQ, V_CEQ) and stability factor S, and plot the DC load line.
**Word Count:** ~172 words

### Candidate Answer
1. Thevenin Equivalent at Base:
V_TH = V_CC * R_2 / (R_1 + R_2) = 12 * 10 / (40 + 10) = 2.40 V.
R_TH = R_1 || R_2 = (40 * 10) / (40 + 10) = 8.0 kOhm.

2. Base-Emitter KVL & Q-Point:
V_TH - I_B * R_TH - V_BE - (beta + 1)*I_B * R_E = 0.
I_B = (2.40 - 0.70) / (8.0 + 101 * 1.0) kOhm = 1.70 / 109 kOhm = 15.596 uA.
I_CQ = beta * I_B = 100 * 15.596 uA = 1.560 mA.
I_EQ = 101 * 15.596 uA = 1.575 mA.
Collector-emitter KVL: V_CEQ = V_CC - I_CQ * R_C - I_EQ * R_E = 12 - 1.560*(2) - 1.575*(1) = 7.305 V.

3. Stability Factor:
S = (1 + beta) / (1 + beta * R_E / (R_E + R_TH)) = 101 / (1 + 100 * 1 / 9) = 101 / 12.111 = 8.34.
Final Answer: I_CQ = 1.56 mA, V_CEQ = 7.30 V, S = 8.34.

---

## PY17 — P1-EMWaves (10M) | `Tier 5 - Topper Complete Rigor`
**Question:** Derive the skin depth delta for a plane electromagnetic wave in a good conductor (sigma >> omega*eps), and compute delta for copper (sigma = 5.8e7 S/m, mu = mu_0, eps_r = 1) at f = 1.0 GHz.
**Word Count:** ~178 words

### Candidate Answer
**1. Complex Wavevector in a Conducting Medium:**
From Maxwell's curl equations in a linear ohmic medium (J = sigma*E, rho_f = 0) for harmonic fields ~ exp(i(k*z - omega*t)):
curl(curl E) = -mu * d/dt(sigma*E + eps * dE/dt) => k^2 = omega^2*mu*eps + i*omega*mu*sigma.

**2. Good-Conductor Approximation Check:**
At f = 1.0 GHz (omega = 2*pi*10^9 rad/s), sigma / (omega*eps_0) = (5.8e7) / (2*pi*10^9 * 8.854e-12) = 1.04e9 >> 1.
Thus conduction current dominates displacement current, so k^2 approx i*omega*mu*sigma.
Since sqrt(i) = (1 + i)/sqrt(2), k = beta + i*alpha = (1 + i) * sqrt(omega*mu*sigma / 2).
The amplitude decays as E(z) = E_0 exp(-alpha*z), so skin depth (1/e decay distance) is:
delta = 1/alpha = sqrt(2 / (omega*mu*sigma)).
Dimensional check: [omega] = s^-1, [mu] = H/m = kg*m/(A^2*s^2), [sigma] = S/m = A^2*s^3/(kg*m^3) => [delta] = sqrt(m^2) = m.

**3. Numerical Evaluation:**
delta = sqrt(2 / (2*pi*10^9 * 4*pi*10^-7 * 5.8e7)) = sqrt(2 / 4.5795e11) = sqrt(4.367e-12) = 2.090e-6 m = 2.09 um.
[Boxed Final Answer: delta = sqrt(2 / (omega*mu*sigma)) = 2.09 um]

---

## PY18 — P1-StatisticalPhysics (15M) | `Tier 5 - Topper Complete Rigor`
**Question:** Derive the Fermi energy E_F(0), average energy <E>, and degeneracy pressure P of a 3D degenerate Fermi gas at T = 0 K. Compute E_F (in eV), T_F (in K), and P for conduction electrons in copper (n = 8.47e28 m^-3), and check degeneracy at 300 K.
**Word Count:** ~268 words

### Candidate Answer
**1. Density of States & Fermi Energy (T = 0 K):**
At T = 0 K, Fermi-Dirac distribution f_FD(E) becomes a step function: f = 1 for E <= E_F, 0 for E > E_F.
Counting k-space modes in volume V with spin degeneracy g_s = 2: N = 2 * V * (4/3 * pi * k_F^3) / (2*pi)^3 = V * k_F^3 / (3*pi^2).
Hence k_F = (3*pi^2 * n)^(1/3), and E_F = hbar^2 * k_F^2 / (2*m_e) = (hbar^2 / (2*m_e)) * (3*pi^2 * n)^(2/3).

**2. Average Energy & Degeneracy Pressure:**
Density of states g(E) = C * E^(1/2). Integrating E_tot = int_0^{E_F} E * C * E^(1/2) dE = (2/5) C E_F^(5/2), while N = int_0^{E_F} C * E^(1/2) dE = (2/3) C E_F^(3/2).
Therefore <E> = E_tot / N = (3/5) E_F, and for relativistic-free 3D non-relativistic gas P = (2/3)*(E_tot/V) = (2/5) n E_F.

**3. Numerical Values & Degeneracy Check for Copper (n = 8.47e28 m^-3):**
k_F = (3 * pi^2 * 8.47e28)^(1/3) = 1.3586e10 m^-1.
E_F = (1.0546e-34)^2 * (1.3586e10)^2 / (2 * 9.1094e-31) = 1.1267e-18 J = 7.032 eV.
Fermi temperature: T_F = E_F / k_B = 1.1267e-18 / 1.3806e-23 = 81,600 K.
Degeneracy Check: At T = 300 K, T / T_F = 300 / 81600 = 0.0037 << 1, so the T = 0 degenerate approximation holds to < 0.01%.
Average energy <E> = (3/5)*(7.032) = 4.22 eV; Pressure P = 0.4 * 8.47e28 * 1.1267e-18 = 3.82e10 Pa.
[Boxed Final Answer: E_F = 7.03 eV, T_F = 81,600 K, <E> = 4.22 eV, P = 3.82e10 Pa]

---

## PY19 — P2-NuclearPhysics (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** Write the Semi-Empirical Mass Formula and derive the most stable isobar Z_0 for odd A, evaluating Z_0 for A = 125 (a_c = 0.72 MeV, a_a = 23.2 MeV). Also compute the Q-value (in MeV) of alpha decay ^{238}_{92}U -> ^{234}_{90}Th + ^{4}_{2}He given M(238U) = 238.050788 u, M(234Th) = 234.043601 u, M(4He) = 4.002603 u (1 u = 931.494 MeV/c^2).
**Word Count:** ~227 words

### Candidate Answer
**1. SEMF & Most Stable Isobar (Odd A):**
The Weizsacker binding energy is:
B(A, Z) = a_v*A - a_s*A^(2/3) - a_c*Z(Z - 1)/A^(1/3) - a_a*(A - 2Z)^2/A + delta(A, Z).
Atomic mass M(A, Z) = Z*M_H + (A - Z)*m_n - B(A, Z)/c^2. For odd A, pairing term delta = 0.
Minimizing M(A, Z) wrt Z at fixed A: (dM/dZ)_A = -(m_n - M_H) + (1/c^2)[a_c*(2Z - 1)/A^(1/3) - 4*a_a*(A - 2Z)/A] = 0.
Using the standard approximation (m_n - M_H)c^2 << 4*a_a and 2Z - 1 approx 2Z:
Z_0 = A / [2 + (a_c / (2*a_a)) * A^(2/3)].
For A = 125 (125^(2/3) = 25), a_c/(2*a_a) = 0.72 / 46.4 = 0.015517:
Z_0 = 125 / (2 + 0.015517 * 25) = 125 / 2.3879 = 52.35 => Nearest integer Z_0 = 52 (^{125}_{52}Te, stable).

**2. Alpha Decay Q-Value & Conservation Check:**
Reaction: ^{238}_{92}U -> ^{234}_{90}Th + ^{4}_{2}He. Conservation check: A: 238 = 234 + 4; Z: 92 = 90 + 2 (electrons balance!).
Mass defect Delta M = M(238U) - M(234Th) - M(4He) = 238.050788 - 234.043601 - 4.002603 = 0.004584 u.
Q = Delta M * 931.494 MeV/u = 0.004584 * 931.494 = 4.270 MeV.
Since Q > 0, alpha decay is energetically allowed via Gamow quantum tunneling through the Coulomb barrier.
[Boxed Final Answer: Z_0 = 52 (^{125}_{52}Te); Q_alpha = 4.270 MeV]

---

## PY20 — P2-QuantumMechanics (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** Using ladder (creation/annihilation) operators for the 1D quantum harmonic oscillator H = p^2/(2m) + (1/2)m*omega^2*x^2, derive the energy eigenvalues E_n, find the normalized ground-state wavefunction psi_0(x), and prove that psi_0(x) is a minimum-uncertainty state (Delta x * Delta p = hbar/2).
**Word Count:** ~293 words

### Candidate Answer
**1. Ladder Operators & Commutator:**
Define a = sqrt(m*omega / (2*hbar)) * (x + i*p/(m*omega)) and a^dagger = sqrt(m*omega / (2*hbar)) * (x - i*p/(m*omega)).
Using [x, p] = i*hbar:
[a, a^dagger] = (m*omega / (2*hbar)) * (-i/(m*omega)*[x, p] + i/(m*omega)*[p, x]) = (1/(2*hbar)) * (2*hbar) = 1.
Expanding a^dagger * a = (m*omega / (2*hbar)) * (x^2 + p^2/(m^2*omega^2) + (i/(m*omega))[x, p]) = H/(hbar*omega) - 1/2,
so H = hbar*omega * (N + 1/2), where N = a^dagger * a is the number operator.

**2. Energy Spectrum:**
Since [H, a] = -hbar*omega*a and [H, a^dagger] = +hbar*omega*a^dagger, a lowers and a^dagger raises energy by hbar*omega.
Because H = p^2/(2m) + (1/2)m*omega^2*x^2 >= 0, there exists a ground state |0> satisfying a|0> = 0 => E_0 = (1/2)hbar*omega.
Repeatedly applying a^dagger yields E_n = (n + 1/2) hbar*omega for n = 0, 1, 2, ... (non-degenerate).

**3. Normalized Ground-State Wavefunction:**
In position space (p = -i*hbar d/dx), a*psi_0(x) = 0 => (x + (hbar/(m*omega)) d/dx) psi_0 = 0.
Integrating: d(psi_0)/psi_0 = -(m*omega/hbar) x dx => psi_0(x) = C * exp(-m*omega*x^2 / (2*hbar)), finite as |x| -> infty.
Normalization: int_{-infty}^{infty} |psi_0(x)|^2 dx = |C|^2 * sqrt(pi*hbar / (m*omega)) = 1 => C = (m*omega / (pi*hbar))^(1/4).

**4. Minimum Uncertainty Verification:**
By parity of |psi_0(x)|^2, <x> = 0 and <p> = 0. Expressing x = sqrt(hbar/(2m*omega))(a + a^dagger) and p = i*sqrt(m*hbar*omega/2)(a^dagger - a):
<0|x^2|0> = hbar / (2*m*omega) => Delta x = sqrt(hbar / (2*m*omega)); <0|p^2|0> = m*hbar*omega / 2 => Delta p = sqrt(m*hbar*omega / 2).
Multiplying: Delta x * Delta p = sqrt((hbar/(2*m*omega)) * (m*hbar*omega/2)) = hbar / 2 (exact Heisenberg bound).
[Boxed Final Answer: E_n = (n + 1/2) hbar*omega; psi_0(x) = (m*omega/(pi*hbar))^(1/4) exp(-m*omega*x^2/(2*hbar)); Delta x * Delta p = hbar/2]

---
