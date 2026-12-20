"""Build the 20-question Physics Optional Paper I & II test suite (`PY01`-`PY20`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify numerical and algebraic results across Tier 2-5 Physics items."""
    # Fundamental SI & atomic constants (CODATA)
    c = 2.99792458e8
    h = 6.62607015e-34
    hbar = h / (2.0 * math.pi)
    e_charge = 1.602176634e-19
    m_e = 9.1093837015e-31
    eps_0 = 8.8541878128e-12
    mu_0 = 4.0 * math.pi * 1e-7
    k_B = 1.380649e-23
    mu_B_eV_T = 5.7883818060e-5
    u_MeV = 931.49410242

    # PY06 (Tier 2 sign slip check): Non-inverting vs Inverting Op-Amp with R1=10 kOhm, Rf=47 kOhm, Vin=0.20 V
    r1_op, rf_op, vin_op = 10e3, 47e3, 0.20
    av_inv = -rf_op / r1_op
    vout_inv = av_inv * vin_op
    assert abs(av_inv - (-4.7)) < 1e-12 and abs(vout_inv - (-0.94)) < 1e-12

    # PY07 (Tier 2 omitted sub-part check): Grating missing orders when (a+b)/a = 3 => n = 3m (orders 3, 6, 9, ...)
    assert (3 * 1) % 3 == 0 and (3 * 2) % 3 == 0

    # PY08 (Tier 2 omitted sub-part check) & PY19: SEMF most stable isobar Z_0 for A=125
    a_c, a_a, A_iso = 0.72, 23.2, 125
    z0_125 = A_iso / (2.0 + (a_c / (2.0 * a_a)) * (A_iso ** (2.0 / 3.0)))
    assert abs(z0_125 - 52.347) < 0.01 and round(z0_125) == 52

    # PY09 (Tier 3): Relativistic electron with K = 2 * m_e c^2 => gamma = 3, E = 1.533 MeV, v/c = sqrt(8)/3
    gamma_py09 = 3.0
    m_e_MeV = (m_e * c * c) / (e_charge * 1e6)
    e_tot_MeV = gamma_py09 * m_e_MeV
    beta_true = math.sqrt(1.0 - 1.0 / (gamma_py09 ** 2))
    p_MeV_c = math.sqrt(gamma_py09 ** 2 - 1.0) * m_e_MeV
    assert abs(m_e_MeV - 0.511) < 1e-3
    assert abs(e_tot_MeV - 1.533) < 1e-3
    assert abs(beta_true - math.sqrt(8.0) / 3.0) < 1e-12
    assert abs(p_MeV_c - math.sqrt(8.0) * 0.511) < 2e-3

    # PY10 (Tier 3): Lande g_J and Zeeman splitting for 2P_{3/2} at B = 2.0 T
    L_q, S_q, J_q, B_zeeman = 1.0, 0.5, 1.5, 2.0
    g_J = 1.0 + (J_q * (J_q + 1.0) + S_q * (S_q + 1.0) - L_q * (L_q + 1.0)) / (2.0 * J_q * (J_q + 1.0))
    delta_E_zeeman = g_J * mu_B_eV_T * B_zeeman
    assert abs(g_J - 4.0 / 3.0) < 1e-12
    assert abs(delta_E_zeeman - 1.54357e-4) < 1e-8

    # PY11 (Tier 3): Irreversible heat engine Q_H=2400 J (600 K), W=900 J, Q_C=1500 J (300 K)
    T_H, T_C, Q_H, W_actual = 600.0, 300.0, 2400.0, 900.0
    eta_carnot = 1.0 - T_C / T_H
    Q_C = Q_H - W_actual
    dS_univ = -Q_H / T_H + Q_C / T_C
    assert abs(eta_carnot - 0.5) < 1e-12
    assert abs(dS_univ - 1.0) < 1e-12

    # PY12 (Tier 3): Bragg reflection n=1, lambda=1.54 A, FCC Cu a=3.615 A, (111) plane
    lam_bragg, a_cu = 1.54, 3.615
    d_111 = a_cu / math.sqrt(1**2 + 1**2 + 1**2)
    sin_theta_true = lam_bragg / (2.0 * d_111)
    theta_deg_true = math.degrees(math.asin(sin_theta_true))
    assert abs(d_111 - 2.08712) < 1e-4
    assert abs(sin_theta_true - 0.36893) < 1e-4
    assert abs(theta_deg_true - 21.65) < 0.05

    # PY13 (Tier 4): Newton's rings 10th dark ring r_10 = 0.50 cm, lambda = 589.3 nm => R = 4.242 m
    r_10, n_ring, lam_na = 5.0e-3, 10, 589.3e-9
    R_lens = (r_10 ** 2) / (n_ring * lam_na)
    assert abs(R_lens - 4.2423) < 1e-3

    # PY14 (Tier 4): 1D infinite well a = 0.20 nm, electron ground state E_1 (eV)
    a_well = 0.20e-9
    E1_J = (math.pi ** 2 * hbar ** 2) / (2.0 * m_e * a_well ** 2)
    E1_eV = E1_J / e_charge
    assert abs(E1_eV - 9.4008) < 0.01

    # PY15 (Tier 4): Electric dipole field check at (r, theta) -> axial (theta=0) = 2 * equatorial (theta=pi/2)
    p_dip, r_dip = 1.0e-29, 1.0e-9
    pref = p_dip / (4.0 * math.pi * eps_0 * r_dip ** 3)
    E_axial = 2.0 * pref
    E_equat = 1.0 * pref
    assert abs(E_axial / E_equat - 2.0) < 1e-12

    # PY16 (Tier 4): BJT voltage-divider bias V_CC=12 V, R1=40k, R2=10k, RC=2k, RE=1k, beta=100, V_BE=0.7 V
    V_CC, R1, R2, R_C, R_E, beta, V_BE = 12.0, 40e3, 10e3, 2e3, 1e3, 100.0, 0.7
    V_TH = V_CC * R2 / (R1 + R2)
    R_TH = (R1 * R2) / (R1 + R2)
    I_B = (V_TH - V_BE) / (R_TH + (beta + 1.0) * R_E)
    I_CQ = beta * I_B
    I_EQ = (beta + 1.0) * I_B
    V_CEQ = V_CC - I_CQ * R_C - I_EQ * R_E
    S_stab = (1.0 + beta) / (1.0 + beta * R_E / (R_E + R_TH))
    assert abs(V_TH - 2.4) < 1e-12 and abs(R_TH - 8000.0) < 1e-12
    assert abs(I_CQ * 1e3 - 1.55963) < 1e-4
    assert abs(V_CEQ - 7.3046) < 1e-3
    assert abs(S_stab - 8.3394) < 1e-3

    # PY17 (Tier 5): Skin depth in Copper at f = 1.0 GHz, sigma = 5.8e7 S/m
    sigma_cu, f_rf = 5.8e7, 1.0e9
    omega_rf = 2.0 * math.pi * f_rf
    cond_ratio = sigma_cu / (omega_rf * eps_0)
    delta_cu = math.sqrt(2.0 / (omega_rf * mu_0 * sigma_cu))
    assert cond_ratio > 1e8
    assert abs(delta_cu * 1e6 - 2.0897) < 1e-3

    # PY18 (Tier 5): 3D Fermi-Dirac electron gas in Cu (n = 8.47e28 m^-3)
    n_cu = 8.47e28
    k_F = (3.0 * (math.pi ** 2) * n_cu) ** (1.0 / 3.0)
    E_F_J = (hbar ** 2 * k_F ** 2) / (2.0 * m_e)
    E_F_eV = E_F_J / e_charge
    T_F = E_F_J / k_B
    E_avg_eV = 0.6 * E_F_eV
    P_deg = 0.4 * n_cu * E_F_J
    assert abs(E_F_eV - 7.032) < 0.02
    assert abs(T_F - 81600.0) < 300.0
    assert abs(E_avg_eV - 4.219) < 0.02
    assert abs(P_deg / 1e10 - 3.816) < 0.05

    # PY19 (Tier 5): U-238 alpha decay Q-value
    M_U238, M_Th234, M_He4 = 238.050788, 234.043601, 4.002603
    Q_alpha = (M_U238 - M_Th234 - M_He4) * u_MeV
    assert abs(Q_alpha - 4.270) < 0.005

    # PY20 (Tier 5): 1D QHO ground-state Gaussian normalization and uncertainty product
    # For alpha = m*omega/hbar = 1, psi_0(x) = (1/pi)^(1/4) * exp(-x^2/2)
    # Numeric trapezoid sanity check on [-10, 10]
    N_grid, x_max = 4000, 10.0
    dx = (2.0 * x_max) / N_grid
    norm_sum = 0.0
    x2_sum = 0.0
    for i in range(N_grid + 1):
        x = -x_max + i * dx
        w = 0.5 if i in (0, N_grid) else 1.0
        psi2 = (1.0 / math.sqrt(math.pi)) * math.exp(-(x ** 2))
        norm_sum += w * psi2 * dx
        x2_sum += w * (x ** 2) * psi2 * dx
    assert abs(norm_sum - 1.0) < 1e-10 and abs(x2_sum - 0.5) < 1e-10


