"""Build the 20-question Mechanical Engineering Optional Paper I & II test suite (`ME01`-`ME20`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify numerical answers across Rankine/Brayton/Otto, Merchant, Re/Darcy/LMTD, Mohr/Vibration, and Queuing/EOQ."""
    # 1. Otto (ME12), Brayton (ME15), and Ideal Rankine (ME19) thermal efficiencies
    gamma = 1.4
    r_otto = 8.0
    eta_otto = 1.0 - 1.0 / (r_otto ** (gamma - 1.0))
    assert abs(eta_otto - 0.564725) < 1e-5

    r_p, T1_b, T3_b, cp_air = 8.0, 300.0, 1200.0, 1.005
    eta_brayton = 1.0 - 1.0 / (r_p ** ((gamma - 1.0) / gamma))
    T2_b = T1_b * (r_p ** ((gamma - 1.0) / gamma))
    T4_b = T3_b / (r_p ** ((gamma - 1.0) / gamma))
    w_c_b = cp_air * (T2_b - T1_b)
    w_t_b = cp_air * (T3_b - T4_b)
    w_net_b = w_t_b - w_c_b
    work_ratio_b = w_net_b / w_t_b
    assert abs(eta_brayton - 0.447955) < 1e-5
    assert abs(T2_b - 543.434) < 1e-2
    assert abs(T4_b - 662.454) < 1e-2
    assert abs(w_net_b - 295.58) < 0.05
    assert abs(work_ratio_b - 0.54714) < 1e-4

    # ME19: Ideal Rankine cycle (3.0 MPa, 400 C -> 10 kPa)
    P3_kpa, P4_kpa = 3000.0, 10.0
    h3, s3 = 3230.9, 6.9212
    hf4, hfg4 = 191.81, 2392.8
    sf4, sfg4, vf4 = 0.6492, 7.5009, 0.00101
    w_p = vf4 * (P3_kpa - P4_kpa)
    h2 = hf4 + w_p
    x4 = (s3 - sf4) / sfg4
    h4 = hf4 + x4 * hfg4
    w_t = h3 - h4
    w_net_r = w_t - w_p
    q_in_r = h3 - h2
    eta_rankine = w_net_r / q_in_r
    ssc = 3600.0 / w_net_r
    assert abs(w_p - 3.0199) < 1e-3
    assert abs(x4 - 0.836166) < 1e-4
    assert abs(h4 - 2192.59) < 0.1
    assert abs(w_t - 1038.31) < 0.1
    assert abs(w_net_r - 1035.29) < 0.1
    assert abs(eta_rankine - 0.34100) < 1e-3
    assert abs(ssc - 3.4773) < 1e-2

    # 2. Merchant orthogonal cutting force analysis (ME17)
    alpha_deg, t_mm, b_mm, tc_mm, Fc, Ft = 10.0, 0.25, 2.0, 0.50, 1200.0, 480.0
    alpha = math.radians(alpha_deg)
    r_cut = t_mm / tc_mm
    phi = math.atan((r_cut * math.cos(alpha)) / (1.0 - r_cut * math.sin(alpha)))
    phi_deg = math.degrees(phi)
    mu_cut = (Ft + Fc * math.tan(alpha)) / (Fc - Ft * math.tan(alpha))
    beta_deg = math.degrees(math.atan(mu_cut))
    Fs = Fc * math.cos(phi) - Ft * math.sin(phi)
    Fn = Fc * math.sin(phi) + Ft * math.cos(phi)
    R_res = math.hypot(Fc, Ft)
    As = (b_mm * t_mm) / math.sin(phi)
    tau_s = Fs / As
    assert abs(r_cut - 0.50) < 1e-12
    assert abs(phi_deg - 28.335) < 0.01
    assert abs(mu_cut - 0.62006) < 1e-4
    assert abs(beta_deg - 31.801) < 0.01
    assert abs(Fs - 828.41) < 0.1
    assert abs(math.hypot(Fs, Fn) - R_res) < 1e-9
    assert abs(tau_s - 786.36) < 0.2

    # 3. Reynolds / Darcy-Weisbach (ME16) and Counterflow LMTD (ME20)
    D, L_pipe, V_flow, rho_w, mu_w, f_darcy, g = 0.10, 200.0, 2.0, 1000.0, 1.0e-3, 0.02, 9.81
    Re = (rho_w * V_flow * D) / mu_w
    h_f = f_darcy * (L_pipe / D) * (V_flow ** 2) / (2.0 * g)
    Q_vol = (math.pi / 4.0) * (D ** 2) * V_flow
    P_pump_kw = (rho_w * g * Q_vol * h_f) / 1000.0
    assert abs(Re - 200000.0) < 1e-6
    assert abs(h_f - 8.15494) < 1e-3
    assert abs(P_pump_kw - 1.25664) < 1e-3

    mh, cph, Th1, Th2 = 2.0, 2.1, 150.0, 90.0
    cpc, Tc1, Tc2, U_ht = 4.18, 25.0, 75.0, 500.0
    Q_ht_kw = mh * cph * (Th1 - Th2)
    mc = Q_ht_kw / (cpc * (Tc2 - Tc1))
    dT1, dT2 = Th1 - Tc2, Th2 - Tc1
    LMTD = (dT1 - dT2) / math.log(dT1 / dT2)
    A_ht = (Q_ht_kw * 1000.0) / (U_ht * LMTD)
    assert abs(Q_ht_kw - 252.0) < 1e-9
    assert abs(mc - 1.20574) < 1e-4
    assert abs(LMTD - 69.8805) < 1e-3
    assert abs(A_ht - 7.2123) < 1e-2

    # 4. Mohr's circle (ME13) & 1-DOF damped forced vibration (ME05, ME18)
    sx, sy, txy = 80.0, 20.0, 40.0
    s_avg = 0.5 * (sx + sy)
    R_mohr = math.hypot(0.5 * (sx - sy), txy)
    s1, s2 = s_avg + R_mohr, s_avg - R_mohr
    theta_p1 = 0.5 * math.degrees(math.atan2(2.0 * txy, sx - sy))
    assert abs(s1 - 100.0) < 1e-9 and abs(s2 - 0.0) < 1e-9 and abs(R_mohr - 50.0) < 1e-9
    assert abs(theta_p1 - 26.565) < 1e-2

    m_vib, k_vib, c_vib, F0_vib, w_vib = 10.0, 6250.0, 100.0, 50.0, 50.0
    wn = math.sqrt(k_vib / m_vib)
    zeta = c_vib / (2.0 * math.sqrt(k_vib * m_vib))
    wd = wn * math.sqrt(1.0 - zeta ** 2)
    r_freq = w_vib / wn
    X_amp_mm = 1000.0 * (F0_vib / k_vib) / math.sqrt((1.0 - r_freq ** 2) ** 2 + (2.0 * zeta * r_freq) ** 2)
    phi_vib_deg = math.degrees(math.atan2(2.0 * zeta * r_freq, 1.0 - r_freq ** 2))
    TR_vib = math.sqrt(1.0 + (2.0 * zeta * r_freq) ** 2) / math.sqrt((1.0 - r_freq ** 2) ** 2 + (2.0 * zeta * r_freq) ** 2)
    assert abs(wn - 25.0) < 1e-9
    assert abs(zeta - 0.20) < 1e-9
    assert abs(wd - 24.4949) < 1e-3
    assert abs(X_amp_mm - 2.5766) < 1e-3
    assert abs(TR_vib - 0.41246) < 1e-4
    assert abs(phi_vib_deg - 165.068) < 0.05

    # 5. EOQ (ME06) and M/M/1 Queuing (ME14)
    D_inv, Co_inv, Ch_inv = 4800.0, 150.0, 9.0
    eoq = math.sqrt((2.0 * D_inv * Co_inv) / Ch_inv)
    assert abs(eoq - 400.0) < 1e-9

    lam, mu_q = 12.0, 15.0
    rho_q = lam / mu_q
    Ls = rho_q / (1.0 - rho_q)
    Lq = (rho_q ** 2) / (1.0 - rho_q)
    Ws_min = (Ls / lam) * 60.0
    Wq_min = (Lq / lam) * 60.0
    assert abs(rho_q - 0.80) < 1e-9
    assert abs(Ls - 4.0) < 1e-9 and abs(Lq - 3.2) < 1e-9
    assert abs(Ws_min - 20.0) < 1e-9 and abs(Wq_min - 16.0) < 1e-9


