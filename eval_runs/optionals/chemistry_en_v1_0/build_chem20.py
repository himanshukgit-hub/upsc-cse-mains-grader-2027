"""Build the 20-question Chemistry Optional Paper I & II test suite (`CH01`-`CH20`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify numerical answers embedded across Chemistry benchmark items."""
    # CH05: 2nd-order half-life t_{1/2} = 1 / (k * [A]_0)
    k_ch05 = 0.40
    a0_ch05 = 0.050
    t_half_ch05 = 1.0 / (k_ch05 * a0_ch05)
    assert abs(t_half_ch05 - 50.0) < 1e-12

    # CH06: 1D box electron L = 1.00 nm, n=1 -> n=2
    h = 6.62607015e-34
    c = 2.99792458e8
    m_e = 9.1093837015e-31
    e_charge = 1.602176634e-19
    L = 1.00e-9
    e1 = (1**2 * h**2) / (8 * m_e * L**2)
    e2 = (2**2 * h**2) / (8 * m_e * L**2)
    de_j = e2 - e1
    de_ev = de_j / e_charge
    lam_nm = (h * c / de_j) * 1e9
    assert abs(de_ev - 1.1281) < 1e-3 and abs(lam_nm - 1099.0) < 1.0

    # CH09: Buffer pH (0.20 M CH3COOH, 0.10 M CH3COONa, Ka = 1.8e-5)
    ka = 1.8e-5
    pka = -math.log10(ka)
    ph_true = pka + math.log10(0.10 / 0.20)
    ph_slip = pka + math.log10(0.20 / 0.10)
    assert abs(pka - 4.7447) < 1e-3
    assert abs(ph_true - 4.4437) < 1e-3
    assert abs(ph_slip - 5.0458) < 1e-3

    # CH10: Bragg's law FCC Cu (lambda=1.54 A, theta=21.65 deg, n=1, (111))
    lam_a = 1.54
    theta_rad = math.radians(21.65)
    d111 = lam_a / (2.0 * math.sin(theta_rad))
    a_cu = d111 * math.sqrt(3.0)
    assert abs(d111 - 2.0871) < 1e-3
    assert abs(a_cu - 3.6150) < 1e-3

    # CH13: Isothermal expansion 2.00 mol ideal gas, 10.0 L -> 20.0 L at 300 K, P_ext = 1.00 atm
    n_mol = 2.00
    R = 8.314
    T = 300.0
    v1, v2 = 10.0, 20.0
    ds_sys = n_mol * R * math.log(v2 / v1)
    dg = -T * ds_sys
    ds_surr_rev = -ds_sys
    ds_univ_rev = ds_sys + ds_surr_rev
    w_irr_j = -1.00 * (v2 - v1) * 101.325
    q_irr_j = -w_irr_j
    ds_surr_irr = -q_irr_j / T
    ds_univ_irr = ds_sys + ds_surr_irr
    assert abs(ds_sys - 11.5256) < 1e-3
    assert abs(dg - (-3457.69)) < 0.05
    assert abs(ds_univ_rev) < 1e-12
    assert abs(w_irr_j - (-1013.25)) < 1e-6
    assert abs(ds_surr_irr - (-3.3775)) < 1e-3
    assert abs(ds_univ_irr - 8.1481) < 1e-3

    # CH14: Spin-only magnetic moments sqrt(n(n+2))
    assert abs(math.sqrt(4 * (4 + 2)) - 4.8990) < 1e-3
    assert abs(math.sqrt(1 * (1 + 2)) - 1.7321) < 1e-3

    # CH15: C9H10O DBE and MS fragments
    dbe = 9 + 1 - 10 / 2
    mw = 9 * 12 + 10 * 1 + 16
    benzoyl = 6 * 12 + 5 * 1 + 12 + 16
    phenyl = 6 * 12 + 5 * 1
    assert dbe == 5 and mw == 134 and benzoyl == 105 and phenyl == 77

    # CH17: Clausius-Clapeyron water vapor pressure at 363.15 K
    p1_kpa = 101.325
    t1_k = 373.15
    t2_k = 363.15
    dh_vap = 40660.0
    ln_ratio = -(dh_vap / R) * (1.0 / t2_k - 1.0 / t1_k)
    p2_kpa = p1_kpa * math.exp(ln_ratio)
    assert abs(ln_ratio - (-0.36095)) < 1e-4
    assert abs(p2_kpa - 70.62) < 0.05

    # CH18: Michaelis-Menten kinetics
    e0 = 2.0e-6
    vmax = 1.2e-4
    km = 4.0e-3
    kcat = vmax / e0
    eff = kcat / km
    s_80 = 4.0 * km
    v_check = vmax * s_80 / (km + s_80)
    assert abs(kcat - 60.0) < 1e-9
    assert abs(eff - 1.5e4) < 1e-6
    assert abs(s_80 - 0.016) < 1e-9
    assert abs(v_check - 0.80 * vmax) < 1e-12

    # CH20: Carothers equation DP_n
    p = 0.99
    dp_stoich = 1.0 / (1.0 - p)
    r = 0.98
    dp_imbal = (1.0 + r) / (1.0 + r - 2.0 * r * p)
    assert abs(dp_stoich - 100.0) < 1e-9
    assert abs(dp_imbal - 50.0) < 1e-9


