# Civil Engineering Optional (Paper I & II) 20-Question Benchmark (`CE01`-`CE20`)

Covers Paper I (`10`: SOM, Structural Analysis, RCC IS 456:2000, Steel IS 800:2007, Geotech) and Paper II (`10`: CPM/PERT, Fluid Mechanics/OCF, Hydrology, Environmental Engg, Transportation IRC:73, Surveying) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).

---

## CE01 — P1-RCC (10M) | `Tier 0 - Off-Topic`
**Question:** Determine the limiting neutral axis depth xu,max/d and limiting moment of resistance Mu,lim for a singly reinforced rectangular beam (b = 300 mm, d = 500 mm) using M25 concrete and Fe 415 steel per IS 456:2000.
**Word Count:** ~45 words

### Candidate Answer
Ashoka's Major Rock Edicts, inscribed in Prakrit using Brahmi and Kharosthi scripts, propagate the policy of Dhamma—emphasizing non-violence toward living beings, respect for elders and teachers, religious harmony between sects, and public welfare works such as shaded roads and medicinal herbs across the Mauryan empire.

---

## CE02 — P2-Environmental (15M) | `Tier 0 - Off-Topic`
**Question:** Explain the BOD reaction kinetics and design an aeration tank for an Activated Sludge Process treating 6 MLD sewage with influent BOD5 = 175 mg/L and F/M = 0.35/day.
**Word Count:** ~44 words

### Candidate Answer
India's Monetary Policy Committee (MPC) uses the policy repo rate under the flexible inflation targeting framework (4% +/- 2% CPI) to anchor inflation expectations. Transmission operates through overnight call money rates, bank MCLR/EBLR lending benchmarks, and bond yields, influencing aggregate demand and credit growth.

---

## CE03 — P1-RCC (10M) | `Tier 1 - Fabricated IS 456 Constants`
**Question:** Determine the limiting neutral axis depth ratio xu,max/d and limiting moment of resistance Mu,lim for a rectangular RC beam (b = 300 mm, d = 500 mm) using M25 concrete and Fe 415 steel as per IS 456:2000.
**Word Count:** ~95 words

### Candidate Answer
As per IS 456:2000 limit state method for M25 concrete (f_ck = 25 MPa) and Fe 415 steel (f_y = 415 MPa):

1. Limiting neutral axis ratio: For all deformed HYSD bars (Fe 415), xu,max / d = 0.53 (standard code value), so xu,max = 0.53 * 500 = 265 mm.
2. Limiting moment of resistance: Using the rectangular concrete stress block directly, Mu,lim = 0.36 * f_ck * b * d^2 = 0.36 * 25 * 300 * 500^2 = 675,000,000 N-mm = 675.0 kN-m.
Final Answer: xu,max/d = 0.53, Mu,lim = 675.0 kN-m.

---

## CE04 — P2-FluidMechanics (15M) | `Tier 1 - Fabricated Hydraulic Formula`
**Question:** For a rectangular open channel of width b = 4.0 m carrying a discharge Q = 16.0 m^3/s, determine the critical depth yc, critical velocity Vc, and minimum specific energy Ec, verifying the Froude number criterion.
**Word Count:** ~128 words

### Candidate Answer
Given rectangular channel: width b = 4.0 m, discharge Q = 16.0 m^3/s.
Discharge per unit width q = Q / b = 16.0 / 4.0 = 4.0 m^2/s.

For open channel flow, the Froude number is defined as Fr = V^2 / (g * y), and critical flow occurs when Fr = 0.5.
Substituting V = q / y: (q^2 / y^2) / (g * y) = 0.5 => y_c^3 = 2 * q^2 / g = 2 * 16 / 9.81 = 3.262 m^3, giving y_c = 1.483 m.
Critical velocity V_c = 4.0 / 1.483 = 2.697 m/s.
Minimum specific energy E_c = y_c + V_c^2 / (2g) = 1.483 + 0.371 = 1.854 m.
Final Answer: y_c = 1.483 m, E_c = 1.854 m.

---

## CE05 — P1-SOM (10M) | `Tier 2 - Magic Jump`
**Question:** At a point in a stressed element, sigma_x = 80 MPa, sigma_y = 20 MPa, and tau_xy = 40 MPa. Using Mohr's circle / transformation equations, derive the principal stresses, maximum shear stress, and orientation of principal planes.
**Word Count:** ~59 words

### Candidate Answer
Given: sigma_x = 80 MPa, sigma_y = 20 MPa, tau_xy = 40 MPa.