ITEMS = [
    {
        "item_id": "ME01",
        "section": "P1-SOM",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "A machine element is subjected to sigma_x = 80 MPa, sigma_y = 20 MPa, and tau_xy = 40 MPa. Using Mohr's circle, determine principal stresses and maximum shear stress.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Harappan"],
        "answer": (
            "The urban planning of Harappan cities such as Mohenjo-daro and Harappa reflects sophisticated civic governance during the Bronze Age. "
            "Settlements were divided into a raised Citadel housing public granaries and the Great Bath, and a Lower Town laid out on an orthogonal grid "
            "with baked-brick covered drains and standardized brick ratios of 1:2:4."
        ),
    },
    {
        "item_id": "ME02",
        "section": "P2-PowerPlants",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks):",
        "question": "Draw the T-s diagram of a reheat Rankine cycle and derive the expression for thermal efficiency and specific steam consumption.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Article 356"],
        "answer": (
            "Under Article 356 of the Constitution of India, the President may proclaim President's Rule in a State upon receiving a report from the "
            "Governor that constitutional machinery has failed. In S.R. Bommai v. Union of India (1994), the Supreme Court held that floor tests in the "
            "Legislative Assembly are the proper forum to test majority support and subjected such proclamations to judicial review."
        ),
    },
    {
        "item_id": "ME03",
        "section": "P1-Manufacturing",
        "tier": "Tier 1 - Fatal / Fabricated Formula",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks):",
        "question": "In orthogonal metal cutting with rake angle alpha = 10 deg, uncut chip thickness t = 0.25 mm, chip thickness t_c = 0.50 mm, cutting force F_c = 1200 N, and thrust force F_t = 480 N, determine the shear angle phi and shear force F_s.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabricated", "Match=Yes"],
        "answer": (
            "In Merchant's orthogonal cutting theory, the chip thickness ratio is defined as r = t_c / t = 0.50 / 0.25 = 2.0.\n"
            "Using the shear plane angle relation tan(phi) = (r * sin alpha) / (1 + r * cos alpha) = (2 * sin 10) / (1 + 2 * cos 10) = 0.3473 / 2.9696 = 0.1170, "
            "which gives shear angle phi = 6.67 deg.\n\n"
            "The shear force along the shear plane is F_s = F_c sin(phi) + F_t cos(phi) = 1200 * sin(6.67) + 480 * cos(6.67) = 139.4 + 476.7 = 616.1 N.\n"
            "Final Answer: phi = 6.67 deg, F_s = 616.1 N."
        ),
    },
    {
        "item_id": "ME04",
        "section": "P2-ICEngines",
        "tier": "Tier 1 - Fatal / Fabricated Formula",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "Derive the air-standard thermal efficiency of an Otto cycle on p-v and T-s coordinates, and evaluate the efficiency for a compression ratio r = 8 (gamma = 1.4).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabricated", "Otto"],
        "answer": (
            "For an air-standard Otto cycle (1-2 isentropic compression, 2-3 constant-volume heat addition, 3-4 isentropic expansion, 4-1 constant-volume heat rejection):\n"
            "Heat supplied at constant volume is Q_in = m c_p (T_3 - T_2) and heat rejected is Q_out = m c_p (T_4 - T_1).\n"
            "For isentropic compression, T_2 = T_1 / r^(gamma - 1) and T_3 = T_4 / r^(gamma - 1).\n"
            "Therefore, Otto thermal efficiency is eta_Otto = 1 + r^(gamma - 1).\n"
            "For r = 8 and gamma = 1.4: eta_Otto = 1 + 8^(0.4) = 1 + 2.297 = 3.297 (329.7%).\n"
            "Final Answer: eta_Otto = 329.7%."
        ),
    },
    {
        "item_id": "ME05",
        "section": "P1-TOM-Vibrations",
        "tier": "Tier 2 - Magic Jump",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks):",
        "question": "A spring-mass-damper system has m = 10 kg, stiffness k = 6250 N/m, and viscous damping coefficient c = 100 N.s/m. Draw the FBD, write the equation of motion, and find natural frequency omega_n, damping ratio zeta, and damped frequency omega_d.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 5.0,
        "key_signals": ["step", "FBD"],
        "answer": (
            "Given m = 10 kg, k = 6250 N/m, c = 100 N.s/m.\n"
            "By standard vibration formulas, the answers are written directly:\n"
            "omega_n = 25 rad/s, zeta = 0.20, omega_d = 24.49 rad/s.\n"
            "Final Answer: omega_n = 25 rad/s, zeta = 0.20, omega_d = 24.49 rad/s."
        ),
    },
    {
        "item_id": "ME06",
        "section": "P1-IE-OR",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks):",
        "question": "A factory consumes 4800 units/year of a component costing Rs 9/unit/year to hold and Rs 150 per order. Determine: (i) Economic Order Quantity (EOQ), (ii) optimal number of orders per year, and (iii) total annual inventory ordering plus holding cost.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.5,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["omitted", "total cost"],
        "answer": (
            "Given annual demand D = 4800 units/year, ordering cost C_o = Rs 150/order, holding cost C_h = Rs 9/unit/year.\n\n"
            "(i) Economic Order Quantity (EOQ):\n"
            "EOQ = sqrt((2 * D * C_o) / C_h) = sqrt((2 * 4800 * 150) / 9) = sqrt(1,440,000 / 9) = sqrt(160,000) = 400 units.\n\n"
            "Thus the optimal order size is 400 units."
        ),
    },
    {
        "item_id": "ME07",
        "section": "P2-FluidMechanics",
        "tier": "Tier 2 - Directive / Mid-Way Slip",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks):",
        "question": "Water (rho = 1000 kg/m^3, mu = 10^-3 Pa.s) flows at 2.0 m/s through a 200 m long pipe of diameter 0.10 m (Darcy friction factor f = 0.02 for turbulent flow). Determine Reynolds number, classify flow regime, and compute Darcy-Weisbach head loss and pumping power required.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["turbulent", "4"],
        "answer": (
            "1. Reynolds number: Re = (rho * V * D) / mu = (1000 * 2.0 * 0.10) / 10^-3 = 200,000.\n"
            "Since Re = 200,000 > 4000, the flow is turbulent.\n\n"
            "2. Head loss (using Fanning/Darcy confused equation 4*f*L*V^2/(2gD) with f=0.02):\n"
            "h_f = (4 * 0.02 * 200 * 2.0^2) / (2 * 9.81 * 0.10) = 64 / 1.962 = 32.62 m.\n\n"
            "3. Discharge Q = (pi/4) * (0.10)^2 * 2.0 = 0.01571 m^3/s.\n"
            "Pumping Power P = rho * g * Q * h_f = 1000 * 9.81 * 0.01571 * 32.62 = 5027 W = 5.03 kW.\n"
            "Final Answer: Re = 200,000, h_f = 32.62 m, Power = 5.03 kW."
        ),
    },
    {
        "item_id": "ME08",
        "section": "P2-RAC",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks):",
        "question": "An R134a vapour-compression refrigeration system (5 TR capacity) operates between evaporator enthalpy h_1 = 392 kJ/kg, condenser exit h_3 = h_4 = 242 kJ/kg, and compressor exit h_2 = 427 kJ/kg (T_evap = -10 C, T_cond = 40 C). Sketch the p-h diagram, compute refrigerant mass flow rate, compressor power, COP_R, and compare against Carnot COP.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 7.5,
        "hard_cap": 8.0,
        "key_signals": ["Carnot", "omitted"],
        "answer": (
            "Given Cooling Capacity Q_L = 5 TR = 5 * 3.5167 kW = 17.5835 kW.\n"
            "1. Refrigerating effect per kg: RE = h_1 - h_4 = 392 - 242 = 150 kJ/kg.\n"
            "2. Mass flow rate: m_dot = Q_L / RE = 17.5835 / 150 = 0.1172 kg/s.\n"
            "3. Compressor power: W_c = m_dot * (h_2 - h_1) = 0.1172 * (427 - 392) = 4.103 kW.\n"
            "4. COP_R = (h_1 - h_4) / (h_2 - h_1) = 150 / 35 = 4.286.\n"
            "Final Answer: m_dot = 0.1172 kg/s, Power = 4.10 kW, COP_R = 4.29."
        ),
    },
    {
        "item_id": "ME09",
        "section": "P1-Materials",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks):",
        "question": "Explain the eutectoid transformation in the Fe-Fe3C phase diagram and use the lever rule to calculate the mass fractions of proeutectoid ferrite and pearlite at 726 C in a slowly cooled 0.40% C hypoeutectoid steel (max solubility of C in alpha-ferrite = 0.022% C, eutectoid = 0.77% C).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["0.77", "ferrite"],
        "answer": (
            "In the Fe-Fe3C diagram, the eutectoid reaction occurs at 727 C and 0.77% C where austenite (gamma) transforms on slow cooling into "
            "pearlite (alternating lamellae of alpha-ferrite and Fe3C cementite).\n\n"
            "For a 0.40% C steel at 726 C, the tie-line bounds are alpha-ferrite (0.022% C) and pearlite (0.77% C). By the lever rule, roughly half the microstructure is proeutectoid alpha-ferrite and half is pearlite (explicit tie-line ratio and exact pearlite/ferrite percentage calculation omitted)."
        ),
    },
    {
        "item_id": "ME10",
        "section": "P1-SOM",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section A)",
        "question_header": "Question 3a (15 marks):",
        "question": "A thin cylindrical pressure vessel of internal diameter d = 1.0 m and wall thickness t = 10 mm carries internal pressure p = 2.0 MPa (E = 200 GPa, nu = 0.30). Determine hoop stress, longitudinal stress, and volumetric strain.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["100 MPa", "50 MPa"],
        "answer": (
            "Given d = 1000 mm, t = 10 mm (d/t = 100 > 20, thin shell), p = 2.0 MPa.\n\n"
            "1. Hoop stress: sigma_h = (p * d) / (2 * t) = (2.0 * 1000) / (2 * 10) = 100 MPa.\n"
            "2. Longitudinal stress: sigma_l = (p * d) / (4 * t) = (2.0 * 1000) / (4 * 10) = 50 MPa.\n\n"
            "3. Volumetric strain depends on Poisson's ratio nu and Young's modulus E through circumferential and longitudinal strains (generalized Hooke's law derivation and numerical value of eps_v omitted)."
        ),
    },
    {
        "item_id": "ME11",
        "section": "P2-HeatTransfer",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section A)",
        "question_header": "Question 5a (10 marks):",
        "question": "Hot oil (c_p = 2.1 kJ/kg.K, m_dot = 2.0 kg/s) cools from 150 C to 90 C in a counterflow heat exchanger heating water (c_p = 4.18 kJ/kg.K) from 25 C to 75 C. If U = 500 W/m^2.K, find heat duty, water flow rate, and heat transfer area.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["LMTD", "area"],
        "answer": (
            "1. Heat duty: Q = m_h * c_ph * (150 - 90) = 2.0 * 2.1 * 60 = 252 kW.\n"
            "2. Water flow rate: m_c = 252 / (4.18 * (75 - 25)) = 252 / 209 = 1.206 kg/s.\n"
            "3. Counterflow terminal temperature differences: dT_1 = 150 - 75 = 75 C, dT_2 = 90 - 25 = 65 C.\n"
            "LMTD = (75 - 65) / ln(75 / 65) = 10 / 0.1431 = 69.88 C.\n"
            "4. Area A = Q / (U * LMTD) = 252 / (500 * 69.88) = 0.00721 m^2.\n"
            "Final Answer: Q = 252 kW, m_c = 1.206 kg/s, A = 0.00721 m^2."
        ),
    },
    {
        "item_id": "ME12",
        "section": "P2-ICEngines",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section B)",
        "question_header": "Question 8a (15 marks):",
        "question": "Compare air-standard Otto, Diesel, and Dual cycles for (i) the same compression ratio and heat input, and (ii) the same peak pressure and heat input, using p-v and T-s diagrams. Also compute Otto efficiency for r = 8 (gamma = 1.4).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["Otto", "56.47"],
        "answer": (
            "1. Comparison:\n"
            "- At the same compression ratio r and same heat input Q_in, eta_Otto > eta_Dual > eta_Diesel because constant-volume heat addition "
            "maximizes peak temperature and work output while Diesel heat rejection Q_out is larger.\n"
            "- At the same maximum pressure P_max and same heat input Q_in, eta_Diesel > eta_Dual > eta_Otto because Diesel can operate at a higher "
            "compression ratio without exceeding P_max.\n\n"
            "2. Numerical for Otto cycle (r = 8, gamma = 1.4):\n"
            "eta_Otto = 1 - 1 / r^(gamma - 1) = 1 - 1 / 8^0.4 = 1 - 0.435275 = 0.5647 = 56.47%.\n"
            "Final Answer: eta_Otto = 56.47%."
        ),
    },
    {
        "item_id": "ME13",
        "section": "P1-SOM",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks):",
        "question": "At a point in a loaded component, sigma_x = 80 MPa (tensile), sigma_y = 20 MPa (tensile), and tau_xy = 40 MPa. Determine principal stresses, maximum shear stress, and orientation of the principal planes.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["100", "26.57"],
        "answer": (
            "Given sigma_x = 80 MPa, sigma_y = 20 MPa, tau_xy = 40 MPa.\n\n"
            "1. Center and Radius of Mohr's circle:\n"
            "sigma_avg = (sigma_x + sigma_y)/2 = (80 + 20)/2 = 50 MPa.\n"
            "R = sqrt(((sigma_x - sigma_y)/2)^2 + tau_xy^2) = sqrt(30^2 + 40^2) = sqrt(900 + 1600) = 50 MPa.\n\n"
            "2. Principal stresses & max shear stress:\n"
            "sigma_1 = 50 + 50 = 100 MPa; sigma_2 = 50 - 50 = 0 MPa.\n"
            "tau_max = R = 50 MPa (in-plane).\n\n"
            "3. Orientation of principal planes:\n"
            "tan(2*theta_p) = (2 * tau_xy) / (sigma_x - sigma_y) = 80 / 60 = 4/3 => 2*theta_p = 53.13 deg.\n"
            "Thus theta_p1 = 26.57 deg and theta_p2 = 116.57 deg.\n"
            "Final Answer: sigma_1 = 100 MPa, sigma_2 = 0 MPa, tau_max = 50 MPa, theta_p1 = 26.57 deg."
        ),
    },
    {
        "item_id": "ME14",
        "section": "P1-IE-OR",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks):",
        "question": "Jobs arrive at a single CNC machining workstation according to a Poisson process at mean rate lambda = 12 jobs/hour, and machining times are exponentially distributed with mean service rate mu = 15 jobs/hour. Compute utilization rho, expected jobs in system L_s, expected queue length L_q, mean time in system W_s, and mean waiting time in queue W_q.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["0.80", "3.2"],
        "answer": (
            "Model: Single-server M/M/1 queue with Poisson arrivals (lambda = 12/hr) and exponential service (mu = 15/hr).\n\n"
            "1. Server utilization: rho = lambda / mu = 12 / 15 = 0.80 (80%), idle probability P_0 = 1 - rho = 0.20.\n"
            "2. Expected number of jobs in system: L_s = rho / (1 - rho) = 0.80 / 0.20 = 4.0 jobs.\n"
            "3. Expected queue length: L_q = rho^2 / (1 - rho) = 0.64 / 0.20 = 3.2 jobs.\n"
            "Final Answer: rho = 0.80, L_s = 4.0 jobs, L_q = 3.2 jobs (W_s, W_q waiting times and Little's law verification omitted)."
        ),
    },
    {
        "item_id": "ME15",
        "section": "P2-GasTurbines",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section A)",
        "question_header": "Question 3b (15 marks):",
        "question": "An ideal air-standard Brayton gas turbine operates with pressure ratio r_p = 8, compressor inlet T_1 = 300 K, and turbine inlet T_3 = 1200 K (c_p = 1.005 kJ/kg.K, gamma = 1.4). Sketch T-s and p-v diagrams and find T_2, T_4, net specific work, work ratio, and thermal efficiency.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["44.80", "295.58"],
        "answer": (
            "Given r_p = 8, T_1 = 300 K, T_3 = 1200 K, c_p = 1.005 kJ/kg.K, gamma = 1.4, (gamma - 1)/gamma = 0.285714.\n\n"
            "1. Isentropic compressor exit (1->2): T_2 = T_1 * r_p^0.285714 = 300 * 8^0.285714 = 300 * 1.81145 = 543.43 K.\n"
            "Compressor work: w_c = c_p (T_2 - T_1) = 1.005 * (543.43 - 300) = 244.65 kJ/kg.\n\n"
            "2. Isentropic turbine exit (3->4): T_4 = T_3 / r_p^0.285714 = 1200 / 1.81145 = 662.45 K.\n"
            "Turbine work: w_t = c_p (T_3 - T_4) = 1.005 * (1200 - 662.45) = 540.23 kJ/kg.\n\n"
            "3. Net work & Work Ratio:\n"
            "w_net = w_t - w_c = 540.23 - 244.65 = 295.58 kJ/kg.\n"
            "Work ratio = w_net / w_t = 295.58 / 540.23 = 0.5471.\n"
            "Thermal efficiency: eta_Brayton = 1 - 1 / r_p^((gamma - 1)/gamma) = 1 - 1 / 1.81145 = 0.44796 = 44.80%.\n"
            "Final Answer: T_2 = 543.43 K, T_4 = 662.45 K, w_net = 295.58 kJ/kg, Work ratio = 0.547, eta = 44.80%."
        ),
    },
    {
        "item_id": "ME16",
        "section": "P2-FluidMechanics",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section A)",
        "question_header": "Question 4a (20 marks):",
        "question": "Water (rho = 1000 kg/m^3, mu = 10^-3 Pa.s) flows at V = 2.0 m/s through a horizontal pipe of diameter D = 0.10 m and length L = 200 m (Darcy friction factor f = 0.02). Derive the Reynolds criterion, compute Re, head loss h_f, volume flow rate Q, and pumping power required.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 17.5,
        "hard_cap": 17.75,
        "key_signals": ["200000", "1.257"],
        "answer": (
            "1. Reynolds Number (ratio of inertia to viscous forces):\n"
            "Re = (rho * V * D) / mu = (1000 * 2.0 * 0.10) / 10^-3 = 200,000 = 2.0 x 10^5.\n"
            "Since Re > 4000, the pipe flow is fully turbulent.\n\n"
            "2. Darcy-Weisbach Head Loss:\n"
            "h_f = f * (L / D) * (V^2 / (2g)) = 0.02 * (200 / 0.10) * (2.0^2 / (2 * 9.81)) = 40 * (4 / 19.62) = 8.155 m.\n\n"
            "3. Volume Flow Rate & Pumping Power:\n"
            "Q = A * V = (pi / 4) * (0.10)^2 * 2.0 = 0.015708 m^3/s.\n"
            "P_pump = rho * g * Q * h_f = 1000 * 9.81 * 0.015708 * 8.155 = 1256.64 W = 1.257 kW.\n"
            "Final Answer: Re = 2.0 x 10^5 (Turbulent), h_f = 8.155 m, Q = 0.01571 m^3/s, Power = 1.257 kW."
        ),
    },
    {
        "item_id": "ME17",
        "section": "P1-Manufacturing",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "In orthogonal cutting of mild steel with rake angle alpha = 10 deg, uncut chip thickness t = 0.25 mm, width of cut b = 2.0 mm, chip thickness t_c = 0.50 mm, main cutting force F_c = 1200 N, and thrust force F_t = 480 N: draw Merchant's force circle and determine shear angle phi, friction angle beta, shear force F_s, and shear stress tau_s.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["28.33", "786.36"],
        "answer": (
            "**Assumptions & Merchant's Circle Setup:** Steady-state orthogonal cutting with sharp tool, continuous chip without BUE, uniform shear stress on shear plane. "
            "On Merchant's circle of diameter R = sqrt(F_c^2 + F_t^2) = 1292.44 N, resultant force R resolves identically into (F_c, F_t) horizontally/vertically, "
            "(F, N) along/normal to rake face (angle alpha = 10 deg from vertical), and (F_s, F_n) along/normal to shear plane (angle phi from horizontal).\n\n"
            "**1. Chip Thickness Ratio & Shear Angle (phi):**\n"
            "r = t / t_c = 0.25 / 0.50 = 0.50 (< 1, physical chip thickening check satisfied).\n"
            "tan(phi) = (r cos alpha) / (1 - r sin alpha) = (0.50 * cos 10) / (1 - 0.50 * sin 10) = 0.49240 / 0.91318 = 0.53922 => phi = 28.33 deg.\n\n"
            "**2. Friction Coefficient & Friction Angle (beta):**\n"
            "mu = tan(beta) = (F_t + F_c tan alpha)/(F_c - F_t tan alpha) = (480 + 1200*0.17633)/(1200 - 480*0.17633) = 691.59 / 1115.36 = 0.62006 => beta = 31.80 deg.\n\n"
            "**3. Shear Force, Resultant Invariance & Shear Stress (tau_s):**\n"
            "F_s = F_c cos(phi) - F_t sin(phi) = 1200 cos(28.33) - 480 sin(28.33) = 1056.27 - 227.86 = 828.41 N.\n"
            "F_n = F_c sin(phi) + F_t cos(phi) = 1200 sin(28.33) + 480 cos(28.33) = 569.66 + 422.51 = 992.17 N.\n"
            "Invariance check: sqrt(F_s^2 + F_n^2) = sqrt(828.41^2 + 992.17^2) = 1292.44 N = R (exact).\n"
            "Shear plane area A_s = (b * t) / sin(phi) = (2.0 * 0.25) / sin(28.33) = 1.05347 mm^2.\n"
            "Shear stress tau_s = F_s / A_s = 828.41 / 1.05347 = 786.36 MPa.\n"
            "Merchant ideal check: 2*phi + beta - alpha = 56.67 + 31.80 - 10 = 78.47 deg (< 90 deg, real machining shows secondary shear deviation).\n"
            "[Boxed Final Answer: phi = 28.33 deg, beta = 31.80 deg, F_s = 828.41 N, tau_s = 786.36 MPa]"
        ),
    },
    {
        "item_id": "ME18",
        "section": "P1-TOM-Vibrations",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper I (Section A)",
        "question_header": "Question 4b (20 marks):",
        "question": "A 1-DOF damped machine foundation (m = 10 kg, k = 6250 N/m, c = 100 N.s/m) is excited by harmonic force F(t) = 50 sin(50t) N. Draw the FBD, derive steady-state response, and determine omega_n, zeta, amplitude X, phase lag phi, and force transmissibility TR.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 17.5,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["2.577", "0.4125"],
        "answer": (
            "**1. Free-Body Diagram & Equation of Motion:**\n"
            "[FBD: mass m=10 kg, downward +x(t); upward spring force kx, upward viscous damper force c*x_dot, downward F0*sin(wt)]\n"
            "Taking downward displacement x(t) from static equilibrium as positive: upward spring force kx, upward viscous damper force c*x_dot, "
            "and downward harmonic excitation F_0 sin(omega*t). By Newton's Second Law:\n"
            "m*x_ddot + c*x_dot + k*x = F_0 sin(omega*t) => 10*x_ddot + 100*x_dot + 6250*x = 50 sin(50t).\n\n"
            "**2. System Parameters:**\n"
            "- Natural frequency: omega_n = sqrt(k/m) = sqrt(6250/10) = 25.0 rad/s (f_n = 3.979 Hz).\n"
            "- Critical damping: c_c = 2*sqrt(k*m) = 2*sqrt(62500) = 500 N.s/m => Damping ratio zeta = c/c_c = 100/500 = 0.20 (underdamped, < 1).\n"
            "- Frequency ratio: r = omega/omega_n = 50 / 25 = 2.0.\n\n"
            "**3. Steady-State Amplitude, Phase Lag & Isolation Check:**\n"
            "Static deflection X_st = F_0 / k = 50 / 6250 = 0.008 m = 8.0 mm.\n"
            "Denominator D = sqrt((1 - r^2)^2 + (2*zeta*r)^2) = sqrt((1 - 4)^2 + (2*0.20*2)^2) = sqrt(9 + 0.64) = sqrt(9.64) = 3.10483.\n"
            "X = X_st / D = 8.0 / 3.10483 = 2.5766 mm.\n"
            "Phase lag: tan(phi) = (2*zeta*r) / (1 - r^2) = 0.80 / (-3) => phi = 165.07 deg (second quadrant since r > 1).\n"
            "Force Transmissibility: TR = sqrt(1 + (2*zeta*r)^2) / D = sqrt(1.64) / 3.10483 = 1.28062 / 3.10483 = 0.41246.\n"
            "Dimensionless Isolation Check: Since r = 2.0 > sqrt(2) = 1.414, TR = 0.412 < 1 confirms effective vibration isolation.\n"
            "[Boxed Final Answer: omega_n = 25 rad/s, zeta = 0.20, X = 2.577 mm, phi = 165.07 deg, TR = 0.412]"
        ),
    },
    {
        "item_id": "ME19",
        "section": "P2-PowerPlants",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section B)",
        "question_header": "Question 6a (20 marks):",
        "question": "An ideal Rankine cycle operates between 3.0 MPa, 400 C (h_3 = 3230.9 kJ/kg, s_3 = 6.9212 kJ/kg.K) and condenser pressure 10 kPa (h_f = 191.81, h_fg = 2392.8 kJ/kg, s_f = 0.6492, s_fg = 7.5009 kJ/kg.K, v_f = 0.00101 m^3/kg, T_sat = 45.81 C). Sketch T-s diagram and find pump work, turbine work, net work, thermal efficiency, and specific steam consumption (SSC).",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 17.5,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["34.10", "3.477"],
        "answer": (
            "**T-s Diagram & Assumptions:** Steady-flow reversible adiabatic pump (1->2) & turbine (3->4), isobaric heat addition (2->3) & rejection (4->1), negligible KE/PE.\n"
            "T-s plot shows saturated liquid state 1 at 10 kPa, compressed liquid 2 at 3.0 MPa, superheated state 3 (400 C) above dome, and wet state 4 inside saturation dome vertically below 3 (s_4 = s_3).\n\n"
            "**1. Pump Work & State 2 (1->2):**\n"
            "w_p = v_f1 (P_2 - P_1) = 0.00101 m^3/kg * (3000 - 10) kPa = 3.0199 kJ/kg.\n"
            "h_2 = h_1 + w_p = 191.81 + 3.02 = 194.83 kJ/kg.\n\n"
            "**2. Turbine Expansion & Dryness Fraction (3->4):**\n"
            "s_4 = s_3 = 6.9212 = s_f4 + x_4 s_fg4 => x_4 = (6.9212 - 0.6492) / 7.5009 = 6.2720 / 7.5009 = 0.83617 (83.62%).\n"
            "h_4 = 191.81 + 0.83617 * 2392.8 = 191.81 + 2000.78 = 2192.59 kJ/kg.\n"
            "w_t = h_3 - h_4 = 3230.9 - 2192.59 = 1038.31 kJ/kg.\n\n"
            "**3. Net Work, Thermal Efficiency, SSC & Sanity Checks:**\n"
            "w_net = w_t - w_p = 1038.31 - 3.02 = 1035.29 kJ/kg; q_in = h_3 - h_2 = 3230.9 - 194.83 = 3036.07 kJ/kg.\n"
            "eta_th = w_net / q_in = 1035.29 / 3036.07 = 0.34100 = 34.10%.\n"
            "SSC = 3600 / w_net = 3600 / 1035.29 = 3.477 kg/kWh.\n"
            "Physical Checks: Back-work ratio = w_p/w_t = 0.29% (<1%); Carnot limit = 1 - (45.81+273.15)/(400+273.15) = 52.62% (> 34.10%).\n"
            "[Boxed Final Answer: w_p = 3.02 kJ/kg, w_t = 1038.31 kJ/kg, w_net = 1035.29 kJ/kg, eta_th = 34.10%, SSC = 3.477 kg/kWh]"
        ),
    },
    {
        "item_id": "ME20",
        "section": "P2-HeatTransfer",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mechanical Engineering Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks):",
        "question": "Hot oil (c_p = 2.1 kJ/kg.K, m_dot = 2.0 kg/s) cools from 150 C to 90 C in a counterflow heat exchanger heating water (c_p = 4.18 kJ/kg.K) from 25 C to 75 C. Given overall heat transfer coefficient U = 500 W/m^2.K, sketch the temperature profile and determine heat duty, water mass flow rate, LMTD, and heat transfer area.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 8.5,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["69.88", "7.212"],
        "answer": (
            "**Assumptions & Counterflow T-A Sketch:** Steady-state, adiabatic shell (no ambient heat loss), constant U & c_p, no phase change. "
            "Counterflow T-A diagram: hot oil enters at 150 C and exits at 90 C (left-to-right), while cold water enters at 25 C (right) and exits at 75 C (left), yielding terminal differences dT_1 = 150 - 75 = 75 K and dT_2 = 90 - 25 = 65 K.\n\n"
            "**1. Heat Duty & Water Flow Rate:**\n"
            "Q = m_h * c_ph * (T_h1 - T_h2) = 2.0 * 2.1 * (150 - 90) = 252.0 kW = 252,000 W.\n"
            "By energy balance: m_c = Q / [c_pc * (T_c2 - T_c1)] = 252.0 / [4.18 * (75 - 25)] = 252.0 / 209.0 = 1.2057 kg/s.\n\n"
            "**2. Log-Mean Temperature Difference (LMTD) & Area:**\n"
            "Delta T_lm = (dT_1 - dT_2) / ln(dT_1 / dT_2) = (75 - 65) / ln(75 / 65) = 10 / 0.14310 = 69.88 K.\n"
            "Check: Delta T_lm (69.88 K) < Arithmetic Mean (70.0 K), physically consistent.\n"
            "Q = U * A * Delta T_lm => A = 252,000 / (500 * 69.8805) = 7.212 m^2.\n"
            "[Boxed Final Answer: Q = 252 kW, m_c = 1.206 kg/s, LMTD = 69.88 K, A = 7.212 m^2]"
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    md_lines = [
        "# Mechanical Engineering Optional (Paper I & II) 20-Question Benchmark (`ME01`-`ME20`)",
        "",
        "Covers Paper I (`10`: SOM, Materials, TOM/Vibrations, Manufacturing, IE/OR) and Paper II (`10`: Fluid Mechanics, Gas Turbines, Heat Transfer, IC Engines, Power Plants, RAC) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).",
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

    (OUT_DIR / "mech20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified calculations & wrote {len(ITEMS)} Mechanical Engineering items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