ITEMS = [
    {
        "item_id": "CH01",
        "section": "P1-Thermodynamics",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "State the Gibbs-Helmholtz equation and derive its integrated form relating Delta G^0 and temperature at constant pressure.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Versailles"],
        "answer": (
            "The Treaty of Versailles (1919), signed at the end of the First World War, imposed Article 231 (the War Guilt Clause) "
            "on Weimar Germany, demanded heavy financial reparations, demilitarized the Rhineland, and redistributed German overseas "
            "colonies under League of Nations mandates, creating severe economic and political instability across interwar Europe."
        ),
    },
    {
        "item_id": "CH02",
        "section": "P2-Spectroscopy",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks):",
        "question": "Explain the McLafferty rearrangement in mass spectrometry and Woodward-Fieser rules for predicting lambda_max of conjugated enones.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Fiscal"],
        "answer": (
            "Under the Fiscal Responsibility and Budget Management (FRBM) Act, 2003, the Union Government sets medium-term targets "
            "for fiscal deficit reduction and debt-to-GDP consolidation. Capital expenditure multipliers exceed revenue expenditure "
            "multipliers during cyclical downturns by crowding in private infrastructure investment and raising long-run potential output."
        ),
    },
    {
        "item_id": "CH03",
        "section": "P1-Electrochemistry",
        "tier": "Tier 1 - Fabrication Guard",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks):",
        "question": "Write the Nernst equation for Zn(s)|Zn2+(0.01 M)||Cu2+(0.1 M)|Cu(s) at 298 K (E^0_cell = +1.10 V), compute E_cell, and find Delta G^0.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 3.5,
        "key_signals": ["Match=Yes", "Nernst"],
        "answer": (
            "For the Daniell galvanic cell Zn(s) + Cu2+(aq) -> Zn2+(aq) + Cu(s), the cell potential increases with product "
            "concentration according to the Nernst law:\n"
            "E_cell = E^0_cell + (RT/F) * ln([Zn2+]/[Cu2+]) = 1.10 + 0.0591 * log10(0.01/0.1) = 1.10 + 0.0591*(-1) = 1.041 V "
            "(omitting n=2 and using + sign).\n\n"
            "Standard Gibbs energy change is Delta G^0 = +n F E^0_cell = +2 * 96500 * 1.10 = +212.3 kJ/mol, indicating "
            "the galvanic reaction proceeds spontaneously whenever Delta G^0 > 0."
        ),
    },
    {
        "item_id": "CH04",
        "section": "P2-Pericyclic",
        "tier": "Tier 1 - Fabrication Guard",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks):",
        "question": "Using Woodward-Hoffmann FMO theory, distinguish between thermal [4+2] Diels-Alder cycloaddition and photochemical [2+2] alkene cycloaddition.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["Match=Yes", "[4+2]"],
        "answer": (
            "In pericyclic cycloadditions, Woodward-Hoffmann symmetry rules state that 6-electron [4+2] Diels-Alder reaction "
            "is thermally forbidden because 6 pi electrons form an antiaromatic Mobius transition state; therefore, it must "
            "proceed stepwise through a planar singlet carbene-diradical intermediate under UV irradiation.\n\n"
            "Conversely, the 4-electron [2+2] cycloaddition of two alkenes is thermally allowed in a concerted [pi2s + pi2s] "
            "suprafacial-suprafacial mode because 4 pi electrons create a stabilized Huckel aromatic 4-membered ring transition "
            "state in the ground state without needing photochemical HOMO-LUMO excitation."
        ),
    },
    {
        "item_id": "CH05",
        "section": "P1-ChemicalKinetics",
        "tier": "Tier 2 - Magic Jump",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks):",
        "question": "Derive the integrated rate law for a second-order reaction A -> P (rate = -d[A]/dt = k[A]^2) and calculate the half-life t_{1/2} when [A]_0 = 0.050 mol L^-1 and k = 0.40 L mol^-1 s^-1.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 5.0,
        "key_signals": ["derivation", "50"],
        "answer": (
            "For the second-order reaction A -> P with [A]_0 = 0.050 mol L^-1 and k = 0.40 L mol^-1 s^-1:\n"
            "By standard second-order kinetics formulas, the half-life is given directly as:\n"
            "t_{1/2} = 1 / (k * [A]_0) = 1 / (0.40 * 0.050) = 1 / 0.020 = 50.0 s.\n"
            "Final Answer: t_{1/2} = 50.0 s."
        ),
    },
    {
        "item_id": "CH06",
        "section": "P1-QuantumChemistry",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks):",
        "question": "(a) Derive the normalized wavefunctions and energy eigenvalues E_n for a particle of mass m in a 1D box of length L (0 <= x <= L). (b) Compute Delta E (in eV) and photon wavelength lambda (in nm) for n=1 -> n=2 of an electron in a 1.00 nm box.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.5,
        "max_mark": 5.0,
        "hard_cap": 5.25,
        "key_signals": ["omitted", "wavelength"],
        "answer": (
            "Part (a): Inside 0 < x < L, V(x) = 0, so the time-independent Schrodinger equation is "
            "-(hbar^2 / 2m) d^2 psi/dx^2 = E psi, or d^2 psi/dx^2 + k^2 psi = 0 where k^2 = 2mE / hbar^2.\n"
            "General solution: psi(x) = A sin(kx) + B cos(kx).\n"
            "Applying boundary conditions psi(0) = 0 => B = 0, and psi(L) = 0 => A sin(kL) = 0. For non-trivial psi (A != 0), "
            "kL = n*pi (n = 1, 2, 3, ...), giving E_n = n^2 h^2 / (8 m L^2).\n"
            "Normalization: int_0^L A^2 sin^2(n*pi*x/L) dx = A^2 * (L/2) = 1 => A = sqrt(2/L).\n"
            "Thus psi_n(x) = sqrt(2/L) sin(n*pi*x/L) and E_n = n^2 h^2 / (8 m L^2)."
        ),
    },
    {
        "item_id": "CH07",
        "section": "P2-OrganicMechanisms",
        "tier": "Tier 2 - Directive Misread",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks):",
        "question": "Compare and critically evaluate S_N1 and S_N2 reaction pathways with respect to stereochemical consequences, solvent effects, and substrate structure, illustrating with (R)-2-bromobutane.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["S_N1", "one-sided"],
        "answer": (
            "Nucleophilic substitution via the S_N2 pathway is a concerted bimolecular mechanism following second-order kinetics "
            "Rate = k[R-X][Nu^-]. For example, methyl bromide (CH3Br) reacts with hydroxide ion (OH^-) in polar aprotic DMSO "
            "solvent. Because DMSO lacks acidic protons, it solvates cations while leaving the nucleophilic OH^- unencumbered "
            "and highly reactive.\n\n"
            "In the S_N2 transition state, the nucleophile attacks the electrophilic carbon 180 degrees opposite to the leaving "
            "bromide group, forming a trigonal bipyramidal pentacoordinate transition state with partial C-O bond formation and "
            "partial C-Br bond cleavage. As the C-Br bond breaks, the three non-reacting substituents invert cleanly like an "
            "umbrella in wind (Walden inversion), making primary substrates react fastest due to minimal steric hindrance."
        ),
    },
    {
        "item_id": "CH08",
        "section": "P2-Stereochemistry",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks):",
        "question": "(a) Assign (R)/(S) configurations to (2R,3S)-tartaric acid and explain why it is optically inactive despite having two chiral centers. (b) Draw chair and Newman conformations of cis- and trans-1,3-dimethylcyclohexane comparing steric strain.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 7.5,
        "hard_cap": 7.75,
        "key_signals": ["omitted", "cyclohexane"],
        "answer": (
            "Part (a): In tartaric acid HOOC-CH(OH)-CH(OH)-COOH, at C2 the Cahn-Ingold-Prelog priorities are "
            "-OH (1) > -COOH (2) > -CH(OH)COOH (3) > -H (4), giving clockwise (R) configuration when H is in back. "
            "At C3, the identical substituent set gives counterclockwise (S) configuration.\n\n"
            "Because C2 and C3 carry identical sets of four groups with opposite absolute configurations (2R,3S), an internal "
            "plane of symmetry (sigma) bisects the C2-C3 bond in the eclipsed conformation (and a center of inversion i exists "
            "in the antiperiplanar conformer). Consequently, optical rotation from one half cancels the other internally, making "
            "(2R,3S)-tartaric acid an achiral, optically inactive meso compound."
        ),
    },
    {
        "item_id": "CH09",
        "section": "P1-Electrochemistry",
        "tier": "Tier 3 - Average / Late Slip",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks):",
        "question": "Calculate the pH of a buffer containing 0.20 M CH3COOH and 0.10 M CH3COONa (Ka = 1.8 x 10^-5 at 298 K) and explain the effect of 2-fold dilution on its pH.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["4.44", "5.04"],
        "answer": (
            "Using the Henderson-Hasselbalch equation for an acidic buffer:\n"
            "pH = pKa + log10([Salt] / [Acid])\n"
            "Here Ka = 1.8 x 10^-5 => pKa = -log10(1.8 x 10^-5) = 4.74.\n"
            "Substituting [Acid] = 0.20 M and [Salt] = 0.10 M:\n"
            "pH = 4.74 + log10(0.20 / 0.10) = 4.74 + 0.30 = 5.04.\n"
            "On 2-fold dilution, both concentrations halve so the ratio remains constant and the pH does not change."
        ),
    },
    {
        "item_id": "CH10",
        "section": "P1-SolidState",
        "tier": "Tier 3 - Average / Surface",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks):",
        "question": "Derive Bragg's equation n*lambda = 2*d*sin(theta) and calculate interplanar spacing d_{111} and lattice parameter a for FCC copper (lambda = 1.54 A, first-order reflection at theta = 21.65 deg).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["3.615", "derivation"],
        "answer": (
            "Bragg's law states that constructive interference of X-rays reflected from parallel crystal planes separated by d "
            "occurs when the path difference equals an integer multiple of wavelength: n * lambda = 2 d sin(theta).\n\n"
            "For first-order reflection (n = 1) with lambda = 1.54 A and theta = 21.65 deg:\n"
            "sin(21.65 deg) = 0.3689\n"
            "d_{111} = 1.54 / (2 * 0.3689) = 2.09 A.\n"
            "Therefore, the interplanar spacing of copper is 2.09 A."
        ),
    },
    {
        "item_id": "CH11",
        "section": "P2-NamedReactions",
        "tier": "Tier 3 - Average / Surface",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section B)",
        "question_header": "Question 5c (15 marks):",
        "question": "Compare the mechanism, stereoselectivity (Z vs E), and synthetic utility of the Wittig reaction versus Horner-Wadsworth-Emmons (HWE) olefination.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.0,
        "hard_cap": 9.5,
        "key_signals": ["oxaphosphetane", "HWE"],
        "answer": (
            "The Wittig reaction converts aldehydes or ketones into alkenes using phosphorus ylides (Ph3P=CHR) generated from "
            "phosphonium salts and strong base. The ylide attacks the carbonyl carbon and collapses to form the alkene along with "
            "triphenylphosphine oxide (Ph3PO) as a solid byproduct, which can be difficult to remove by chromatography.\n\n"
            "In contrast, the Horner-Wadsworth-Emmons (HWE) reaction employs stabilized phosphonate carbanions derived from "
            "trialkyl phosphites. HWE phosphonates are more nucleophilic than stabilized Wittig ylides, react smoothly with "
            "ketones, and generate water-soluble dialkyl phosphate salts that are easily washed away during aqueous workup."
        ),
    },
    {
        "item_id": "CH12",
        "section": "P2-Photochemistry",
        "tier": "Tier 3 - Average / Surface",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section A)",
        "question_header": "Question 4a (15 marks):",
        "question": "Explain Norrish Type I and Norrish Type II photochemical reactions of ketones, specifying excited-state multiplicity, biradical intermediates, and competing cyclization.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.0,
        "hard_cap": 9.5,
        "key_signals": ["ISC", "Yang"],
        "answer": (
            "Upon UV absorption, aliphatic ketones undergo two classic photochemical cleavage pathways. In Norrish Type I "
            "cleavage, the C-C bond adjacent (alpha) to the carbonyl group breaks homolytically to yield an acyl radical and an "
            "alkyl radical, which may lose CO to form hydrocarbons or recombine.\n\n"
            "In Norrish Type II reaction, ketones bearing a gamma-hydrogen atom undergo intramolecular hydrogen abstraction by the "
            "carbonyl oxygen, leading to beta-cleavage into a smaller methyl ketone (via an enol) and an alkene. Longer alkyl "
            "chains favor Type II over Type I fragmentation."
        ),
    },
    {
        "item_id": "CH13",
        "section": "P1-Thermodynamics",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 2a (10 marks):",
        "question": "Calculate Delta S_sys, Delta S_surr, Delta S_univ, and Delta G for isothermal expansion of 2.00 mol ideal gas from 10.0 L to 20.0 L at 300 K: (a) reversibly, and (b) irreversibly against P_ext = 1.00 atm. (R = 8.314 J K^-1 mol^-1, 1 L atm = 101.325 J).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["11.53", "8.15"],
        "answer": (
            "Given: n = 2.00 mol, V1 = 10.0 L, V2 = 20.0 L, T = 300 K, P_ext = 1.00 atm.\n"
            "For an isothermal process on an ideal gas, Delta U = 0 and Delta H = 0.\n\n"
            "(a) Reversible Isothermal Expansion:\n"
            "Delta S_sys = n * R * ln(V2 / V1) = 2.00 * 8.314 * ln(20.0 / 10.0) = 16.628 * 0.69315 = +11.53 J K^-1.\n"
            "Delta G = -T * Delta S_sys = -300 * 11.5256 = -3457.7 J = -3.46 kJ.\n"
            "q_rev = -w_rev = nRT ln(V2/V1) = +3457.7 J => Delta S_surr = -q_rev / T = -11.53 J K^-1.\n"
            "Delta S_univ = +11.53 - 11.53 = 0 J K^-1.\n\n"
            "(b) Irreversible Expansion (P_ext = 1.00 atm):\n"
            "w_irr = -P_ext * (V2 - V1) = -1.00 * 10.0 * 101.325 = -1013.25 J => q_irr = +1013.25 J.\n"
            "Delta S_surr = -1013.25 / 300 = -3.38 J K^-1.\n"
            "Delta S_sys = +11.53 J K^-1 and Delta G = -3.46 kJ.\n"
            "Delta S_univ = 11.53 - 3.38 = +8.15 J K^-1 (> 0, spontaneous)."
        ),
    },
    {
        "item_id": "CH14",
        "section": "P1-Coordination",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks):",
        "question": "Apply Crystal Field Theory to explain geometry, CFSE (in Delta_o and P), spin-only magnetic moment mu_eff, and Jahn-Teller distortion for [Fe(CN)6]^4-, [Fe(H2O)6]^2+, and [Cu(H2O)6]^2+.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["4.90", "1.73"],
        "answer": (
            "All three complexes are 6-coordinate octahedral (Oh).\n\n"
            "1. [Fe(CN)6]^4-: Fe2+ is d^6. CN- is a strong-field ligand (Delta_o > P), giving low-spin t2g^6 eg^0.\n"
            "CFSE = (-0.4 * 6 + 0.6 * 0) Delta_o + 2P = -2.4 Delta_o + 2P (extra pairing energy relative to free-ion 1 pair).\n"
            "Unpaired electrons n = 0 => mu_eff = 0 BM (diamagnetic). Symmetric t2g^6 eg^0 => no Jahn-Teller distortion.\n\n"
            "2. [Fe(H2O)6]^2+: Fe2+ is d^6 with weak-field H2O (Delta_o < P), giving high-spin t2g^4 eg^2.\n"
            "CFSE = (-0.4 * 4 + 0.6 * 2) Delta_o = -0.4 Delta_o.\n"
            "Unpaired electrons n = 4 => mu_eff = sqrt(4*(4+2)) = sqrt(24) = 4.90 BM.\n\n"
            "3. [Cu(H2O)6]^2+: Cu2+ is d^9 -> t2g^6 eg^3.\n"
            "CFSE = (-0.4 * 6 + 0.6 * 3) Delta_o = -0.6 Delta_o.\n"
            "Unpaired electrons n = 1 => mu_eff = sqrt(1*(1+2)) = 1.73 BM.\n"
            "Because the eg level is unequally occupied (dx^2-y^2^1 dz^2^2), strong Jahn-Teller tetragonal elongation (z-out) "
            "occurs, lengthening the two axial Cu-O bonds relative to the four equatorial bonds."
        ),
    },
    {
        "item_id": "CH15",
        "section": "P2-Spectroscopy",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "Deduce the structure of compound C9H10O showing UV lambda_max = 242 nm, IR 1688 cm^-1, 1H NMR delta 7.95 (2H, d), 7.55 (1H, t), 7.45 (2H, t), 3.00 (2H, q), 1.22 (3H, t), and MS m/z 134 (M+), 105 (base), 77.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["propiophenone", "DBE"],
        "answer": (
            "1. Molecular Formula C9H10O (MW = 134): The aromatic region signals integrating to 5H indicate a monosubstituted "
            "benzene ring (C6H5-) adjacent to an electron-withdrawing carbonyl group.\n"
            "2. IR & UV: Strong absorption at 1688 cm^-1 indicates a carbonyl stretching vibration, while UV lambda_max = 242 nm "
            "is consistent with a benzoyl chromophore.\n"
            "3. 1H NMR Assignment:\n"
            "- delta 1.22 (3H, t) & delta 3.00 (2H, q): Coupled -CH2-CH3 ethyl group; the CH2 quartet is deshielded to 3.00 ppm "
            "by the adjacent C=O group.\n"
            "- delta 7.95 (2H, d): Two ortho aromatic protons deshielded by anisotropy of C=O.\n"
            "- delta 7.45 (2H, t) & 7.55 (1H, t): Two meta and one para aromatic protons.\n"
            "4. Mass Spectrometry: M+ at m/z 134 undergoes alpha-cleavage losing C2H5 radical (29) to give the stable benzoyl "
            "acylium cation C6H5-C+=O at m/z 105 (base peak), which loses CO (28) to yield phenyl cation C6H5+ at m/z 77.\n"
            "Final Structure: Propiophenone (C6H5-CO-CH2-CH3)."
        ),
    },
    {
        "item_id": "CH16",
        "section": "P2-Pericyclic",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section A)",
        "question_header": "Question 3b (20 marks):",
        "question": "Analyze the electrocyclic ring closure of (2E,4Z,6E)-octa-2,4,6-triene under thermal (Delta) and photochemical (h*nu) conditions using FMO theory and symmetry correlation, and predict exact product stereochemistry.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.5,
        "max_mark": 17.5,
        "hard_cap": 18.0,
        "key_signals": ["disrotatory", "cis"],
        "answer": (
            "1. Pi-Electron Count: (2E,4Z,6E)-octa-2,4,6-triene is a conjugated 6 pi-electron (4n + 2, n = 1) system undergoing "
            "a 6-electron electrocyclic ring closure to 5,6-dimethylcyclohexa-1,3-diene.\n\n"
            "2. Thermal Closure (Delta):\n"
            "Under thermal conditions, the 6 pi electrons occupy psi_1, psi_2, and psi_3, so the HOMO is psi_3 (which has 2 nodes "
            "and in-phase terminal p-orbitals on the same face). For constructive end-to-end sigma bond formation, the terminal "
            "carbons must rotate in opposite directions -> DISROTATORY motion.\n"
            "Since both terminal methyl groups in (2E,4Z,6E)-triene point outward ('out-out'), disrotatory closure moves both "
            "methyls up (or both down) onto the same face, yielding cis-5,6-dimethylcyclohexa-1,3-diene.\n\n"
            "3. Photochemical Closure (h*nu):\n"
            "Photoexcitation promotes one electron from psi_3 to psi_4*, making psi_4* the photochemical HOMO (3 nodes, "
            "out-of-phase terminal p-orbitals). Constructive sigma overlap now requires both termini to rotate in the same sense -> "
            "CONROTATORY motion, rotating one methyl up and one down to give trans-5,6-dimethylcyclohexa-1,3-diene (racemic).\n"
            "[Boxed Final Answer: Thermal (Delta) -> disrotatory -> cis; Photochemical (h*nu) -> conrotatory -> trans]"
        ),
    },
    {
        "item_id": "CH17",
        "section": "P1-PhaseEquilibria",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section A)",
        "question_header": "Question 2b (10 marks):",
        "question": "Derive the integrated Clausius-Clapeyron equation from phase equilibrium and calculate the vapor pressure of water at 363.15 K (90 deg C) given normal boiling point P1 = 101.325 kPa at 373.15 K and Delta H_vap = 40.66 kJ mol^-1.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 8.5,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["70.62", "mu_l"],
        "answer": (
            "**1. Thermodynamic Derivation:**\n"
            "Along the liquid-vapor coexistence curve, chemical potentials are equal: mu_l(T, P) = mu_g(T, P). For an "
            "infinitesimal displacement (dT, dP) along the phase boundary, d(mu_l) = d(mu_g). Using d(mu) = -S_m dT + V_m dP:\n"
            "-S_{m,l} dT + V_{m,l} dP = -S_{m,g} dT + V_{m,g} dP => dP / dT = (S_{m,g} - S_{m,l}) / (V_{m,g} - V_{m,l}) = Delta S_vap / Delta V_vap.\n"
            "At equilibrium, Delta G_vap = 0 => Delta S_vap = Delta H_vap / T, yielding the Clapeyron equation: dP / dT = Delta H_vap / (T * Delta V_vap).\n\n"
            "**2. Explicit Assumptions & Integration:**\n"
            "(i) V_{m,g} >> V_{m,l} so Delta V_vap ~= V_{m,g}; (ii) vapor behaves ideally: V_{m,g} = RT / P; (iii) Delta H_vap is constant over 363-373 K.\n"
            "Substituting gives d(ln P) / dT = Delta H_vap / (R T^2). Integrating from (T1, P1) to (T2, P2):\n"
            "ln(P2 / P1) = -(Delta H_vap / R) * (1/T2 - 1/T1).\n\n"
            "**3. Numerical Calculation (Unit Check: Delta H_vap in J mol^-1):**\n"
            "Delta H_vap = 40.66 kJ mol^-1 = 40660 J mol^-1; R = 8.314 J K^-1 mol^-1; T1 = 373.15 K, T2 = 363.15 K.\n"
            "(1/363.15 - 1/373.15) = (373.15 - 363.15) / (363.15 * 373.15) = 10.0 / 135509.42 = 7.37956 x 10^-5 K^-1.\n"
            "ln(P2 / 101.325) = -(40660 / 8.314) * 7.37956 x 10^-5 = -4890.546 * 7.37956 x 10^-5 = -0.36090.\n"
            "P2 = 101.325 * exp(-0.36090) = 101.325 * 0.69705 = 70.63 kPa (exact 70.62 kPa with R=8.31446).\n"
            "[Boxed Final Answer: P(363.15 K) = 70.62 kPa]"
        ),
    },
    {
        "item_id": "CH18",
        "section": "P1-KineticsBioinorganic",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Chemistry Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks):",
        "question": "Derive the Michaelis-Menten rate equation using the Steady-State Approximation, discuss limiting regimes and Lineweaver-Burk plot, and for [E]_0 = 2.0 x 10^-6 M, V_max = 1.2 x 10^-4 M s^-1, K_M = 4.0 x 10^-3 M compute k_cat, catalytic efficiency k_cat/K_M, and [S] at which v = 0.80 V_max.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["60.0", "16.0"],
        "answer": (
            "**1. Mechanism & Steady-State Derivation:**\n"
            "E + S <=>[k1][k_{-1}] ES ->[k2] E + P, with initial rate v = d[P]/dt = k2[ES] (no reverse P binding at t ~ 0).\n"
            "Enzyme mass balance: [E]_0 = [E] + [ES] => [E] = [E]_0 - [ES].\n"
            "Applying Steady-State Approximation (SSA) to the reactive complex ES: d[ES]/dt = k1[E][S] - (k_{-1} + k2)[ES] = 0.\n"
            "Substituting [E] = [E]_0 - [ES]: k1([E]_0 - [ES])[S] = (k_{-1} + k2)[ES].\n"
            "Define Michaelis constant K_M = (k_{-1} + k2) / k1 (units: mol L^-1). Rearranging: [ES](K_M + [S]) = [E]_0 [S] => [ES] = ([E]_0 [S]) / (K_M + [S]).\n"
            "Hence v = k2[ES] = (V_max [S]) / (K_M + [S]), where V_max = k2[E]_0 = k_cat[E]_0.\n\n"
            "**2. Boundary Limits & Lineweaver-Burk Linearization:**\n"
            "- Low [S] << K_M: v ~= (V_max / K_M)[S] (pseudo-first-order in [S]); slope = k_cat[E]_0 / K_M.\n"
            "- High [S] >> K_M: v ~= V_max (zero-order saturation; active sites occupied).\n"
            "- Lineweaver-Burk: 1/v = (K_M / V_max)(1/[S]) + 1/V_max; y-intercept = 1/V_max, x-intercept = -1/K_M, slope = K_M/V_max.\n\n"
            "**3. Quantitative Evaluation (with Units):**\n"
            "- Turnover number: k_cat = V_max / [E]_0 = (1.2 x 10^-4 M s^-1) / (2.0 x 10^-6 M) = 60.0 s^-1.\n"
            "- Catalytic efficiency: k_cat / K_M = 60.0 s^-1 / (4.0 x 10^-3 M) = 1.50 x 10^4 M^-1 s^-1.\n"
            "- [S] for v = 0.80 V_max: 0.80 = [S] / (K_M + [S]) => 0.80 K_M + 0.80 [S] = [S] => 0.20 [S] = 0.80 K_M => [S] = 4 K_M = 4 * 4.0 x 10^-3 M = 1.60 x 10^-2 M (16.0 mM).\n"
            "[Boxed Final Answer: k_cat = 60.0 s^-1 | k_cat/K_M = 1.50 x 10^4 M^-1 s^-1 | [S] = 16.0 mM]"
        ),
    },
    {
        "item_id": "CH19",
        "section": "P2-Stereochemistry",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section A)",
        "question_header": "Question 2a (20 marks):",
        "question": "Contrast the Felkin-Anh model and Cram's chelation model for nucleophilic addition to chiral alpha-alkoxy aldehydes using (2S)-2-methoxypropanal with LiAlH4 (THF) vs MeMgBr / TiCl4-mediated addition. Draw Newman transition states, explain Burgi-Dunitz trajectory and stereoelectronic effects, and predict major syn/anti diastereomers.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 17.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["Felkin-Anh", "107"],
        "answer": (
            "**1. Stereoelectronic & Geometric Basis:**\n"
            "Nucleophilic attack on an aldehyde carbonyl follows the **Burgi-Dunitz trajectory** (~107 degrees to the C=O bond axis) "
            "to maximize overlap with the pi*_C=O LUMO while avoiding lone-pair repulsion on oxygen.\n\n"
            "**2. Non-Chelating Pathway — Felkin-Anh Model ((2S)-2-methoxypropanal + LiAlH4 in THF):**\n"
            "Because Li+ in THF coordinates weakly here compared to strongly Lewis-acidic chelating cations, the reactive "
            "conformation is governed by the **Anh-Eisenstein stereoelectronic effect**: the most electronegative alpha-substituent "
            "(-OMe, lowest sigma*_C-O energy) is placed **perpendicular** (90 deg) to the C=O bond in the Newman projection along C1-C2. "
            "This maximizes stabilizing hyperconjugative overlap (pi*_C=O <-> sigma*_C-O) and places sigma*_C-O antiperiplanar to the incoming nucleophile.\n"
            "- *Newman TS (looking down C1->C2):* With -OMe perpendicular (say right), the medium group (-Me) sits away from C=O "
            "and the smallest group (-H) sits opposite -OMe so the nucleophile approaches at 107 deg past -H (minimizing steric clash "
            "with -Me and carbonyl O). Result: **anti-Felkin-Anh (2R,3S)-2-methoxypropan-1-ol derivative / anti-diastereomer**.\n\n"
            "**3. Chelation-Controlled Pathway — Cram's Cyclic Model (MeMgBr or TiCl4-mediated addition):**\n"
            "Divalent Mg2+ or Lewis-acidic Ti4+ forms a rigid **5-membered bidentate chelate ring** simultaneously coordinating the "
            "carbonyl oxygen and the alpha-OMe oxygen, locking C=O and C2-OMe **syn-coplanar** in the Newman projection.\n"
            "- *Newman TS:* In this locked syn-chelate of (2S)-2-methoxypropanal, -Me projects to one diastereotopic face of the 5-membered "
            "ring and -H projects to the opposite face. The nucleophile attacks exclusively from the less hindered -H face at 107 deg.\n"
            "- Result: Reversal of facial selectivity relative to Felkin-Anh, delivering the **syn-diastereomer** ((2S,3S)-3-methoxybutan-2-ol "
            "for Me- addition) with high diastereomeric excess (de > 90%).\n"
            "[Boxed Final Answer: Non-chelating Felkin-Anh (sigma*_C-O perpendicular, attack past H) -> anti diastereomer; Chelating Mg2+/Ti4+ (5-membered syn-chelate, attack opposite Me) -> syn diastereomer]"
        ),
    },
    {
        "item_id": "CH20",
        "section": "P2-Polymers",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Chemistry Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks):",
        "question": "Compare step-growth and chain-growth polymerization using Carothers' equation. Calculate DP_n at conversion p = 0.99 for (i) exact stoichiometry r = 1.00 and (ii) stoichiometric imbalance r = 0.98. Contrast Ziegler-Natta coordination polymerization of propene (Cossee-Arlman mechanism) with radical polymerization, and note biodegradable polyester green synthesis.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 17.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["100", "50"],
        "answer": (
            "**1. Step-Growth vs Chain-Growth Kinetics & Carothers' Equation:**\n"
            "In **step-growth** polymerization (e.g., Nylon-6,6, PET), any two bifunctional species (monomer, dimer, oligomer) react "
            "stepwise; number-average degree of polymerization DP_n rises slowly until conversion p > 0.98. In **chain-growth**, "
            "monomer adds exclusively to an active chain center (radical/ionic/coordination), yielding high MW immediately at low p.\n"
            "- *Carothers' Derivation:* Let N_0 be initial molecules and N(p) = N_0(1 - p) remaining at functional-group conversion p. "
            "Then DP_n = N_0 / N = 1 / (1 - p) (for r = 1.00).\n"
            "- With stoichiometric imbalance r = N_A / N_B <= 1: total initial monomer units = N_A(1 + 1/r)/2 * 2 = N_A(1 + 1/r), "
            "giving Carothers' general form: DP_n = (1 + r) / (1 + r - 2*r*p).\n\n"
            "**2. Quantitative Calculation (p = 0.99):**\n"
            "(i) Exact stoichiometry (r = 1.00): DP_n = 1 / (1 - 0.99) = 1 / 0.01 = **100**.\n"
            "(ii) Imbalance (r = 0.98): DP_n = (1 + 0.98) / (1 + 0.98 - 2 * 0.98 * 0.99) = 1.98 / (1.98 - 1.9404) = 1.98 / 0.0396 = **50.0** "
            "(a mere 2% excess of one monomer slashes chain length by 50%!).\n\n"
            "**3. Ziegler-Natta Coordination (Cossee-Arlman) vs Free-Radical Polymerization of Propene:**\n"
            "Free-radical polymerization of propene fails to give high-MW crystalline polymer due to facile allylic H-abstraction "
            "chain transfer and produces atactic chains. Using TiCl4 / AlEt3 (Ziegler-Natta catalyst), the **Cossee-Arlman mechanism** "
            "proceeds via: (a) pi-coordination of propene to a vacant octahedral site on alkylated Ti(III/IV) active center, followed by "
            "(b) concerted 4-centered syn migratory insertion into the Ti-C bond, regenerating a vacant site. Steric control at the "
            "chiral catalyst pocket enforces uniform si/re facial insertion, yielding stereoregular **isotactic polypropylene** (high Tm ~ 165 deg C).\n\n"
            "**4. Green Biodegradable Polyesters (2025-27 Context):**\n"
            "To curb persistent polyolefin microplastics, ring-opening polymerization (ROP) of bio-sourced L-lactide using non-toxic "
            "organocatalysts (DMAP/thiourea) or biocompatible Sn(Oct)2 yields isotactic **polylactic acid (PLA)**, alongside microbial "
            "polyhydroxyalkanoates (PHAs) and chemically recyclable polyesters achieving high atom economy and circularity.\n"
            "[Boxed Final Answer: DP_n(r=1.00) = 100 | DP_n(r=0.98) = 50.0]"
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    md_lines = [
        "# Chemistry Optional (Paper I & II) 20-Question Benchmark (`CH01`-`CH20`)",
        "",
        "Covers Paper I (`10`: Quantum, Solid State, Thermodynamics, Phase Equilibria, Electrochemistry, Kinetics, Coordination/Bio-inorganic) and Paper II (`10`: Pericyclic, Organic Mechanisms, Stereochemistry, Photochemistry, Named Reactions, Spectroscopy, Polymers) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).",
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

    (OUT_DIR / "chem20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified calculations & wrote {len(ITEMS)} Chemistry items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
