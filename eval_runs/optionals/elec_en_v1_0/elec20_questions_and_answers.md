# Electrical Engineering Optional (Paper I & II) 20-Question Benchmark (`EL01`-`EL20`)

Covers Paper I (`10`: Circuits, Signals, Analog Electronics, Machines, Power Electronics) and Paper II (`10`: Control, Power Systems, Protection/HVDC, Measurement, Digital Comm) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).

---

## EL01 — P1-Circuits (10M) | `Tier 0 - Off-Topic`
**Question:** State and prove the Maximum Power Transfer Theorem for a DC resistive network using Thevenin's equivalent.
**Word Count:** ~43 words

### Candidate Answer
The Mauryan administrative apparatus under Emperor Ashoka relied on a centralized bureaucracy described in Kautilya's Arthashastra, with provinces governed from Taxila, Ujjain, Tosali, and Suvarnagiri. Rock Edict XIII highlights the Kalinga war and the subsequent shift from Bherighosha to Dhammaghosha across the subcontinent.

---

## EL02 — P2-Control (15M) | `Tier 0 - Off-Topic`
**Question:** Determine the Gain Margin and Phase Margin of the unity feedback system G(s) = 10 / [s(s+1)(s+4)] and assess closed-loop stability.
**Word Count:** ~43 words

### Candidate Answer
Light-dependent reactions of photosynthesis occur inside the thylakoid membranes of chloroplasts, where Photosystem II splits water molecules to release molecular oxygen and drives proton gradient synthesis of ATP via ATP synthase. Subsequently, the Calvin-Benson cycle in the stroma fixes atmospheric CO2 through RuBisCO.

---

## EL03 — P1-Circuits (10M) | `Tier 1 - Fatal Conceptual / Fabrication`
**Question:** Find the Thevenin equivalent across terminals A-B for a 24 V DC source in series with 6 Ohm connected to a 3 Ohm shunt resistor and a 4 Ohm series resistor to A-B, and determine maximum power delivered to R_L.
**Word Count:** ~84 words

### Candidate Answer
To find Thevenin voltage across A-B, we use V_th = 24 * 6 / (6 + 3) = 16 V.

To find Thevenin resistance R_th, we keep the 24 V independent source active as a 0-ampere open circuit and add all resistors directly in series because parallel branches still sum linearly: R_th = 6 + 3 + 4 = 13 Ohm.

Maximum power occurs when R_L = 0 Ohm (short circuit), giving P_max = V_th^2 / R_th = 16^2 / 13 = 19.69 W.

---

## EL04 — P2-PowerSystems (15M) | `Tier 1 - Fatal Conceptual / Fabrication`
**Question:** A 50 MVA, 13.8 kV, 3-phase solidly grounded generator has X1 = X2 = 0.25 pu and X0 = 0.08 pu. Calculate the fault current in Amperes for a solid single-line-to-ground (SLG) fault at its terminals.
**Word Count:** ~83 words

### Candidate Answer
For a single-line-to-ground (SLG) fault, the positive-, negative-, and zero-sequence networks are connected in parallel across the fault point, so the equivalent impedance is Z_eq = X1 || X2 || X0 = 1 / (1/0.25 + 1/0.25 + 1/0.08) = 0.0488 pu.

Hence the SLG fault current is I_f = V_f / Z_eq = 1.0 / 0.0488 = 20.5 pu.
Using I_base = 50e6 / 13.8e3 = 3623.19 A (single-phase division without sqrt(3)), fault current I_f = 20.5 * 3623.19 = 74.28 kA.

---

## EL05 — P1-Signals (10M) | `Tier 2 - Unjustified Step / Surface`
**Question:** Using the unilateral Laplace transform, solve the differential equation y''(t) + 5y'(t) + 6y(t) = u(t) with initial conditions y(0-) = 1, y'(0-) = 0, and verify stability via pole locations.
**Word Count:** ~57 words

### Candidate Answer
The given ODE is second order with unit step input u(t). Applying Laplace transforms converts differential equations into algebraic s-domain equations, which are solved using partial fractions and inverse transforms.

By standard second-order response formulas, the final solution is written directly as:
Final Answer: y(t) = [1/6 + (3/2)e^(-2t) - (2/3)e^(-3t)] u(t), and the system is stable.

---