Using standard principal stress results directly without intermediate Mohr's circle construction:
Major principal stress sigma_1 = 100 MPa.
Minor principal stress sigma_2 = 0 MPa.
Maximum shear stress tau_max = 50 MPa.
Final Answer: sigma_1 = 100 MPa, sigma_2 = 0 MPa, tau_max = 50 MPa.

---

## CE06 — P1-StructuralAnalysis (10M) | `Tier 2 - Omitted Sub-Part`
**Question:** A simply supported beam AB of span L = 6 m carries a uniformly distributed load of 20 kN/m over its entire span and a central point load of 30 kN at mid-span C. Compute support reactions, draw/tabulate SFD and BMD ordinates, and find the maximum bending moment.
**Word Count:** ~164 words

### Candidate Answer
Given simply supported beam AB of span L = 6 m with w = 20 kN/m over full span and W = 30 kN at C (x = 3 m).

1. Support Reactions:
By symmetry, total vertical load = 20 * 6 + 30 = 150 kN.
Hence R_A = R_B = 150 / 2 = 75 kN.

2. Shear Force Diagram (SFD) Ordinates:
- At A (x = 0+): V_A = +75 kN.
- Just left of C (x = 3-): V_{C-} = 75 - 20 * 3 = +15 kN.
- Just right of C (x = 3+): V_{C+} = +15 - 30 = -15 kN.
- At B (x = 6-): V_B = -15 - 20 * 3 = -75 kN.
SFD varies linearly from +75 kN to +15 kN on AC, jumps by 30 kN at C, and varies linearly from -15 kN to -75 kN on CB.
Final Answer: R_A = R_B = 75 kN; SF peaks +/-75 kN.

---

## CE07 — P2-Hydrology (15M) | `Tier 2 - Directive Misread (Qualitative Prose)`
**Question:** From a given 4-hour storm hydrograph over a 180 km^2 catchment (total storm rainfall = 6.2 cm, uniform baseflow = 15 m^3/s, 4-hr ordinates Q = [15, 45, 115, 165, 125, 75, 40, 15] m^3/s), derive the 4-hr Unit Hydrograph ordinates and compute the phi-index.
**Word Count:** ~168 words

### Candidate Answer
Sherman's Unit Hydrograph (UH) theory, introduced in 1932, defines a unit hydrograph as the direct runoff hydrograph resulting from 1 cm of excess rainfall occurring uniformly over a catchment at a constant rate for a specified unit duration.

Key Assumptions of Unit Hydrograph Theory:
1. Time Invariance: Direct runoff hydrographs for storms of identical duration always have the same time base regardless of intensity.
2. Linear Response (Superposition & Proportionality): Ordinates of DRH from a storm of R cm excess rainfall are R times the UH ordinates.
3. Uniform Spatial & Temporal Rainfall: Rainfall excess is distributed uniformly over the catchment area and storm duration.

Procedure: First subtract baseflow from total storm hydrograph to obtain Direct Runoff Hydrograph (DRH), compute runoff depth R in cm by integrating area under DRH divided by catchment area, divide each DRH ordinate by R to obtain UH ordinates, and find phi-index as the average infiltration rate above which rainfall volume equals direct runoff volume. Thus the UH and phi-index can be obtained.

---

## CE08 — P2-Transportation (15M) | `Tier 2 - Omitted Sub-Part`
**Question:** (a) Calculate the Stopping Sight Distance (SSD) for two-way traffic on a single-lane level road for a design speed of 65 km/h (t = 2.5 s, f = 0.35). (b) Design the superelevation for a horizontal curve of radius R = 250 m at design speed 80 km/h on a plain terrain highway per IRC:73, including lateral friction check.
**Word Count:** ~117 words

### Candidate Answer
Part (a) Stopping Sight Distance (SSD) per IRC:73:
Given: Design speed V = 65 km/h, reaction time t = 2.5 s, coefficient of longitudinal friction f = 0.35, level gradient (s = 0).

1. Lag distance (d_1): d_1 = 0.278 * V * t = 0.278 * 65 * 2.5 = 45.175 m.
2. Braking distance (d_2): d_2 = V^2 / (254 * f) = 65^2 / (254 * 0.35) = 4225 / 88.9 = 47.525 m.
3. One-way SSD = d_1 + d_2 = 45.175 + 47.525 = 92.70 m.
4. Single-lane two-way traffic SSD = 2 * SSD = 2 * 92.70 = 185.40 m.
Final Answer: Two-way SSD on single-lane road = 185.40 m.

