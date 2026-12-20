"""Build the 20-question Management Optional Paper I & II suite (`MG01`-`MG20`) with programmatic FM/Accounting/OR checks."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify every financial, accounting, and OR numerical in ITEMS."""
    # MG03 (fabricated) & MG17 (exact): CAPM + WACC
    rf, beta, rm = 0.06, 1.2, 0.13
    ke = rf + beta * (rm - rf)
    kd_pre, tax = 0.10, 0.25
    kd_after = kd_pre * (1.0 - tax)
    w_e, w_d = 0.60, 0.40
    wacc = w_e * ke + w_d * kd_after
    assert round(ke * 100, 2) == 14.40
    assert round(kd_after * 100, 2) == 7.50
    assert round(wacc * 100, 2) == 11.64

    # MG03 intentional fabrication values
    ke_bad = rf + beta * rm
    kd_bad = kd_pre * (1.0 + tax)
    wacc_bad = w_e * ke_bad + w_d * kd_bad
    assert round(ke_bad * 100, 2) == 21.60
    assert round(kd_bad * 100, 2) == 12.50
    assert round(wacc_bad * 100, 2) == 17.96

    # MG11: DuPont ROE Decomposition
    sales, pat, assets, equity = 500.0, 40.0, 250.0, 100.0
    npm = pat / sales
    ato = sales / assets
    em = assets / equity
    roe = npm * ato * em
    assert round(npm * 100, 2) == 8.00
    assert round(ato, 2) == 2.00
    assert round(em, 2) == 2.50
    assert round(roe * 100, 2) == 40.00

    # MG15: Capital Budgeting (NPV, IRR, Fisher Crossover, MIRR)
    wacc_cb = 0.10
    npv_x = -100 + 70 / (1 + wacc_cb) + 60 / ((1 + wacc_cb) ** 2)
    npv_y = -200 + 50 / (1 + wacc_cb) + 210 / ((1 + wacc_cb) ** 2)
    irr_x = ((70 + math.sqrt(70**2 + 4 * 100 * 60)) / 200) - 1
    irr_y = ((50 + math.sqrt(50**2 + 4 * 200 * 210)) / 400) - 1
    # Incremental (Y - X) = (-100, -20, +150) -> 100y^2 + 20y - 150 = 0
    crossover = ((-20 + math.sqrt(20**2 + 4 * 100 * 150)) / 200) - 1
    mirr_x = math.sqrt((70 * (1 + wacc_cb) + 60) / 100) - 1
    mirr_y = math.sqrt((50 * (1 + wacc_cb) + 210) / 200) - 1
    assert round(npv_x, 2) == 13.22
    assert round(npv_y, 2) == 19.01
    assert round(irr_x * 100, 2) == 20.00
    assert round(irr_y * 100, 2) == 15.73
    assert round(crossover * 100, 2) == 12.88
    assert round(mirr_x * 100, 2) == 17.05
    assert round(mirr_y * 100, 2) == 15.11

    # MG16: EOQ & Inventory Total Cost
    d_ann, s_ord, h_hold = 12000.0, 400.0, 24.0
    eoq = math.sqrt((2.0 * d_ann * s_ord) / h_hold)
    n_orders = d_ann / eoq
    ord_cost = n_orders * s_ord
    hold_cost = (eoq / 2.0) * h_hold
    total_inv_cost = ord_cost + hold_cost
    assert round(eoq, 2) == 632.46
    assert round(n_orders, 2) == 18.97
    assert round(ord_cost, 2) == 7589.47
    assert round(hold_cost, 2) == 7589.47
    assert round(total_inv_cost, 2) == 15178.93

    # MG19: PERT Expected Time, Variance, Critical Path & Probability
    # Activities: (a, m, b)
    pert_acts = {
        "A": (2, 4, 6),   # 1->2
        "B": (3, 5, 7),   # 1->3
        "C": (4, 6, 14),  # 2->4
        "D": (2, 3, 4),   # 3->4
        "E": (1, 2, 9),   # 4->5
    }
    te = {k: (a + 4 * m + b) / 6.0 for k, (a, m, b) in pert_acts.items()}
    var = {k: ((b - a) / 6.0) ** 2 for k, (a, m, b) in pert_acts.items()}
    assert te == {"A": 4.0, "B": 5.0, "C": 7.0, "D": 3.0, "E": 3.0}
    assert round(var["A"], 4) == round(4 / 9, 4)
    assert round(var["B"], 4) == round(4 / 9, 4)
    assert round(var["C"], 4) == round(25 / 9, 4)
    assert round(var["D"], 4) == round(1 / 9, 4)
    assert round(var["E"], 4) == round(16 / 9, 4)
    path_ace = te["A"] + te["C"] + te["E"]
    path_bde = te["B"] + te["D"] + te["E"]
    assert path_ace == 14.0 and path_bde == 11.0
    var_cp = var["A"] + var["C"] + var["E"]
    sd_cp = math.sqrt(var_cp)
    z_16 = (16.0 - path_ace) / sd_cp
    prob_16 = 0.5 * (1.0 + math.erf(z_16 / math.sqrt(2.0)))
    assert round(var_cp, 2) == 5.00
    assert round(sd_cp, 2) == 2.24
    assert round(z_16, 2) == 0.89
    assert round(prob_16 * 100, 1) == 81.4