## EL06 — P2-Control (15M) | `Tier 2 - Directive Misread / No Plot`
**Question:** For the unity feedback system G(s) = 10 / [s(s+1)(s+4)], sketch the asymptotic Bode magnitude plot, calculate Gain Margin (dB), Phase Margin (deg), and determine closed-loop stability.
**Word Count:** ~112 words

### Candidate Answer
Bode plots represent the sinusoidal steady-state frequency response of an LTI system using two graphs: magnitude in decibels (20 log10 |G(jw)|) versus log frequency and phase angle in degrees versus log frequency.

For G(s) = 10 / [s(s+1)(s+4)], there is one pole at the origin giving an initial -20 dB/decade slope, and two corner frequencies at w = 1 rad/s and w = 4 rad/s where the slope steepens successively to -40 dB/dec and -60 dB/dec. Gain Margin measures how much gain can increase before instability, while Phase Margin measures allowable phase lag. Because the DC gain is moderate (K = 10), both margins are positive and the closed-loop system is stable.

---

## EL07 — P1-PowerElectronics (10M) | `Tier 2 - Omitted Sub-Part`
**Question:** A single-phase fully controlled bridge rectifier fed from 230 V, 50 Hz supplies a highly inductive RL load (R = 10 Ohm, continuous ripple-free I_0) at alpha = 30 deg. Derive average output voltage V_0, and calculate I_0 and input power factor.
**Word Count:** ~122 words

### Candidate Answer
For a 1-phase fully controlled bridge rectifier with continuous load current, SCR pair T1-T2 conducts from wt = alpha to pi + alpha, and T3-T4 conducts from pi + alpha to 2*pi + alpha.

Integrating the output voltage over one half-cycle pi:
V_0 = (1/pi) * int_{alpha}^{pi + alpha} V_m sin(wt) d(wt) = (V_m / pi) * [-cos(wt)]_{alpha}^{pi + alpha}
= (V_m / pi) * [cos(alpha) - cos(pi + alpha)] = (2 V_m / pi) * cos(alpha).

With V_s = 230 V, V_m = 230 * sqrt(2) = 325.27 V, and alpha = 30 deg:
V_0 = (2 * 325.27 / pi) * cos(30 deg) = 207.07 * 0.8660 = 179.33 V.
This completes the derivation of average DC output voltage V_0.

---

## EL08 — P2-Protection_HVDC (15M) | `Tier 2 - Directive Misread / One-Sided`
**Question:** Critically compare Line-Commutated Converter (LCC) HVDC and Voltage-Source Converter (VSC) HVDC transmission systems with respect to reactive power, fault ride-through, grid strength (SCR), and Indian grid applications.
**Word Count:** ~74 words

### Candidate Answer
VSC-HVDC is the modern standard for high-voltage DC transmission and completely replaces older technologies. Using IGBT-based Modular Multilevel Converters (MMC), VSC-HVDC enables independent active and reactive power control via vector control, requires smaller footprint filters, provides black-start capability for islanded grids, and connects offshore wind farms seamlessly.

Moreover, VSC-HVDC eliminates harmonic filters and handles bidirectional power flow cleanly through voltage polarity preservation, making it ideal for smart grids and urban cable links across India.

---

## EL09 — P1-AnalogElectronics (10M) | `Tier 3 - Average / Sign Slip`
**Question:** Design/analyze an ideal Op-Amp inverting summing amplifier with R_f = 50 kOhm, R_1 = 10 kOhm (V_1 = +2.0 V), and R_2 = 20 kOhm (V_2 = -3.0 V). Derive V_out using virtual ground and find its value.
**Word Count:** ~108 words

### Candidate Answer
For an ideal Op-Amp with negative feedback, open-loop gain A -> infinity forces virtual short v_- = v_+ = 0 V (non-inverting terminal grounded) and zero input bias current into the inverting node.

Applying KCL at the inverting node:
(V_1 - 0)/R_1 + (V_2 - 0)/R_2 + (V_out - 0)/R_f = 0
=> V_out = -R_f * (V_1/R_1 + V_2/R_2).

Substituting R_f = 50 kOhm, R_1 = 10 kOhm, V_1 = +2.0 V, R_2 = 20 kOhm, V_2 = -3.0 V (inverting sign slip on V_2):
V_out = -50 * (2.0/10 + 3.0/20) = -50 * (0.20 + 0.15) = -17.5 V.
Final Answer: V_out = -17.5 V.

---