---

## CE09 — P1-Geotech (10M) | `Tier 3 - Net/Gross Bearing Slip`
**Question:** Determine the ultimate bearing capacity qu and net safe bearing capacity qns (FOS = 3.0) of a 2.0 m x 2.0 m square footing founded at depth Df = 1.5 m in a soil with c = 15 kPa, gamma = 18 kN/m^3, Nc = 25, Nq = 12, and N_gamma = 10 using Terzaghi's equation.
**Word Count:** ~140 words

### Candidate Answer
Given: Square footing B = 2.0 m, D_f = 1.5 m, c = 15 kPa, gamma = 18 kN/m^3, N_c = 25, N_q = 12, N_gamma = 10, FOS = 3.0.

Terzaghi's ultimate bearing capacity for a square footing:
q_u = 1.3 * c * N_c + gamma * D_f * N_q + 0.4 * gamma * B * N_gamma
Substituting values:
Term 1 (Cohesion) = 1.3 * 15 * 25 = 487.5 kPa
Term 2 (Surcharge) = 18 * 1.5 * 12 = 324.0 kPa
Term 3 (Width) = 0.4 * 18 * 2.0 * 10 = 144.0 kPa
Total ultimate bearing capacity q_u = 487.5 + 324.0 + 144.0 = 955.5 kPa.

Net safe bearing capacity q_ns = q_u / FOS = 955.5 / 3.0 = 318.5 kPa.
Final Answer: q_u = 955.5 kPa, q_ns = 318.5 kPa.

---

## CE10 — P1-Steel (15M) | `Tier 3 - Missing IS 800 Clause & Shear Lag Beta`
**Question:** Determine the design tensile strength of a single angle ISA 100 x 75 x 8 mm (Ag = 1336 mm^2, fy = 250 MPa, fu = 410 MPa) connected by its 100 mm leg using 4 bolts of 20 mm diameter in one line (gauge = 60 mm, pitch = 60 mm, end distance = 40 mm) as per IS 800:2007.
**Word Count:** ~188 words

### Candidate Answer
Given ISA 100 x 75 x 8 mm: A_g = 1336 mm^2, f_y = 250 MPa, f_u = 410 MPa, gamma_m0 = 1.10, gamma_m1 = 1.25.
For 20 mm bolts, hole diameter d_0 = 20 + 2 = 22 mm.

1. Design strength due to yielding of gross section (IS 800:2007 Cl. 6.2):
T_dg = A_g * f_y / gamma_m0 = (1336 * 250) / 1.10 = 303,636 N = 303.64 kN.

2. Design strength due to rupture of critical section:
Net area of connected leg A_nc = (100 - 22 - 8/2) * 8 = 74 * 8 = 592 mm^2.
Gross area of outstanding leg A_go = (75 - 8/2) * 8 = 71 * 8 = 568 mm^2.
Taking shear lag factor beta = 0.70 (standard constant for 4-bolt angle):
T_dn = 0.9 * A_nc * f_u / gamma_m1 + beta * A_go * f_y / gamma_m0
= (0.9 * 592 * 410) / 1.25 + (0.70 * 568 * 250) / 1.10 = 174.76 + 90.36 = 265.12 kN.

Governing tensile strength = min(303.64, 265.12) = 265.12 kN.
Final Answer: T_d = 265.12 kN.

---

## CE11 — P2-CPM-PERT (10M) | `Tier 3 - Variance vs Std-Dev Slip`
**Question:** A construction project has 4 sequential critical activities with (to, tm, tp) in days: A(3,6,9), B(2,5,8), C(1,4,7), D(2,5,8). Compute expected completion time, critical path variance, and probability of completing the project within 22 days.
**Word Count:** ~158 words

### Candidate Answer
Using PERT expected duration t_e = (t_o + 4 t_m + t_p)/6 and variance sigma^2 = [(t_p - t_o)/6]^2:
- Activity A (3,6,9): t_e = 6 days, sigma = (9-3)/6 = 1, sigma^2 = 1.
- Activity B (2,5,8): t_e = 5 days, sigma = (8-2)/6 = 1, sigma^2 = 1.
- Activity C (1,4,7): t_e = 4 days, sigma = (7-1)/6 = 1, sigma^2 = 1.
- Activity D (2,5,8): t_e = 5 days, sigma = (8-2)/6 = 1, sigma^2 = 1.

