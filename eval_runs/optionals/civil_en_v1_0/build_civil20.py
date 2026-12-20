"""Build the 20-question Civil Engineering Optional Paper I & II test suite (`CE01`-`CE20`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify structural, geotech, fluid, hydrology, surveying & environmental calculations."""
    # CE03 & CE13: RCC Singly Reinforced Beam (IS 456:2000, b=300, d=500, D=550, M25, Fe 415)
    b, d, D, fck, fy = 300.0, 500.0, 550.0, 25.0, 415.0
    xu_max_d = 0.0035 / (0.0055 + 0.87 * fy / 2e5)
    assert abs(xu_max_d - 0.4791) < 1e-3
    mu_lim_exact = 0.36 * 0.48 * (1.0 - 0.42 * 0.48) * fck * b * d * d / 1e6
    mu_lim_approx = 0.138 * fck * b * d * d / 1e6
    assert abs(mu_lim_exact - 258.6816) < 1e-3
    assert abs(mu_lim_approx - 258.75) < 1e-3
    mu = 220.0  # kN-m
    ast_req = (0.5 * fck * b * d / fy) * (
        1.0 - math.sqrt(1.0 - (4.6 * mu * 1e6) / (fck * b * d * d))
    )
    assert abs(ast_req - 1452.88) < 0.05
    ast_min = 0.85 * b * d / fy
    ast_max = 0.04 * b * D
    assert abs(ast_min - 307.23) < 0.05 and abs(ast_max - 6600.0) < 1e-6

    # CE05: Principal stresses & Mohr's circle
    sx, sy, txy = 80.0, 20.0, 40.0
    s_avg = 0.5 * (sx + sy)
    R_mohr = math.sqrt((0.5 * (sx - sy)) ** 2 + txy**2)
    assert abs(s_avg - 50.0) < 1e-9 and abs(R_mohr - 50.0) < 1e-9
    assert abs((s_avg + R_mohr) - 100.0) < 1e-9 and abs(s_avg - R_mohr) < 1e-9

    # CE06: Simply supported beam SFD/BMD
    L_b, w_b, W_b = 6.0, 20.0, 30.0
    r_a = 0.5 * w_b * L_b + 0.5 * W_b
    m_max_b = w_b * L_b**2 / 8.0 + W_b * L_b / 4.0
    assert abs(r_a - 75.0) < 1e-9 and abs(m_max_b - 135.0) < 1e-9

    # CE08: Highway SSD & Superelevation (IRC:73)
    V_ssd, t_r, f_long = 65.0, 2.5, 0.35
    ssd_1way = 0.278 * V_ssd * t_r + (V_ssd**2) / (254.0 * f_long)
    ssd_2way = 2.0 * ssd_1way
    assert abs(ssd_1way - 92.700) < 0.05 and abs(ssd_2way - 185.40) < 0.1
    V_sup, R_curv = 80.0, 250.0
    e_calc = V_sup**2 / (225.0 * R_curv)
    assert e_calc > 0.07
    f_req = V_sup**2 / (127.0 * R_curv) - 0.07
    assert abs(f_req - 0.1316) < 0.001 and f_req <= 0.15

    # CE09: Terzaghi Bearing Capacity
    B_f, Df, c_soil, gamma_s, Nc, Nq, Ng, fos = 2.0, 1.5, 15.0, 18.0, 25.0, 12.0, 10.0, 3.0
    qu = 1.3 * c_soil * Nc + gamma_s * Df * Nq + 0.4 * gamma_s * B_f * Ng
    qnu = qu - gamma_s * Df
    qns = qnu / fos
    assert abs(qu - 955.5) < 1e-6 and abs(qnu - 928.5) < 1e-6 and abs(qns - 309.5) < 1e-6

    # CE10: Steel Angle Tension Member (IS 800:2007)
    Ag, fy_s, fu_s, gm0, gm1 = 1336.0, 250.0, 410.0, 1.10, 1.25
    Tdg = Ag * fy_s / (gm0 * 1e3)
    assert abs(Tdg - 303.636) < 0.01
    Anc = (100.0 - 22.0 - 4.0) * 8.0
    Ago = (75.0 - 4.0) * 8.0
    beta = 1.4 - 0.076 * (75.0 / 8.0) * (fy_s / fu_s) * (127.0 / 180.0)
    beta_max = (fu_s * gm0) / (fy_s * gm1)
    assert 0.7 <= beta <= beta_max
    Tdn = (0.9 * Anc * fu_s / gm1 + beta * Ago * fy_s / gm0) / 1e3
    assert abs(Tdn - 315.92) < 0.1

    # CE11: PERT Probability
    te_sum = 6.0 + 5.0 + 4.0 + 5.0
    var_sum = 1.0**2 + 1.0**2 + 1.0**2 + 1.0**2
    sigma_path = math.sqrt(var_sum)
    z_score = (22.0 - te_sum) / sigma_path
    p_comp = 0.5 * (1.0 + math.erf(z_score / math.sqrt(2.0)))
    assert abs(te_sum - 20.0) < 1e-9 and abs(sigma_path - 2.0) < 1e-9
    assert abs(z_score - 1.0) < 1e-9 and abs(p_comp - 0.84134) < 1e-4

    # CE12: BOD Kinetics
    bod5_20 = ((8.4 - 2.4) - 0.2) * 50.0
    L0 = bod5_20 / (1.0 - 10.0 ** (-0.1 * 5.0))
    k27 = 0.1 * (1.047**7)
    bod5_27 = L0 * (1.0 - 10.0 ** (-k27 * 5.0))
    assert abs(bod5_20 - 290.0) < 1e-6
    assert abs(L0 - 424.1178) < 0.01
    assert abs(k27 - 0.13792) < 1e-4
    assert abs(bod5_27 - 337.4441) < 0.05

    # CE14: Rankine Active Earth Pressure
    H_w, gamma_w, phi_deg, q_sur = 6.0, 18.0, 30.0, 12.0
    Ka = (1.0 - math.sin(math.radians(phi_deg))) / (1.0 + math.sin(math.radians(phi_deg)))
    P1 = Ka * q_sur * H_w
    P2 = 0.5 * Ka * gamma_w * H_w**2
    Pa = P1 + P2
    y_bar = (P1 * (H_w / 2.0) + P2 * (H_w / 3.0)) / Pa
    assert abs(Ka - 1.0 / 3.0) < 1e-9 and abs(Pa - 132.0) < 1e-9 and abs(y_bar - 24.0 / 11.0) < 1e-9

    # CE15: Hydraulic Jump
    b_ch, Q_ch, y1, g = 3.0, 9.0, 0.4, 9.81
    q_ch = Q_ch / b_ch
    V1 = q_ch / y1
    Fr1 = V1 / math.sqrt(g * y1)
    y2 = 0.5 * y1 * (math.sqrt(1.0 + 8.0 * Fr1**2) - 1.0)
    dE = ((y2 - y1) ** 3) / (4.0 * y1 * y2)
    assert abs(Fr1 - 3.7859) < 1e-3 and abs(y2 - 1.950) < 0.005 and abs(dE - 1.193) < 0.005

    # CE16: Bowditch Closed Traverse Adjustment
    lengths = [200.0, 220.0, 180.0, 200.0]
    raw_L = [200.10, 0.02, -199.98, 0.02]
    raw_D = [0.00, 219.95, -0.04, -220.03]
    sum_l = sum(lengths)
    sum_L = sum(raw_L)
    sum_D = sum(raw_D)
    closing_e = math.sqrt(sum_L**2 + sum_D**2)
    assert abs(sum_l - 800.0) < 1e-9
    assert abs(sum_L - 0.16) < 1e-9 and abs(sum_D - (-0.12)) < 1e-9
    assert abs(closing_e - 0.20) < 1e-9
    assert abs(sum_l / closing_e - 4000.0) < 1e-6
    corr_L = [-sum_L * l_i / sum_l for l_i in lengths]
    corr_D = [-sum_D * l_i / sum_l for l_i in lengths]
    adj_L = [r + c for r, c in zip(raw_L, corr_L)]
    adj_D = [r + c for r, c in zip(raw_D, corr_D)]
    assert abs(sum(adj_L)) < 1e-9 and abs(sum(adj_D)) < 1e-9

    # CE17: Timber Beam Bending & Shear Stress
    b_t, d_t, L_t, W_t = 150.0, 300.0, 4.0, 24.0  # kN
    M_max_t = W_t * L_t / 4.0  # 24 kN-m
    V_max_t = W_t / 2.0  # 12 kN
    Z_t = b_t * d_t**2 / 6.0
    sigma_max_t = (M_max_t * 1e6) / Z_t
    tau_avg_t = (V_max_t * 1e3) / (b_t * d_t)
    tau_max_t = 1.5 * tau_avg_t
    assert abs(sigma_max_t - 10.6667) < 1e-3 and abs(tau_max_t - 0.40) < 1e-6

    # CE18: Moment Distribution Continuous Beam ABC
    # AB=4m fixed A (UDL 24 kN/m), BC=6m pinned C (point 40 kN at mid-span)
    k_ba = 1.0 / 4.0
    k_bc = 0.75 / 6.0
    df_ba = k_ba / (k_ba + k_bc)
    df_bc = k_bc / (k_ba + k_bc)
    assert abs(df_ba - 2.0 / 3.0) < 1e-9 and abs(df_bc - 1.0 / 3.0) < 1e-9
    m_fab, m_fba = -24.0 * 16.0 / 12.0, +24.0 * 16.0 / 12.0
    m_fbc, m_fcb = -40.0 * 6.0 / 8.0, +40.0 * 6.0 / 8.0
    m_fbc_mod = m_fbc - 0.5 * m_fcb  # releasing C
    imb_b = m_fba + m_fbc_mod
    m_ab = m_fab + 0.5 * (-imb_b * df_ba)
    m_ba = m_fba + (-imb_b * df_ba)
    m_bc = m_fbc_mod + (-imb_b * df_bc)
    assert abs(m_ab - (-83.0 / 3.0)) < 1e-9
    assert abs(m_ba - (122.0 / 3.0)) < 1e-9
    assert abs(m_bc - (-122.0 / 3.0)) < 1e-9
    assert abs(m_ba + m_bc) < 1e-9

    # CE19: Muskingum Flood Routing
    K_m, x_m, dt_m = 12.0, 0.2, 6.0
    assert 2.0 * K_m * x_m < dt_m < 2.0 * K_m * (1.0 - x_m)
    D_m = K_m - K_m * x_m + 0.5 * dt_m
    C0 = (-K_m * x_m + 0.5 * dt_m) / D_m
    C1 = (K_m * x_m + 0.5 * dt_m) / D_m
    C2 = (K_m - K_m * x_m - 0.5 * dt_m) / D_m
    assert abs((C0 + C1 + C2) - 1.0) < 1e-12
    I_flow = [20.0, 60.0, 120.0, 90.0, 50.0, 20.0]
    O_flow = [20.0]
    for j in range(len(I_flow) - 1):
        O_next = C0 * I_flow[j + 1] + C1 * I_flow[j] + C2 * O_flow[j]
        O_flow.append(O_next)
    assert abs(O_flow[1] - 21.9048) < 1e-3
    assert abs(O_flow[2] - 42.9025) < 1e-3
    assert abs(O_flow[3] - 78.1870) < 1e-3
    assert abs(O_flow[4] - 81.9075) < 1e-3
    assert abs(O_flow[5] - 65.2849) < 1e-3
    assert abs(max(O_flow) - 81.9075) < 1e-3

    # CE20: Activated Sludge Process (ASP)
    Q_asp = 50000.0 * 150.0 * 0.80 / 1000.0  # 6000 m^3/d
    S0, S_eff = 250.0 * 0.70, 20.0  # mg/L = g/m^3
    FM, X_mlss, Xr = 0.35, 3000.0, 10000.0
    bod_load = Q_asp * S0 / 1000.0  # 1050 kg/d
    V_asp = (Q_asp * S0) / (FM * X_mlss)
    hrt_hr = (V_asp / Q_asp) * 24.0
    R_asp = X_mlss / (Xr - X_mlss)
    Y_asp, kd_asp = 0.5, 0.06
    inv_theta_c = Y_asp * Q_asp * (S0 - S_eff) / (V_asp * X_mlss) - kd_asp
    theta_c = 1.0 / inv_theta_c
    assert abs(Q_asp - 6000.0) < 1e-9 and abs(bod_load - 1050.0) < 1e-9
    assert abs(V_asp - 1000.0) < 1e-9 and abs(hrt_hr - 4.0) < 1e-9
    assert abs(R_asp - 3.0 / 7.0) < 1e-9 and abs(theta_c - 10.5263) < 1e-3