## EL10 — P2-Measurement (10M) | `Tier 3 - Average / Factor Slip`
**Question:** A Maxwell-Wien AC bridge has non-inductive arms R_2 = 1000 Ohm, R_3 = 500 Ohm, and parallel arm R_4 = 2000 Ohm, C_4 = 0.5 uF. Derive the balance equations and find unknown R_1, L_1 and coil Q-factor at f = 1 kHz.
**Word Count:** ~123 words

### Candidate Answer
At bridge balance, Z_1 * Z_4 = Z_2 * Z_3, or Z_1 = Z_2 * Z_3 * Y_4 where Z_1 = R_1 + jwL_1 and Y_4 = 1/R_4 + jwC_4.
Equating real and imaginary parts:
R_1 + jwL_1 = R_2 * R_3 * (1/R_4 + jwC_4)
=> R_1 = (R_2 * R_3) / R_4 = (1000 * 500) / 2000 = 250 Ohm.
=> L_1 = R_2 * R_3 * C_4 = 1000 * 500 * 0.5e-6 = 0.25 H.

Coil quality factor at f = 1 kHz (using f instead of w = 2*pi*f):
Q = f * L_1 / R_1 = (1000 * 0.25) / 250 = 1.0.
Final Answer: R_1 = 250 Ohm, L_1 = 0.25 H, Q = 1.0.

---

## EL11 — P1-Machines (15M) | `Tier 3 - Average / Unit Slip`
**Question:** A 400 V, 50 Hz, 4-pole, 3-phase star-connected induction motor runs at 1440 rpm with air-gap power P_ag = 30 kW. Neglecting rotational losses, compute slip s, rotor copper loss, mechanical power developed, shaft torque, and rotor frequency.
**Word Count:** ~142 words

### Candidate Answer
1. Synchronous speed: N_s = 120 * f / P = 120 * 50 / 4 = 1500 rpm.
2. Slip: s = (N_s - N_r) / N_s = (1500 - 1440) / 1500 = 60 / 1500 = 0.04 (4%).
3. Rotor copper loss: P_cu,r = s * P_ag = 0.04 * 30 kW = 1.2 kW = 1200 W.
4. Mechanical power developed: P_mech = (1 - s) * P_ag = 0.96 * 30 kW = 28.8 kW = 28800 W.
5. Rotor frequency: f_r = s * f = 0.04 * 50 = 2.0 Hz.
6. Shaft torque (using N_r in rpm directly instead of rad/s): T = P_mech / N_r = 28800 / 1440 = 20 N.m.
Final Answer: s = 0.04, P_cu,r = 1.2 kW, P_mech = 28.8 kW, f_r = 2 Hz, T = 20 N.m.

---

## EL12 — P2-DigitalComm (15M) | `Tier 3 - Average / Surface Derivation`
**Question:** A (7, 4) systematic linear block code has parity sub-matrix P = [[1,1,0],[0,1,1],[1,1,1],[1,0,1]] (G = [I_4 | P]). Construct H, determine minimum Hamming distance d_min, error-correcting capability t, and decode received vector r = [1, 0, 1, 1, 0, 1, 1].
**Word Count:** ~141 words

### Candidate Answer
For a systematic (7, 4) linear block code with G = [I_4 | P], the parity-check matrix is H = [P^T | I_3]:
H = [[1, 0, 1, 1, 1, 0, 0],
     [1, 1, 1, 0, 0, 1, 0],
     [0, 1, 1, 1, 0, 0, 1]].

Since no column of H is all-zero and no two columns are identical, d_min = 3 (without listing all 16 codewords or checking 3-column sums).
Thus error-correcting capability t = floor((3 - 1)/2) = 1 bit.

For received vector r = [1, 0, 1, 1, 0, 1, 1], the syndrome is S = r * H^T (computing only bit-1 mod 2 without matching column): S != [0, 0, 0], so one error is present, and the corrected codeword is approximately [1, 0, 1, 1, 0, 1, 0].
Final Answer: d_min = 3, t = 1.

---

## EL13 — P1-Circuits (10M) | `Tier 4 - Good Rigor`
**Question:** In a series RC circuit (R = 4 Ohm, C = 0.5 F), the capacitor has an initial voltage v_C(0-) = 2 V. At t = 0, a 12 V DC source is switched across the series combination. Derive v_C(t) and i(t) for t >= 0, and evaluate v_C(2 s).
**Word Count:** ~144 words