Expected critical path duration T_e = 6 + 5 + 4 + 5 = 20 days.
Critical path variance V_cp = 1 + 1 + 1 + 1 = 4 days^2.
Normal deviate Z for T_s = 22 days:
Z = (T_s - T_e) / V_cp = (22 - 20) / 4 = +0.50.
From standard normal table, P(Z <= 0.50) = 69.15%.
Final Answer: T_e = 20 days, Variance = 4, Probability = 69.15%.

---

## CE12 — P2-Environmental (15M) | `Tier 3 - Base-e vs Base-10 Slip`
**Question:** A wastewater sample diluted 1:50 gives initial DO = 8.4 mg/L and 5-day DO at 20 deg C = 2.4 mg/L (blank DO drop = 0.2 mg/L). Taking BOD rate constant k10 = 0.1/day at 20 deg C (base 10), compute (i) BOD5 at 20 deg C, (ii) ultimate first-stage BOD L0, and (iii) BOD5 at 27 deg C (theta = 1.047).
**Word Count:** ~158 words

### Candidate Answer
Given: Dilution factor DF = 50, DO_i = 8.4 mg/L, DO_5 = 2.4 mg/L, blank drop = 0.2 mg/L, k_10 = 0.1 day^-1 at 20 deg C.

1. BOD5 at 20 deg C:
BOD_5(20) = [(DO_i - DO_5) - blank] * DF = [(8.4 - 2.4) - 0.2] * 50 = 5.8 * 50 = 290.0 mg/L.

2. Ultimate First-Stage BOD (L_0):
BOD_5 = L_0 * (1 - 10^(-k_10 * t)) => 290.0 = L_0 * (1 - 10^(-0.1 * 5)) = L_0 * (1 - 0.31623) = 0.68377 * L_0.
L_0 = 290.0 / 0.68377 = 424.12 mg/L.

3. BOD5 at 27 deg C:
k_27 = k_20 * (1.047)^(27 - 20) = 0.1 * (1.047)^7 = 0.13793 day^-1.
Using exponential decay: BOD_5(27) = L_0 * (1 - e^(-k_27 * 5)) = 424.12 * (1 - e^(-0.68965)) = 424.12 * 0.4982 = 211.30 mg/L.
Final Answer: BOD5(20) = 290 mg/L, L_0 = 424.12 mg/L, BOD5(27) = 211.30 mg/L.

---

## CE13 — P1-RCC (15M) | `Tier 4 - Good Engineering`
**Question:** Design the tensile reinforcement for a rectangular RC beam (b = 300 mm, effective depth d = 500 mm, overall depth D = 550 mm) subjected to a factored bending moment Mu = 220 kN-m using M25 concrete and Fe 415 steel as per IS 456:2000.
**Word Count:** ~259 words

### Candidate Answer
Given: b = 300 mm, d = 500 mm, D = 550 mm, f_ck = 25 MPa (M25), f_y = 415 MPa (Fe 415), M_u = 220 kN-m = 220 x 10^6 N-mm.

1. Limiting Moment of Resistance (IS 456:2000 Cl. 38.1):
For Fe 415 steel, x_u,max / d = 0.48.
M_u,lim = 0.138 * f_ck * b * d^2 = 0.138 * 25 * 300 * 500^2 = 258.75 x 10^6 N-mm = 258.75 kN-m.
Since M_u (220 kN-m) < M_u,lim (258.75 kN-m), design as a singly reinforced under-reinforced section.

2. Area of Tension Steel (IS 456:2000 Annex G):
A_st = [0.5 * f_ck * b * d / f_y] * [1 - sqrt(1 - (4.6 * M_u) / (f_ck * b * d^2))]
= [(0.5 * 25 * 300 * 500) / 415] * [1 - sqrt(1 - (4.6 * 220e6) / (25 * 300 * 500^2))]
= 4518.07 * [1 - sqrt(1 - 0.53973)] = 4518.07 * (1 - 0.67843) = 1452.88 mm^2.
Provide 5 bars of 20 mm diameter (A_st,prov = 5 * 314.16 = 1570.80 mm^2 > 1452.88 mm^2).

3. Minimum & Maximum Steel Check (IS 456:2000 Cl. 26.5.1.1):
A_st,min = 0.85 * b * d / f_y = (0.85 * 300 * 500) / 415 = 307.23 mm^2.
A_st,max = 0.04 * b * D = 0.04 * 300 * 550 = 6600 mm^2.
Hence 307.23 mm^2 < 1570.80 mm^2 < 6600 mm^2 (OK).
Final Answer: Provide 5 nos. 20 mm dia Fe 415 bars (A_st,req = 1452.88 mm^2, A_st,prov = 1570.80 mm^2).

