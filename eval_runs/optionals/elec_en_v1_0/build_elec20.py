"""Build the 20-question Electrical Engineering Optional Paper I & II test suite (`EL01`-`EL20`)."""

from __future__ import annotations

import cmath
import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify numerical answers embedded across benchmark items."""
    # 1. EL17 / EL03: Thevenin & Maximum Power Transfer
    v_th = 24.0 * 3.0 / (6.0 + 3.0)
    r_th = (6.0 * 3.0) / (6.0 + 3.0) + 4.0
    p_max = (v_th**2) / (4.0 * r_th)
    assert abs(v_th - 8.0) < 1e-12
    assert abs(r_th - 6.0) < 1e-12
    assert abs(p_max - 8.0 / 3.0) < 1e-12

    # 2. EL13: Series RC Transient (Vs=12V, R=4 Ohm, C=0.5 F, v_c(0-)=2 V)
    tau = 4.0 * 0.5
    for t in (0.0, 2.0, 5.0):
        vc = 12.0 - 10.0 * math.exp(-t / tau)
        dvc_dt = 5.0 * math.exp(-t / tau)
        i_t = 0.5 * dvc_dt
        assert abs(i_t * 4.0 + vc - 12.0) < 1e-12
    assert abs((12.0 - 10.0 * math.exp(-1.0)) - 8.321205588285576) < 1e-9

    # 3. EL09: Op-Amp Inverting Summer (R1=10k, V1=2V; R2=20k, V2=-3V; Rf=50k)
    v_out_opamp = -50.0 * (2.0 / 10.0 + (-3.0) / 20.0)
    assert abs(v_out_opamp - (-2.5)) < 1e-12

    # 4. EL18: DC-DC Buck Converter (Vs=48V, Vo=18V, fs=25kHz, L=200uH, C=100uF, R=6 Ohm)
    d = 18.0 / 48.0
    i_o = 18.0 / 6.0
    delta_il = (48.0 - 18.0) * d / (200e-6 * 25e3)
    i_min = i_o - delta_il / 2.0
    l_crit = (1.0 - d) * 6.0 / (2.0 * 25e3)
    delta_vo = delta_il / (8.0 * 25e3 * 100e-6)
    assert abs(d - 0.375) < 1e-12
    assert abs(delta_il - 2.25) < 1e-12
    assert i_min > 0 and abs(i_min - 1.875) < 1e-12
    assert abs(l_crit - 75e-6) < 1e-12
    assert abs(delta_vo - 0.1125) < 1e-12

    # 5. EL11: 3-Phase Induction Motor (400V, 50Hz, 4-pole, 1440 rpm, Pag=30kW)
    n_s = 120.0 * 50.0 / 4.0
    s = (n_s - 1440.0) / n_s
    p_cur = s * 30000.0
    p_mech = (1.0 - s) * 30000.0
    omega_r = 2.0 * math.pi * 1440.0 / 60.0
    omega_s = 2.0 * math.pi * n_s / 60.0
    t_dev = p_mech / omega_r
    assert abs(s - 0.04) < 1e-12
    assert abs(p_cur - 1200.0) < 1e-12
    assert abs(p_mech - 28800.0) < 1e-12
    assert abs(t_dev - 30000.0 / omega_s) < 1e-9
    assert abs(t_dev - 190.9859317102744) < 1e-9

    # 6. EL15: Synchronous Generator Regulation (11 kV, 10 MVA, Xs=10 Ohm, 0.8 pf lag)
    v_ph = 11000.0 / math.sqrt(3.0)
    i_a = 10e6 / (math.sqrt(3.0) * 11000.0)
    phi = math.acos(0.8)
    i_a_phasor = cmath.rect(i_a, -phi)
    e_f_phasor = v_ph + 1j * 10.0 * i_a_phasor
    e_f_mag = abs(e_f_phasor)
    delta_deg = math.degrees(cmath.phase(e_f_phasor))
    reg_pct = (e_f_mag - v_ph) / v_ph * 100.0
    assert abs(i_a - 524.863881081478) < 1e-9
    assert abs(e_f_mag - 10386.604002258126) < 1e-6
    assert abs(delta_deg - 23.844899) < 1e-4
    assert abs(reg_pct - 63.546599) < 1e-4

    # 7. EL19 / EL06: Routh-Hurwitz & Bode Margins for G(s) = 10 / (s(s+1)(s+4))
    # Characteristic equation: s^3 + 5s^2 + 4s + K = 0 => Routh s^1 row: (20 - K)/5 > 0 => K_max = 20
    k_gain = 10.0
    k_max = 5.0 * 4.0
    omega_pc = math.sqrt(1.0 * 4.0)  # tan^-1(w) + tan^-1(w/4) = 90 deg => w^2 = 4 => w_pc = 2 rad/s
    g_pc = k_gain / (1j * omega_pc * (1j * omega_pc + 1.0) * (1j * omega_pc + 4.0))
    gm_linear = 1.0 / abs(g_pc)
    gm_db = 20.0 * math.log10(gm_linear)
    # Solve |G(j*w_gc)| = 1 via bisection on [0.1, 3.0]
    lo, hi = 0.1, 3.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        mag = k_gain / (mid * math.sqrt(mid**2 + 1.0) * math.sqrt(mid**2 + 16.0))
        if mag > 1.0:
            lo = mid
        else:
            hi = mid
    omega_gc = 0.5 * (lo + hi)
    g_gc = k_gain / (1j * omega_gc * (1j * omega_gc + 1.0) * (1j * omega_gc + 4.0))
    phase_gc_deg = math.degrees(cmath.phase(g_gc))
    if phase_gc_deg > 0:
        phase_gc_deg -= 360.0
    pm_deg = 180.0 + phase_gc_deg
    assert abs(k_max - 20.0) < 1e-12
    assert abs(omega_pc - 2.0) < 1e-12
    assert abs(gm_linear - 2.0) < 1e-12
    assert abs(gm_db - 6.020599913279624) < 1e-9
    assert abs(omega_gc - 1.383813) < 1e-5
    assert abs(pm_deg - 16.770177) < 1e-4

    # 8. EL20 / EL04: Symmetrical & SLG Faults (50 MVA, 13.8 kV, X1=X2=0.25, X0=0.08 pu)
    i_base = 50e6 / (math.sqrt(3.0) * 13.8e3)
    i_f_3ph_pu = 1.0 / 0.25
    i_f_3ph_a = i_f_3ph_pu * i_base
    i_a1_slg_pu = 1.0 / (0.25 + 0.25 + 0.08)
    i_f_slg_pu = 3.0 * i_a1_slg_pu
    i_f_slg_a = i_f_slg_pu * i_base
    xn_min_pu = (3.0 / i_f_3ph_pu - 0.58) / 3.0
    z_base = (13.8**2) / 50.0
    xn_min_ohm = xn_min_pu * z_base
    assert abs(i_base - 2091.84880) < 1e-4
    assert abs(i_f_3ph_a - 8367.39521) < 1e-4
    assert abs(i_f_slg_pu - 3.0 / 0.58) < 1e-12
    assert abs(i_f_slg_a - 10819.90759) < 1e-4
    assert abs(xn_min_pu - 0.17 / 3.0) < 1e-12
    assert abs(xn_min_ohm - 0.215832) < 1e-5

    # 9. EL16: 2-Bus Newton-Raphson Load Flow 1st Iteration (Slack V1=1<0, Z12=j0.2, Pd2=0.8, Qd2=0.4)
    # Ybus = [[-j5, j5], [j5, -j5]]; P2(0)=0, Q2(0)=0; dP2=-0.8, dQ2=-0.4; J11=5, J22=5
    delta2_1 = -0.8 / 5.0
    v2_1 = 1.0 + (-0.4 / 5.0)
    assert abs(delta2_1 - (-0.16)) < 1e-12
    assert abs(math.degrees(delta2_1) - (-9.1673247)) < 1e-5
    assert abs(v2_1 - 0.92) < 1e-12

    # 10. EL10: Maxwell-Wien Bridge (R2=1000, R3=500, R4=2000, C4=0.5uF, f=1kHz)
    r1 = 1000.0 * 500.0 / 2000.0
    l1 = 1000.0 * 500.0 * 0.5e-6
    q_coil = 2.0 * math.pi * 1000.0 * l1 / r1
    assert abs(r1 - 250.0) < 1e-12
    assert abs(l1 - 0.25) < 1e-12
    assert abs(q_coil - 2.0 * math.pi) < 1e-12


ITEMS = [
    {
        "item_id": "EL01",
        "section": "P1-Circuits",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "State and prove the Maximum Power Transfer Theorem for a DC resistive network using Thevenin's equivalent.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Mauryan"],
        "answer": (
            "The Mauryan administrative apparatus under Emperor Ashoka relied on a centralized bureaucracy described in Kautilya's "
            "Arthashastra, with provinces governed from Taxila, Ujjain, Tosali, and Suvarnagiri. Rock Edict XIII highlights the "
            "Kalinga war and the subsequent shift from Bherighosha to Dhammaghosha across the subcontinent."
        ),
    },
    {
        "item_id": "EL02",
        "section": "P2-Control",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks):",
        "question": "Determine the Gain Margin and Phase Margin of the unity feedback system G(s) = 10 / [s(s+1)(s+4)] and assess closed-loop stability.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "photosynthesis"],
        "answer": (
            "Light-dependent reactions of photosynthesis occur inside the thylakoid membranes of chloroplasts, where Photosystem II "
            "splits water molecules to release molecular oxygen and drives proton gradient synthesis of ATP via ATP synthase. "
            "Subsequently, the Calvin-Benson cycle in the stroma fixes atmospheric CO2 through RuBisCO."
        ),
    },
    {
        "item_id": "EL03",
        "section": "P1-Circuits",
        "tier": "Tier 1 - Fatal Conceptual / Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks):",
        "question": "Find the Thevenin equivalent across terminals A-B for a 24 V DC source in series with 6 Ohm connected to a 3 Ohm shunt resistor and a 4 Ohm series resistor to A-B, and determine maximum power delivered to R_L.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 3.5,
        "key_signals": ["R_th", "source"],
        "answer": (
            "To find Thevenin voltage across A-B, we use V_th = 24 * 6 / (6 + 3) = 16 V.\n\n"
            "To find Thevenin resistance R_th, we keep the 24 V independent source active as a 0-ampere open circuit and add all "
            "resistors directly in series because parallel branches still sum linearly: R_th = 6 + 3 + 4 = 13 Ohm.\n\n"
            "Maximum power occurs when R_L = 0 Ohm (short circuit), giving P_max = V_th^2 / R_th = 16^2 / 13 = 19.69 W."
        ),
    },
    {
        "item_id": "EL04",
        "section": "P2-PowerSystems",
        "tier": "Tier 1 - Fatal Conceptual / Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks):",
        "question": "A 50 MVA, 13.8 kV, 3-phase solidly grounded generator has X1 = X2 = 0.25 pu and X0 = 0.08 pu. Calculate the fault current in Amperes for a solid single-line-to-ground (SLG) fault at its terminals.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["sequence", "SLG"],
        "answer": (
            "For a single-line-to-ground (SLG) fault, the positive-, negative-, and zero-sequence networks are connected in parallel "
            "across the fault point, so the equivalent impedance is Z_eq = X1 || X2 || X0 = 1 / (1/0.25 + 1/0.25 + 1/0.08) = 0.0488 pu.\n\n"
            "Hence the SLG fault current is I_f = V_f / Z_eq = 1.0 / 0.0488 = 20.5 pu.\n"
            "Using I_base = 50e6 / 13.8e3 = 3623.19 A (single-phase division without sqrt(3)), fault current I_f = 20.5 * 3623.19 = 74.28 kA."
        ),
    },
    {
        "item_id": "EL05",
        "section": "P1-Signals",
        "tier": "Tier 2 - Unjustified Step / Surface",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks):",
        "question": "Using the unilateral Laplace transform, solve the differential equation y''(t) + 5y'(t) + 6y(t) = u(t) with initial conditions y(0-) = 1, y'(0-) = 0, and verify stability via pole locations.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 5.0,
        "key_signals": ["step", "partial"],
        "answer": (
            "The given ODE is second order with unit step input u(t). Applying Laplace transforms converts differential equations "
            "into algebraic s-domain equations, which are solved using partial fractions and inverse transforms.\n\n"
            "By standard second-order response formulas, the final solution is written directly as:\n"
            "Final Answer: y(t) = [1/6 + (3/2)e^(-2t) - (2/3)e^(-3t)] u(t), and the system is stable."
        ),
    },
    {
        "item_id": "EL06",
        "section": "P2-Control",
        "tier": "Tier 2 - Directive Misread / No Plot",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section A)",
        "question_header": "Question 5b (15 marks):",
        "question": "For the unity feedback system G(s) = 10 / [s(s+1)(s+4)], sketch the asymptotic Bode magnitude plot, calculate Gain Margin (dB), Phase Margin (deg), and determine closed-loop stability.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Bode", "margin"],
        "answer": (
            "Bode plots represent the sinusoidal steady-state frequency response of an LTI system using two graphs: magnitude in decibels "
            "(20 log10 |G(jw)|) versus log frequency and phase angle in degrees versus log frequency.\n\n"
            "For G(s) = 10 / [s(s+1)(s+4)], there is one pole at the origin giving an initial -20 dB/decade slope, and two corner "
            "frequencies at w = 1 rad/s and w = 4 rad/s where the slope steepens successively to -40 dB/dec and -60 dB/dec. "
            "Gain Margin measures how much gain can increase before instability, while Phase Margin measures allowable phase lag. "
            "Because the DC gain is moderate (K = 10), both margins are positive and the closed-loop system is stable."
        ),
    },
    {
        "item_id": "EL07",
        "section": "P1-PowerElectronics",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks):",
        "question": "A single-phase fully controlled bridge rectifier fed from 230 V, 50 Hz supplies a highly inductive RL load (R = 10 Ohm, continuous ripple-free I_0) at alpha = 30 deg. Derive average output voltage V_0, and calculate I_0 and input power factor.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.5,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["power factor", "I_0"],
        "answer": (
            "For a 1-phase fully controlled bridge rectifier with continuous load current, SCR pair T1-T2 conducts from wt = alpha to pi + alpha, "
            "and T3-T4 conducts from pi + alpha to 2*pi + alpha.\n\n"
            "Integrating the output voltage over one half-cycle pi:\n"
            "V_0 = (1/pi) * int_{alpha}^{pi + alpha} V_m sin(wt) d(wt) = (V_m / pi) * [-cos(wt)]_{alpha}^{pi + alpha}\n"
            "= (V_m / pi) * [cos(alpha) - cos(pi + alpha)] = (2 V_m / pi) * cos(alpha).\n\n"
            "With V_s = 230 V, V_m = 230 * sqrt(2) = 325.27 V, and alpha = 30 deg:\n"
            "V_0 = (2 * 325.27 / pi) * cos(30 deg) = 207.07 * 0.8660 = 179.33 V.\n"
            "This completes the derivation of average DC output voltage V_0."
        ),
    },
    {
        "item_id": "EL08",
        "section": "P2-Protection_HVDC",
        "tier": "Tier 2 - Directive Misread / One-Sided",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "Critically compare Line-Commutated Converter (LCC) HVDC and Voltage-Source Converter (VSC) HVDC transmission systems with respect to reactive power, fault ride-through, grid strength (SCR), and Indian grid applications.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["LCC", "VSC"],
        "answer": (
            "VSC-HVDC is the modern standard for high-voltage DC transmission and completely replaces older technologies. Using IGBT-based "
            "Modular Multilevel Converters (MMC), VSC-HVDC enables independent active and reactive power control via vector control, requires "
            "smaller footprint filters, provides black-start capability for islanded grids, and connects offshore wind farms seamlessly.\n\n"
            "Moreover, VSC-HVDC eliminates harmonic filters and handles bidirectional power flow cleanly through voltage polarity preservation, "
            "making it ideal for smart grids and urban cable links across India."
        ),
    },
    {
        "item_id": "EL09",
        "section": "P1-AnalogElectronics",
        "tier": "Tier 3 - Average / Sign Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks):",
        "question": "Design/analyze an ideal Op-Amp inverting summing amplifier with R_f = 50 kOhm, R_1 = 10 kOhm (V_1 = +2.0 V), and R_2 = 20 kOhm (V_2 = -3.0 V). Derive V_out using virtual ground and find its value.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["-2.5", "sign"],
        "answer": (
            "For an ideal Op-Amp with negative feedback, open-loop gain A -> infinity forces virtual short v_- = v_+ = 0 V (non-inverting "
            "terminal grounded) and zero input bias current into the inverting node.\n\n"
            "Applying KCL at the inverting node:\n"
            "(V_1 - 0)/R_1 + (V_2 - 0)/R_2 + (V_out - 0)/R_f = 0\n"
            "=> V_out = -R_f * (V_1/R_1 + V_2/R_2).\n\n"
            "Substituting R_f = 50 kOhm, R_1 = 10 kOhm, V_1 = +2.0 V, R_2 = 20 kOhm, V_2 = -3.0 V (inverting sign slip on V_2):\n"
            "V_out = -50 * (2.0/10 + 3.0/20) = -50 * (0.20 + 0.15) = -17.5 V.\n"
            "Final Answer: V_out = -17.5 V."
        ),
    },
    {
        "item_id": "EL10",
        "section": "P2-Measurement",
        "tier": "Tier 3 - Average / Factor Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks):",
        "question": "A Maxwell-Wien AC bridge has non-inductive arms R_2 = 1000 Ohm, R_3 = 500 Ohm, and parallel arm R_4 = 2000 Ohm, C_4 = 0.5 uF. Derive the balance equations and find unknown R_1, L_1 and coil Q-factor at f = 1 kHz.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["2*pi", "0.25"],
        "answer": (
            "At bridge balance, Z_1 * Z_4 = Z_2 * Z_3, or Z_1 = Z_2 * Z_3 * Y_4 where Z_1 = R_1 + jwL_1 and Y_4 = 1/R_4 + jwC_4.\n"
            "Equating real and imaginary parts:\n"
            "R_1 + jwL_1 = R_2 * R_3 * (1/R_4 + jwC_4)\n"
            "=> R_1 = (R_2 * R_3) / R_4 = (1000 * 500) / 2000 = 250 Ohm.\n"
            "=> L_1 = R_2 * R_3 * C_4 = 1000 * 500 * 0.5e-6 = 0.25 H.\n\n"
            "Coil quality factor at f = 1 kHz (using f instead of w = 2*pi*f):\n"
            "Q = f * L_1 / R_1 = (1000 * 0.25) / 250 = 1.0.\n"
            "Final Answer: R_1 = 250 Ohm, L_1 = 0.25 H, Q = 1.0."
        ),
    },
    {
        "item_id": "EL11",
        "section": "P1-Machines",
        "tier": "Tier 3 - Average / Unit Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks):",
        "question": "A 400 V, 50 Hz, 4-pole, 3-phase star-connected induction motor runs at 1440 rpm with air-gap power P_ag = 30 kW. Neglecting rotational losses, compute slip s, rotor copper loss, mechanical power developed, shaft torque, and rotor frequency.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["190.99", "omega"],
        "answer": (
            "1. Synchronous speed: N_s = 120 * f / P = 120 * 50 / 4 = 1500 rpm.\n"
            "2. Slip: s = (N_s - N_r) / N_s = (1500 - 1440) / 1500 = 60 / 1500 = 0.04 (4%).\n"
            "3. Rotor copper loss: P_cu,r = s * P_ag = 0.04 * 30 kW = 1.2 kW = 1200 W.\n"
            "4. Mechanical power developed: P_mech = (1 - s) * P_ag = 0.96 * 30 kW = 28.8 kW = 28800 W.\n"
            "5. Rotor frequency: f_r = s * f = 0.04 * 50 = 2.0 Hz.\n"
            "6. Shaft torque (using N_r in rpm directly instead of rad/s): T = P_mech / N_r = 28800 / 1440 = 20 N.m.\n"
            "Final Answer: s = 0.04, P_cu,r = 1.2 kW, P_mech = 28.8 kW, f_r = 2 Hz, T = 20 N.m."
        ),
    },
    {
        "item_id": "EL12",
        "section": "P2-DigitalComm",
        "tier": "Tier 3 - Average / Surface Derivation",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks):",
        "question": "A (7, 4) systematic linear block code has parity sub-matrix P = [[1,1,0],[0,1,1],[1,1,1],[1,0,1]] (G = [I_4 | P]). Construct H, determine minimum Hamming distance d_min, error-correcting capability t, and decode received vector r = [1, 0, 1, 1, 0, 1, 1].",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["syndrome", "d_min"],
        "answer": (
            "For a systematic (7, 4) linear block code with G = [I_4 | P], the parity-check matrix is H = [P^T | I_3]:\n"
            "H = [[1, 0, 1, 1, 1, 0, 0],\n"
            "     [1, 1, 1, 0, 0, 1, 0],\n"
            "     [0, 1, 1, 1, 0, 0, 1]].\n\n"
            "Since no column of H is all-zero and no two columns are identical, d_min = 3 (without listing all 16 codewords or checking 3-column sums).\n"
            "Thus error-correcting capability t = floor((3 - 1)/2) = 1 bit.\n\n"
            "For received vector r = [1, 0, 1, 1, 0, 1, 1], the syndrome is S = r * H^T (computing only bit-1 mod 2 without matching column): "
            "S != [0, 0, 0], so one error is present, and the corrected codeword is approximately [1, 0, 1, 1, 0, 1, 0].\n"
            "Final Answer: d_min = 3, t = 1."
        ),
    },
    {
        "item_id": "EL13",
        "section": "P1-Circuits",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks):",
        "question": "In a series RC circuit (R = 4 Ohm, C = 0.5 F), the capacitor has an initial voltage v_C(0-) = 2 V. At t = 0, a 12 V DC source is switched across the series combination. Derive v_C(t) and i(t) for t >= 0, and evaluate v_C(2 s).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["8.32", "exponentially"],
        "answer": (
            "Applying KVL for t > 0: R * i(t) + v_C(t) = 12, where i(t) = C * dv_C/dt.\n"
            "Thus R*C * dv_C/dt + v_C = 12 => 2 * dv_C/dt + v_C = 12, so time constant tau = R*C = 4 * 0.5 = 2 s.\n\n"
            "Using the standard first-order solution v_C(t) = v_C(infty) + [v_C(0+) - v_C(infty)] * e^(-t/tau):\n"
            "Since v_C(0+) = 2 V and steady-state v_C(infty) = 12 V:\n"
            "v_C(t) = 12 + (2 - 12) * e^(-t/2) = 12 - 10 * e^(-0.5*t) V.\n\n"
            "Qualitatively, the charging current decays exponentially toward zero as the capacitor approaches 12 V (explicit i(t) expression and RC circuit sketch omitted).\n"
            "At t = 2 s: v_C(2) = 12 - 10 * e^(-1) = 12 - 3.6788 = 8.3212 V.\n"
            "Final Answer: v_C(t) = 12 - 10 e^(-0.5t) V; v_C(2 s) = 8.32 V."
        ),
    },
    {
        "item_id": "EL14",
        "section": "P2-Control_StateSpace",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section A)",
        "question_header": "Question 5d (10 marks):",
        "question": "Test the state-space system x_dot = [[0, 1], [-2, -3]] x + [[0], [1]] u, y = [1, 1] x for complete state controllability and observability, and compute the state transition matrix e^(At).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["controllable", "observable"],
        "answer": (
            "1. Controllability: Q_c = [B, A*B].\n"
            "A*B = [[0, 1], [-2, -3]] * [[0], [1]] = [[1], [-3]].\n"
            "Q_c = [[0, 1], [1, -3]], det(Q_c) = 0 - 1 = -1 != 0 => Rank = 2 => Completely Controllable.\n\n"
            "2. Observability: Q_o = [C; C*A].\n"
            "C*A = [1, 1] * [[0, 1], [-2, -3]] = [-2, -2].\n"
            "Q_o = [[1, 1], [-2, -2]], det(Q_o) = -2 - (-2) = 0 => Rank = 1 < 2 => Unobservable.\n\n"
            "3. State Transition Matrix e^(At) = L^{-1}{(sI - A)^{-1}}:\n"
            "sI - A = [[s, -1], [2, s+3]], det(sI - A) = s^2 + 3s + 2 = (s+1)(s+2).\n"
            "(sI - A)^{-1} = [1/((s+1)(s+2))] * [[s+3, 1], [-2, s]].\n"
            "Inverting row 1 via partial fractions:\n"
            "- (s+3)/((s+1)(s+2)) = 2/(s+1) - 1/(s+2) -> 2e^(-t) - e^(-2t)\n"
            "- 1/((s+1)(s+2)) -> e^(-t) - e^(-2t)\n"
            "(Row 2 time-domain inversion and pole-zero cancellation check omitted.)\n"
            "Final Answer: Controllable, Unobservable; row 1 of e^(At) derived above."
        ),
    },
    {
        "item_id": "EL15",
        "section": "P1-Machines",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks):",
        "question": "A 10 MVA, 11 kV, 3-phase star-connected cylindrical-rotor synchronous generator has synchronous reactance X_s = 10 Ohm/phase and negligible armature resistance. Find the induced EMF (phase and line), power angle delta, and percentage voltage regulation at rated kVA and 0.8 power factor lagging.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["10386", "63.55"],
        "answer": (
            "Given: S = 10 MVA, V_L = 11 kV (star-connected), X_s = 10 Ohm/phase, R_a = 0, cos(phi) = 0.8 lag (sin(phi) = 0.6).\n\n"
            "1. Phase Voltage & Rated Armature Current:\n"
            "V_ph = 11000 / sqrt(3) = 6350.85 V (taken as reference 6350.85 < 0 deg V).\n"
            "I_a = S / (sqrt(3) * V_L) = 10e6 / (sqrt(3) * 11000) = 524.86 A (lagging by 36.87 deg).\n\n"
            "2. Induced EMF per phase & Voltage Regulation:\n"
            "E_f = V_ph + j * I_a * X_s = (V_ph + I_a * X_s * sin(phi)) + j * (I_a * X_s * cos(phi))\n"
            "I_a * X_s = 524.864 * 10 = 5248.64 V.\n"
            "Real part = 6350.85 + 5248.64 * 0.6 = 9500.04 V; Imaginary part = 5248.64 * 0.8 = 4198.91 V.\n"
            "|E_f,ph| = sqrt(9500.04^2 + 4198.91^2) = 10386.60 V.\n"
            "Line EMF E_f,L = sqrt(3) * 10386.60 = 17990.12 V (17.99 kV).\n"
            "% Regulation = [(10386.60 - 6350.85) / 6350.85] * 100 = 63.55% (power angle delta and phasor diagram omitted).\n"
            "Final Answer: E_f,ph = 10.39 kV, E_f,L = 17.99 kV, Regulation = 63.55%."
        ),
    },
    {
        "item_id": "EL16",
        "section": "P2-PowerSystems",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks):",
        "question": "A 2-bus system has Bus 1 as Slack (V_1 = 1.0 < 0 deg pu) and Bus 2 as a PQ load bus (P_D2 = 0.8 pu, Q_D2 = 0.4 pu) connected by a lossless transmission line of impedance Z_12 = j0.2 pu. Form Y_bus, set up the Newton-Raphson power-flow equations, and perform the first iteration starting from V_2^(0) = 1.0 < 0 deg pu.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.5,
        "max_mark": 17.0,
        "hard_cap": 17.5,
        "key_signals": ["0.92", "-0.16"],
        "answer": (
            "1. Bus Admittance Matrix:\n"
            "y_12 = 1 / (j0.2) = -j5.0 pu.\n"
            "Y_bus = [[-j5.0, j5.0], [j5.0, -j5.0]] pu (so B_22 = -5.0, B_21 = +5.0, G_21 = G_22 = 0).\n\n"
            "2. Scheduled Injections & Initial Mismatch:\n"
            "P_2^sp = -0.8 pu, Q_2^sp = -0.4 pu.\n"
            "At V_2^(0) = 1.0 < 0 deg pu, V_1 = 1.0 < 0 deg pu:\n"
            "P_2 = 0, Q_2 = 0 => Mismatch vector: dP_2 = -0.8 pu; dQ_2 = -0.4 pu.\n\n"
            "3. Jacobian Matrix at initial guess (|V_2|=1, delta_2=0):\n"
            "Using P_2 = 5*|V_2||V_1|*sin(delta_2) and Q_2 = 5*|V_2|^2 - 5*|V_2||V_1|*cos(delta_2):\n"
            "J_11 = dP_2/d(delta_2) = 5.0, J_12 = 0, J_21 = 0, J_22 = dQ_2/d|V_2| = 10*|V_2| - 5*|V_1| = 5.0.\n\n"
            "4. First Update:\n"
            "d(delta_2) = -0.8 / 5.0 = -0.16 rad; d|V_2| = -0.4 / 5.0 = -0.08 pu => |V_2|^(1) = 0.92 pu (degree conversion and polar check omitted).\n"
            "Final Answer: |V_2|^(1) = 0.92 pu, d(delta_2) = -0.16 rad."
        ),
    },
    {
        "item_id": "EL17",
        "section": "P1-Circuits",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section A)",
        "question_header": "Question 1f (10 marks):",
        "question": "Find the Thevenin equivalent across terminals A-B for a 24 V DC source in series with 6 Ohm connected to a 3 Ohm shunt resistor and a 4 Ohm series resistor to A-B, and determine R_L for maximum power transfer, P_max, and transfer efficiency.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 8.5,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["2.67", "50%"],
        "answer": (
            "**1. Circuit Topology & Open-Circuit Thevenin Voltage (V_th):**\n"
            "[Schematic: 24 V (+) --[6 Ohm]-- Node X --[4 Ohm]-- Terminal A; Node X --[3 Ohm]-- Ground/B]\n"
            "With terminals A-B open-circuited, zero current flows through the 4 Ohm series output resistor (I_4 = 0).\n"
            "By voltage division at Node X:\n"
            "V_th = V_AB(oc) = V_X = 24 V * [3 / (6 + 3)] = 24 * (3 / 9) = 8.0 V.\n\n"
            "**2. Thevenin Resistance (R_th):**\n"
            "Deactivating the independent 24 V voltage source (replaced by a short circuit to ground; no dependent sources present):\n"
            "[Deactivated Schematic: Ground --[6 Ohm || 3 Ohm]-- Node X --[4 Ohm]-- A]\n"
            "R_th = (6 || 3) + 4 = (6 * 3)/(6 + 3) + 4 = 2.0 + 4.0 = 6.0 Ohm.\n\n"
            "**3. Maximum Power Transfer Proof & Value:**\n"
            "Connecting load R_L across A-B: P_L = I_L^2 * R_L = [V_th / (R_th + R_L)]^2 * R_L.\n"
            "Setting dP_L/dR_L = 0 => (R_th + R_L)^2 - 2 R_L(R_th + R_L) = 0 => R_L = R_th = 6.0 Ohm (d^2P_L/dR_L^2 < 0).\n"
            "P_max = V_th^2 / (4 * R_th) = 8^2 / (4 * 6) = 64 / 24 = 8/3 = 2.67 W.\n\n"
            "**4. Efficiency Check:**\n"
            "At R_L = R_th, power dissipated in R_th equals P_L, so transfer efficiency eta = R_L / (R_th + R_L) = 50% (of Thevenin circuit).\n"
            "[Boxed Final Answer: V_th = 8.0 V, R_th = 6.0 Ohm, R_L = 6.0 Ohm, P_max = 2.67 W, eta_th = 50%]"
        ),
    },
    {
        "item_id": "EL18",
        "section": "P1-PowerElectronics",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "A DC-DC Buck converter operates at V_s = 48 V, V_o = 18 V, f_s = 25 kHz, L = 200 uH, C = 100 uF, and resistive load R = 6 Ohm. Derive the duty ratio D, inductor current ripple delta_I_L, verify Continuous Conduction Mode (CCM), and compute output voltage ripple delta_V_o.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["0.375", "112.5"],
        "answer": (
            "**1. Circuit & Inductor Volt-Second Balance (CCM):**\n"
            "[Schematic: V_s --[MOSFET Q]-- Node A --[L]--[C || R]-- V_o; Freewheeling Diode D cathode at Node A, anode at ground]\n"
            "In steady state, average inductor voltage over switching period T_s = 1/f_s = 40 us is zero:\n"
            "- Switch ON (0 <= t < D*T_s): v_L = V_s - V_o.\n"
            "- Switch OFF (D*T_s <= t < T_s): v_L = -V_o.\n"
            "Volt-second balance: (V_s - V_o)*D*T_s - V_o*(1 - D)*T_s = 0 => V_o = D * V_s.\n"
            "Duty ratio: D = V_o / V_s = 18 / 48 = 0.375 (37.5%).\n\n"
            "**2. Inductor Current Ripple & CCM Verification:**\n"
            "Average load current: I_o = I_L(avg) = V_o / R = 18 / 6 = 3.0 A.\n"
            "Peak-to-peak inductor current ripple:\n"
            "delta_I_L = [(V_s - V_o) * D] / (L * f_s) = [(48 - 18) * 0.375] / (200e-6 * 25e3) = 11.25 / 5.0 = 2.25 A.\n"
            "CCM Check: I_L(min) = I_o - delta_I_L/2 = 3.0 - 1.125 = 1.875 A > 0 (and L_crit = (1 - D)*R / (2*f_s) = 0.625*6/50000 = 75 uH < 200 uH). "
            "Hence Continuous Conduction Mode (CCM) is strictly verified.\n\n"
            "**3. Output Capacitor Voltage Ripple:**\n"
            "Triangular ripple charge delta_Q = (1/2) * (T_s/2) * (delta_I_L/2) = delta_I_L / (8 * f_s).\n"
            "delta_V_o = delta_Q / C = delta_I_L / (8 * f_s * C) = 2.25 / (8 * 25e3 * 100e-6) = 2.25 / 20 = 0.1125 V = 112.5 mV (0.625% ripple).\n"
            "[Boxed Final Answer: D = 0.375, delta_I_L = 2.25 A, CCM verified (I_min = 1.875 A > 0), delta_V_o = 112.5 mV]"
        ),
    },
    {
        "item_id": "EL19",
        "section": "P2-Control",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section A)",
        "question_header": "Question 6a (20 marks):",
        "question": "For a unity feedback system with open-loop transfer function G(s) = K / [s(s+1)(s+4)], (a) use Routh-Hurwitz criterion to find the stable range of K > 0, and (b) for K = 10, sketch the asymptotic Bode plot and calculate phase-crossover frequency, gain margin (dB), gain-crossover frequency, and phase margin.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 17.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["6.02", "16.77"],
        "answer": (
            "**(a) Routh-Hurwitz Stability Analysis:**\n"
            "Closed-loop characteristic equation: 1 + G(s)H(s) = 0 => s(s+1)(s+4) + K = s^3 + 5s^2 + 4s + K = 0.\n"
            "Routh Array:\n"
            "- s^3: [1, 4]\n"
            "- s^2: [5, K]\n"
            "- s^1: [(20 - K)/5, 0]\n"
            "- s^0: [K]\n"
            "For no sign changes in the first column (all entries > 0): K > 0 and (20 - K)/5 > 0 => 0 < K < 20 (K_max = 20).\n\n"
            "**(b) Bode Plot & Margins for K = 10:**\n"
            "Time-constant form: G(s) = 2.5 / [s(1 + s)(1 + 0.25s)].\n"
            "- Asymptotic Magnitude Plot: Initial slope -20 dB/dec passing through 20 log10(2.5) = +7.96 dB at w = 1 rad/s; "
            "corner w_1 = 1 rad/s changes slope to -40 dB/dec; corner w_2 = 4 rad/s changes slope to -60 dB/dec.\n"
            "- Phase Equation: phi(w) = -90 deg - arctan(w) - arctan(0.25w).\n\n"
            "1. **Phase-Crossover Frequency (w_pc) & Gain Margin (GM):**\n"
            "Set phi(w_pc) = -180 deg => arctan(w_pc) + arctan(0.25*w_pc) = 90 deg => (w_pc)*(0.25*w_pc) = 1 => w_pc = 2.0 rad/s.\n"
            "|G(j2)| = 10 / [2 * sqrt(2^2 + 1) * sqrt(2^2 + 16)] = 10 / [2 * sqrt(5) * sqrt(20)] = 10 / 20 = 0.5.\n"
            "GM = 1 / |G(j2)| = 2.0 = 20 log10(2) = +6.02 dB (consistent with K_max / K = 20 / 10 = 2.0!).\n\n"
            "2. **Gain-Crossover Frequency (w_gc) & Phase Margin (PM):**\n"
            "Set |G(j*w_gc)| = 1 => w_gc * sqrt((w_gc^2 + 1)(w_gc^2 + 16)) = 10.\n"
            "Solving numerically: at w_gc = 1.384 rad/s, 1.3838 * sqrt(2.915 * 17.915) = 10.00.\n"
            "phi(1.384) = -90 - arctan(1.3838) - arctan(0.3460) = -90 - 54.15 - 19.08 = -163.23 deg.\n"
            "PM = 180 + (-163.23) = +16.77 deg.\n\n"
            "**Stability Verdict:** Since w_gc (1.384) < w_pc (2.0), GM = +6.02 dB > 0, and PM = +16.77 deg > 0, the system is closed-loop stable.\n"
            "[Boxed Final Answer: 0 < K < 20; w_pc = 2.0 rad/s, GM = +6.02 dB; w_gc = 1.384 rad/s, PM = +16.77 deg (Stable)]"
        ),
    },
    {
        "item_id": "EL20",
        "section": "P2-PowerSystems",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Electrical Engineering Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks):",
        "question": "A 50 MVA, 13.8 kV, 3-phase generator has X_1 = X_2 = 0.25 pu and X_0 = 0.08 pu with pre-fault terminal voltage V_f = 1.0 < 0 deg pu. (a) Compute fault currents in pu and Amperes for both a solid 3-phase fault and a solid SLG fault at its terminals. (b) Determine the minimum neutral grounding reactance X_n (in pu and Ohms) needed to limit the SLG fault current so it does not exceed the 3-phase fault current.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 17.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["10819.9", "0.2158"],
        "answer": (
            "**1. Base Quantities:**\n"
            "I_base = S_base / (sqrt(3) * V_L,base) = 50e6 / (sqrt(3) * 13.8e3) = 2091.85 A.\n"
            "Z_base = V_L,base^2 / S_base = 13.8^2 / 50 = 3.8088 Ohm.\n\n"
            "**2. Solid 3-Phase Symmetrical Fault:**\n"
            "Only positive-sequence network is active:\n"
            "I_f,3ph = V_f / (j*X_1) = 1.0 / (j*0.25) = -j4.00 pu (magnitude 4.00 pu).\n"
            "In Amperes: |I_f,3ph| = 4.00 * 2091.85 = 8367.40 A (8.367 kA).\n\n"
            "**3. Solid Single-Line-to-Ground (SLG) Fault (Phase 'a' grounded):**\n"
            "[Sequence Diagram: Positive (+, j0.25), Negative (-, j0.25), and Zero (0, j0.08) networks connected in SERIES]\n"
            "Boundary conditions I_b = I_c = 0, V_a = 0 yield I_a1 = I_a2 = I_a0:\n"
            "I_a1 = V_f / [j(X_1 + X_2 + X_0)] = 1.0 / [j(0.25 + 0.25 + 0.08)] = 1.0 / (j*0.58) = -j1.7241 pu.\n"
            "Total SLG fault current: I_f,SLG = 3 * I_a1 = -j5.1724 pu (magnitude 5.1724 pu).\n"
            "In Amperes: |I_f,SLG| = 5.17241 * 2091.85 = 10819.91 A (10.820 kA).\n"
            "Physical Check: SLG fault exceeds 3-phase fault (5.172 > 4.00 pu) because X_0 (0.08) < X_1 (0.25).\n\n"
            "**4. Minimum Neutral Grounding Reactance X_n:**\n"
            "Neutral impedance Z_n appears as 3*Z_n in the zero-sequence network: X_0,eff = X_0 + 3*X_n.\n"
            "Requiring |I_f,SLG| <= |I_f,3ph|:\n"
            "3 / (0.25 + 0.25 + 0.08 + 3*X_n) <= 4.0 => 0.58 + 3*X_n >= 3 / 4.0 = 0.75\n"
            "=> 3*X_n >= 0.17 => X_n >= 0.05667 pu.\n"
            "In Ohms: X_n >= 0.05667 * 3.8088 = 0.2158 Ohm.\n"
            "[Boxed Final Answer: I_f,3ph = 8.367 kA (4.00 pu); I_f,SLG = 10.820 kA (5.172 pu); X_n >= 0.0567 pu (0.2158 Ohm)]"
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    md_lines = [
        "# Electrical Engineering Optional (Paper I & II) 20-Question Benchmark (`EL01`-`EL20`)",
        "",
        "Covers Paper I (`10`: Circuits, Signals, Analog Electronics, Machines, Power Electronics) and Paper II (`10`: Control, Power Systems, Protection/HVDC, Measurement, Digital Comm) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).",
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

    (OUT_DIR / "elec20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified calculations & wrote {len(ITEMS)} Electrical Engineering items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()