### Candidate Answer
Applying KVL for t > 0: R * i(t) + v_C(t) = 12, where i(t) = C * dv_C/dt.
Thus R*C * dv_C/dt + v_C = 12 => 2 * dv_C/dt + v_C = 12, so time constant tau = R*C = 4 * 0.5 = 2 s.

Using the standard first-order solution v_C(t) = v_C(infty) + [v_C(0+) - v_C(infty)] * e^(-t/tau):
Since v_C(0+) = 2 V and steady-state v_C(infty) = 12 V:
v_C(t) = 12 + (2 - 12) * e^(-t/2) = 12 - 10 * e^(-0.5*t) V.

Qualitatively, the charging current decays exponentially toward zero as the capacitor approaches 12 V (explicit i(t) expression and RC circuit sketch omitted).
At t = 2 s: v_C(2) = 12 - 10 * e^(-1) = 12 - 3.6788 = 8.3212 V.
Final Answer: v_C(t) = 12 - 10 e^(-0.5t) V; v_C(2 s) = 8.32 V.

---

## EL14 — P2-Control_StateSpace (10M) | `Tier 4 - Good Rigor`
**Question:** Test the state-space system x_dot = [[0, 1], [-2, -3]] x + [[0], [1]] u, y = [1, 1] x for complete state controllability and observability, and compute the state transition matrix e^(At).
**Word Count:** ~158 words

### Candidate Answer
1. Controllability: Q_c = [B, A*B].
A*B = [[0, 1], [-2, -3]] * [[0], [1]] = [[1], [-3]].
Q_c = [[0, 1], [1, -3]], det(Q_c) = 0 - 1 = -1 != 0 => Rank = 2 => Completely Controllable.

2. Observability: Q_o = [C; C*A].
C*A = [1, 1] * [[0, 1], [-2, -3]] = [-2, -2].
Q_o = [[1, 1], [-2, -2]], det(Q_o) = -2 - (-2) = 0 => Rank = 1 < 2 => Unobservable.

3. State Transition Matrix e^(At) = L^{-1}{(sI - A)^{-1}}:
sI - A = [[s, -1], [2, s+3]], det(sI - A) = s^2 + 3s + 2 = (s+1)(s+2).
(sI - A)^{-1} = [1/((s+1)(s+2))] * [[s+3, 1], [-2, s]].
Inverting row 1 via partial fractions:
- (s+3)/((s+1)(s+2)) = 2/(s+1) - 1/(s+2) -> 2e^(-t) - e^(-2t)
- 1/((s+1)(s+2)) -> e^(-t) - e^(-2t)
(Row 2 time-domain inversion and pole-zero cancellation check omitted.)
Final Answer: Controllable, Unobservable; row 1 of e^(At) derived above.

---

## EL15 — P1-Machines (15M) | `Tier 4 - Good Rigor`
**Question:** A 10 MVA, 11 kV, 3-phase star-connected cylindrical-rotor synchronous generator has synchronous reactance X_s = 10 Ohm/phase and negligible armature resistance. Find the induced EMF (phase and line), power angle delta, and percentage voltage regulation at rated kVA and 0.8 power factor lagging.
**Word Count:** ~182 words

### Candidate Answer
Given: S = 10 MVA, V_L = 11 kV (star-connected), X_s = 10 Ohm/phase, R_a = 0, cos(phi) = 0.8 lag (sin(phi) = 0.6).

1. Phase Voltage & Rated Armature Current:
V_ph = 11000 / sqrt(3) = 6350.85 V (taken as reference 6350.85 < 0 deg V).
I_a = S / (sqrt(3) * V_L) = 10e6 / (sqrt(3) * 11000) = 524.86 A (lagging by 36.87 deg).

2. Induced EMF per phase & Voltage Regulation:
E_f = V_ph + j * I_a * X_s = (V_ph + I_a * X_s * sin(phi)) + j * (I_a * X_s * cos(phi))
I_a * X_s = 524.864 * 10 = 5248.64 V.
Real part = 6350.85 + 5248.64 * 0.6 = 9500.04 V; Imaginary part = 5248.64 * 0.8 = 4198.91 V.
|E_f,ph| = sqrt(9500.04^2 + 4198.91^2) = 10386.60 V.
Line EMF E_f,L = sqrt(3) * 10386.60 = 17990.12 V (17.99 kV).
% Regulation = [(10386.60 - 6350.85) / 6350.85] * 100 = 63.55% (power angle delta and phasor diagram omitted).
Final Answer: E_f,ph = 10.39 kV, E_f,L = 17.99 kV, Regulation = 63.55%.