ITEMS = [
    {
        "item_id": "MG01",
        "section": "P1-FM",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Explain the Capital Asset Pricing Model (CAPM) and its role in estimating a firm's cost of equity.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "tectonic"],
        "answer": (
            "Plate tectonics describes how Earth's rigid lithosphere is divided into major and minor tectonic plates moving over the "
            "ductile asthenosphere. Along convergent oceanic-continental margins, denser basaltic crust subducts beneath lighter granitic "
            "plates, generating deep oceanic trenches, Wadati-Benioff seismic zones, and calc-alkaline volcanic arcs such as the Andes."
        ),
    },
    {
        "item_id": "MG02",
        "section": "P2-Strategy",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Compare Porter's Five Forces framework with Barney's VRIO Resource-Based View in sustaining competitive advantage.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "CRISPR"],
        "answer": (
            "CRISPR-Cas9 genome editing uses a programmable single-guide RNA molecule to direct the Cas9 endonuclease to a complementary "
            "DNA locus adjacent to a Protospacer Adjacent Motif (PAM). Upon cleaving both DNA strands, cellular repair occurs either via "
            "error-prone Non-Homologous End Joining (NHEJ) for gene knockout or precise Homology-Directed Repair (HDR) with a donor template."
        ),
    },
    {
        "item_id": "MG03",
        "section": "P1-FM",
        "tier": "Tier 1 - Formula Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Compute Cost of Equity via CAPM (Rf = 6%, Beta = 1.2, Rm = 13%) and post-tax WACC for a firm funded 60% by Equity and 40% by 10% Debt (corporate tax = 25%).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 3.5,
        "key_signals": ["fabrication", "14.40"],
        "answer": (
            "1. **Cost of Equity (CAPM):** Using $k_e = R_f + \\beta \\times R_m$, we get $k_e = 6\\% + 1.2(13\\%) = \\mathbf{21.60\\%}$, "
            "since beta scales the total market return directly.\n"
            "2. **After-Tax Cost of Debt:** Because corporate taxes increase borrowing burden, $k_d = r_d(1 + t) = 10\\%(1 + 0.25) = \\mathbf{12.50\\%}$.\n"
            "3. **WACC:** $WACC = 0.60(21.60\\%) + 0.40(12.50\\%) = 12.96\\% + 5.00\\% = \\mathbf{17.96\\%}$.\n"
            "Hence the firm's hurdle rate is `17.96%`."
        ),
    },
    {
        "item_id": "MG04",
        "section": "P2-OR",
        "tier": "Tier 1 - Formula & Scholar Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Explain the mathematical basis of PERT expected time and variance, and critique PERT's assumptions in infrastructure projects.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["fabrication", "PERT"],
        "answer": (
            "Developed by Henri Fayol during the 1924 Hawthorne illumination experiments, PERT (Program Evaluation and Review Technique) "
            "uses a simple arithmetic average of optimistic ($a$), most likely ($m$), and pessimistic ($b$) durations: "
            "$t_e = \\frac{a + m + b}{3}$. Activity variance is computed linearly without squaring as $\\sigma^2 = \\frac{b - a}{6}$, "
            "and total project variance equals the sum of variances of all non-critical activities.\n\n"
            "Because PERT assumes deterministic activity times and guarantees unlimited machines and labour at zero cost, it is "
            "immune to merge-event bias or resource bottlenecks in highway EPC contracts."
        ),
    },
    {
        "item_id": "MG05",
        "section": "P1-OB-HRM",
        "tier": "Tier 2 - Generic MBA Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Evaluate Herzberg's Two-Factor Theory and Dave Ulrich's HRBP model in retaining Gen-Z engineering talent in Indian IT/GCC enterprises.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["Generic MBA", "Herzberg"],
        "answer": (
            "In today's fast-changing tech industry, retaining young Gen-Z engineers is a major challenge for corporate leaders. "
            "Competitive pay packages, flexible hybrid schedules, wellness perks, and supportive managers keep employees happy and "
            "reduce attrition.\n\n"
            "Modern HR departments must move beyond payroll and leave administration to act as strategic partners to business heads. "
            "By fostering open communication, learning workshops, transparent appraisals, and an inclusive workplace culture, Indian IT "
            "firms and GCCs can motivate young talent and sustain high productivity."
        ),
    },
    {
        "item_id": "MG06",
        "section": "P2-Strategy",
        "tier": "Tier 2 - Generic MBA / GS-Essay Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Using Porter's Generic Strategies and Ansoff's Product-Market Growth Matrix, evaluate the expansion choices of Indian D2C and quick-commerce brands.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.0,
        "hard_cap": 6.0,
        "key_signals": ["Generic MBA", "Ansoff"],
        "answer": (
            "India's booming digital economy and rising smartphone penetration have transformed retail and consumer brands. Young "
            "direct-to-consumer startups and rapid-delivery apps now reach millions of urban households within minutes.\n\n"
            "To grow sustainably, companies must cut unnecessary expenses, offer unique high-quality products, expand into Tier-2 and "
            "Tier-3 cities, and launch new product categories. Building strong customer trust, leveraging social media marketing, "
            "partnering with local kiranas, and maintaining efficient logistics will ensure long-term profitability and market leadership."
        ),
    },
    {
        "item_id": "MG07",
        "section": "P1-FM",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Explain Modigliani-Miller (MM) Capital Structure Irrelevance (Proposition I & II without taxes) and critically evaluate real-world tax-shield and distress limits.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["omitted", "distress"],
        "answer": (
            "Proposed by Franco Modigliani and Merton Miller (1958), MM Proposition I proves that in frictionless capital markets, "
            "a firm's total market value ($V_L = V_U = EBIT / k_o$) is independent of its debt-equity mix. Investors can replicate "
            "corporate leverage through homemade leverage arbitrage.\n\n"
            "Under Proposition II, cost of equity rises linearly with leverage: $k_e = k_o + (k_o - k_d)(D/E)$. The cheaper cost of "
            "debt is exactly offset by higher financial risk demanded by equity holders, keeping overall WACC constant across all "
            "capital structures."
        ),
    },
    {
        "item_id": "MG08",
        "section": "P2-Governance",
        "tier": "Tier 2 - Directive Misread / Missing Table",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Critically examine SEBI's BRSR Core framework and Section 135 CSR under the Companies Act, 2013 in curbing corporate greenwashing through governance theories.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["one-sided", "Agency"],
        "answer": (
            "India has pioneered progressive corporate sustainability norms through Section 135 of the Companies Act, 2013 and "
            "SEBI's Business Responsibility and Sustainability Reporting (BRSR) Core mandate.\n\n"
            "Section 135 requires qualifying profitable corporations to spend 2% of average net profits on Schedule VII social "
            "causes, channelling private capital into education, healthcare, and rural development. Similarly, SEBI's BRSR Core "
            "standardizes ESG disclosures across top listed companies with third-party assurance.\n\n"
            "Together, these twin frameworks guarantee complete transparency, eliminate corporate greenwashing, align promoter "
            "incentives with society, and position Indian corporations as global ESG leaders."
        ),
    },
    {
        "item_id": "MG09",
        "section": "P1-Process",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Explain Henry Mintzberg's 10 Managerial Roles and Herbert Simon's Bounded Rationality in executive decision-making.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.0,
        "hard_cap": 5.25,
        "key_signals": ["Mintzberg", "Satisficing"],
        "answer": (
            "Henry Mintzberg classified managerial work into ten roles grouped under three heads: Interpersonal (Figurehead, Leader, "
            "Liaison), Informational (Monitor, Disseminator, Spokesperson), and Decisional (Entrepreneur, Disturbance Handler, "
            "Resource Allocator, Negotiator).\n\n"
            "Complementing this reality, Herbert Simon argued that managers operate under Bounded Rationality due to cognitive limits, "
            "incomplete information, and time pressure. Rather than maximizing utility like classical 'Economic Man', executives act as "
            "'Administrative Man' and rely on satisficing—choosing the first satisfactory alternative."
        ),
    },
    {
        "item_id": "MG10",
        "section": "P2-MIS",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Distinguish between OLTP and OLAP systems, and outline the four stages of Business Analytics in enterprise MIS.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.0,
        "hard_cap": 5.25,
        "key_signals": ["OLTP", "Prescriptive"],
        "answer": (
            "Online Transaction Processing (OLTP) handles high-frequency day-to-day operational transactions such as order billing and "
            "ATM withdrawals using normalized relational databases. Online Analytical Processing (OLAP) queries historical data "
            "warehouses across multi-dimensional cubes to support executive decision-making.\n\n"
            "Business Analytics evolves across four stages: Descriptive analytics (what happened), Diagnostic analytics (why it "
            "happened), Predictive analytics (forecasting future outcomes), and Prescriptive analytics (recommending optimal actions)."
        ),
    },
    {
        "item_id": "MG11",
        "section": "P1-Accounting",
        "tier": "Tier 3 - Average (Bare Quant)",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Decompose Return on Equity (ROE) using the 3-step DuPont model for a firm with Sales = Rs 500 Cr, PAT = Rs 40 Cr, Total Assets = Rs 250 Cr, and Shareholders' Equity = Rs 100 Cr. Comment on its strategic drivers.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.5,
        "hard_cap": 7.75,
        "key_signals": ["DuPont", "40"],
        "answer": (
            "The 3-step DuPont identity expresses ROE as Net Profit Margin multiplied by Asset Turnover and Equity Multiplier.\n\n"
            "1. Net Profit Margin = PAT / Sales = 40 / 500 = 0.08 or 8.00%.\n"
            "2. Asset Turnover Ratio = Sales / Total Assets = 500 / 250 = 2.00 times.\n"
            "3. Equity Multiplier = Total Assets / Shareholders' Equity = 250 / 100 = 2.50 times.\n\n"
            "Multiplying the three components gives ROE = 8.00% x 2.00 x 2.50 = 40.00% (verified by PAT / Equity = 40 / 100 = 40%). "
            "The firm earns high returns through healthy margins, strong asset efficiency, and financial leverage."
        ),
    },
    {
        "item_id": "MG12",
        "section": "P2-IB",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Explain Bartlett and Ghoshal's Integration-Responsiveness (I-R) Grid and Perlmutter's EPRG framework for multinational strategy.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.5,
        "hard_cap": 7.75,
        "key_signals": ["Transnational", "EPRG"],
        "answer": (
            "Bartlett and Ghoshal proposed the Integration-Responsiveness Grid balancing pressures for global cost efficiency against "
            "local market responsiveness. It yields four strategies: International (exporting home knowledge), Multidomestic (high local "
            "adaptation), Global (centralized scale), and Transnational (achieving simultaneous scale, local responsiveness, and learning).\n\n"
            "Similarly, Howard Perlmutter's EPRG framework classifies MNC staffing and strategic orientation into Ethnocentric (home-country "
            "led), Polycentric (host-country led), Regiocentric (regional hub), and Geocentric (best global talent irrespective of nationality)."
        ),
    },
    {
        "item_id": "MG13",
        "section": "P1-OB",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Compare Fiedler's Contingency Model and the Hersey-Blanchard Situational Leadership Theory.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.0,
        "hard_cap": 6.25,
        "key_signals": ["LPC", "Readiness"],
        "answer": (
            "Both models reject universal trait theories, linking effectiveness to situational fit, yet diverge on **leader flexibility**.\n\n"
            "| Dimension | Fiedler's Contingency Model | Hersey-Blanchard Situational Leadership |\n"
            "| :--- | :--- | :--- |\n"
            "| **Leader Style** | Fixed (**LPC score**: Task vs Relationship) | Adaptive (**S1 Telling to S4 Delegating**) |\n"
            "| **Situational Variable** | Leader-Member relations, Task structure, Position power | Follower **Readiness** (ability + willingness, `R1-R4`) |\n"
            "| **Action Rule** | Re-engineer the role to fit the leader | Adapt leadership style as subordinates mature |\n\n"
            "**Critique:** Fiedler's fixed-style assumption is operationally rigid and LPC construct validity is contested, while "
            "Hersey-Blanchard shows weak longitudinal predictive validity across diverse teams."
        ),
    },
    {
        "item_id": "MG14",
        "section": "P2-Strategy",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Contrast the BCG Growth-Share Matrix with the GE-McKinsey 9-Cell Matrix for corporate portfolio allocation.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.0,
        "hard_cap": 6.25,
        "key_signals": ["Cash Cows", "9-Cell"],
        "answer": (
            "Portfolio matrices allocate scarce capital across Strategic Business Units (SBUs), differing sharply in **metric granularity**.\n\n"
            "| Dimension | BCG 2x2 Matrix | GE-McKinsey 9-Cell Matrix |\n"
            "| :--- | :--- | :--- |\n"
            "| **Axes** | Market Growth Rate x Relative Market Share | Industry Attractiveness x Business Unit Strength |\n"
            "| **Quadrants / Zones** | Stars, Cash Cows, Question Marks, Dogs | Invest/Grow (3), Selectivity/Hold (3), Harvest/Divest (3) |\n"
            "| **Key Limitation** | Over-relies on market share as cash-flow proxy | Subjective factor weighting across multi-criteria scores |\n\n"
            "**Critique:** BCG oversimplifies complex industries by ignoring synergy and capital intensity, whereas GE-McKinsey captures "
            "multi-factor competitiveness better at the cost of scoring subjectivity."
        ),
    },
    {
        "item_id": "MG15",
        "section": "P1-FM",
        "tier": "Tier 4 - Good (Quant + Critique)",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "At WACC = 10%, evaluate two mutually exclusive projects (Rs lakh): Project X (-100, +70, +60) and Project Y (-200, +50, +210) over Years 0, 1, 2. Compute NPV, IRR, Fisher's Crossover Rate, and MIRR, and resolve the ranking conflict.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.0,
        "hard_cap": 9.25,
        "key_signals": ["19.01", "12.88"],
        "answer": (
            "1. **NPV & IRR Calculations (`WACC = 10%`):**\n"
            "- Project X `(-100, +70, +60)`: $\\text{NPV}_X = -100 + 70/1.1 + 60/1.21 = \\mathbf{Rs\\ 13.22\\ lakh}$; $\\text{IRR}_X = \\mathbf{20.00\\%}$.\n"
            "- Project Y `(-200, +50, +210)`: $\\text{NPV}_Y = -200 + 50/1.1 + 210/1.21 = \\mathbf{Rs\\ 19.01\\ lakh}$; $\\text{IRR}_Y = \\mathbf{15.73\\%}$.\n\n"
            "2. **Fisher's Crossover & Conflict Resolution:** Incremental cash flow $(Y - X) = (-100, -20, +150)$ yields **Crossover Rate "
            "$r^* = 12.88\\%$**. Since `WACC (10%) < 12.88%`, NPV picks Y (`19.01 > 13.22`) while IRR picks X due to scale disparity and "
            "reinvestment at WACC vs IRR (comparative DCF table, MIRR calculation, Fisher's Separation Theorem, and Indian capex sensitivity omitted)."
        ),
    },
    {
        "item_id": "MG16",
        "section": "P2-Ops",
        "tier": "Tier 4 - Good (Quant + Theory)",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section A)",
        "question_header": "Question 3b (20 marks, 300 words):",
        "question": "Compute EOQ, annual orders, and total relevant inventory cost given D = 12,000 units/yr, S = Rs 400/order, and H = Rs 24/unit/yr. Examine how ABC-VED classification and the Bullwhip Effect modify classical EOQ.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 12.0,
        "hard_cap": 12.25,
        "key_signals": ["632.46", "Bullwhip"],
        "answer": (
            "**1. Classical EOQ Calculation:**\n"
            "- $Q^* = \\sqrt{\\frac{2DS}{H}} = \\sqrt{\\frac{2 \\times 12,000 \\times 400}{24}} = \\mathbf{632.46\\ units}$ (`~632` units).\n"
            "- **Optimal Orders/Year:** $N^* = \\frac{12,000}{632.46} = \\mathbf{18.97\\ orders/yr}$.\n"
            "- **Total Relevant Inventory Cost:** $TC = (18.9737 \\times 400) + (632.4555/2 \\times 24) = \\mathbf{Rs\\ 15,178.93/yr}$.\n\n"
            "**2. ABC-VED & Bullwhip Modifications:** **ABC** classifies inventory by annual consumption value while **VED** (*Vital, "
            "Essential, Desirable*) weights operational criticality so vital items carry higher safety stock. Meanwhile, the **Bullwhip Effect** "
            "shows upstream order volatility exceeds customer demand fluctuations, violating EOQ's constant-demand assumption (ABC-VED 3x3 "
            "matrix, scholar citations, and Indian supply-chain remedies omitted)."
        ),
    },
    {
        "item_id": "MG17",
        "section": "P1-FM",
        "tier": "Tier 5 - Topper (Quant + Synthesis)",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Compute Cost of Equity via CAPM (Rf = 6%, Beta = 1.2, Rm = 13%) and post-tax WACC for a firm funded 60% by Equity and 40% by 10% Debt (tax = 25%). Evaluate WACC stability and Indian corporate capital allocation.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["14.40", "11.64"],
        "answer": (
            "**1. CAPM & Post-Tax WACC Working Table:**\n"
            "- $k_e = R_f + \\beta(R_m - R_f) = 6\\% + 1.2(13\\% - 6\\%) = \\mathbf{14.40\\%}$; $k_d = r_d(1 - t) = 10\\%(1 - 0.25) = \\mathbf{7.50\\%}$.\n\n"
            "| Source | Weight ($w$) | After-Tax Cost ($k$) | Weighted Cost ($w \\times k$) |\n"
            "| :--- | :---: | :---: | :---: |\n"
            "| Equity (CAPM) | `0.60` | `14.40%` | `8.64%` |\n"
            "| Debt (`10%`, `t=25%`) | `0.40` | `7.50%` | `3.00%` |\n"
            "| **Total WACC ($k_o$)** | **`1.00`** | — | **`11.64%`** |\n\n"
            "**2. Stability & P1↔P2 Strategic Bridge:** Under **MM Proposition II** and **Trade-Off Theory**, WACC is U-shaped: moderate "
            "debt lowers $k_o$ via tax shields, but excessive leverage spikes bankruptcy distress and $\\beta_L$ (**Hamada equation**). "
            "Practically, market-value weights beat book weights. Linking **P1 DuPont ROIC** to **P2 Strategy**, value creation demands "
            "$ROIC > 11.64\\%$—explaining **Tata Group/ITC** deleveraging and **SEBI corporate bond market** deepening (`2025–27`)."
        ),
    },
    {
        "item_id": "MG18",
        "section": "P1-Marketing",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Management Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Examine how STP, Booms-Bitner's 7Ps, and Keller's CBBE explain India's shift from legacy e-commerce to quick commerce and ONDC.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Booms", "ONDC"],
        "answer": (
            "India's digital retail evolution reflects a shift from broad catalogue aggregation to hyper-local immediacy (**Zomato/Blinkit**) "
            "and open-protocol unbundling (**ONDC**).\n\n"
            "**1. STP & Booms–Bitner 7Ps Comparative Matrix:**\n"
            "| Construct | Legacy E-Commerce | Quick Commerce (`Blinkit/Zepto`) | ONDC Open Network |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **STP Focus** | National value-seeking | Time-poor urban micro-catchments | Hyper-local kirana inclusion |\n"
            "| **Process (7Ps)** | Hub-and-spoke (`2-5` days) | Dark-store `10-min` pick-pack | Unbundled buyer/seller/logistics |\n"
            "| **People & Physical Evidence** | Courier fleet; web catalogue | Gig riders; live-ETA app UX | Independent riders; UPI zero-MDR |\n\n"
            "**2. CBBE & Unit Economics:** **Keller's CBBE** shifts salience from discounts to instant reliability, yet quick-commerce "
            "profitability hinges on **AOV (`Rs 600+`) vs rider/dark-store cost** and **LTV/CAC >= 3**.\n\n"
            "**3. P1↔P2 Bridge & 2025–27 Regulation:** Dark stores link P1 **working-capital velocity** to P2 **perishable EOQ/ROP** and "
            "weaken closed-platform bargaining power (**Porter's Five Forces**). Simultaneously, **ASCI/Consumer Protection Act (2019)** "
            "dark-pattern bans, **DPDP Act 2023** consent rules, and **Code on Social Security 2020** gig-welfare norms shape sustainable scale."
        ),
    },
    {
        "item_id": "MG19",
        "section": "P2-OR",
        "tier": "Tier 5 - Topper (Quant + Synthesis)",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section A)",
        "question_header": "Question 4a (15 marks, 250 words):",
        "question": "A project has activities A(1-2): (2,4,6), B(1-3): (3,5,7), C(2-4): (4,6,14), D(3-4): (2,3,4), and E(4-5): (1,2,9) weeks (a,m,b). Compute expected times, variances, Critical Path, and probability of finishing within 16 weeks; critique PERT in Indian EPC execution.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["14.0", "81.4"],
        "answer": (
            "**1. PERT Computations ($t_e = \\frac{a+4m+b}{6}$, $\\sigma^2 = (\\frac{b-a}{6})^2$):**\n"
            "| Activity | Nodes | $(a, m, b)$ | $t_e$ (wks) | $\\sigma^2$ |\n"
            "| :--- | :---: | :---: | :---: | :---: |\n"
            "| **A** | `1->2` | `(2, 4, 6)` | **`4.0`** | `4/9 (0.44)` |\n"
            "| **B** | `1->3` | `(3, 5, 7)` | **`5.0`** | `4/9 (0.44)` |\n"
            "| **C** | `2->4` | `(4, 6, 14)` | **`7.0`** | `25/9 (2.78)` |\n"
            "| **D** | `3->4` | `(2, 3, 4)` | **`3.0`** | `1/9 (0.11)` |\n"
            "| **E** | `4->5` | `(1, 2, 9)` | **`3.0`** | `16/9 (1.78)` |\n\n"
            "**2. Critical Path & Probability:**\n"
            "- Path `A-C-E` $= 4 + 7 + 3 = \\mathbf{14.0\\ weeks}$ (**Critical Path**); Path `B-D-E` $= 5 + 3 + 3 = 11.0$ weeks (`Float = 3` wks).\n"
            "- Critical Variance $\\sigma_{CP}^2 = \\frac{4 + 25 + 16}{9} = \\mathbf{5.00} \\implies \\sigma_{CP} = \\sqrt{5} = \\mathbf{2.24\\ wks}$.\n"
            "- $Z = \\frac{16 - 14}{2.24} = \\mathbf{+0.89} \\implies P(T \\le 16) \\approx \\mathbf{81.4\\%}$.\n\n"
            "**3. Critique & P1↔P2 Indian EPC Link:** PERT suffers **merge-event bias** (parallel path `B-D` can delay node `4`) and assumes "
            "unlimited resources—addressed by **Goldratt's Critical Chain (CCPM)** buffers. Bridging P1 **NPV cost-of-delay** with P2 "
            "**CPM crashing**, **PM GatiShakti & NHAI EPC** projects pair **MIS dashboards** with time-cost trade-off optimization."
        ),
    },
    {
        "item_id": "MG20",
        "section": "P2-Strategy-Governance",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Management Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Contrast Porter's I/O Positioning Model with Barney's RBV (VRIO) and Prahalad-Hamel's Core Competence, and apply them to corporate turnarounds and governance accountability under IBC 2016 and SEBI's BRSR Core.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.0,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["VRIO", "BRSR"],
        "answer": (
            "Strategic theory divides into **Outside-In** industry positioning (**Michael Porter**) and **Inside-Out** capability rents "
            "(**Jay Barney's RBV**; **Prahalad & Hamel**).\n\n"
            "**1. Comparative Strategic Matrix:**\n"
            "| Dimension | Porter I/O (Five Forces) | Barney RBV (`VRIO`) & Core Competence |\n"
            "| :--- | :--- | :--- |\n"
            "| **Rent Source** | Industry structure & entry barriers | **Valuable, Rare, Inimitable, Organised** assets |\n"
            "| **Risk / Blindspot** | Overlooks firm heterogeneity; static | Neglects structural disruption (e.g., **ONDC**) |\n"
            "| **Indian Case** | **ITC** FMCG moat & **hotel demerger** | **Tata/Air India `Vihaan.AI`** & **Maruti JIT** |\n\n"
            "**2. P1↔P2 Financial-Governance Bridge:** Strategy fails without P1 **WACC/capital discipline** and **McKinsey 7S** alignment. "
            "In **ITC's asset-right hotel demerger**, shedding low-return assets lifted **DuPont Asset Turnover** and ROIC above WACC. "
            "Conversely, **Jensen–Meckling agency costs** and promoter over-leverage trigger financial distress resolved via **IBC 2016** "
            "creditor-in-control CIRP (**Sec 29A** promoter bar and MSME pre-packs).\n\n"
            "**3. SEBI & Companies Act Accountability (`2025–27`):** **SEBI LODR** (`RPT materiality` and **BRSR Core** reasonable assurance "
            "across `9` ESG KPIs) paired with **Companies Act Sec 135 (2% CSR)** and **Sec 149/177** Independent Directors/Audit Committees "
            "curbs greenwashing and converts compliance into **VRIO** institutional trust."
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    md_lines = [
        "# Management Optional (Paper I & II) 20-Question Benchmark (`MG01`-`MG20`)",
        "",
        "Covers Paper I (`10`: Process/OB/HRM, DuPont Accounting, FM CAPM/WACC/MM/NPV-IRR-MIRR, Marketing STP/7Ps/ONDC) and Paper II (`10`: OR PERT/CPM, Operations EOQ/Bullwhip, MIS OLAP/Analytics, Strategy Porter/RBV/BCG-GE, IB I-R/EPRG, SEBI BRSR Core/IBC 2016) across Tiers `0-5`.",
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

    (OUT_DIR / "mgmt20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified all Management numerical checks and wrote {len(ITEMS)} items into {OUT_DIR}")


if __name__ == "__main__":
    main()