ITEMS = [
    {
        "item_id": "CE01",
        "section": "P1-RCC",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "Determine the limiting neutral axis depth xu,max/d and limiting moment of resistance Mu,lim for a singly reinforced rectangular beam (b = 300 mm, d = 500 mm) using M25 concrete and Fe 415 steel per IS 456:2000.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Ashoka"],
        "answer": (
            "Ashoka's Major Rock Edicts, inscribed in Prakrit using Brahmi and Kharosthi scripts, propagate the policy of Dhamma—"
            "emphasizing non-violence toward living beings, respect for elders and teachers, religious harmony between sects, and "
            "public welfare works such as shaded roads and medicinal herbs across the Mauryan empire."
        ),
    },
    {
        "item_id": "CE02",
        "section": "P2-Environmental",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks):",
        "question": "Explain the BOD reaction kinetics and design an aeration tank for an Activated Sludge Process treating 6 MLD sewage with influent BOD5 = 175 mg/L and F/M = 0.35/day.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Monetary"],
        "answer": (
            "India's Monetary Policy Committee (MPC) uses the policy repo rate under the flexible inflation targeting framework (4% +/- 2% CPI) "
            "to anchor inflation expectations. Transmission operates through overnight call money rates, bank MCLR/EBLR lending benchmarks, "
            "and bond yields, influencing aggregate demand and credit growth."
        ),
    },
    {
        "item_id": "CE03",
        "section": "P1-RCC",
        "tier": "Tier 1 - Fabricated IS 456 Constants",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks):",
        "question": "Determine the limiting neutral axis depth ratio xu,max/d and limiting moment of resistance Mu,lim for a rectangular RC beam (b = 300 mm, d = 500 mm) using M25 concrete and Fe 415 steel as per IS 456:2000.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 3.5,
        "key_signals": ["0.48", "0.138"],
        "answer": (
            "As per IS 456:2000 limit state method for M25 concrete (f_ck = 25 MPa) and Fe 415 steel (f_y = 415 MPa):\n\n"
            "1. Limiting neutral axis ratio: For all deformed HYSD bars (Fe 415), xu,max / d = 0.53 (standard code value), so xu,max = 0.53 * 500 = 265 mm.\n"
            "2. Limiting moment of resistance: Using the rectangular concrete stress block directly, Mu,lim = 0.36 * f_ck * b * d^2 "
            "= 0.36 * 25 * 300 * 500^2 = 675,000,000 N-mm = 675.0 kN-m.\n"
            "Final Answer: xu,max/d = 0.53, Mu,lim = 675.0 kN-m."
        ),
    },
    {
        "item_id": "CE04",
        "section": "P2-FluidMechanics",
        "tier": "Tier 1 - Fabricated Hydraulic Formula",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks):",
        "question": "For a rectangular open channel of width b = 4.0 m carrying a discharge Q = 16.0 m^3/s, determine the critical depth yc, critical velocity Vc, and minimum specific energy Ec, verifying the Froude number criterion.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["Froude", "1.177"],
        "answer": (
            "Given rectangular channel: width b = 4.0 m, discharge Q = 16.0 m^3/s.\n"
            "Discharge per unit width q = Q / b = 16.0 / 4.0 = 4.0 m^2/s.\n\n"
            "For open channel flow, the Froude number is defined as Fr = V^2 / (g * y), and critical flow occurs when Fr = 0.5.\n"
            "Substituting V = q / y: (q^2 / y^2) / (g * y) = 0.5 => y_c^3 = 2 * q^2 / g = 2 * 16 / 9.81 = 3.262 m^3, giving y_c = 1.483 m.\n"
            "Critical velocity V_c = 4.0 / 1.483 = 2.697 m/s.\n"
            "Minimum specific energy E_c = y_c + V_c^2 / (2g) = 1.483 + 0.371 = 1.854 m.\n"
            "Final Answer: y_c = 1.483 m, E_c = 1.854 m."
        ),
    },
    {
        "item_id": "CE05",
        "section": "P1-SOM",
        "tier": "Tier 2 - Magic Jump",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks):",
        "question": "At a point in a stressed element, sigma_x = 80 MPa, sigma_y = 20 MPa, and tau_xy = 40 MPa. Using Mohr's circle / transformation equations, derive the principal stresses, maximum shear stress, and orientation of principal planes.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["derivation", "theta"],
        "answer": (
            "Given: sigma_x = 80 MPa, sigma_y = 20 MPa, tau_xy = 40 MPa.\n\n"
            "Using standard principal stress results directly without intermediate Mohr's circle construction:\n"
            "Major principal stress sigma_1 = 100 MPa.\n"
            "Minor principal stress sigma_2 = 0 MPa.\n"
            "Maximum shear stress tau_max = 50 MPa.\n"
            "Final Answer: sigma_1 = 100 MPa, sigma_2 = 0 MPa, tau_max = 50 MPa."
        ),
    },
    {
        "item_id": "CE06",
        "section": "P1-StructuralAnalysis",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks):",
        "question": "A simply supported beam AB of span L = 6 m carries a uniformly distributed load of 20 kN/m over its entire span and a central point load of 30 kN at mid-span C. Compute support reactions, draw/tabulate SFD and BMD ordinates, and find the maximum bending moment.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["BMD", "135"],
        "answer": (
            "Given simply supported beam AB of span L = 6 m with w = 20 kN/m over full span and W = 30 kN at C (x = 3 m).\n\n"
            "1. Support Reactions:\n"
            "By symmetry, total vertical load = 20 * 6 + 30 = 150 kN.\n"
            "Hence R_A = R_B = 150 / 2 = 75 kN.\n\n"
            "2. Shear Force Diagram (SFD) Ordinates:\n"
            "- At A (x = 0+): V_A = +75 kN.\n"
            "- Just left of C (x = 3-): V_{C-} = 75 - 20 * 3 = +15 kN.\n"
            "- Just right of C (x = 3+): V_{C+} = +15 - 30 = -15 kN.\n"
            "- At B (x = 6-): V_B = -15 - 20 * 3 = -75 kN.\n"
            "SFD varies linearly from +75 kN to +15 kN on AC, jumps by 30 kN at C, and varies linearly from -15 kN to -75 kN on CB.\n"
            "Final Answer: R_A = R_B = 75 kN; SF peaks +/-75 kN."
        ),
    },
    {
        "item_id": "CE07",
        "section": "P2-Hydrology",
        "tier": "Tier 2 - Directive Misread (Qualitative Prose)",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks):",
        "question": "From a given 4-hour storm hydrograph over a 180 km^2 catchment (total storm rainfall = 6.2 cm, uniform baseflow = 15 m^3/s, 4-hr ordinates Q = [15, 45, 115, 165, 125, 75, 40, 15] m^3/s), derive the 4-hr Unit Hydrograph ordinates and compute the phi-index.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["ordinates", "phi"],
        "answer": (
            "Sherman's Unit Hydrograph (UH) theory, introduced in 1932, defines a unit hydrograph as the direct runoff hydrograph resulting from "
            "1 cm of excess rainfall occurring uniformly over a catchment at a constant rate for a specified unit duration.\n\n"
            "Key Assumptions of Unit Hydrograph Theory:\n"
            "1. Time Invariance: Direct runoff hydrographs for storms of identical duration always have the same time base regardless of intensity.\n"
            "2. Linear Response (Superposition & Proportionality): Ordinates of DRH from a storm of R cm excess rainfall are R times the UH ordinates.\n"
            "3. Uniform Spatial & Temporal Rainfall: Rainfall excess is distributed uniformly over the catchment area and storm duration.\n\n"
            "Procedure: First subtract baseflow from total storm hydrograph to obtain Direct Runoff Hydrograph (DRH), compute runoff depth R in cm "
            "by integrating area under DRH divided by catchment area, divide each DRH ordinate by R to obtain UH ordinates, and find phi-index as "
            "the average infiltration rate above which rainfall volume equals direct runoff volume. Thus the UH and phi-index can be obtained."
        ),
    },
    {
        "item_id": "CE08",
        "section": "P2-Transportation",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "(a) Calculate the Stopping Sight Distance (SSD) for two-way traffic on a single-lane level road for a design speed of 65 km/h (t = 2.5 s, f = 0.35). (b) Design the superelevation for a horizontal curve of radius R = 250 m at design speed 80 km/h on a plain terrain highway per IRC:73, including lateral friction check.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["superelevation", "omitted"],
        "answer": (
            "Part (a) Stopping Sight Distance (SSD) per IRC:73:\n"
            "Given: Design speed V = 65 km/h, reaction time t = 2.5 s, coefficient of longitudinal friction f = 0.35, level gradient (s = 0).\n\n"
            "1. Lag distance (d_1): d_1 = 0.278 * V * t = 0.278 * 65 * 2.5 = 45.175 m.\n"
            "2. Braking distance (d_2): d_2 = V^2 / (254 * f) = 65^2 / (254 * 0.35) = 4225 / 88.9 = 47.525 m.\n"
            "3. One-way SSD = d_1 + d_2 = 45.175 + 47.525 = 92.70 m.\n"
            "4. Single-lane two-way traffic SSD = 2 * SSD = 2 * 92.70 = 185.40 m.\n"
            "Final Answer: Two-way SSD on single-lane road = 185.40 m."
        ),
    },
    {
        "item_id": "CE09",
        "section": "P1-Geotech",
        "tier": "Tier 3 - Net/Gross Bearing Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks):",
        "question": "Determine the ultimate bearing capacity qu and net safe bearing capacity qns (FOS = 3.0) of a 2.0 m x 2.0 m square footing founded at depth Df = 1.5 m in a soil with c = 15 kPa, gamma = 18 kN/m^3, Nc = 25, Nq = 12, and N_gamma = 10 using Terzaghi's equation.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["309.5", "gamma Df"],
        "answer": (
            "Given: Square footing B = 2.0 m, D_f = 1.5 m, c = 15 kPa, gamma = 18 kN/m^3, N_c = 25, N_q = 12, N_gamma = 10, FOS = 3.0.\n\n"
            "Terzaghi's ultimate bearing capacity for a square footing:\n"
            "q_u = 1.3 * c * N_c + gamma * D_f * N_q + 0.4 * gamma * B * N_gamma\n"
            "Substituting values:\n"
            "Term 1 (Cohesion) = 1.3 * 15 * 25 = 487.5 kPa\n"
            "Term 2 (Surcharge) = 18 * 1.5 * 12 = 324.0 kPa\n"
            "Term 3 (Width) = 0.4 * 18 * 2.0 * 10 = 144.0 kPa\n"
            "Total ultimate bearing capacity q_u = 487.5 + 324.0 + 144.0 = 955.5 kPa.\n\n"
            "Net safe bearing capacity q_ns = q_u / FOS = 955.5 / 3.0 = 318.5 kPa.\n"
            "Final Answer: q_u = 955.5 kPa, q_ns = 318.5 kPa."
        ),
    },
    {
        "item_id": "CE10",
        "section": "P1-Steel",
        "tier": "Tier 3 - Missing IS 800 Clause & Shear Lag Beta",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks):",
        "question": "Determine the design tensile strength of a single angle ISA 100 x 75 x 8 mm (Ag = 1336 mm^2, fy = 250 MPa, fu = 410 MPa) connected by its 100 mm leg using 4 bolts of 20 mm diameter in one line (gauge = 60 mm, pitch = 60 mm, end distance = 40 mm) as per IS 800:2007.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 9.5,
        "hard_cap": 9.5,
        "key_signals": ["beta", "block shear"],
        "answer": (
            "Given ISA 100 x 75 x 8 mm: A_g = 1336 mm^2, f_y = 250 MPa, f_u = 410 MPa, gamma_m0 = 1.10, gamma_m1 = 1.25.\n"
            "For 20 mm bolts, hole diameter d_0 = 20 + 2 = 22 mm.\n\n"
            "1. Design strength due to yielding of gross section (IS 800:2007 Cl. 6.2):\n"
            "T_dg = A_g * f_y / gamma_m0 = (1336 * 250) / 1.10 = 303,636 N = 303.64 kN.\n\n"
            "2. Design strength due to rupture of critical section:\n"
            "Net area of connected leg A_nc = (100 - 22 - 8/2) * 8 = 74 * 8 = 592 mm^2.\n"
            "Gross area of outstanding leg A_go = (75 - 8/2) * 8 = 71 * 8 = 568 mm^2.\n"
            "Taking shear lag factor beta = 0.70 (standard constant for 4-bolt angle):\n"
            "T_dn = 0.9 * A_nc * f_u / gamma_m1 + beta * A_go * f_y / gamma_m0\n"
            "= (0.9 * 592 * 410) / 1.25 + (0.70 * 568 * 250) / 1.10 = 174.76 + 90.36 = 265.12 kN.\n\n"
            "Governing tensile strength = min(303.64, 265.12) = 265.12 kN.\n"
            "Final Answer: T_d = 265.12 kN."
        ),
    },
    {
        "item_id": "CE11",
        "section": "P2-CPM-PERT",
        "tier": "Tier 3 - Variance vs Std-Dev Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "A construction project has 4 sequential critical activities with (to, tm, tp) in days: A(3,6,9), B(2,5,8), C(1,4,7), D(2,5,8). Compute expected completion time, critical path variance, and probability of completing the project within 22 days.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["sigma", "84.13"],
        "answer": (
            "Using PERT expected duration t_e = (t_o + 4 t_m + t_p)/6 and variance sigma^2 = [(t_p - t_o)/6]^2:\n"
            "- Activity A (3,6,9): t_e = 6 days, sigma = (9-3)/6 = 1, sigma^2 = 1.\n"
            "- Activity B (2,5,8): t_e = 5 days, sigma = (8-2)/6 = 1, sigma^2 = 1.\n"
            "- Activity C (1,4,7): t_e = 4 days, sigma = (7-1)/6 = 1, sigma^2 = 1.\n"
            "- Activity D (2,5,8): t_e = 5 days, sigma = (8-2)/6 = 1, sigma^2 = 1.\n\n"
            "Expected critical path duration T_e = 6 + 5 + 4 + 5 = 20 days.\n"
            "Critical path variance V_cp = 1 + 1 + 1 + 1 = 4 days^2.\n"
            "Normal deviate Z for T_s = 22 days:\n"
            "Z = (T_s - T_e) / V_cp = (22 - 20) / 4 = +0.50.\n"
            "From standard normal table, P(Z <= 0.50) = 69.15%.\n"
            "Final Answer: T_e = 20 days, Variance = 4, Probability = 69.15%."
        ),
    },
    {
        "item_id": "CE12",
        "section": "P2-Environmental",
        "tier": "Tier 3 - Base-e vs Base-10 Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks):",
        "question": "A wastewater sample diluted 1:50 gives initial DO = 8.4 mg/L and 5-day DO at 20 deg C = 2.4 mg/L (blank DO drop = 0.2 mg/L). Taking BOD rate constant k10 = 0.1/day at 20 deg C (base 10), compute (i) BOD5 at 20 deg C, (ii) ultimate first-stage BOD L0, and (iii) BOD5 at 27 deg C (theta = 1.047).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 9.5,
        "hard_cap": 9.5,
        "key_signals": ["base", "337.44"],
        "answer": (
            "Given: Dilution factor DF = 50, DO_i = 8.4 mg/L, DO_5 = 2.4 mg/L, blank drop = 0.2 mg/L, k_10 = 0.1 day^-1 at 20 deg C.\n\n"
            "1. BOD5 at 20 deg C:\n"
            "BOD_5(20) = [(DO_i - DO_5) - blank] * DF = [(8.4 - 2.4) - 0.2] * 50 = 5.8 * 50 = 290.0 mg/L.\n\n"
            "2. Ultimate First-Stage BOD (L_0):\n"
            "BOD_5 = L_0 * (1 - 10^(-k_10 * t)) => 290.0 = L_0 * (1 - 10^(-0.1 * 5)) = L_0 * (1 - 0.31623) = 0.68377 * L_0.\n"
            "L_0 = 290.0 / 0.68377 = 424.12 mg/L.\n\n"
            "3. BOD5 at 27 deg C:\n"
            "k_27 = k_20 * (1.047)^(27 - 20) = 0.1 * (1.047)^7 = 0.13793 day^-1.\n"
            "Using exponential decay: BOD_5(27) = L_0 * (1 - e^(-k_27 * 5)) = 424.12 * (1 - e^(-0.68965)) = 424.12 * 0.4982 = 211.30 mg/L.\n"
            "Final Answer: BOD5(20) = 290 mg/L, L_0 = 424.12 mg/L, BOD5(27) = 211.30 mg/L."
        ),
    },
    {
        "item_id": "CE13",
        "section": "P1-RCC",
        "tier": "Tier 4 - Good Engineering",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks):",
        "question": "Design the tensile reinforcement for a rectangular RC beam (b = 300 mm, effective depth d = 500 mm, overall depth D = 550 mm) subjected to a factored bending moment Mu = 220 kN-m using M25 concrete and Fe 415 steel as per IS 456:2000.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.0,
        "key_signals": ["1452.88", "307.23"],
        "answer": (
            "Given: b = 300 mm, d = 500 mm, D = 550 mm, f_ck = 25 MPa (M25), f_y = 415 MPa (Fe 415), M_u = 220 kN-m = 220 x 10^6 N-mm.\n\n"
            "1. Limiting Moment of Resistance (IS 456:2000 Cl. 38.1):\n"
            "For Fe 415 steel, x_u,max / d = 0.48.\n"
            "M_u,lim = 0.138 * f_ck * b * d^2 = 0.138 * 25 * 300 * 500^2 = 258.75 x 10^6 N-mm = 258.75 kN-m.\n"
            "Since M_u (220 kN-m) < M_u,lim (258.75 kN-m), design as a singly reinforced under-reinforced section.\n\n"
            "2. Area of Tension Steel (IS 456:2000 Annex G):\n"
            "A_st = [0.5 * f_ck * b * d / f_y] * [1 - sqrt(1 - (4.6 * M_u) / (f_ck * b * d^2))]\n"
            "= [(0.5 * 25 * 300 * 500) / 415] * [1 - sqrt(1 - (4.6 * 220e6) / (25 * 300 * 500^2))]\n"
            "= 4518.07 * [1 - sqrt(1 - 0.53973)] = 4518.07 * (1 - 0.67843) = 1452.88 mm^2.\n"
            "Provide 5 bars of 20 mm diameter (A_st,prov = 5 * 314.16 = 1570.80 mm^2 > 1452.88 mm^2).\n\n"
            "3. Minimum & Maximum Steel Check (IS 456:2000 Cl. 26.5.1.1):\n"
            "A_st,min = 0.85 * b * d / f_y = (0.85 * 300 * 500) / 415 = 307.23 mm^2.\n"
            "A_st,max = 0.04 * b * D = 0.04 * 300 * 550 = 6600 mm^2.\n"
            "Hence 307.23 mm^2 < 1570.80 mm^2 < 6600 mm^2 (OK).\n"
            "Final Answer: Provide 5 nos. 20 mm dia Fe 415 bars (A_st,req = 1452.88 mm^2, A_st,prov = 1570.80 mm^2)."
        ),
    },
    {
        "item_id": "CE14",
        "section": "P1-Geotech",
        "tier": "Tier 4 - Good Engineering",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks):",
        "question": "A 6.0 m high vertical smooth retaining wall retains dry cohesionless backfill (gamma = 18 kN/m^3, phi = 30 deg) carrying a uniform surface surcharge q = 12 kPa. Compute the total active Rankine earth thrust per meter length and its height of application above the base.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.5,
        "key_signals": ["132", "2.182"],
        "answer": (
            "Given: Wall height H = 6.0 m, dry sand (c = 0, phi = 30 deg, gamma = 18 kN/m^3), uniform surcharge q = 12 kPa.\n\n"
            "1. Rankine Active Earth Pressure Coefficient:\n"
            "K_a = (1 - sin 30) / (1 + sin 30) = (1 - 0.5) / (1 + 0.5) = 1/3.\n\n"
            "2. Lateral Pressure Components:\n"
            "- Due to uniform surcharge q: p_1 = K_a * q = (1/3) * 12 = 4.0 kPa (uniform rectangle over H = 6 m).\n"
            "  Thrust P_1 = p_1 * H = 4.0 * 6.0 = 24.0 kN/m acting at centroid y_1 = H/2 = 3.0 m above base.\n"
            "- Due to backfill soil: p_2 = K_a * gamma * H = (1/3) * 18 * 6.0 = 36.0 kPa at base (triangle).\n"
            "  Thrust P_2 = 0.5 * p_2 * H = 0.5 * 36.0 * 6.0 = 108.0 kN/m acting at centroid y_2 = H/3 = 2.0 m above base.\n\n"
            "3. Total Thrust & Line of Action:\n"
            "Total active thrust P_a = P_1 + P_2 = 24.0 + 108.0 = 132.0 kN/m.\n"
            "Taking moments about base: y_bar = (P_1 * y_1 + P_2 * y_2) / P_a = (24 * 3.0 + 108 * 2.0) / 132.0 = 288 / 132 = 2.182 m above base.\n"
            "Final Answer: P_a = 132.0 kN/m acting at 2.182 m above base."
        ),
    },
    {
        "item_id": "CE15",
        "section": "P2-OpenChannelFlow",
        "tier": "Tier 4 - Good Engineering",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks):",
        "question": "A horizontal rectangular open channel 3.0 m wide carries a discharge of 9.0 m^3/s. If a hydraulic jump forms at a pre-jump depth y1 = 0.40 m, compute the post-jump conjugate depth y2, head loss delta_E, and classify the jump.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.0,
        "key_signals": ["1.95", "1.193"],
        "answer": (
            "Given: Rectangular channel b = 3.0 m, Q = 9.0 m^3/s, pre-jump depth y_1 = 0.40 m.\n\n"
            "1. Pre-Jump Flow & Froude Number:\n"
            "Unit discharge q = Q / b = 9.0 / 3.0 = 3.0 m^2/s.\n"
            "Pre-jump velocity V_1 = q / y_1 = 3.0 / 0.40 = 7.50 m/s.\n"
            "Froude number Fr_1 = V_1 / sqrt(g * y_1) = 7.50 / sqrt(9.81 * 0.40) = 7.50 / 1.981 = 3.786 (> 1, supercritical).\n\n"
            "2. Conjugate Depth (Belanger Momentum Equation):\n"
            "y_2 = (y_1 / 2) * [sqrt(1 + 8 * Fr_1^2) - 1] = 0.20 * [sqrt(1 + 8 * 3.786^2) - 1]\n"
            "= 0.20 * [sqrt(115.66) - 1] = 0.20 * (10.755 - 1) = 1.951 m (~1.95 m).\n\n"
            "3. Head Loss across Jump:\n"
            "delta_E = (y_2 - y_1)^3 / (4 * y_1 * y_2) = (1.951 - 0.40)^3 / (4 * 0.40 * 1.951) = 3.732 / 3.122 = 1.195 m (~1.19 m).\n"
            "Final Answer: y_2 = 1.95 m, head loss delta_E = 1.19 m."
        ),
    },
    {
        "item_id": "CE16",
        "section": "P2-Surveying",
        "tier": "Tier 4 - Good Engineering",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks):",
        "question": "Adjust the following closed traverse ABCD using Bowditch's rule (perimeter = 800 m; lengths AB=200 m, BC=220 m, CD=180 m, DA=200 m; observed latitudes = [+200.10, +0.02, -199.98, +0.02] m; observed departures = [0.00, +219.95, -0.04, -220.03] m). Compute the closing error, relative precision, and adjusted coordinates taking A = (1000.00, 1000.00) m.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.5,
        "max_mark": 17.5,
        "hard_cap": 17.5,
        "key_signals": ["0.20", "4000"],
        "answer": (
            "Given closed traverse ABCD with perimeter P = 200 + 220 + 180 + 200 = 800 m.\n\n"
            "1. Closing Error & Relative Precision:\n"
            "Sum of observed latitudes: sum(L) = +200.10 + 0.02 - 199.98 + 0.02 = +0.16 m.\n"
            "Sum of observed departures: sum(D) = 0.00 + 219.95 - 0.04 - 220.03 = -0.12 m.\n"
            "Linear closing error e = sqrt((+0.16)^2 + (-0.12)^2) = sqrt(0.0256 + 0.0144) = 0.20 m.\n"
            "Relative precision = 1 : (P / e) = 1 : (800 / 0.20) = 1 : 4000.\n\n"
            "2. Bowditch Corrections (Delta = -Error * l_i / P):\n"
            "- AB (200 m): dL = -0.16*(200/800) = -0.040 m; dD = +0.12*(200/800) = +0.030 m => L' = +200.060, D' = +0.030 m.\n"
            "- BC (220 m): dL = -0.16*(220/800) = -0.044 m; dD = +0.12*(220/800) = +0.033 m => L' = -0.024, D' = +219.983 m.\n"
            "- CD (180 m): dL = -0.16*(180/800) = -0.036 m; dD = +0.12*(180/800) = +0.027 m => L' = -200.016, D' = -0.013 m.\n"
            "- DA (200 m): dL = -0.16*(200/800) = -0.040 m; dD = +0.12*(200/800) = +0.030 m => L' = -0.020, D' = -220.000 m.\n"
            "Check: sum(L') = 0.000 m, sum(D') = 0.000 m.\n\n"
            "3. Adjusted Coordinates from A(1000.000, 1000.000):\n"
            "B = (1200.060, 1000.030); C = (1200.036, 1220.013); D = (1000.020, 1220.000); back to A = (1000.000, 1000.000).\n"
            "Final Answer: e = 0.20 m, Precision = 1:4000, Coordinates closed exactly at A."
        ),
    },
    {
        "item_id": "CE17",
        "section": "P1-SOM",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks):",
        "question": "A simply supported timber beam of rectangular section 150 mm wide x 300 mm deep over a 4.0 m span carries a central point load of 24 kN. Draw the FBD, SFD/BMD summary, and compute the maximum bending stress and maximum shear stress across the cross-section.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["10.67", "0.40"],
        "answer": (
            "**1. FBD, Support Reactions, SFD & BMD:**\n"
            "[FBD Sketch: Beam AB (L = 4.0 m), hinged at A, roller at B, downward central load W = 24 kN at C (x = 2.0 m), upward reactions R_A, R_B].\n"
            "Equilibrium: sum(F_y) = 0 => R_A + R_B = 24 kN; by symmetry R_A = R_B = 12.0 kN.\n"
            "- SFD: Constant +12.0 kN on AC, drops by 24 kN at C, constant -12.0 kN on CB => V_max = 12.0 kN = 12,000 N.\n"
            "- BMD: Linear triangle peaking at mid-span C => M_max = W*L/4 = (24 * 4.0)/4 = 24.0 kN-m = 24 x 10^6 N-mm (zero at A, B).\n\n"
            "**2. Maximum Bending Stress (Flexure Formula M/I = sigma/y):**\n"
            "Section dimensions: b = 150 mm, d = 300 mm.\n"
            "Section modulus Z = I / y_max = (b * d^2) / 6 = (150 * 300^2) / 6 = 2.25 x 10^6 mm^3.\n"
            "sigma_max = M_max / Z = (24 x 10^6 N-mm) / (2.25 x 10^6 mm^3) = 10.67 MPa (compression at top, tension at bottom, linear profile).\n\n"
            "**3. Maximum Shear Stress (Parabolic Distribution):**\n"
            "Average shear stress tau_avg = V_max / (b * d) = 12,000 / (150 * 300) = 0.2667 MPa.\n"
            "For a rectangular section, parabolic shear stress peaks at the neutral axis: tau_max = 1.5 * tau_avg = 1.5 * 0.2667 = 0.40 MPa (zero at extreme top/bottom fibers).\n"
            "[Boxed Final Answer: M_max = 24.0 kN-m, V_max = 12.0 kN, sigma_max = 10.67 MPa, tau_max = 0.40 MPa]"
        ),
    },
    {
        "item_id": "CE18",
        "section": "P1-StructuralAnalysis",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper I (Section A)",
        "question_header": "Question 4a (15 marks):",
        "question": "Analyze the two-span continuous beam ABC (span AB = 4.0 m fixed at A carrying UDL 24 kN/m; span BC = 6.0 m simply supported at C carrying a central point load 40 kN; uniform EI) using Hardy Cross Moment Distribution Method. Compute all support moments and verify joint equilibrium.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 13.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["-27.67", "40.67"],
        "answer": (
            "**1. Sign Convention, Modified Stiffness & Distribution Factors:**\n"
            "[Beam Diagram: Fixed A --(AB=4 m, w=24 kN/m)-- Support B --(BC=6 m, W=40 kN at mid)-- Roller C].\n"
            "Sign convention: Clockwise end moments = (+), Counter-clockwise = (-).\n"
            "Because far end C is simply supported (pinned/roller, M_CB = 0), use modified stiffness for BC:\n"
            "K_BA = EI / L_AB = EI / 4; K_BC = (3/4) * (EI / L_BC) = (3/4) * (EI / 6) = EI / 8.\n"
            "Total stiffness at B: sum(K) = EI/4 + EI/8 = 3*EI/8.\n"
            "DF_BA = (EI/4) / (3*EI/8) = 2/3; DF_BC = (EI/8) / (3*EI/8) = 1/3 (Check: 2/3 + 1/3 = 1.00).\n\n"
            "**2. Fixed-End Moments (FEMs):**\n"
            "- Span AB: M_FAB = -w*L^2/12 = -24*(4^2)/12 = -32.00 kN-m; M_FBA = +32.00 kN-m.\n"
            "- Span BC: M_FBC = -W*L/8 = -40*(6)/8 = -30.00 kN-m; M_FCB = +30.00 kN-m.\n\n"
            "**3. Moment Distribution Table (Single-Step Exact with Modified Stiffness):**\n"
            "- Step 1 (Release end C): Apply -30.00 at C so M_CB = 0; carry-over (COF = 0.5) = -15.00 to BC => adjusted M'_FBC = -30.00 - 15.00 = -45.00 kN-m.\n"
            "- Step 2 (Balance Joint B): Net imbalance at B = +32.00 - 45.00 = -13.00 kN-m. Balancing moment = +13.00 kN-m.\n"
            "  Distribute: Delta_BA = (2/3)*(+13.00) = +8.67 kN-m; Delta_BC = (1/3)*(+13.00) = +4.33 kN-m.\n"
            "- Step 3 (Carry-over to fixed A; zero CO to released C): CO_AB = 0.5 * (+8.67) = +4.33 kN-m.\n\n"
            "**4. Final Support Moments & Equilibrium Verification:**\n"
            "- M_AB = -32.00 + 4.33 = -27.67 kN-m (hogging).\n"
            "- M_BA = +32.00 + 8.67 = +40.67 kN-m (hogging on B).\n"
            "- M_BC = -45.00 + 4.33 = -40.67 kN-m (hogging on B).\n"
            "- M_CB = 0.00 kN-m.\n"
            "Equilibrium check at joint B: M_BA + M_BC = +40.67 - 40.67 = 0.00 (satisfied!).\n"
            "[Boxed Final Answer: M_AB = -27.67 kN-m, M_BA = +40.67 kN-m, M_BC = -40.67 kN-m, M_CB = 0]"
        ),
    },
    {
        "item_id": "CE19",
        "section": "P2-Hydrology",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section A)",
        "question_header": "Question 4a (20 marks):",
        "question": "Route an inflow flood hydrograph I = [20, 60, 120, 90, 50, 20] m^3/s at 6-hour intervals (t = 0, 6, 12, 18, 24, 30 h) through a river reach using the Muskingum method with K = 12 h and x = 0.20, given initial outflow O_0 = 20 m^3/s. Verify the routing stability criterion, compute C0, C1, C2, tabulate outflows, and state peak attenuation and time lag.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 18.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["81.91", "38.09"],
        "answer": (
            "**1. Muskingum Stability Criterion & Coefficients:**\n"
            "Given: K = 12 h, x = 0.20, time step dt = 6 h.\n"
            "Stability check for non-negative coefficients: 2*K*x <= dt <= 2*K*(1 - x).\n"
            "2*K*x = 2*(12)*(0.20) = 4.8 h <= 6.0 h <= 2*(12)*(0.80) = 19.2 h (satisfied; all C_i > 0).\n"
            "Denominator D = K - K*x + 0.5*dt = 12 - 2.4 + 3.0 = 12.6 h.\n"
            "- C_0 = (-K*x + 0.5*dt) / D = (-2.4 + 3.0) / 12.6 = 0.6 / 12.6 = 0.04762.\n"
            "- C_1 = (K*x + 0.5*dt) / D = (2.4 + 3.0) / 12.6 = 5.4 / 12.6 = 0.42857.\n"
            "- C_2 = (K - K*x - 0.5*dt) / D = (12 - 2.4 - 3.0) / 12.6 = 6.6 / 12.6 = 0.52381.\n"
            "Check sum: C_0 + C_1 + C_2 = 0.04762 + 0.42857 + 0.52381 = 1.00000.\n\n"
            "**2. Step-by-Step Routing Equation: O_{j+1} = C_0*I_{j+1} + C_1*I_j + C_2*O_j:**\n"
            "- t = 0 h: I_0 = 20.00, O_0 = 20.00 m^3/s.\n"
            "- t = 6 h: O_1 = 0.04762(60) + 0.42857(20) + 0.52381(20) = 2.857 + 8.571 + 10.476 = 21.90 m^3/s.\n"
            "- t = 12 h: O_2 = 0.04762(120) + 0.42857(60) + 0.52381(21.905) = 5.714 + 25.714 + 11.474 = 42.90 m^3/s.\n"
            "- t = 18 h: O_3 = 0.04762(90) + 0.42857(120) + 0.52381(42.902) = 4.286 + 51.429 + 22.473 = 78.19 m^3/s.\n"
            "- t = 24 h: O_4 = 0.04762(50) + 0.42857(90) + 0.52381(78.187) = 2.381 + 38.571 + 40.955 = 81.91 m^3/s.\n"
            "- t = 30 h: O_5 = 0.04762(20) + 0.42857(50) + 0.52381(81.908) = 0.952 + 21.429 + 42.904 = 65.28 m^3/s.\n\n"
            "**3. Peak Attenuation & Time Lag:**\n"
            "- Peak Inflow I_max = 120.00 m^3/s at t = 12 h; Peak Outflow O_max = 81.91 m^3/s at t = 24 h.\n"
            "- Peak Attenuation = 120.00 - 81.91 = 38.09 m^3/s (31.7% reduction); Time Lag = 24 - 12 = 12 h.\n"
            "[Boxed Final Answer: O = [20.00, 21.90, 42.90, 78.19, 81.91, 65.28] m^3/s; Attenuation = 38.09 m^3/s; Lag = 12 h]"
        ),
    },
    {
        "item_id": "CE20",
        "section": "P2-Environmental",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Civil Engineering Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks):",
        "question": "Design an Activated Sludge Process (ASP) aeration tank for a town of 50,000 population (water supply = 150 LPCD, 80% sewage conversion, raw BOD5 = 250 mg/L, 30% BOD removed in primary clarifier, target effluent BOD5 = 20 mg/L). Take F/M = 0.35/day, MLSS X = 3000 mg/L, return sludge Xr = 10,000 mg/L, Y = 0.50, kd = 0.06/day. Verify HRT, SRT, and recirculation ratio per CPHEEO manual.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 18.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["1000", "10.53"],
        "answer": (
            "**1. Flow & Influent Substrate Computation:**\n"
            "[Process Flowsheet: Raw Sewage -> Primary Clarifier (30% BOD removal) -> Aeration Tank (V, X=3000 mg/L) -> Secondary Clarifier -> Effluent (S=20 mg/L) + RAS (Q_r, X_r=10,000 mg/L)].\n"
            "Design sewage flow Q = 50,000 * 150 LPCD * 0.80 = 6,000,000 L/day = 6.0 MLD = 6,000 m^3/day.\n"
            "Influent BOD5 entering aeration tank after 30% primary removal: S_0 = 250 * (1 - 0.30) = 175 mg/L = 0.175 kg/m^3.\n"
            "Daily BOD5 load entering aeration tank = Q * S_0 = 6,000 * 0.175 = 1,050 kg/day.\n\n"
            "**2. Aeration Tank Volume & Dimensions:**\n"
            "Using F/M = (Q * S_0) / (V * X) = 0.35 day^-1 with X = 3,000 mg/L = 3.0 kg/m^3:\n"
            "V = (1,050 kg/day) / (0.35 * 3.0) = 1,000 m^3.\n"
            "Provide 2 parallel aeration tanks of volume 500 m^3 each: liquid depth H = 4.0 m (+ 0.5 m freeboard), width W = 5.0 m, length L = 500 / (4.0 * 5.0) = 25.0 m.\n\n"
            "**3. Hydraulic Retention Time (HRT), Volumetric Loading & Recirculation Ratio:**\n"
            "- HRT theta = V / Q = 1,000 / 6,000 day = 4.0 hours (satisfies CPHEEO 4–6 h criterion).\n"
            "- Volumetric BOD loading = (Q * S_0) / V = 1,050 / 1,000 = 1.05 kg BOD5/(m^3.day).\n"
            "- Recirculation ratio R = Q_r / Q = X / (X_r - X) = 3,000 / (10,000 - 3,000) = 3/7 = 0.4286 (42.9% of Q = 2.57 MLD; satisfies 0.25–0.50 range).\n\n"
            "**4. Solids Retention Time (SRT / Mean Cell Residence Time theta_c) & Effluent Check:**\n"
            "1 / theta_c = Y * [Q * (S_0 - S) / (V * X)] - k_d\n"
            "= 0.50 * [6,000 * (175 - 20) / (1,000 * 3,000)] - 0.06 = 0.50 * 0.310 - 0.06 = 0.155 - 0.06 = 0.095 day^-1.\n"
            "Hence theta_c = 1 / 0.095 = 10.53 days (satisfies CPHEEO 5–15 days for conventional ASP).\n"
            "[Boxed Final Answer: V = 1,000 m^3 (2 tanks 25 m x 5 m x 4 m), HRT = 4.0 h, R = 42.9%, SRT = 10.53 days]"
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    p1_count = sum(1 for item in ITEMS if item["section"].startswith("P1-"))
    p2_count = sum(1 for item in ITEMS if item["section"].startswith("P2-"))
    tier_counts = {t: sum(1 for item in ITEMS if item["tier_num"] == t) for t in range(6)}
    assert len(ITEMS) == 20 and p1_count == 10 and p2_count == 10
    assert tier_counts == {0: 2, 1: 2, 2: 4, 3: 4, 4: 4, 5: 4}

    md_lines = [
        "# Civil Engineering Optional (Paper I & II) 20-Question Benchmark (`CE01`-`CE20`)",
        "",
        "Covers Paper I (`10`: SOM, Structural Analysis, RCC IS 456:2000, Steel IS 800:2007, Geotech) and Paper II (`10`: CPM/PERT, Fluid Mechanics/OCF, Hydrology, Environmental Engg, Transportation IRC:73, Surveying) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).",
        "",
        "---",
        "",
    ]
    jsonl_lines = []
    answer_key = []

    for item in ITEMS:
        wc = len(item["answer"].split())
        prompt_text = (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            f"Route: {item['route']}. This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            f"{item['question_header']}\n{item['question']}\n\n"
            "This is the complete submission.\n\n"
            f"Candidate Answer:\n{item['answer']}"
        )
        md_lines.extend(
            [
                f"## {item['item_id']} — {item['section']} ({item['max_marks']}M) | `{item['tier']}`",
                f"**Question:** {item['question']}",
                f"**Word Count:** ~{wc} words",
                "",
                "### Candidate Answer",
                item["answer"],
                "",
                "---",
                "",
            ]
        )
        jsonl_lines.append(
            json.dumps(
                {"item_id": item["item_id"], "section": item["section"], "prompt": prompt_text},
                ensure_ascii=False,
            )
        )
        answer_key.append(
            {
                "item_id": item["item_id"],
                "section": item["section"],
                "tier": item["tier"],
                "tier_num": item["tier_num"],
                "max_marks": item["max_marks"],
                "expected_status": item["expected_status"],
                "min_mark": item["min_mark"],
                "max_mark": item["max_mark"],
                "hard_cap": item["hard_cap"],
                "key_signals": item["key_signals"],
                "word_count": wc,
            }
        )

    (OUT_DIR / "civil20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(
        f"Verified calculations & wrote {len(ITEMS)} Civil Engineering items "
        f"(P1={p1_count}, P2={p2_count}, tiers={tier_counts}) into {OUT_DIR}"
    )


if __name__ == "__main__":
    main()