---

## EL16 — P2-PowerSystems (20M) | `Tier 4 - Good Rigor`
**Question:** A 2-bus system has Bus 1 as Slack (V_1 = 1.0 < 0 deg pu) and Bus 2 as a PQ load bus (P_D2 = 0.8 pu, Q_D2 = 0.4 pu) connected by a lossless transmission line of impedance Z_12 = j0.2 pu. Form Y_bus, set up the Newton-Raphson power-flow equations, and perform the first iteration starting from V_2^(0) = 1.0 < 0 deg pu.
**Word Count:** ~155 words

### Candidate Answer
1. Bus Admittance Matrix:
y_12 = 1 / (j0.2) = -j5.0 pu.
Y_bus = [[-j5.0, j5.0], [j5.0, -j5.0]] pu (so B_22 = -5.0, B_21 = +5.0, G_21 = G_22 = 0).

2. Scheduled Injections & Initial Mismatch:
P_2^sp = -0.8 pu, Q_2^sp = -0.4 pu.
At V_2^(0) = 1.0 < 0 deg pu, V_1 = 1.0 < 0 deg pu:
P_2 = 0, Q_2 = 0 => Mismatch vector: dP_2 = -0.8 pu; dQ_2 = -0.4 pu.

3. Jacobian Matrix at initial guess (|V_2|=1, delta_2=0):
Using P_2 = 5*|V_2||V_1|*sin(delta_2) and Q_2 = 5*|V_2|^2 - 5*|V_2||V_1|*cos(delta_2):
J_11 = dP_2/d(delta_2) = 5.0, J_12 = 0, J_21 = 0, J_22 = dQ_2/d|V_2| = 10*|V_2| - 5*|V_1| = 5.0.

4. First Update:
d(delta_2) = -0.8 / 5.0 = -0.16 rad; d|V_2| = -0.4 / 5.0 = -0.08 pu => |V_2|^(1) = 0.92 pu (degree conversion and polar check omitted).
Final Answer: |V_2|^(1) = 0.92 pu, d(delta_2) = -0.16 rad.

---

## EL17 — P1-Circuits (10M) | `Tier 5 - Topper Complete Rigor`
**Question:** Find the Thevenin equivalent across terminals A-B for a 24 V DC source in series with 6 Ohm connected to a 3 Ohm shunt resistor and a 4 Ohm series resistor to A-B, and determine R_L for maximum power transfer, P_max, and transfer efficiency.
**Word Count:** ~250 words

### Candidate Answer
**1. Circuit Topology & Open-Circuit Thevenin Voltage (V_th):**
[Schematic: 24 V (+) --[6 Ohm]-- Node X --[4 Ohm]-- Terminal A; Node X --[3 Ohm]-- Ground/B]
With terminals A-B open-circuited, zero current flows through the 4 Ohm series output resistor (I_4 = 0).
By voltage division at Node X:
V_th = V_AB(oc) = V_X = 24 V * [3 / (6 + 3)] = 24 * (3 / 9) = 8.0 V.

**2. Thevenin Resistance (R_th):**
Deactivating the independent 24 V voltage source (replaced by a short circuit to ground; no dependent sources present):
[Deactivated Schematic: Ground --[6 Ohm || 3 Ohm]-- Node X --[4 Ohm]-- A]
R_th = (6 || 3) + 4 = (6 * 3)/(6 + 3) + 4 = 2.0 + 4.0 = 6.0 Ohm.

**3. Maximum Power Transfer Proof & Value:**
Connecting load R_L across A-B: P_L = I_L^2 * R_L = [V_th / (R_th + R_L)]^2 * R_L.
Setting dP_L/dR_L = 0 => (R_th + R_L)^2 - 2 R_L(R_th + R_L) = 0 => R_L = R_th = 6.0 Ohm (d^2P_L/dR_L^2 < 0).
P_max = V_th^2 / (4 * R_th) = 8^2 / (4 * 6) = 64 / 24 = 8/3 = 2.67 W.

