# Mechanical Engineering Optional (Paper I & II) 20-Question Benchmark (`ME01`-`ME20`)

Covers Paper I (`10`: SOM, Materials, TOM/Vibrations, Manufacturing, IE/OR) and Paper II (`10`: Fluid Mechanics, Gas Turbines, Heat Transfer, IC Engines, Power Plants, RAC) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).

---

## ME01 — P1-SOM (10M) | `Tier 0 - Off-Topic`
**Question:** A machine element is subjected to sigma_x = 80 MPa, sigma_y = 20 MPa, and tau_xy = 40 MPa. Using Mohr's circle, determine principal stresses and maximum shear stress.
**Word Count:** ~53 words

### Candidate Answer
The urban planning of Harappan cities such as Mohenjo-daro and Harappa reflects sophisticated civic governance during the Bronze Age. Settlements were divided into a raised Citadel housing public granaries and the Great Bath, and a Lower Town laid out on an orthogonal grid with baked-brick covered drains and standardized brick ratios of 1:2:4.

---

## ME02 — P2-PowerPlants (15M) | `Tier 0 - Off-Topic`
**Question:** Draw the T-s diagram of a reheat Rankine cycle and derive the expression for thermal efficiency and specific steam consumption.
**Word Count:** ~63 words

### Candidate Answer
Under Article 356 of the Constitution of India, the President may proclaim President's Rule in a State upon receiving a report from the Governor that constitutional machinery has failed. In S.R. Bommai v. Union of India (1994), the Supreme Court held that floor tests in the Legislative Assembly are the proper forum to test majority support and subjected such proclamations to judicial review.

---

## ME03 — P1-Manufacturing (10M) | `Tier 1 - Fatal / Fabricated Formula`
**Question:** In orthogonal metal cutting with rake angle alpha = 10 deg, uncut chip thickness t = 0.25 mm, chip thickness t_c = 0.50 mm, cutting force F_c = 1200 N, and thrust force F_t = 480 N, determine the shear angle phi and shear force F_s.
**Word Count:** ~108 words

### Candidate Answer
In Merchant's orthogonal cutting theory, the chip thickness ratio is defined as r = t_c / t = 0.50 / 0.25 = 2.0.
Using the shear plane angle relation tan(phi) = (r * sin alpha) / (1 + r * cos alpha) = (2 * sin 10) / (1 + 2 * cos 10) = 0.3473 / 2.9696 = 0.1170, which gives shear angle phi = 6.67 deg.

The shear force along the shear plane is F_s = F_c sin(phi) + F_t cos(phi) = 1200 * sin(6.67) + 480 * cos(6.67) = 139.4 + 476.7 = 616.1 N.
Final Answer: phi = 6.67 deg, F_s = 616.1 N.

---

## ME04 — P2-ICEngines (15M) | `Tier 1 - Fatal / Fabricated Formula`
**Question:** Derive the air-standard thermal efficiency of an Otto cycle on p-v and T-s coordinates, and evaluate the efficiency for a compression ratio r = 8 (gamma = 1.4).
**Word Count:** ~98 words

### Candidate Answer
For an air-standard Otto cycle (1-2 isentropic compression, 2-3 constant-volume heat addition, 3-4 isentropic expansion, 4-1 constant-volume heat rejection):
Heat supplied at constant volume is Q_in = m c_p (T_3 - T_2) and heat rejected is Q_out = m c_p (T_4 - T_1).
For isentropic compression, T_2 = T_1 / r^(gamma - 1) and T_3 = T_4 / r^(gamma - 1).
Therefore, Otto thermal efficiency is eta_Otto = 1 + r^(gamma - 1).
For r = 8 and gamma = 1.4: eta_Otto = 1 + 8^(0.4) = 1 + 2.297 = 3.297 (329.7%).
Final Answer: eta_Otto = 329.7%.

---

## ME05 — P1-TOM-Vibrations (10M) | `Tier 2 - Magic Jump`
**Question:** A spring-mass-damper system has m = 10 kg, stiffness k = 6250 N/m, and viscous damping coefficient c = 100 N.s/m. Draw the FBD, write the equation of motion, and find natural frequency omega_n, damping ratio zeta, and damped frequency omega_d.
**Word Count:** ~46 words