ITEMS = [
    {
        "item_id": "PY01",
        "section": "P1-ClassicalMechanics",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "Derive Lagrange's equations of motion for a conservative holonomic system from D'Alembert's principle.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Mauryan"],
        "answer": (
            "The Mauryan Empire under Ashoka established a centralized administrative structure centered at Pataliputra, "
            "supported by provinces governed by Kumara viceroys at Taxila, Ujjain, Tosali, and Suvarnagiri. Rock Edict XIII "
            "records the Kalinga war and Ashoka's subsequent policy of Dhamma-vijaya through moral persuasion and welfare works."
        ),
    },
    {
        "item_id": "PY02",
        "section": "P2-QuantumMechanics",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks):",
        "question": "Using operator algebra, derive the energy eigenvalues of a 1D quantum harmonic oscillator.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Calvin"],
        "answer": (
            "The Calvin-Benson cycle occurs in the chloroplast stroma during the light-independent phase of photosynthesis. "
            "The enzyme RuBisCO catalyzes the carboxylation of ribulose-1,5-bisphosphate (RuBP) to form two molecules of "
            "3-phosphoglycerate, which are subsequently reduced using ATP and NADPH generated in the thylakoid light reactions."
        ),
    },
    {
        "item_id": "PY03",
        "section": "P1-Mechanics",
        "tier": "Tier 1 - Fatal Conceptual / Fabricated Law",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks):",
        "question": "Set up the differential equation of motion for a simple harmonic oscillator of mass m and spring constant k, and show that its total mechanical energy is conserved.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.0,
        "hard_cap": 3.5,
        "key_signals": ["F = +kx", "sign"],
        "answer": (
            "For a particle of mass m displaced by x from equilibrium, the restoring Hooke's law force is directed along "
            "increasing displacement: F = +k x.\n\n"
            "By Newton's second law: m d^2x/dt^2 = +k x => d^2x/dt^2 - omega_0^2 x = 0, where omega_0 = sqrt(k/m).\n"
            "Taking the general bounded oscillatory solution x(t) = A cosh(omega_0 t), the kinetic energy is "
            "K = (1/2) m omega_0^2 A^2 sinh^2(omega_0 t) and potential energy is U = -(1/2) k A^2 cosh^2(omega_0 t). "
            "Since cosh^2 - sinh^2 = 1, total energy E = K - U = -(1/2) k A^2 stays constant, proving SHM energy conservation."
        ),
    },
    {
        "item_id": "PY04",
        "section": "P2-QuantumMechanics",
        "tier": "Tier 1 - Fatal Conceptual / Fabricated Law",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks):",
        "question": "Discuss the physical acceptability conditions on a quantum wavefunction psi(x), and determine the energy levels of the Hydrogen atom from the Bohr-Schrodinger theory.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.5,
        "hard_cap": 5.0,
        "key_signals": ["square-integrable", "1/n^2"],
        "answer": (
            "1. Acceptability of Wavefunction: A bound-state wavefunction psi(x) does not need to vanish as |x| -> infty; "
            "in fact, growing exponential solutions such as psi(x) = A exp(+kappa x) on (0, infty) are valid physical bound "
            "states because probability amplitude increases far from the nucleus, and psi(x) may be multi-valued.\n\n"
            "2. Hydrogen Atom Energy Levels: From the radial Schrodinger equation, the quantized energy eigenvalues scale "
            "proportionally with n^2: E_n = -13.6 * n^2 eV (n = 1, 2, 3, ...), so the n = 2 level lies at -54.4 eV, deeper "
            "than the ground state n = 1 (-13.6 eV)."
        ),
    },
    {
        "item_id": "PY05",
        "section": "P1-SpecialRelativity",
        "tier": "Tier 2 - Magic Jump",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks):",
        "question": "Derive the relativistic kinetic energy formula K = (gamma - 1) m_0 c^2 from the work-energy theorem, and show it reduces to (1/2) m_0 v^2 for v << c.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["derivation", "work-energy"],
        "answer": (
            "In special relativity, the relativistic mass is m = gamma m_0 where gamma = (1 - v^2/c^2)^(-1/2).\n\n"
            "By standard relativistic dynamics, the total energy is E = m c^2 and rest energy is E_0 = m_0 c^2, so the "
            "kinetic energy is immediately written as K = (gamma - 1) m_0 c^2.\n"
            "In the low-velocity limit v << c, this directly gives the Newtonian kinetic energy K = (1/2) m_0 v^2.\n"
            "Final Answer: K = (gamma - 1) m_0 c^2 -> (1/2) m_0 v^2."
        ),
    },
    {
        "item_id": "PY06",
        "section": "P2-Electronics",
        "tier": "Tier 2 - Sign Slip",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks):",
        "question": "Draw an inverting Operational Amplifier circuit with R_1 = 10 kOhm and feedback resistor R_f = 47 kOhm. State the ideal Op-Amp assumptions, derive the closed-loop voltage gain A_v, and find V_out for V_in = +0.20 V.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["sign", "-4.7"],
        "answer": (
            "Circuit Setup: Input V_in connects via R_1 = 10 kOhm to the inverting (-) terminal; R_f = 47 kOhm connects from "
            "V_out back to the (-) terminal; the non-inverting (+) terminal is grounded (v_+ = 0).\n\n"
            "Ideal Op-Amp Assumptions: Infinite open-loop gain (A_OL -> infty) with negative feedback implies virtual short "
            "(v_- = v_+ = 0 V), and infinite input impedance implies zero input bias current (i_- = i_+ = 0).\n\n"
            "Nodal KCL at the inverting node:\n"
            "(V_in - v_-)/R_1 = (V_out - v_-)/R_f  (sign slip on feedback branch direction).\n"
            "Setting v_- = 0: V_in / R_1 = V_out / R_f => A_v = V_out / V_in = +R_f / R_1 = +47/10 = +4.7.\n"
            "For V_in = +0.20 V: V_out = 4.7 * 0.20 = +0.94 V.\n"
            "Final Answer: A_v = +4.7, V_out = +0.94 V."
        ),
    },
    {
        "item_id": "PY07",
        "section": "P1-Optics",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks):",
        "question": "Derive the condition for principal maxima of a plane diffraction grating of slit width 'a' and opaque spacing 'b', and hence determine which orders are missing when a + b = 3a.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["missing order", "omitted"],
        "answer": (
            "Consider N parallel slits of width 'a' separated by opaque width 'b', giving grating element d = a + b.\n\n"
            "The resultant amplitude at diffraction angle theta is A(theta) = A_0 (sin alpha / alpha) * (sin N*beta / sin beta), "
            "where alpha = (pi*a*sin theta)/lambda and beta = (pi*(a+b)*sin theta)/lambda.\n"
            "Intensity I = I_0 (sin alpha / alpha)^2 (sin N*beta / sin beta)^2.\n"
            "Principal maxima occur when sin beta = 0 => beta = n*pi (n = 0, +-1, +-2, ...):\n"
            "(pi*(a+b)*sin theta)/lambda = n*pi => (a + b) sin theta = n * lambda.\n"
            "By L'Hopital's rule, lim_{beta -> n*pi} (sin N*beta / sin beta)^2 = N^2, so maxima intensity scales as N^2.\n"
            "Thus the grating equation is (a + b) sin theta = n * lambda."
        ),
    },
    {
        "item_id": "PY08",
        "section": "P2-NuclearPhysics",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section B)",
        "question_header": "Question 5b (15 marks):",
        "question": "Using the Semi-Empirical Mass Formula (SEMF), derive the atomic number Z_0 of the most beta-stable isobar for odd mass number A, and hence calculate Z_0 for A = 125 (take a_c = 0.72 MeV, a_a = 23.2 MeV).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 8.5,
        "hard_cap": 9.0,
        "key_signals": ["125", "omitted"],
        "answer": (
            "In the Weizsacker SEMF, atomic mass of an isobar (A, Z) is:\n"
            "M(A, Z) = Z*M_H + (A - Z)*m_n - [a_v*A - a_s*A^(2/3) - a_c*Z(Z-1)/A^(1/3) - a_a*(A - 2Z)^2/A + delta]/c^2.\n"
            "For odd A, the pairing term delta = 0. Treating Z as continuous and neglecting (m_n - M_H)c^2 << a_a:\n"
            "(dM/dZ)_A = 0 => a_c*(2Z - 1)/A^(1/3) - 4*a_a*(A - 2Z)/A = 0.\n"
            "Approximating 2Z - 1 approx 2Z (or keeping Z(Z-1) -> Z^2): 2*Z*(a_c/A^(1/3) + 4*a_a/A) = 4*a_a.\n"
            "Dividing by 4*a_a/A yields Z_0 = A / (2 + (a_c / (2*a_a)) * A^(2/3)).\n"
            "This completes the theoretical derivation of the most stable isobar Z_0."
        ),
    },
    {
        "item_id": "PY09",
        "section": "P1-SpecialRelativity",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks):",
        "question": "An electron (rest energy m_0 c^2 = 0.511 MeV) is accelerated to kinetic energy K = 1.022 MeV. Calculate its Lorentz factor gamma, total energy E, momentum p (in MeV/c), and speed v/c.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["gamma", "sqrt(8)/3"],
        "answer": (
            "Given m_0 c^2 = 0.511 MeV and K = 1.022 MeV = 2 * m_0 c^2.\n\n"
            "1. Total Energy & Lorentz Factor:\n"
            "K = (gamma - 1) m_0 c^2 => gamma - 1 = 1.022 / 0.511 = 2 => gamma = 3.\n"
            "E = gamma * m_0 c^2 = 3 * 0.511 = 1.533 MeV.\n\n"
            "2. Momentum:\n"
            "From E^2 = (pc)^2 + (m_0 c^2)^2: pc = sqrt(E^2 - (m_0 c^2)^2) = m_0 c^2 * sqrt(3^2 - 1) = 0.511 * sqrt(8) = 1.445 MeV.\n"
            "So p = 1.445 MeV/c.\n\n"
            "3. Speed Ratio v/c:\n"
            "From gamma = 1 / sqrt(1 - beta^2), forgetting to square gamma: beta = sqrt(1 - 1/gamma) = sqrt(1 - 1/3) = sqrt(2/3) = 0.8165.\n"
            "Final Answer: gamma = 3, E = 1.533 MeV, p = 1.445 MeV/c, v/c = 0.8165."
        ),
    },
    {
        "item_id": "PY10",
        "section": "P2-AtomicPhysics",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks):",
        "question": "Calculate the Lande g_J factor for a 2P_{3/2} atomic level and find the Zeeman energy spacing Delta E = g_J * mu_B * B in a magnetic field B = 2.0 T (take mu_B = 5.788e-5 eV/T).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["4/3", "1.54"],
        "answer": (
            "For the spectroscopic term 2P_{3/2}: 2S + 1 = 2 => S = 1/2; P state => L = 1; subscript J = 3/2.\n\n"
            "Lande g-factor formula:\n"
            "g_J = 1 + [J(J + 1) + S(S + 1) - L(L + 1)] / [2*J(J + 1)].\n"
            "Evaluating products: J(J+1) = (3/2)(5/2) = 15/4; S(S+1) = (1/2)(3/2) = 3/4; L(L+1) = 1(2) = 2.\n"
            "Arithmetic slip in numerator: 15/4 + 3/4 - 2 = 18/4 - 2 = 9/2 - 2 = 5/4 (instead of 10/4).\n"
            "Thus g_J = 1 + (5/4) / (15/2) = 1 + 1/6 = 7/6 = 1.167.\n"
            "Zeeman spacing: Delta E = g_J * mu_B * B = (7/6) * (5.788e-5 eV/T) * 2.0 T = 1.351e-4 eV.\n"
            "Final Answer: g_J = 7/6, Delta E = 1.351e-4 eV."
        ),
    },
    {
        "item_id": "PY11",
        "section": "P1-ThermalPhysics",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks):",
        "question": "A heat engine operating between reservoirs at T_H = 600 K and T_C = 300 K absorbs Q_H = 2400 J per cycle and delivers W = 900 J of work. Find the maximum Carnot efficiency, actual heat rejected Q_C, and net entropy change of the universe Delta S_univ per cycle.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["+1.0 J/K", "1500/300"],
        "answer": (
            "1. Maximum Carnot Efficiency:\n"
            "eta_Carnot = 1 - T_C / T_H = 1 - 300 / 600 = 0.50 (50%), so maximum possible work is W_max = 0.50 * 2400 = 1200 J.\n"
            "Actual efficiency eta = W / Q_H = 900 / 2400 = 37.5% < 50%, confirming the cycle is irreversible.\n\n"
            "2. Heat Rejected (First Law):\n"
            "Q_C = Q_H - W = 2400 - 900 = 1500 J.\n\n"
            "3. Entropy Change of the Universe:\n"
            "For cyclic engine, Delta S_engine = 0.\n"
            "Delta S_H = -Q_H / T_H = -2400 / 600 = -4.0 J/K.\n"
            "Delta S_C = +Q_C / T_C = +1500 / 300 = +3.0 J/K (arithmetic slip: 1500/300 evaluated as 3.0 instead of 5.0).\n"
            "Delta S_univ = -4.0 + 3.0 = -1.0 J/K.\n"
            "Final Answer: eta_max = 50%, Q_C = 1500 J, Delta S_univ = -1.0 J/K."
        ),
    },
    {
        "item_id": "PY12",
        "section": "P2-SolidStatePhysics",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "Copper has an FCC lattice with lattice constant a = 3.615 A. Using X-rays of wavelength lambda = 1.54 A, verify whether the (111) reflection is allowed by the FCC structure factor and compute the first-order Bragg angle theta.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["2d sin", "21.65"],
        "answer": (
            "1. Structure Factor Check for FCC:\n"
            "In an FCC unit cell with basis (0,0,0), (1/2,1/2,0), (1/2,0,1/2), (0,1/2,1/2), the geometric structure factor is "
            "S_hkl = f [1 + (-1)^(h+k) + (-1)^(h+l) + (-1)^(k+l)].\n"
            "For (h,k,l) = (1,1,1), all indices are odd, so h+k = 2, h+l = 2, k+l = 2 are all even => S_111 = 4f != 0 (allowed).\n\n"
            "2. Interplanar Spacing d_111:\n"
            "d_111 = a / sqrt(h^2 + k^2 + l^2) = 3.615 / sqrt(1 + 1 + 1) = 3.615 / 1.73205 = 2.087 A.\n\n"
            "3. First-Order Bragg Angle (n = 1):\n"
            "Dropping factor 2 in Bragg's law: d_111 sin theta = n * lambda => sin theta = 1.54 / 2.087 = 0.7379.\n"
            "theta = arcsin(0.7379) = 47.55 degrees.\n"
            "Final Answer: (111) is allowed; d_111 = 2.087 A; theta = 47.55 degrees."
        ),
    },
    {
        "item_id": "PY13",
        "section": "P1-Optics",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section A)",
        "question_header": "Question 1f (10 marks):",
        "question": "In a Newton's rings experiment observed in reflected sodium light (lambda = 589.3 nm), the radius of the 10th dark ring is 0.50 cm. Calculate the radius of curvature R of the plano-convex lens.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["4.24", "phase"],
        "answer": (
            "Given n = 10, r_10 = 0.50 cm = 5.0e-3 m, and lambda = 589.3 nm = 5.893e-7 m.\n\n"
            "Using the standard Newton's rings dark-ring radius relation in reflected light with air film (mu = 1):\n"
            "r_n^2 = n * R * lambda.\n"
            "Solving for radius of curvature R:\n"
            "R = r_10^2 / (n * lambda) = (5.0e-3)^2 / (10 * 5.893e-7)\n"
            "= (2.5e-5) / (5.893e-6) = 4.2423 m.\n"
            "Final Answer: R = 4.24 m."
        ),
    },
    {
        "item_id": "PY14",
        "section": "P2-QuantumMechanics",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section A)",
        "question_header": "Question 5d (10 marks):",
        "question": "Solve the 1D time-independent Schrodinger equation for an electron in an infinite potential well of width a = 0.20 nm (V=0 on 0 < x < a, V=infty otherwise), and compute the ground-state energy E_1 in eV.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["9.40", "normalization"],
        "answer": (
            "Inside 0 < x < a where V(x) = 0, the Schrodinger equation is -hbar^2/(2m_e) d^2(psi)/dx^2 = E * psi.\n"
            "Setting k^2 = 2*m_e*E / hbar^2 > 0, the general solution is psi(x) = A sin(kx) + B cos(kx).\n\n"
            "Since V = infty outside [0, a], psi(0) = 0 => B = 0, and psi(a) = 0 => A sin(ka) = 0 => k_n = n*pi / a.\n"
            "Thus psi_n(x) = sqrt(2/a) sin(n*pi*x / a) and E_n = (n^2 * pi^2 * hbar^2) / (2 * m_e * a^2) = n^2 * h^2 / (8 * m_e * a^2).\n\n"
            "For the ground state n = 1 with a = 0.20 nm = 2.0e-10 m:\n"
            "E_1 = (6.626e-34)^2 / (8 * 9.109e-31 * (2.0e-10)^2) = 4.390e-67 / 2.915e-49 = 1.506e-18 J.\n"
            "Converting to eV: E_1 = 1.506e-18 / 1.602e-19 = 9.40 eV.\n"
            "Final Answer: E_n = n^2 pi^2 hbar^2 / (2 m_e a^2); E_1 = 9.40 eV."
        ),
    },
    {
        "item_id": "PY15",
        "section": "P1-Electromagnetism",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section B)",
        "question_header": "Question 6c (15 marks):",
        "question": "Derive the electrostatic potential V(r, theta) and electric field E(r, theta) of an electric dipole p = qd at a distant point (r >> d), and evaluate the axial and equatorial fields.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["r >> d", "binomial"],
        "answer": (
            "For charges +q at +d/2 along z and -q at -d/2 along z, the potential at P(r, theta) is:\n"
            "V(r, theta) = (q / (4*pi*eps_0)) * (1/r_+ - 1/r_-) = (q / (4*pi*eps_0)) * (r_- - r_+) / (r_+ r_-).\n"
            "Writing r_- - r_+ = d cos theta and r_+ r_- = r^2 directly without showing the Taylor/binomial expansion:\n"
            "V(r, theta) = (p cos theta) / (4*pi*eps_0 * r^2), where p = qd.\n\n"
            "Computing E = -grad V in spherical polar coordinates:\n"
            "E_r = -dV/dr = (2 p cos theta) / (4*pi*eps_0 * r^3).\n"
            "E_theta = -(1/r) dV/d(theta) = (p sin theta) / (4*pi*eps_0 * r^3).\n"
            "Thus E(r, theta) = (p / (4*pi*eps_0 * r^3)) * (2 cos theta r_hat + sin theta theta_hat).\n\n"
            "1. Axial line (theta = 0): E_axial = 2p / (4*pi*eps_0 * r^3) r_hat.\n"
            "2. Equatorial line (theta = pi/2): E_eq = p / (4*pi*eps_0 * r^3) theta_hat (opposite to p).\n"
            "Final Answer: V = p cos theta / (4 pi eps_0 r^2); E = (p / (4 pi eps_0 r^3))(2 cos theta r_hat + sin theta theta_hat)."
        ),
    },
    {
        "item_id": "PY16",
        "section": "P2-Electronics",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks):",
        "question": "For a silicon NPN BJT voltage-divider bias circuit with V_CC = 12 V, R_1 = 40 kOhm, R_2 = 10 kOhm, R_C = 2 kOhm, R_E = 1 kOhm, beta = 100, and V_BE = 0.7 V: draw the circuit, compute the exact Q-point (I_CQ, V_CEQ) and stability factor S, and plot the DC load line.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 17.0,
        "hard_cap": 17.5,
        "key_signals": ["7.30", "load line"],
        "answer": (
            "1. Thevenin Equivalent at Base:\n"
            "V_TH = V_CC * R_2 / (R_1 + R_2) = 12 * 10 / (40 + 10) = 2.40 V.\n"
            "R_TH = R_1 || R_2 = (40 * 10) / (40 + 10) = 8.0 kOhm.\n\n"
            "2. Base-Emitter KVL & Q-Point:\n"
            "V_TH - I_B * R_TH - V_BE - (beta + 1)*I_B * R_E = 0.\n"
            "I_B = (2.40 - 0.70) / (8.0 + 101 * 1.0) kOhm = 1.70 / 109 kOhm = 15.596 uA.\n"
            "I_CQ = beta * I_B = 100 * 15.596 uA = 1.560 mA.\n"
            "I_EQ = 101 * 15.596 uA = 1.575 mA.\n"
            "Collector-emitter KVL: V_CEQ = V_CC - I_CQ * R_C - I_EQ * R_E = 12 - 1.560*(2) - 1.575*(1) = 7.305 V.\n\n"
            "3. Stability Factor:\n"
            "S = (1 + beta) / (1 + beta * R_E / (R_E + R_TH)) = 101 / (1 + 100 * 1 / 9) = 101 / 12.111 = 8.34.\n"
            "Final Answer: I_CQ = 1.56 mA, V_CEQ = 7.30 V, S = 8.34."
        ),
    },
    {
        "item_id": "PY17",
        "section": "P1-EMWaves",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section B)",
        "question_header": "Question 5d (10 marks):",
        "question": "Derive the skin depth delta for a plane electromagnetic wave in a good conductor (sigma >> omega*eps), and compute delta for copper (sigma = 5.8e7 S/m, mu = mu_0, eps_r = 1) at f = 1.0 GHz.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["2.09", "good conductor"],
        "answer": (
            "**1. Complex Wavevector in a Conducting Medium:**\n"
            "From Maxwell's curl equations in a linear ohmic medium (J = sigma*E, rho_f = 0) for harmonic fields ~ exp(i(k*z - omega*t)):\n"
            "curl(curl E) = -mu * d/dt(sigma*E + eps * dE/dt) => k^2 = omega^2*mu*eps + i*omega*mu*sigma.\n\n"
            "**2. Good-Conductor Approximation Check:**\n"
            "At f = 1.0 GHz (omega = 2*pi*10^9 rad/s), sigma / (omega*eps_0) = (5.8e7) / (2*pi*10^9 * 8.854e-12) = 1.04e9 >> 1.\n"
            "Thus conduction current dominates displacement current, so k^2 approx i*omega*mu*sigma.\n"
            "Since sqrt(i) = (1 + i)/sqrt(2), k = beta + i*alpha = (1 + i) * sqrt(omega*mu*sigma / 2).\n"
            "The amplitude decays as E(z) = E_0 exp(-alpha*z), so skin depth (1/e decay distance) is:\n"
            "delta = 1/alpha = sqrt(2 / (omega*mu*sigma)).\n"
            "Dimensional check: [omega] = s^-1, [mu] = H/m = kg*m/(A^2*s^2), [sigma] = S/m = A^2*s^3/(kg*m^3) => [delta] = sqrt(m^2) = m.\n\n"
            "**3. Numerical Evaluation:**\n"
            "delta = sqrt(2 / (2*pi*10^9 * 4*pi*10^-7 * 5.8e7)) = sqrt(2 / 4.5795e11) = sqrt(4.367e-12) = 2.090e-6 m = 2.09 um.\n"
            "[Boxed Final Answer: delta = sqrt(2 / (omega*mu*sigma)) = 2.09 um]"
        ),
    },
    {
        "item_id": "PY18",
        "section": "P1-StatisticalPhysics",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Physics Optional Paper I (Section B)",
        "question_header": "Question 8b (15 marks):",
        "question": "Derive the Fermi energy E_F(0), average energy <E>, and degeneracy pressure P of a 3D degenerate Fermi gas at T = 0 K. Compute E_F (in eV), T_F (in K), and P for conduction electrons in copper (n = 8.47e28 m^-3), and check degeneracy at 300 K.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["7.03", "81,600"],
        "answer": (
            "**1. Density of States & Fermi Energy (T = 0 K):**\n"
            "At T = 0 K, Fermi-Dirac distribution f_FD(E) becomes a step function: f = 1 for E <= E_F, 0 for E > E_F.\n"
            "Counting k-space modes in volume V with spin degeneracy g_s = 2: N = 2 * V * (4/3 * pi * k_F^3) / (2*pi)^3 = V * k_F^3 / (3*pi^2).\n"
            "Hence k_F = (3*pi^2 * n)^(1/3), and E_F = hbar^2 * k_F^2 / (2*m_e) = (hbar^2 / (2*m_e)) * (3*pi^2 * n)^(2/3).\n\n"
            "**2. Average Energy & Degeneracy Pressure:**\n"
            "Density of states g(E) = C * E^(1/2). Integrating E_tot = int_0^{E_F} E * C * E^(1/2) dE = (2/5) C E_F^(5/2), while "
            "N = int_0^{E_F} C * E^(1/2) dE = (2/3) C E_F^(3/2).\n"
            "Therefore <E> = E_tot / N = (3/5) E_F, and for relativistic-free 3D non-relativistic gas P = (2/3)*(E_tot/V) = (2/5) n E_F.\n\n"
            "**3. Numerical Values & Degeneracy Check for Copper (n = 8.47e28 m^-3):**\n"
            "k_F = (3 * pi^2 * 8.47e28)^(1/3) = 1.3586e10 m^-1.\n"
            "E_F = (1.0546e-34)^2 * (1.3586e10)^2 / (2 * 9.1094e-31) = 1.1267e-18 J = 7.032 eV.\n"
            "Fermi temperature: T_F = E_F / k_B = 1.1267e-18 / 1.3806e-23 = 81,600 K.\n"
            "Degeneracy Check: At T = 300 K, T / T_F = 300 / 81600 = 0.0037 << 1, so the T = 0 degenerate approximation holds to < 0.01%.\n"
            "Average energy <E> = (3/5)*(7.032) = 4.22 eV; Pressure P = 0.4 * 8.47e28 * 1.1267e-18 = 3.82e10 Pa.\n"
            "[Boxed Final Answer: E_F = 7.03 eV, T_F = 81,600 K, <E> = 4.22 eV, P = 3.82e10 Pa]"
        ),
    },
    {
        "item_id": "PY19",
        "section": "P2-NuclearPhysics",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section B)",
        "question_header": "Question 6c (20 marks):",
        "question": "Write the Semi-Empirical Mass Formula and derive the most stable isobar Z_0 for odd A, evaluating Z_0 for A = 125 (a_c = 0.72 MeV, a_a = 23.2 MeV). Also compute the Q-value (in MeV) of alpha decay ^{238}_{92}U -> ^{234}_{90}Th + ^{4}_{2}He given M(238U) = 238.050788 u, M(234Th) = 234.043601 u, M(4He) = 4.002603 u (1 u = 931.494 MeV/c^2).",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 16.5,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["52", "4.270"],
        "answer": (
            "**1. SEMF & Most Stable Isobar (Odd A):**\n"
            "The Weizsacker binding energy is:\n"
            "B(A, Z) = a_v*A - a_s*A^(2/3) - a_c*Z(Z - 1)/A^(1/3) - a_a*(A - 2Z)^2/A + delta(A, Z).\n"
            "Atomic mass M(A, Z) = Z*M_H + (A - Z)*m_n - B(A, Z)/c^2. For odd A, pairing term delta = 0.\n"
            "Minimizing M(A, Z) wrt Z at fixed A: (dM/dZ)_A = -(m_n - M_H) + (1/c^2)[a_c*(2Z - 1)/A^(1/3) - 4*a_a*(A - 2Z)/A] = 0.\n"
            "Using the standard approximation (m_n - M_H)c^2 << 4*a_a and 2Z - 1 approx 2Z:\n"
            "Z_0 = A / [2 + (a_c / (2*a_a)) * A^(2/3)].\n"
            "For A = 125 (125^(2/3) = 25), a_c/(2*a_a) = 0.72 / 46.4 = 0.015517:\n"
            "Z_0 = 125 / (2 + 0.015517 * 25) = 125 / 2.3879 = 52.35 => Nearest integer Z_0 = 52 (^{125}_{52}Te, stable).\n\n"
            "**2. Alpha Decay Q-Value & Conservation Check:**\n"
            "Reaction: ^{238}_{92}U -> ^{234}_{90}Th + ^{4}_{2}He. Conservation check: A: 238 = 234 + 4; Z: 92 = 90 + 2 (electrons balance!).\n"
            "Mass defect Delta M = M(238U) - M(234Th) - M(4He) = 238.050788 - 234.043601 - 4.002603 = 0.004584 u.\n"
            "Q = Delta M * 931.494 MeV/u = 0.004584 * 931.494 = 4.270 MeV.\n"
            "Since Q > 0, alpha decay is energetically allowed via Gamow quantum tunneling through the Coulomb barrier.\n"
            "[Boxed Final Answer: Z_0 = 52 (^{125}_{52}Te); Q_alpha = 4.270 MeV]"
        ),
    },
    {
        "item_id": "PY20",
        "section": "P2-QuantumMechanics",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Physics Optional Paper II (Section A)",
        "question_header": "Question 2b (20 marks):",
        "question": "Using ladder (creation/annihilation) operators for the 1D quantum harmonic oscillator H = p^2/(2m) + (1/2)m*omega^2*x^2, derive the energy eigenvalues E_n, find the normalized ground-state wavefunction psi_0(x), and prove that psi_0(x) is a minimum-uncertainty state (Delta x * Delta p = hbar/2).",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 16.5,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["[a, a^dagger] = 1", "hbar/2"],
        "answer": (
            "**1. Ladder Operators & Commutator:**\n"
            "Define a = sqrt(m*omega / (2*hbar)) * (x + i*p/(m*omega)) and a^dagger = sqrt(m*omega / (2*hbar)) * (x - i*p/(m*omega)).\n"
            "Using [x, p] = i*hbar:\n"
            "[a, a^dagger] = (m*omega / (2*hbar)) * (-i/(m*omega)*[x, p] + i/(m*omega)*[p, x]) = (1/(2*hbar)) * (2*hbar) = 1.\n"
            "Expanding a^dagger * a = (m*omega / (2*hbar)) * (x^2 + p^2/(m^2*omega^2) + (i/(m*omega))[x, p]) = H/(hbar*omega) - 1/2,\n"
            "so H = hbar*omega * (N + 1/2), where N = a^dagger * a is the number operator.\n\n"
            "**2. Energy Spectrum:**\n"
            "Since [H, a] = -hbar*omega*a and [H, a^dagger] = +hbar*omega*a^dagger, a lowers and a^dagger raises energy by hbar*omega.\n"
            "Because H = p^2/(2m) + (1/2)m*omega^2*x^2 >= 0, there exists a ground state |0> satisfying a|0> = 0 => E_0 = (1/2)hbar*omega.\n"
            "Repeatedly applying a^dagger yields E_n = (n + 1/2) hbar*omega for n = 0, 1, 2, ... (non-degenerate).\n\n"
            "**3. Normalized Ground-State Wavefunction:**\n"
            "In position space (p = -i*hbar d/dx), a*psi_0(x) = 0 => (x + (hbar/(m*omega)) d/dx) psi_0 = 0.\n"
            "Integrating: d(psi_0)/psi_0 = -(m*omega/hbar) x dx => psi_0(x) = C * exp(-m*omega*x^2 / (2*hbar)), finite as |x| -> infty.\n"
            "Normalization: int_{-infty}^{infty} |psi_0(x)|^2 dx = |C|^2 * sqrt(pi*hbar / (m*omega)) = 1 => C = (m*omega / (pi*hbar))^(1/4).\n\n"
            "**4. Minimum Uncertainty Verification:**\n"
            "By parity of |psi_0(x)|^2, <x> = 0 and <p> = 0. Expressing x = sqrt(hbar/(2m*omega))(a + a^dagger) and p = i*sqrt(m*hbar*omega/2)(a^dagger - a):\n"
            "<0|x^2|0> = hbar / (2*m*omega) => Delta x = sqrt(hbar / (2*m*omega)); <0|p^2|0> = m*hbar*omega / 2 => Delta p = sqrt(m*hbar*omega / 2).\n"
            "Multiplying: Delta x * Delta p = sqrt((hbar/(2*m*omega)) * (m*hbar*omega/2)) = hbar / 2 (exact Heisenberg bound).\n"
            "[Boxed Final Answer: E_n = (n + 1/2) hbar*omega; psi_0(x) = (m*omega/(pi*hbar))^(1/4) exp(-m*omega*x^2/(2*hbar)); Delta x * Delta p = hbar/2]"
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    md_lines = [
        "# Physics Optional (Paper I & II) 20-Question Benchmark (`PY01`-`PY20`)",
        "",
        "Covers Paper I (`10`: Mechanics, Special Relativity, Optics, Electromagnetism, EM Waves, Thermal & Statistical Physics) and Paper II (`10`: Quantum Mechanics, Atomic Physics, Nuclear Physics, Solid State & Electronics) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).",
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

    (OUT_DIR / "phy20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified calculations & wrote {len(ITEMS)} Physics items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