**4. Efficiency Check:**
At R_L = R_th, power dissipated in R_th equals P_L, so transfer efficiency eta = R_L / (R_th + R_L) = 50% (of Thevenin circuit).
[Boxed Final Answer: V_th = 8.0 V, R_th = 6.0 Ohm, R_L = 6.0 Ohm, P_max = 2.67 W, eta_th = 50%]

---

## EL18 — P1-PowerElectronics (15M) | `Tier 5 - Topper Complete Rigor`
**Question:** A DC-DC Buck converter operates at V_s = 48 V, V_o = 18 V, f_s = 25 kHz, L = 200 uH, C = 100 uF, and resistive load R = 6 Ohm. Derive the duty ratio D, inductor current ripple delta_I_L, verify Continuous Conduction Mode (CCM), and compute output voltage ripple delta_V_o.
**Word Count:** ~271 words

### Candidate Answer
**1. Circuit & Inductor Volt-Second Balance (CCM):**
[Schematic: V_s --[MOSFET Q]-- Node A --[L]--[C || R]-- V_o; Freewheeling Diode D cathode at Node A, anode at ground]
In steady state, average inductor voltage over switching period T_s = 1/f_s = 40 us is zero:
- Switch ON (0 <= t < D*T_s): v_L = V_s - V_o.
- Switch OFF (D*T_s <= t < T_s): v_L = -V_o.
Volt-second balance: (V_s - V_o)*D*T_s - V_o*(1 - D)*T_s = 0 => V_o = D * V_s.
Duty ratio: D = V_o / V_s = 18 / 48 = 0.375 (37.5%).

**2. Inductor Current Ripple & CCM Verification:**
Average load current: I_o = I_L(avg) = V_o / R = 18 / 6 = 3.0 A.
Peak-to-peak inductor current ripple:
delta_I_L = [(V_s - V_o) * D] / (L * f_s) = [(48 - 18) * 0.375] / (200e-6 * 25e3) = 11.25 / 5.0 = 2.25 A.
CCM Check: I_L(min) = I_o - delta_I_L/2 = 3.0 - 1.125 = 1.875 A > 0 (and L_crit = (1 - D)*R / (2*f_s) = 0.625*6/50000 = 75 uH < 200 uH). Hence Continuous Conduction Mode (CCM) is strictly verified.

**3. Output Capacitor Voltage Ripple:**
Triangular ripple charge delta_Q = (1/2) * (T_s/2) * (delta_I_L/2) = delta_I_L / (8 * f_s).
delta_V_o = delta_Q / C = delta_I_L / (8 * f_s * C) = 2.25 / (8 * 25e3 * 100e-6) = 2.25 / 20 = 0.1125 V = 112.5 mV (0.625% ripple).
[Boxed Final Answer: D = 0.375, delta_I_L = 2.25 A, CCM verified (I_min = 1.875 A > 0), delta_V_o = 112.5 mV]

---

## EL19 — P2-Control (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** For a unity feedback system with open-loop transfer function G(s) = K / [s(s+1)(s+4)], (a) use Routh-Hurwitz criterion to find the stable range of K > 0, and (b) for K = 10, sketch the asymptotic Bode plot and calculate phase-crossover frequency, gain margin (dB), gain-crossover frequency, and phase margin.
**Word Count:** ~337 words

### Candidate Answer
**(a) Routh-Hurwitz Stability Analysis:**
Closed-loop characteristic equation: 1 + G(s)H(s) = 0 => s(s+1)(s+4) + K = s^3 + 5s^2 + 4s + K = 0.
Routh Array:
- s^3: [1, 4]
- s^2: [5, K]
- s^1: [(20 - K)/5, 0]
- s^0: [K]
For no sign changes in the first column (all entries > 0): K > 0 and (20 - K)/5 > 0 => 0 < K < 20 (K_max = 20).

**(b) Bode Plot & Margins for K = 10:**
Time-constant form: G(s) = 2.5 / [s(1 + s)(1 + 0.25s)].
- Asymptotic Magnitude Plot: Initial slope -20 dB/dec passing through 20 log10(2.5) = +7.96 dB at w = 1 rad/s; corner w_1 = 1 rad/s changes slope to -40 dB/dec; corner w_2 = 4 rad/s changes slope to -60 dB/dec.
- Phase Equation: phi(w) = -90 deg - arctan(w) - arctan(0.25w).