### Candidate Answer
Given m = 10 kg, k = 6250 N/m, c = 100 N.s/m.
By standard vibration formulas, the answers are written directly:
omega_n = 25 rad/s, zeta = 0.20, omega_d = 24.49 rad/s.
Final Answer: omega_n = 25 rad/s, zeta = 0.20, omega_d = 24.49 rad/s.

---

## ME06 — P1-IE-OR (10M) | `Tier 2 - Omitted Sub-Part`
**Question:** A factory consumes 4800 units/year of a component costing Rs 9/unit/year to hold and Rs 150 per order. Determine: (i) Economic Order Quantity (EOQ), (ii) optimal number of orders per year, and (iii) total annual inventory ordering plus holding cost.
**Word Count:** ~58 words

### Candidate Answer
Given annual demand D = 4800 units/year, ordering cost C_o = Rs 150/order, holding cost C_h = Rs 9/unit/year.

(i) Economic Order Quantity (EOQ):
EOQ = sqrt((2 * D * C_o) / C_h) = sqrt((2 * 4800 * 150) / 9) = sqrt(1,440,000 / 9) = sqrt(160,000) = 400 units.

Thus the optimal order size is 400 units.

---

## ME07 — P2-FluidMechanics (15M) | `Tier 2 - Directive / Mid-Way Slip`
**Question:** Water (rho = 1000 kg/m^3, mu = 10^-3 Pa.s) flows at 2.0 m/s through a 200 m long pipe of diameter 0.10 m (Darcy friction factor f = 0.02 for turbulent flow). Determine Reynolds number, classify flow regime, and compute Darcy-Weisbach head loss and pumping power required.
**Word Count:** ~114 words

### Candidate Answer
1. Reynolds number: Re = (rho * V * D) / mu = (1000 * 2.0 * 0.10) / 10^-3 = 200,000.
Since Re = 200,000 > 4000, the flow is turbulent.

2. Head loss (using Fanning/Darcy confused equation 4*f*L*V^2/(2gD) with f=0.02):
h_f = (4 * 0.02 * 200 * 2.0^2) / (2 * 9.81 * 0.10) = 64 / 1.962 = 32.62 m.

3. Discharge Q = (pi/4) * (0.10)^2 * 2.0 = 0.01571 m^3/s.
Pumping Power P = rho * g * Q * h_f = 1000 * 9.81 * 0.01571 * 32.62 = 5027 W = 5.03 kW.
Final Answer: Re = 200,000, h_f = 32.62 m, Power = 5.03 kW.

---

## ME08 — P2-RAC (15M) | `Tier 2 - Omitted Sub-Part`
**Question:** An R134a vapour-compression refrigeration system (5 TR capacity) operates between evaporator enthalpy h_1 = 392 kJ/kg, condenser exit h_3 = h_4 = 242 kJ/kg, and compressor exit h_2 = 427 kJ/kg (T_evap = -10 C, T_cond = 40 C). Sketch the p-h diagram, compute refrigerant mass flow rate, compressor power, COP_R, and compare against Carnot COP.
**Word Count:** ~96 words

### Candidate Answer
Given Cooling Capacity Q_L = 5 TR = 5 * 3.5167 kW = 17.5835 kW.
1. Refrigerating effect per kg: RE = h_1 - h_4 = 392 - 242 = 150 kJ/kg.
2. Mass flow rate: m_dot = Q_L / RE = 17.5835 / 150 = 0.1172 kg/s.
3. Compressor power: W_c = m_dot * (h_2 - h_1) = 0.1172 * (427 - 392) = 4.103 kW.
4. COP_R = (h_1 - h_4) / (h_2 - h_1) = 150 / 35 = 4.286.
Final Answer: m_dot = 0.1172 kg/s, Power = 4.10 kW, COP_R = 4.29.

---