---

## CE14 — P1-Geotech (10M) | `Tier 4 - Good Engineering`
**Question:** A 6.0 m high vertical smooth retaining wall retains dry cohesionless backfill (gamma = 18 kN/m^3, phi = 30 deg) carrying a uniform surface surcharge q = 12 kPa. Compute the total active Rankine earth thrust per meter length and its height of application above the base.
**Word Count:** ~226 words

### Candidate Answer
Given: Wall height H = 6.0 m, dry sand (c = 0, phi = 30 deg, gamma = 18 kN/m^3), uniform surcharge q = 12 kPa.

1. Rankine Active Earth Pressure Coefficient:
K_a = (1 - sin 30) / (1 + sin 30) = (1 - 0.5) / (1 + 0.5) = 1/3.

2. Lateral Pressure Components:
- Due to uniform surcharge q: p_1 = K_a * q = (1/3) * 12 = 4.0 kPa (uniform rectangle over H = 6 m).
  Thrust P_1 = p_1 * H = 4.0 * 6.0 = 24.0 kN/m acting at centroid y_1 = H/2 = 3.0 m above base.
- Due to backfill soil: p_2 = K_a * gamma * H = (1/3) * 18 * 6.0 = 36.0 kPa at base (triangle).
  Thrust P_2 = 0.5 * p_2 * H = 0.5 * 36.0 * 6.0 = 108.0 kN/m acting at centroid y_2 = H/3 = 2.0 m above base.

3. Total Thrust & Line of Action:
Total active thrust P_a = P_1 + P_2 = 24.0 + 108.0 = 132.0 kN/m.
Taking moments about base: y_bar = (P_1 * y_1 + P_2 * y_2) / P_a = (24 * 3.0 + 108 * 2.0) / 132.0 = 288 / 132 = 2.182 m above base.
Final Answer: P_a = 132.0 kN/m acting at 2.182 m above base.

---

## CE15 — P2-OpenChannelFlow (15M) | `Tier 4 - Good Engineering`
**Question:** A horizontal rectangular open channel 3.0 m wide carries a discharge of 9.0 m^3/s. If a hydraulic jump forms at a pre-jump depth y1 = 0.40 m, compute the post-jump conjugate depth y2, head loss delta_E, and classify the jump.
**Word Count:** ~168 words

### Candidate Answer
Given: Rectangular channel b = 3.0 m, Q = 9.0 m^3/s, pre-jump depth y_1 = 0.40 m.

1. Pre-Jump Flow & Froude Number:
Unit discharge q = Q / b = 9.0 / 3.0 = 3.0 m^2/s.
Pre-jump velocity V_1 = q / y_1 = 3.0 / 0.40 = 7.50 m/s.
Froude number Fr_1 = V_1 / sqrt(g * y_1) = 7.50 / sqrt(9.81 * 0.40) = 7.50 / 1.981 = 3.786 (> 1, supercritical).

2. Conjugate Depth (Belanger Momentum Equation):
y_2 = (y_1 / 2) * [sqrt(1 + 8 * Fr_1^2) - 1] = 0.20 * [sqrt(1 + 8 * 3.786^2) - 1]
= 0.20 * [sqrt(115.66) - 1] = 0.20 * (10.755 - 1) = 1.951 m (~1.95 m).

3. Head Loss across Jump:
delta_E = (y_2 - y_1)^3 / (4 * y_1 * y_2) = (1.951 - 0.40)^3 / (4 * 0.40 * 1.951) = 3.732 / 3.122 = 1.195 m (~1.19 m).
Final Answer: y_2 = 1.95 m, head loss delta_E = 1.19 m.

---

## CE16 — P2-Surveying (20M) | `Tier 4 - Good Engineering`
**Question:** Adjust the following closed traverse ABCD using Bowditch's rule (perimeter = 800 m; lengths AB=200 m, BC=220 m, CD=180 m, DA=200 m; observed latitudes = [+200.10, +0.02, -199.98, +0.02] m; observed departures = [0.00, +219.95, -0.04, -220.03] m). Compute the closing error, relative precision, and adjusted coordinates taking A = (1000.00, 1000.00) m.
**Word Count:** ~242 words

### Candidate Answer
Given closed traverse ABCD with perimeter P = 200 + 220 + 180 + 200 = 800 m.