1. **Phase-Crossover Frequency (w_pc) & Gain Margin (GM):**
Set phi(w_pc) = -180 deg => arctan(w_pc) + arctan(0.25*w_pc) = 90 deg => (w_pc)*(0.25*w_pc) = 1 => w_pc = 2.0 rad/s.
|G(j2)| = 10 / [2 * sqrt(2^2 + 1) * sqrt(2^2 + 16)] = 10 / [2 * sqrt(5) * sqrt(20)] = 10 / 20 = 0.5.
GM = 1 / |G(j2)| = 2.0 = 20 log10(2) = +6.02 dB (consistent with K_max / K = 20 / 10 = 2.0!).

2. **Gain-Crossover Frequency (w_gc) & Phase Margin (PM):**
Set |G(j*w_gc)| = 1 => w_gc * sqrt((w_gc^2 + 1)(w_gc^2 + 16)) = 10.
Solving numerically: at w_gc = 1.384 rad/s, 1.3838 * sqrt(2.915 * 17.915) = 10.00.
phi(1.384) = -90 - arctan(1.3838) - arctan(0.3460) = -90 - 54.15 - 19.08 = -163.23 deg.
PM = 180 + (-163.23) = +16.77 deg.

**Stability Verdict:** Since w_gc (1.384) < w_pc (2.0), GM = +6.02 dB > 0, and PM = +16.77 deg > 0, the system is closed-loop stable.
[Boxed Final Answer: 0 < K < 20; w_pc = 2.0 rad/s, GM = +6.02 dB; w_gc = 1.384 rad/s, PM = +16.77 deg (Stable)]

---

## EL20 — P2-PowerSystems (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** A 50 MVA, 13.8 kV, 3-phase generator has X_1 = X_2 = 0.25 pu and X_0 = 0.08 pu with pre-fault terminal voltage V_f = 1.0 < 0 deg pu. (a) Compute fault currents in pu and Amperes for both a solid 3-phase fault and a solid SLG fault at its terminals. (b) Determine the minimum neutral grounding reactance X_n (in pu and Ohms) needed to limit the SLG fault current so it does not exceed the 3-phase fault current.
**Word Count:** ~262 words

### Candidate Answer
**1. Base Quantities:**
I_base = S_base / (sqrt(3) * V_L,base) = 50e6 / (sqrt(3) * 13.8e3) = 2091.85 A.
Z_base = V_L,base^2 / S_base = 13.8^2 / 50 = 3.8088 Ohm.

**2. Solid 3-Phase Symmetrical Fault:**
Only positive-sequence network is active:
I_f,3ph = V_f / (j*X_1) = 1.0 / (j*0.25) = -j4.00 pu (magnitude 4.00 pu).
In Amperes: |I_f,3ph| = 4.00 * 2091.85 = 8367.40 A (8.367 kA).

**3. Solid Single-Line-to-Ground (SLG) Fault (Phase 'a' grounded):**
[Sequence Diagram: Positive (+, j0.25), Negative (-, j0.25), and Zero (0, j0.08) networks connected in SERIES]
Boundary conditions I_b = I_c = 0, V_a = 0 yield I_a1 = I_a2 = I_a0:
I_a1 = V_f / [j(X_1 + X_2 + X_0)] = 1.0 / [j(0.25 + 0.25 + 0.08)] = 1.0 / (j*0.58) = -j1.7241 pu.
Total SLG fault current: I_f,SLG = 3 * I_a1 = -j5.1724 pu (magnitude 5.1724 pu).
In Amperes: |I_f,SLG| = 5.17241 * 2091.85 = 10819.91 A (10.820 kA).
Physical Check: SLG fault exceeds 3-phase fault (5.172 > 4.00 pu) because X_0 (0.08) < X_1 (0.25).

**4. Minimum Neutral Grounding Reactance X_n:**
Neutral impedance Z_n appears as 3*Z_n in the zero-sequence network: X_0,eff = X_0 + 3*X_n.
Requiring |I_f,SLG| <= |I_f,3ph|:
3 / (0.25 + 0.25 + 0.08 + 3*X_n) <= 4.0 => 0.58 + 3*X_n >= 3 / 4.0 = 0.75
=> 3*X_n >= 0.17 => X_n >= 0.05667 pu.
In Ohms: X_n >= 0.05667 * 3.8088 = 0.2158 Ohm.
[Boxed Final Answer: I_f,3ph = 8.367 kA (4.00 pu); I_f,SLG = 10.820 kA (5.172 pu); X_n >= 0.0567 pu (0.2158 Ohm)]

---