## ME09 — P1-Materials (10M) | `Tier 3 - Average`
**Question:** Explain the eutectoid transformation in the Fe-Fe3C phase diagram and use the lever rule to calculate the mass fractions of proeutectoid ferrite and pearlite at 726 C in a slowly cooled 0.40% C hypoeutectoid steel (max solubility of C in alpha-ferrite = 0.022% C, eutectoid = 0.77% C).
**Word Count:** ~73 words

### Candidate Answer
In the Fe-Fe3C diagram, the eutectoid reaction occurs at 727 C and 0.77% C where austenite (gamma) transforms on slow cooling into pearlite (alternating lamellae of alpha-ferrite and Fe3C cementite).

For a 0.40% C steel at 726 C, the tie-line bounds are alpha-ferrite (0.022% C) and pearlite (0.77% C). By the lever rule, roughly half the microstructure is proeutectoid alpha-ferrite and half is pearlite (explicit tie-line ratio and exact pearlite/ferrite percentage calculation omitted).

---

## ME10 — P1-SOM (15M) | `Tier 3 - Average`
**Question:** A thin cylindrical pressure vessel of internal diameter d = 1.0 m and wall thickness t = 10 mm carries internal pressure p = 2.0 MPa (E = 200 GPa, nu = 0.30). Determine hoop stress, longitudinal stress, and volumetric strain.
**Word Count:** ~93 words

### Candidate Answer
Given d = 1000 mm, t = 10 mm (d/t = 100 > 20, thin shell), p = 2.0 MPa.

1. Hoop stress: sigma_h = (p * d) / (2 * t) = (2.0 * 1000) / (2 * 10) = 100 MPa.
2. Longitudinal stress: sigma_l = (p * d) / (4 * t) = (2.0 * 1000) / (4 * 10) = 50 MPa.