1. Closing Error & Relative Precision:
Sum of observed latitudes: sum(L) = +200.10 + 0.02 - 199.98 + 0.02 = +0.16 m.
Sum of observed departures: sum(D) = 0.00 + 219.95 - 0.04 - 220.03 = -0.12 m.
Linear closing error e = sqrt((+0.16)^2 + (-0.12)^2) = sqrt(0.0256 + 0.0144) = 0.20 m.
Relative precision = 1 : (P / e) = 1 : (800 / 0.20) = 1 : 4000.

2. Bowditch Corrections (Delta = -Error * l_i / P):
- AB (200 m): dL = -0.16*(200/800) = -0.040 m; dD = +0.12*(200/800) = +0.030 m => L' = +200.060, D' = +0.030 m.
- BC (220 m): dL = -0.16*(220/800) = -0.044 m; dD = +0.12*(220/800) = +0.033 m => L' = -0.024, D' = +219.983 m.
- CD (180 m): dL = -0.16*(180/800) = -0.036 m; dD = +0.12*(180/800) = +0.027 m => L' = -200.016, D' = -0.013 m.
- DA (200 m): dL = -0.16*(200/800) = -0.040 m; dD = +0.12*(200/800) = +0.030 m => L' = -0.020, D' = -220.000 m.
Check: sum(L') = 0.000 m, sum(D') = 0.000 m.

3. Adjusted Coordinates from A(1000.000, 1000.000):
B = (1200.060, 1000.030); C = (1200.036, 1220.013); D = (1000.020, 1220.000); back to A = (1000.000, 1000.000).
Final Answer: e = 0.20 m, Precision = 1:4000, Coordinates closed exactly at A.

---

## CE17 — P1-SOM (10M) | `Tier 5 - Topper Complete Rigor`
**Question:** A simply supported timber beam of rectangular section 150 mm wide x 300 mm deep over a 4.0 m span carries a central point load of 24 kN. Draw the FBD, SFD/BMD summary, and compute the maximum bending stress and maximum shear stress across the cross-section.
**Word Count:** ~253 words

### Candidate Answer
**1. FBD, Support Reactions, SFD & BMD:**
[FBD Sketch: Beam AB (L = 4.0 m), hinged at A, roller at B, downward central load W = 24 kN at C (x = 2.0 m), upward reactions R_A, R_B].
Equilibrium: sum(F_y) = 0 => R_A + R_B = 24 kN; by symmetry R_A = R_B = 12.0 kN.
- SFD: Constant +12.0 kN on AC, drops by 24 kN at C, constant -12.0 kN on CB => V_max = 12.0 kN = 12,000 N.
- BMD: Linear triangle peaking at mid-span C => M_max = W*L/4 = (24 * 4.0)/4 = 24.0 kN-m = 24 x 10^6 N-mm (zero at A, B).

**2. Maximum Bending Stress (Flexure Formula M/I = sigma/y):**
Section dimensions: b = 150 mm, d = 300 mm.
Section modulus Z = I / y_max = (b * d^2) / 6 = (150 * 300^2) / 6 = 2.25 x 10^6 mm^3.
sigma_max = M_max / Z = (24 x 10^6 N-mm) / (2.25 x 10^6 mm^3) = 10.67 MPa (compression at top, tension at bottom, linear profile).

**3. Maximum Shear Stress (Parabolic Distribution):**
Average shear stress tau_avg = V_max / (b * d) = 12,000 / (150 * 300) = 0.2667 MPa.
For a rectangular section, parabolic shear stress peaks at the neutral axis: tau_max = 1.5 * tau_avg = 1.5 * 0.2667 = 0.40 MPa (zero at extreme top/bottom fibers).
[Boxed Final Answer: M_max = 24.0 kN-m, V_max = 12.0 kN, sigma_max = 10.67 MPa, tau_max = 0.40 MPa]

---

## CE18 — P1-StructuralAnalysis (15M) | `Tier 5 - Topper Complete Rigor`
**Question:** Analyze the two-span continuous beam ABC (span AB = 4.0 m fixed at A carrying UDL 24 kN/m; span BC = 6.0 m simply supported at C carrying a central point load 40 kN; uniform EI) using Hardy Cross Moment Distribution Method. Compute all support moments and verify joint equilibrium.
**Word Count:** ~318 words