3. Volumetric strain depends on Poisson's ratio nu and Young's modulus E through circumferential and longitudinal strains (generalized Hooke's law derivation and numerical value of eps_v omitted).

---

## ME11 — P2-HeatTransfer (10M) | `Tier 3 - Average`
**Question:** Hot oil (c_p = 2.1 kJ/kg.K, m_dot = 2.0 kg/s) cools from 150 C to 90 C in a counterflow heat exchanger heating water (c_p = 4.18 kJ/kg.K) from 25 C to 75 C. If U = 500 W/m^2.K, find heat duty, water flow rate, and heat transfer area.
**Word Count:** ~110 words

### Candidate Answer
1. Heat duty: Q = m_h * c_ph * (150 - 90) = 2.0 * 2.1 * 60 = 252 kW.
2. Water flow rate: m_c = 252 / (4.18 * (75 - 25)) = 252 / 209 = 1.206 kg/s.
3. Counterflow terminal temperature differences: dT_1 = 150 - 75 = 75 C, dT_2 = 90 - 25 = 65 C.
LMTD = (75 - 65) / ln(75 / 65) = 10 / 0.1431 = 69.88 C.
4. Area A = Q / (U * LMTD) = 252 / (500 * 69.88) = 0.00721 m^2.
Final Answer: Q = 252 kW, m_c = 1.206 kg/s, A = 0.00721 m^2.

---

## ME12 — P2-ICEngines (15M) | `Tier 3 - Average`
**Question:** Compare air-standard Otto, Diesel, and Dual cycles for (i) the same compression ratio and heat input, and (ii) the same peak pressure and heat input, using p-v and T-s diagrams. Also compute Otto efficiency for r = 8 (gamma = 1.4).
**Word Count:** ~104 words

### Candidate Answer
1. Comparison:
- At the same compression ratio r and same heat input Q_in, eta_Otto > eta_Dual > eta_Diesel because constant-volume heat addition maximizes peak temperature and work output while Diesel heat rejection Q_out is larger.
- At the same maximum pressure P_max and same heat input Q_in, eta_Diesel > eta_Dual > eta_Otto because Diesel can operate at a higher compression ratio without exceeding P_max.

2. Numerical for Otto cycle (r = 8, gamma = 1.4):
eta_Otto = 1 - 1 / r^(gamma - 1) = 1 - 1 / 8^0.4 = 1 - 0.435275 = 0.5647 = 56.47%.
Final Answer: eta_Otto = 56.47%.

---

## ME13 — P1-SOM (10M) | `Tier 4 - Good Rigor`
**Question:** At a point in a loaded component, sigma_x = 80 MPa (tensile), sigma_y = 20 MPa (tensile), and tau_xy = 40 MPa. Determine principal stresses, maximum shear stress, and orientation of the principal planes.
**Word Count:** ~133 words

### Candidate Answer
Given sigma_x = 80 MPa, sigma_y = 20 MPa, tau_xy = 40 MPa.

1. Center and Radius of Mohr's circle:
sigma_avg = (sigma_x + sigma_y)/2 = (80 + 20)/2 = 50 MPa.
R = sqrt(((sigma_x - sigma_y)/2)^2 + tau_xy^2) = sqrt(30^2 + 40^2) = sqrt(900 + 1600) = 50 MPa.

2. Principal stresses & max shear stress:
sigma_1 = 50 + 50 = 100 MPa; sigma_2 = 50 - 50 = 0 MPa.
tau_max = R = 50 MPa (in-plane).

3. Orientation of principal planes:
tan(2*theta_p) = (2 * tau_xy) / (sigma_x - sigma_y) = 80 / 60 = 4/3 => 2*theta_p = 53.13 deg.
Thus theta_p1 = 26.57 deg and theta_p2 = 116.57 deg.
Final Answer: sigma_1 = 100 MPa, sigma_2 = 0 MPa, tau_max = 50 MPa, theta_p1 = 26.57 deg.

---

## ME14 — P1-IE-OR (15M) | `Tier 4 - Good Rigor`
**Question:** Jobs arrive at a single CNC machining workstation according to a Poisson process at mean rate lambda = 12 jobs/hour, and machining times are exponentially distributed with mean service rate mu = 15 jobs/hour. Compute utilization rho, expected jobs in system L_s, expected queue length L_q, mean time in system W_s, and mean waiting time in queue W_q.
**Word Count:** ~101 words

### Candidate Answer
Model: Single-server M/M/1 queue with Poisson arrivals (lambda = 12/hr) and exponential service (mu = 15/hr).

1. Server utilization: rho = lambda / mu = 12 / 15 = 0.80 (80%), idle probability P_0 = 1 - rho = 0.20.
2. Expected number of jobs in system: L_s = rho / (1 - rho) = 0.80 / 0.20 = 4.0 jobs.
3. Expected queue length: L_q = rho^2 / (1 - rho) = 0.64 / 0.20 = 3.2 jobs.
Final Answer: rho = 0.80, L_s = 4.0 jobs, L_q = 3.2 jobs (W_s, W_q waiting times and Little's law verification omitted).

---

## ME15 — P2-GasTurbines (15M) | `Tier 4 - Good Rigor`
**Question:** An ideal air-standard Brayton gas turbine operates with pressure ratio r_p = 8, compressor inlet T_1 = 300 K, and turbine inlet T_3 = 1200 K (c_p = 1.005 kJ/kg.K, gamma = 1.4). Sketch T-s and p-v diagrams and find T_2, T_4, net specific work, work ratio, and thermal efficiency.
**Word Count:** ~168 words

### Candidate Answer
Given r_p = 8, T_1 = 300 K, T_3 = 1200 K, c_p = 1.005 kJ/kg.K, gamma = 1.4, (gamma - 1)/gamma = 0.285714.

1. Isentropic compressor exit (1->2): T_2 = T_1 * r_p^0.285714 = 300 * 8^0.285714 = 300 * 1.81145 = 543.43 K.
Compressor work: w_c = c_p (T_2 - T_1) = 1.005 * (543.43 - 300) = 244.65 kJ/kg.

2. Isentropic turbine exit (3->4): T_4 = T_3 / r_p^0.285714 = 1200 / 1.81145 = 662.45 K.
Turbine work: w_t = c_p (T_3 - T_4) = 1.005 * (1200 - 662.45) = 540.23 kJ/kg.

3. Net work & Work Ratio:
w_net = w_t - w_c = 540.23 - 244.65 = 295.58 kJ/kg.
Work ratio = w_net / w_t = 295.58 / 540.23 = 0.5471.
Thermal efficiency: eta_Brayton = 1 - 1 / r_p^((gamma - 1)/gamma) = 1 - 1 / 1.81145 = 0.44796 = 44.80%.
Final Answer: T_2 = 543.43 K, T_4 = 662.45 K, w_net = 295.58 kJ/kg, Work ratio = 0.547, eta = 44.80%.

---

## ME16 — P2-FluidMechanics (20M) | `Tier 4 - Good Rigor`
**Question:** Water (rho = 1000 kg/m^3, mu = 10^-3 Pa.s) flows at V = 2.0 m/s through a horizontal pipe of diameter D = 0.10 m and length L = 200 m (Darcy friction factor f = 0.02). Derive the Reynolds criterion, compute Re, head loss h_f, volume flow rate Q, and pumping power required.
**Word Count:** ~144 words

### Candidate Answer
1. Reynolds Number (ratio of inertia to viscous forces):
Re = (rho * V * D) / mu = (1000 * 2.0 * 0.10) / 10^-3 = 200,000 = 2.0 x 10^5.
Since Re > 4000, the pipe flow is fully turbulent.

2. Darcy-Weisbach Head Loss:
h_f = f * (L / D) * (V^2 / (2g)) = 0.02 * (200 / 0.10) * (2.0^2 / (2 * 9.81)) = 40 * (4 / 19.62) = 8.155 m.

3. Volume Flow Rate & Pumping Power:
Q = A * V = (pi / 4) * (0.10)^2 * 2.0 = 0.015708 m^3/s.
P_pump = rho * g * Q * h_f = 1000 * 9.81 * 0.015708 * 8.155 = 1256.64 W = 1.257 kW.
Final Answer: Re = 2.0 x 10^5 (Turbulent), h_f = 8.155 m, Q = 0.01571 m^3/s, Power = 1.257 kW.

---

## ME17 — P1-Manufacturing (15M) | `Tier 5 - Topper Complete Rigor`
**Question:** In orthogonal cutting of mild steel with rake angle alpha = 10 deg, uncut chip thickness t = 0.25 mm, width of cut b = 2.0 mm, chip thickness t_c = 0.50 mm, main cutting force F_c = 1200 N, and thrust force F_t = 480 N: draw Merchant's force circle and determine shear angle phi, friction angle beta, shear force F_s, and shear stress tau_s.
**Word Count:** ~306 words

### Candidate Answer
**Assumptions & Merchant's Circle Setup:** Steady-state orthogonal cutting with sharp tool, continuous chip without BUE, uniform shear stress on shear plane. On Merchant's circle of diameter R = sqrt(F_c^2 + F_t^2) = 1292.44 N, resultant force R resolves identically into (F_c, F_t) horizontally/vertically, (F, N) along/normal to rake face (angle alpha = 10 deg from vertical), and (F_s, F_n) along/normal to shear plane (angle phi from horizontal).

**1. Chip Thickness Ratio & Shear Angle (phi):**
r = t / t_c = 0.25 / 0.50 = 0.50 (< 1, physical chip thickening check satisfied).
tan(phi) = (r cos alpha) / (1 - r sin alpha) = (0.50 * cos 10) / (1 - 0.50 * sin 10) = 0.49240 / 0.91318 = 0.53922 => phi = 28.33 deg.

**2. Friction Coefficient & Friction Angle (beta):**
mu = tan(beta) = (F_t + F_c tan alpha)/(F_c - F_t tan alpha) = (480 + 1200*0.17633)/(1200 - 480*0.17633) = 691.59 / 1115.36 = 0.62006 => beta = 31.80 deg.

**3. Shear Force, Resultant Invariance & Shear Stress (tau_s):**
F_s = F_c cos(phi) - F_t sin(phi) = 1200 cos(28.33) - 480 sin(28.33) = 1056.27 - 227.86 = 828.41 N.
F_n = F_c sin(phi) + F_t cos(phi) = 1200 sin(28.33) + 480 cos(28.33) = 569.66 + 422.51 = 992.17 N.
Invariance check: sqrt(F_s^2 + F_n^2) = sqrt(828.41^2 + 992.17^2) = 1292.44 N = R (exact).
Shear plane area A_s = (b * t) / sin(phi) = (2.0 * 0.25) / sin(28.33) = 1.05347 mm^2.
Shear stress tau_s = F_s / A_s = 828.41 / 1.05347 = 786.36 MPa.
Merchant ideal check: 2*phi + beta - alpha = 56.67 + 31.80 - 10 = 78.47 deg (< 90 deg, real machining shows secondary shear deviation).
[Boxed Final Answer: phi = 28.33 deg, beta = 31.80 deg, F_s = 828.41 N, tau_s = 786.36 MPa]

---

## ME18 — P1-TOM-Vibrations (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** A 1-DOF damped machine foundation (m = 10 kg, k = 6250 N/m, c = 100 N.s/m) is excited by harmonic force F(t) = 50 sin(50t) N. Draw the FBD, derive steady-state response, and determine omega_n, zeta, amplitude X, phase lag phi, and force transmissibility TR.
**Word Count:** ~266 words

### Candidate Answer
**1. Free-Body Diagram & Equation of Motion:**
[FBD: mass m=10 kg, downward +x(t); upward spring force kx, upward viscous damper force c*x_dot, downward F0*sin(wt)]
Taking downward displacement x(t) from static equilibrium as positive: upward spring force kx, upward viscous damper force c*x_dot, and downward harmonic excitation F_0 sin(omega*t). By Newton's Second Law:
m*x_ddot + c*x_dot + k*x = F_0 sin(omega*t) => 10*x_ddot + 100*x_dot + 6250*x = 50 sin(50t).

**2. System Parameters:**
- Natural frequency: omega_n = sqrt(k/m) = sqrt(6250/10) = 25.0 rad/s (f_n = 3.979 Hz).
- Critical damping: c_c = 2*sqrt(k*m) = 2*sqrt(62500) = 500 N.s/m => Damping ratio zeta = c/c_c = 100/500 = 0.20 (underdamped, < 1).
- Frequency ratio: r = omega/omega_n = 50 / 25 = 2.0.

**3. Steady-State Amplitude, Phase Lag & Isolation Check:**
Static deflection X_st = F_0 / k = 50 / 6250 = 0.008 m = 8.0 mm.
Denominator D = sqrt((1 - r^2)^2 + (2*zeta*r)^2) = sqrt((1 - 4)^2 + (2*0.20*2)^2) = sqrt(9 + 0.64) = sqrt(9.64) = 3.10483.
X = X_st / D = 8.0 / 3.10483 = 2.5766 mm.
Phase lag: tan(phi) = (2*zeta*r) / (1 - r^2) = 0.80 / (-3) => phi = 165.07 deg (second quadrant since r > 1).
Force Transmissibility: TR = sqrt(1 + (2*zeta*r)^2) / D = sqrt(1.64) / 3.10483 = 1.28062 / 3.10483 = 0.41246.
Dimensionless Isolation Check: Since r = 2.0 > sqrt(2) = 1.414, TR = 0.412 < 1 confirms effective vibration isolation.
[Boxed Final Answer: omega_n = 25 rad/s, zeta = 0.20, X = 2.577 mm, phi = 165.07 deg, TR = 0.412]

---

## ME19 — P2-PowerPlants (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** An ideal Rankine cycle operates between 3.0 MPa, 400 C (h_3 = 3230.9 kJ/kg, s_3 = 6.9212 kJ/kg.K) and condenser pressure 10 kPa (h_f = 191.81, h_fg = 2392.8 kJ/kg, s_f = 0.6492, s_fg = 7.5009 kJ/kg.K, v_f = 0.00101 m^3/kg, T_sat = 45.81 C). Sketch T-s diagram and find pump work, turbine work, net work, thermal efficiency, and specific steam consumption (SSC).
**Word Count:** ~250 words

### Candidate Answer
**T-s Diagram & Assumptions:** Steady-flow reversible adiabatic pump (1->2) & turbine (3->4), isobaric heat addition (2->3) & rejection (4->1), negligible KE/PE.
T-s plot shows saturated liquid state 1 at 10 kPa, compressed liquid 2 at 3.0 MPa, superheated state 3 (400 C) above dome, and wet state 4 inside saturation dome vertically below 3 (s_4 = s_3).

**1. Pump Work & State 2 (1->2):**
w_p = v_f1 (P_2 - P_1) = 0.00101 m^3/kg * (3000 - 10) kPa = 3.0199 kJ/kg.
h_2 = h_1 + w_p = 191.81 + 3.02 = 194.83 kJ/kg.

**2. Turbine Expansion & Dryness Fraction (3->4):**
s_4 = s_3 = 6.9212 = s_f4 + x_4 s_fg4 => x_4 = (6.9212 - 0.6492) / 7.5009 = 6.2720 / 7.5009 = 0.83617 (83.62%).
h_4 = 191.81 + 0.83617 * 2392.8 = 191.81 + 2000.78 = 2192.59 kJ/kg.
w_t = h_3 - h_4 = 3230.9 - 2192.59 = 1038.31 kJ/kg.

**3. Net Work, Thermal Efficiency, SSC & Sanity Checks:**
w_net = w_t - w_p = 1038.31 - 3.02 = 1035.29 kJ/kg; q_in = h_3 - h_2 = 3230.9 - 194.83 = 3036.07 kJ/kg.
eta_th = w_net / q_in = 1035.29 / 3036.07 = 0.34100 = 34.10%.
SSC = 3600 / w_net = 3600 / 1035.29 = 3.477 kg/kWh.
Physical Checks: Back-work ratio = w_p/w_t = 0.29% (<1%); Carnot limit = 1 - (45.81+273.15)/(400+273.15) = 52.62% (> 34.10%).
[Boxed Final Answer: w_p = 3.02 kJ/kg, w_t = 1038.31 kJ/kg, w_net = 1035.29 kJ/kg, eta_th = 34.10%, SSC = 3.477 kg/kWh]

---

## ME20 — P2-HeatTransfer (10M) | `Tier 5 - Topper Complete Rigor`
**Question:** Hot oil (c_p = 2.1 kJ/kg.K, m_dot = 2.0 kg/s) cools from 150 C to 90 C in a counterflow heat exchanger heating water (c_p = 4.18 kJ/kg.K) from 25 C to 75 C. Given overall heat transfer coefficient U = 500 W/m^2.K, sketch the temperature profile and determine heat duty, water mass flow rate, LMTD, and heat transfer area.
**Word Count:** ~207 words

### Candidate Answer
**Assumptions & Counterflow T-A Sketch:** Steady-state, adiabatic shell (no ambient heat loss), constant U & c_p, no phase change. Counterflow T-A diagram: hot oil enters at 150 C and exits at 90 C (left-to-right), while cold water enters at 25 C (right) and exits at 75 C (left), yielding terminal differences dT_1 = 150 - 75 = 75 K and dT_2 = 90 - 25 = 65 K.

**1. Heat Duty & Water Flow Rate:**
Q = m_h * c_ph * (T_h1 - T_h2) = 2.0 * 2.1 * (150 - 90) = 252.0 kW = 252,000 W.
By energy balance: m_c = Q / [c_pc * (T_c2 - T_c1)] = 252.0 / [4.18 * (75 - 25)] = 252.0 / 209.0 = 1.2057 kg/s.

**2. Log-Mean Temperature Difference (LMTD) & Area:**
Delta T_lm = (dT_1 - dT_2) / ln(dT_1 / dT_2) = (75 - 65) / ln(75 / 65) = 10 / 0.14310 = 69.88 K.
Check: Delta T_lm (69.88 K) < Arithmetic Mean (70.0 K), physically consistent.
Q = U * A * Delta T_lm => A = 252,000 / (500 * 69.8805) = 7.212 m^2.
[Boxed Final Answer: Q = 252 kW, m_c = 1.206 kg/s, LMTD = 69.88 K, A = 7.212 m^2]

---