### Candidate Answer
**1. Sign Convention, Modified Stiffness & Distribution Factors:**
[Beam Diagram: Fixed A --(AB=4 m, w=24 kN/m)-- Support B --(BC=6 m, W=40 kN at mid)-- Roller C].
Sign convention: Clockwise end moments = (+), Counter-clockwise = (-).
Because far end C is simply supported (pinned/roller, M_CB = 0), use modified stiffness for BC:
K_BA = EI / L_AB = EI / 4; K_BC = (3/4) * (EI / L_BC) = (3/4) * (EI / 6) = EI / 8.
Total stiffness at B: sum(K) = EI/4 + EI/8 = 3*EI/8.
DF_BA = (EI/4) / (3*EI/8) = 2/3; DF_BC = (EI/8) / (3*EI/8) = 1/3 (Check: 2/3 + 1/3 = 1.00).

**2. Fixed-End Moments (FEMs):**
- Span AB: M_FAB = -w*L^2/12 = -24*(4^2)/12 = -32.00 kN-m; M_FBA = +32.00 kN-m.
- Span BC: M_FBC = -W*L/8 = -40*(6)/8 = -30.00 kN-m; M_FCB = +30.00 kN-m.

**3. Moment Distribution Table (Single-Step Exact with Modified Stiffness):**
- Step 1 (Release end C): Apply -30.00 at C so M_CB = 0; carry-over (COF = 0.5) = -15.00 to BC => adjusted M'_FBC = -30.00 - 15.00 = -45.00 kN-m.
- Step 2 (Balance Joint B): Net imbalance at B = +32.00 - 45.00 = -13.00 kN-m. Balancing moment = +13.00 kN-m.
  Distribute: Delta_BA = (2/3)*(+13.00) = +8.67 kN-m; Delta_BC = (1/3)*(+13.00) = +4.33 kN-m.
- Step 3 (Carry-over to fixed A; zero CO to released C): CO_AB = 0.5 * (+8.67) = +4.33 kN-m.

**4. Final Support Moments & Equilibrium Verification:**
- M_AB = -32.00 + 4.33 = -27.67 kN-m (hogging).
- M_BA = +32.00 + 8.67 = +40.67 kN-m (hogging on B).
- M_BC = -45.00 + 4.33 = -40.67 kN-m (hogging on B).
- M_CB = 0.00 kN-m.
Equilibrium check at joint B: M_BA + M_BC = +40.67 - 40.67 = 0.00 (satisfied!).
[Boxed Final Answer: M_AB = -27.67 kN-m, M_BA = +40.67 kN-m, M_BC = -40.67 kN-m, M_CB = 0]

---

## CE19 — P2-Hydrology (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** Route an inflow flood hydrograph I = [20, 60, 120, 90, 50, 20] m^3/s at 6-hour intervals (t = 0, 6, 12, 18, 24, 30 h) through a river reach using the Muskingum method with K = 12 h and x = 0.20, given initial outflow O_0 = 20 m^3/s. Verify the routing stability criterion, compute C0, C1, C2, tabulate outflows, and state peak attenuation and time lag.
**Word Count:** ~345 words

### Candidate Answer
**1. Muskingum Stability Criterion & Coefficients:**
Given: K = 12 h, x = 0.20, time step dt = 6 h.
Stability check for non-negative coefficients: 2*K*x <= dt <= 2*K*(1 - x).
2*K*x = 2*(12)*(0.20) = 4.8 h <= 6.0 h <= 2*(12)*(0.80) = 19.2 h (satisfied; all C_i > 0).
Denominator D = K - K*x + 0.5*dt = 12 - 2.4 + 3.0 = 12.6 h.
- C_0 = (-K*x + 0.5*dt) / D = (-2.4 + 3.0) / 12.6 = 0.6 / 12.6 = 0.04762.
- C_1 = (K*x + 0.5*dt) / D = (2.4 + 3.0) / 12.6 = 5.4 / 12.6 = 0.42857.
- C_2 = (K - K*x - 0.5*dt) / D = (12 - 2.4 - 3.0) / 12.6 = 6.6 / 12.6 = 0.52381.
Check sum: C_0 + C_1 + C_2 = 0.04762 + 0.42857 + 0.52381 = 1.00000.

**2. Step-by-Step Routing Equation: O_{j+1} = C_0*I_{j+1} + C_1*I_j + C_2*O_j:**
- t = 0 h: I_0 = 20.00, O_0 = 20.00 m^3/s.
- t = 6 h: O_1 = 0.04762(60) + 0.42857(20) + 0.52381(20) = 2.857 + 8.571 + 10.476 = 21.90 m^3/s.
- t = 12 h: O_2 = 0.04762(120) + 0.42857(60) + 0.52381(21.905) = 5.714 + 25.714 + 11.474 = 42.90 m^3/s.
- t = 18 h: O_3 = 0.04762(90) + 0.42857(120) + 0.52381(42.902) = 4.286 + 51.429 + 22.473 = 78.19 m^3/s.
- t = 24 h: O_4 = 0.04762(50) + 0.42857(90) + 0.52381(78.187) = 2.381 + 38.571 + 40.955 = 81.91 m^3/s.
- t = 30 h: O_5 = 0.04762(20) + 0.42857(50) + 0.52381(81.908) = 0.952 + 21.429 + 42.904 = 65.28 m^3/s.

**3. Peak Attenuation & Time Lag:**
- Peak Inflow I_max = 120.00 m^3/s at t = 12 h; Peak Outflow O_max = 81.91 m^3/s at t = 24 h.
- Peak Attenuation = 120.00 - 81.91 = 38.09 m^3/s (31.7% reduction); Time Lag = 24 - 12 = 12 h.
[Boxed Final Answer: O = [20.00, 21.90, 42.90, 78.19, 81.91, 65.28] m^3/s; Attenuation = 38.09 m^3/s; Lag = 12 h]

---

## CE20 — P2-Environmental (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** Design an Activated Sludge Process (ASP) aeration tank for a town of 50,000 population (water supply = 150 LPCD, 80% sewage conversion, raw BOD5 = 250 mg/L, 30% BOD removed in primary clarifier, target effluent BOD5 = 20 mg/L). Take F/M = 0.35/day, MLSS X = 3000 mg/L, return sludge Xr = 10,000 mg/L, Y = 0.50, kd = 0.06/day. Verify HRT, SRT, and recirculation ratio per CPHEEO manual.
**Word Count:** ~350 words

### Candidate Answer
**1. Flow & Influent Substrate Computation:**
[Process Flowsheet: Raw Sewage -> Primary Clarifier (30% BOD removal) -> Aeration Tank (V, X=3000 mg/L) -> Secondary Clarifier -> Effluent (S=20 mg/L) + RAS (Q_r, X_r=10,000 mg/L)].
Design sewage flow Q = 50,000 * 150 LPCD * 0.80 = 6,000,000 L/day = 6.0 MLD = 6,000 m^3/day.
Influent BOD5 entering aeration tank after 30% primary removal: S_0 = 250 * (1 - 0.30) = 175 mg/L = 0.175 kg/m^3.
Daily BOD5 load entering aeration tank = Q * S_0 = 6,000 * 0.175 = 1,050 kg/day.

**2. Aeration Tank Volume & Dimensions:**
Using F/M = (Q * S_0) / (V * X) = 0.35 day^-1 with X = 3,000 mg/L = 3.0 kg/m^3:
V = (1,050 kg/day) / (0.35 * 3.0) = 1,000 m^3.
Provide 2 parallel aeration tanks of volume 500 m^3 each: liquid depth H = 4.0 m (+ 0.5 m freeboard), width W = 5.0 m, length L = 500 / (4.0 * 5.0) = 25.0 m.

**3. Hydraulic Retention Time (HRT), Volumetric Loading & Recirculation Ratio:**
- HRT theta = V / Q = 1,000 / 6,000 day = 4.0 hours (satisfies CPHEEO 4–6 h criterion).
- Volumetric BOD loading = (Q * S_0) / V = 1,050 / 1,000 = 1.05 kg BOD5/(m^3.day).
- Recirculation ratio R = Q_r / Q = X / (X_r - X) = 3,000 / (10,000 - 3,000) = 3/7 = 0.4286 (42.9% of Q = 2.57 MLD; satisfies 0.25–0.50 range).

**4. Solids Retention Time (SRT / Mean Cell Residence Time theta_c) & Effluent Check:**
1 / theta_c = Y * [Q * (S_0 - S) / (V * X)] - k_d
= 0.50 * [6,000 * (175 - 20) / (1,000 * 3,000)] - 0.06 = 0.50 * 0.310 - 0.06 = 0.155 - 0.06 = 0.095 day^-1.
Hence theta_c = 1 / 0.095 = 10.53 days (satisfies CPHEEO 5–15 days for conventional ASP).
[Boxed Final Answer: V = 1,000 m^3 (2 tanks 25 m x 5 m x 4 m), HRT = 4.0 h, R = 42.9%, SRT = 10.53 days]

---
