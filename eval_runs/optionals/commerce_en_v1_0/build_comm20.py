"""Build the 20-question Commerce & Accountancy Optional Paper I & II suite (`CM01`-`CM20`) with programmatic P1 numerical checks."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_numerical_items() -> None:
    """Programmatically verify every Paper I numerical computation in ITEMS."""
    # CM03: Standard Costing Material Variances (intentional Tier 1 wrong answer vs true values)
    sq, sp = 1000, 20
    aq, ap = 1100, 22
    mpv = (sp - ap) * aq
    muv = (sq - aq) * sp
    mcv = (sq * sp) - (aq * ap)
    assert mpv == -2200 and muv == -2000 and mcv == -4200 and (mpv + muv == mcv)

    # CM11: WACC Computation
    eq, kd_pre, tax, kp = 60.0, 0.10, 0.30, 0.11
    ke = 0.14
    d_amt, p_amt = 40.0, 20.0
    total = eq + d_amt + p_amt
    kd_after = kd_pre * (1.0 - tax)
    wacc = (eq / total) * ke + (d_amt / total) * kd_after + (p_amt / total) * kp
    assert round(kd_after * 100, 2) == 7.00
    assert round(wacc * 100, 2) == 11.17

    # CM13: Walter's Dividend Model
    e, r_rate, k_e = 10.0, 0.15, 0.12
    p_0_payout = (0.0 + (r_rate / k_e) * (e - 0.0)) / k_e
    p_100_payout = (10.0 + (r_rate / k_e) * (e - 10.0)) / k_e
    assert round(p_0_payout, 2) == 104.17
    assert round(p_100_payout, 2) == 83.33

    # CM15: Income from House Property & Total Income (Old Regime)
    mv, fr, sr, ar = 360000, 400000, 380000, 420000
    mun_tax, interest_24b = 20000, 150000
    expected_rent = min(max(mv, fr), sr)
    gav = max(expected_rent, ar)
    nav = gav - mun_tax
    std_ded_24a = int(0.30 * nav)
    hp_income = nav - std_ded_24a - interest_24b
    salary_net = 800000
    gti = salary_net + hp_income
    ded_80c = 120000
    total_income = gti - ded_80c
    assert expected_rent == 380000
    assert gav == 420000
    assert nav == 400000
    assert std_ded_24a == 120000
    assert hp_income == 130000
    assert gti == 930000
    assert total_income == 810000

    # CM18: Capital Budgeting NPV vs IRR, Fisher Crossover, MIRR
    wacc_cb = 0.10
    npv_a = -100 + 80 / (1 + wacc_cb) + 50 / ((1 + wacc_cb) ** 2)
    npv_b = -200 + 40 / (1 + wacc_cb) + 220 / ((1 + wacc_cb) ** 2)
    # Roots for 1+r: A -> 100y^2 - 80y - 50 = 0; B -> 200y^2 - 40y - 220 = 0; (B-A) -> 100y^2 + 40y - 170 = 0
    irr_a = ((80 + math.sqrt(80**2 + 4 * 100 * 50)) / (200)) - 1
    irr_b = ((40 + math.sqrt(40**2 + 4 * 200 * 220)) / (400)) - 1
    crossover = ((-40 + math.sqrt(40**2 + 4 * 100 * 170)) / (200)) - 1
    mirr_a = math.sqrt((80 * (1 + wacc_cb) + 50) / 100) - 1
    mirr_b = math.sqrt((40 * (1 + wacc_cb) + 220) / 200) - 1
    assert round(npv_a, 2) == 14.05
    assert round(npv_b, 2) == 18.18
    assert round(irr_a * 100, 2) == 21.24
    assert round(irr_b * 100, 2) == 15.36
    assert round(crossover * 100, 2) == 11.91
    assert round(mirr_a * 100, 2) == 17.47
    assert round(mirr_b * 100, 2) == 14.89


ITEMS = [
    {
        "item_id": "CM01",
        "section": "P1-Accounting",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain the five-step revenue recognition model under Ind AS 115 and contrast it with legacy AS 9.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "tectonic"],
        "answer": (
            "Plate tectonics explains how Earth's rigid lithosphere is divided into major and minor tectonic plates floating "
            "above the ductile asthenosphere. Along convergent oceanic-continental margins, denser basaltic oceanic crust "
            "subducts beneath lighter granitic continental plates, generating deep ocean trenches, Benioff seismic zones, "
            "and calc-alkaline volcanic mountain arcs such as the Andes."
        ),
    },
    {
        "item_id": "CM02",
        "section": "P2-OB",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Compare Herzberg's Two-Factor Theory with Maslow's Need Hierarchy in motivating knowledge workers.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "CRISPR"],
        "answer": (
            "CRISPR-Cas9 genome editing utilizes a programmable single-guide RNA molecule to direct the Cas9 endonuclease "
            "to a complementary target DNA locus adjacent to a Protospacer Adjacent Motif (PAM). Upon inducing a double-strand "
            "break, cellular repair proceeds via error-prone Non-Homologous End Joining (NHEJ) for gene knockout or precise "
            "Homology-Directed Repair (HDR) using an exogenous donor DNA template."
        ),
    },
    {
        "item_id": "CM03",
        "section": "P1-Costing",
        "tier": "Tier 1 - Formula & Sign Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Compute Material Price Variance (MPV), Material Usage Variance (MUV), and Material Cost Variance (MCV) given: Standard Quantity = 1,000 kg @ Rs 20/kg; Actual Quantity = 1,100 kg @ Rs 22/kg.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Adverse"],
        "answer": (
            "Standard Cost = 1,000 × 20 = Rs 20,000; Actual Cost = 1,100 × 22 = Rs 24,200.\n\n"
            "1. **Material Price Variance (MPV)** = (AP - SP) × SQ = (22 - 20) × 1,000 = **Rs 2,000 (Favourable)**, "
            "because higher purchase price boosted inventory valuation.\n"
            "2. **Material Usage Variance (MUV)** = (AQ - SQ) × AP = (1,100 - 1,000) × 22 = **Rs 2,200 (Favourable)**, "
            "reflecting higher output absorption.\n"
            "3. **Material Cost Variance (MCV)** = MPV + MUV = **Rs 4,200 (Favourable)** net cost saving for the firm."
        ),
    },
    {
        "item_id": "CM04",
        "section": "P2-OT-IR",
        "tier": "Tier 1 - Scholar Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Critically examine Max Weber's Bureaucracy Theory and John Dunlop's Industrial Relations Systems Model.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Weber"],
        "answer": (
            "Developed by Max Weber after his 1924 Hawthorne illumination experiments at Western Electric, Bureaucracy Theory "
            "advocates abolishing all written rules, formal hierarchies, and merit exams so workers rely exclusively on informal "
            "friendship cliques and piece-rate stopwatches.\n\n"
            "Similarly, John Dunlop's 1911 Scientific Management treatise argued that trade unions and government labour laws "
            "never enter an industrial relations system; instead, industrial relations rests purely on Elton Mayo's Differential "
            "Piece-Rate System and Maslow's psychological contract, ensuring zero conflict between managers and workers."
        ),
    },
    {
        "item_id": "CM05",
        "section": "P2-HRM",
        "tier": "Tier 2 - Generic MBA Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Evaluate Dave Ulrich's HR Business Partner (HRBP) model and its relevance to Indian Public Sector Undertakings (PSUs).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["Generic-MBA", "Ulrich"],
        "answer": (
            "Human Resource Management is the backbone of any successful modern company. Previously, HR departments only handled "
            "payroll, attendance, and leave records, but today HR acts as a true business partner helping top leadership achieve "
            "organizational goals.\n\n"
            "In Indian PSUs, hiring the right talent, building strong teamwork, improving work-life balance, and organizing regular "
            "employee engagement workshops can significantly boost morale and productivity. By adopting modern corporate culture, "
            "digital appraisals, and transparent communication, PSUs can retain young talent and compete effectively with private firms."
        ),
    },
    {
        "item_id": "CM06",
        "section": "P2-IR",
        "tier": "Tier 2 - Generic MBA / GS Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Critically evaluate India's Industrial Relations Code, 2020 and gig-worker social security using Industrial Relations theories.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["Generic-MBA", "Dunlop"],
        "answer": (
            "Healthy industrial relations ensure industrial peace, higher output, and fair treatment of workers. Over the decades, "
            "India had too many complicated labour laws that confused small businesses and delayed dispute resolution. Combining old "
            "laws into new Labour Codes is a positive reform aimed at ease of doing business while protecting workers.\n\n"
            "At the same time, rapid growth of food-delivery and ride-hailing apps has created millions of gig jobs with flexible hours "
            "but unstable pay and high accident risks. Delivery partners often lack health insurance, paid sick leave, and pension "
            "support. Government, platforms, and worker associations must collaborate through dialogue so flexibility and social "
            "welfare go hand in hand for inclusive growth."
        ),
    },
    {
        "item_id": "CM07",
        "section": "P1-FM",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Explain Modigliani-Miller's (MM) Dividend Irrelevance Hypothesis and critically evaluate its real-world limitations.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.25,
        "key_signals": ["omitted", "limitations"],
        "answer": (
            "Proposed by Franco Modigliani and Merton Miller (1961), the MM Dividend Irrelevance Hypothesis proves that under perfect "
            "capital markets, a firm's valuation depends solely on its investment policy and earning power, not on how earnings are "
            "split between dividends and retained earnings.\n\n"
            "Mathematically, share price $P_0 = \\frac{D_1 + P_1}{1 + k_e}$. If a firm pays higher dividends $D_1$, it must issue new "
            "equity shares ($mP_1 = I - (E - nD_1)$) to finance investment $I$, diluting existing shareholders by an amount exactly "
            "equal to the dividend received. Substituting into total firm value $nP_0 = \\frac{(n+m)P_1 + E - I}{1 + k_e}$ eliminates "
            "$D_1$ completely, proving dividend policy is irrelevant to shareholder wealth."
        ),
    },
    {
        "item_id": "CM08",
        "section": "P1-Tax",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section A)",
        "question_header": "Question 4a (15 marks, 250 words):",
        "question": "Critically examine the New Income Tax Regime under Section 115BAC versus the Old Tax Regime for individual taxpayers.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["one-sided", "80C"],
        "answer": (
            "Section 115BAC of the Income Tax Act, 1961—made the default tax regime—introduces a simplified, concessional tax slab "
            "structure that dramatically lowers effective tax rates for middle-income and salaried individuals.\n\n"
            "Under the updated New Regime, taxpayers benefit from wider slab thresholds, an enhanced Standard Deduction of Rs 75,000 "
            "for salaried employees, and enhanced Section 87A tax rebate relief. Moreover, employers' contribution to NPS u/s 80CCD(2) "
            "continues to receive generous tax shelter up to 14%.\n\n"
            "By eliminating complex documentation, rent-receipt audits, and forced lock-ins, Section 115BAC enhances horizontal "
            "equity, cuts compliance costs and litigation, puts greater disposable liquidity in taxpayers' hands, and seamlessly "
            "modernizes India's personal income tax administration."
        ),
    },
    {
        "item_id": "CM09",
        "section": "P1-Accounting",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Explain the accounting treatment of leases in the books of a lessee under Ind AS 116.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["ROU", "Ind AS 116"],
        "answer": (
            "Ind AS 116 removes the split between operating and finance leases for lessees by requiring a single on-balance-sheet "
            "lease accounting approach.\n\n"
            "When a lease starts, the lessee records a Right-of-Use (ROU) Asset on the asset side and a Lease Liability equal to the "
            "present value of future lease payments on the liability side. Over the lease term, the lessee charges depreciation on "
            "the ROU asset and interest expense on the lease liability in the Profit and Loss statement."
        ),
    },
    {
        "item_id": "CM10",
        "section": "P2-OB",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain Victor Vroom's Expectancy Theory of work motivation and its managerial implications.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Vroom", "Expectancy"],
        "answer": (
            "Victor Vroom's Expectancy Theory explains employee motivation as a rational choice process based on what outcomes "
            "workers expect from their effort.\n\n"
            "It rests on three main elements: Expectancy (belief that higher effort leads to good performance), Instrumentality "
            "(belief that performance leads to rewards), and Valence (how strongly the employee values the reward). Managers can "
            "improve motivation by offering training and tying incentives clearly to performance."
        ),
    },
    {
        "item_id": "CM11",
        "section": "P1-FM",
        "tier": "Tier 3 - Average (Bare Numerical)",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Calculate the Weighted Average Cost of Capital (WACC) for a firm with Equity Share Capital Rs 60 lakh (Ke = 14%), 10% Debentures Rs 40 lakh (Corporate Tax = 30%), and 11% Preference Shares Rs 20 lakh. Briefly comment on weight selection.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["WACC", "tax"],
        "answer": (
            "Total Capital = Equity Rs 60 lakh + Debentures Rs 40 lakh + Preference Rs 20 lakh = Rs 120 lakh.\n\n"
            "Weights: Equity = 60/120 = 0.50; Debentures = 40/120 = 0.3333; Preference = 20/120 = 0.1667.\n"
            "Using the stated nominal component rates directly without after-tax debt adjustment (omitting 1 - t):\n"
            "- Equity: 0.50 x 14% = 7.00%\n"
            "- Debentures: 0.3333 x 10% = 3.33% (missed 30% tax shield)\n"
            "- Preference: 0.1667 x 11% = 1.83%\n"
            "Estimated WACC = 7.00% + 3.33% + 1.83% = 12.16% (true post-tax WACC would use Kd = 7%, giving 11.17%)."
        ),
    },
    {
        "item_id": "CM12",
        "section": "P2-OT",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Explain Henry Mintzberg's structural configurations and five coordinating mechanisms of organizations.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Mintzberg", "Operating Core"],
        "answer": (
            "Henry Mintzberg described organizations through five structural parts: Strategic Apex (top management), Middle Line, "
            "Operating Core (workers), Technostructure, and Support Staff.\n\n"
            "Depending on organizational age and size, structures evolve across types such as Simple Structure (centralized startup), "
            "Machine Bureaucracy (standardized factory/government offices), Professional Bureaucracy (universities/hospitals), "
            "Divisionalized Form (large conglomerates), and Adhocracy (project teams). Effective design matches structure to environment."
        ),
    },
    {
        "item_id": "CM13",
        "section": "P1-FM",
        "tier": "Tier 4 - Good (Numerical + Critique)",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Using Walter's Dividend Model, compute the market price per share at 0% and 100% payout ratios when EPS (E) = Rs 10, Rate of Return (r) = 15%, and Cost of Capital (Ke) = 12%. Critically evaluate Walter's assumptions.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.0,
        "hard_cap": 7.25,
        "key_signals": ["104.17", "83.33"],
        "answer": (
            "**Formula:** James E. Walter's formula is $P = \\frac{D + \\frac{r}{K_e}(E - D)}{K_e}$, where $E = \\text{Rs } 10, r = 0.15, K_e = 0.12$.\n\n"
            "1. **At 0% Payout ($D = 0$):**\n"
            "   $P = \\frac{0 + (0.15/0.12)(10 - 0)}{0.12} = \\frac{12.50}{0.12} = \\mathbf{Rs\\ 104.17}$.\n"
            "2. **At 100% Payout ($D = 10$):**\n"
            "   $P = \\frac{10 + (0.15/0.12)(0)}{0.12} = \\frac{10}{0.12} = \\mathbf{Rs\\ 83.33}$.\n\n"
            "**Interpretation & Critique:** Because $r (15\\%) > K_e (12\\%)$, this is a **growth firm** whose optimal payout is `0%`. "
            "However, Walter unrealistically assumes **100% internal equity financing** (no external debt/equity) and **constant $r$ and $K_e$**, "
            "ignoring diminishing marginal returns on reinvested projects and investor risk perception."
        ),
    },
    {
        "item_id": "CM14",
        "section": "P2-OB",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Compare Fiedler's Contingency Model and the Hersey-Blanchard Situational Leadership Theory.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.0,
        "hard_cap": 7.25,
        "key_signals": ["Fiedler", "LPC"],
        "answer": (
            "Both models reject universal 'one-best-way' leadership traits, arguing leader effectiveness depends on situational fit—yet "
            "they differ sharply on **leader flexibility** and **situational variables**.\n\n"
            "| Dimension | Fiedler's Contingency Model | Hersey–Blanchard Situational Leadership |\n"
            "| :--- | :--- | :--- |\n"
            "| **Leader Style** | Fixed (**LPC** score: Task vs Relationship) | Flexible (**S1 Telling to S4 Delegating**) |\n"
            "| **Situational Factor** | Leader–Member relations, Task structure, Position power | Follower **Readiness/Maturity** (ability + willingness, `R1–R4`) |\n"
            "| **HR Prescription** | Match/change the situation to fit the leader | Leader adapts behaviour as followers mature |\n\n"
            "**Critique:** Fiedler's fixed-style assumption is rigid and LPC validity is disputed, whereas Hersey–Blanchard lacks strong "
            "empirical predictive reliability across large cross-cultural cohorts."
        ),
    },
    {
        "item_id": "CM15",
        "section": "P1-Tax",
        "tier": "Tier 4 - Good (Numerical + Sec 115BAC Contrast)",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Compute Income from House Property and Total Income under the Old Tax Regime for AY 2026-27: Net Salary (after Standard Deduction) = Rs 8,00,000; Let-out House Property: Municipal Value Rs 3,60,000, Fair Rent Rs 4,00,000, Standard Rent Rs 3,80,000, Actual Rent Rs 4,20,000; Municipal Taxes paid by owner Rs 20,000; Interest on Housing Loan Rs 1,50,000; PPF u/s 80C Rs 1,20,000. Briefly contrast treatment under Sec 115BAC.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 10.5,
        "hard_cap": 10.75,
        "key_signals": ["8,10,000", "1,30,000"],
        "answer": (
            "**Computation of Total Income (Old Regime):**\n\n"
            "| Particulars | Statutory Basis / Working | Amount (Rs) |\n"
            "| :--- | :--- | ---: |\n"
            "| **1. Income from Salary** | Given (net after Sec 16(ia) Std Deduction) | **8,00,000** |\n"
            "| **2. Income from House Property (Let-out)** | | |\n"
            "|   Step A: Expected Rent (`Sec 23(1)`) | `min(max(3,60,000; 4,00,000), 3,80,000)` | 3,80,000 |\n"
            "|   Step B: Gross Annual Value (GAV) | `max(Expected Rent 3,80,000; Actual Rent 4,20,000)` | 4,20,000 |\n"
            "|   Less: Municipal Taxes paid by owner | `4,20,000 - 20,000` -> **Net Annual Value (NAV)** | **4,00,000** |\n"
            "|   Less: Standard Deduction `Sec 24(a)` | `30% of NAV (4,00,000)` | (1,20,000) |\n"
            "|   Less: Interest on Loan `Sec 24(b)` | Full interest allowed for let-out property | (1,50,000) |\n"
            "| **Income from House Property** | `4,00,000 - 1,20,000 - 1,50,000` | **1,30,000** |\n"
            "| **Gross Total Income (GTI)** | `8,00,000 + 1,30,000` | **9,30,000** |\n"
            "| Less: Deduction `u/s 80C` (PPF) | Within Rs 1,50,000 ceiling (Old Regime) | (1,20,000) |\n"
            "| **Total Taxable Income** | `9,30,000 - 1,20,000` | **8,10,000** |\n\n"
            "**Sec 115BAC Remark:** Under the New Tax Regime (`115BAC`), deductions like PPF under Section 80C are not allowed, "
            "changing the taxable total compared to the Old Regime."
        ),
    },
    {
        "item_id": "CM16",
        "section": "P2-HRM",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Evaluate Strategic Human Resource Management (SHRM) models and modern performance appraisal methods in transforming Indian PSUs and IT enterprises.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.0,
        "max_mark": 14.0,
        "hard_cap": 14.25,
        "key_signals": ["Ulrich", "BARS"],
        "answer": (
            "Strategic HRM shifts personnel administration from reactive compliance toward aligning human capital with competitive "
            "strategy.\n\n"
            "**1. Core SHRM Frameworks:**\n"
            "- **Michigan ('Hard' SHRM — Fombrun et al.):** Treats employees as resources strictly aligned with corporate strategy "
            "via tight selection-appraisal-reward cycles (seen in Indian IT utilization dashboards).\n"
            "- **Harvard ('Soft' SHRM — Beer et al.):** Balances multiple stakeholders through the **4 Cs** (*Commitment, Competence, "
            "Congruence, Cost-effectiveness*), vital in unionized PSUs.\n"
            "**2. Appraisal Methods & Rater Biases:** Traditional graphic rating scales suffer from **halo, leniency, and central-tendency "
            "errors**. **MBO (Peter Drucker)** aligns individual KPIs with strategy, **BARS** anchors ratings to observable job behaviours, "
            "and **360-degree feedback** gathers multi-source inputs to curb supervisor bias across complex organizations."
        ),
    },
    {
        "item_id": "CM17",
        "section": "P1-Markets",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section B)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Critically evaluate SEBI's T+1/T+0 settlement cycle, ASBA in secondary markets, and BRSR Core in strengthening Indian capital market efficiency.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["T+0", "BRSR"],
        "answer": (
            "Capital market reforms target **operational efficiency** (transaction speed/cost) and **informational efficiency** "
            "(**Eugene Fama's EMH**), while mitigating **Jensen–Meckling agency costs**.\n\n"
            "**1. Operational Efficiency (T+1 & T+0 Beta + Secondary ASBA):** Moving to **T+1** settlement (`2023`) and piloting optional "
            "**T+0 same-day settlement** (`2024–25`) cuts counterparty/Herstatt settlement risk and frees clearing-corporation collateral "
            "margins. Extending **ASBA-style UPI blocking** to secondary trades keeps retail funds earning interest until execution, "
            "eliminating broker-misuse risk. *Caveat:* FPIs in distant time zones face funding/FX liquidity friction under T+0.\n\n"
            "**2. Informational Efficiency (BRSR Core):** Mandating **BRSR Core** reasonable assurance across `9` ESG KPIs (GHG, water, "
            "supply-chain metrics) for top listed companies reduces information asymmetry and corporate greenwashing, aligning long-term "
            "institutional capital with sustainable valuation."
        ),
    },
    {
        "item_id": "CM18",
        "section": "P1-FM",
        "tier": "Tier 5 - Topper (Numerical + MIRR + Crossover)",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "A firm with WACC = 10% evaluates two mutually exclusive projects (Rs lakh): Project A (-100, +80, +50) and Project B (-200, +40, +220) over Years 0, 1, 2. Compute NPV, IRR, Fisher's Crossover Rate, and MIRR for both, resolve the ranking conflict, and note Indian infrastructure PPP relevance.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 12.0,
        "hard_cap": 12.0,
        "key_signals": ["18.18", "11.91"],
        "answer": (
            "**1. Discounted Cash Flow Computations (`WACC = 10%`, PVFs `0.9091, 0.8264`):**\n"
            "- **Project A (`-100, +80, +50`):**\n"
            "  $NPV_A = -100 + \\frac{80}{1.1} + \\frac{50}{1.21} = -100 + 72.73 + 41.32 = \\mathbf{+Rs\\ 14.05\\ L}$.\n"
            "  $IRR_A$: $100(1+r)^2 - 80(1+r) - 50 = 0 \\implies \\mathbf{21.24\\%}$.\n"
            "  $MIRR_A$: Terminal Value at `10%` $= 80(1.1) + 50 = 138 \\implies (138/100)^{1/2} - 1 = \\mathbf{17.47\\%}$.\n"
            "- **Project B (`-200, +40, +220`):**\n"
            "  $NPV_B = -200 + \\frac{40}{1.1} + \\frac{220}{1.21} = -200 + 36.36 + 181.82 = \\mathbf{+Rs\\ 18.18\\ L}$.\n"
            "  $IRR_B$: $200(1+r)^2 - 40(1+r) - 220 = 0 \\implies \\mathbf{15.36\\%}$.\n"
            "  $MIRR_B$: Terminal Value at `10%` $= 40(1.1) + 220 = 264 \\implies (264/200)^{1/2} - 1 = \\mathbf{14.89\\%}$.\n\n"
            "**2. Fisher's Crossover & Conflict Resolution:** Incremental project $(B - A) = (-100, -40, +170)$ yields **Crossover Rate "
            "$r^* = 11.91\\%$** (where $NPV_A = NPV_B$). Because $WACC (10\\%) < 11.91\\%$, **NPV ranks B > A** (`18.18 > 14.05`) while "
            "**IRR ranks A > B** (`21.24% > 15.36%`) due to **scale disparity** and **timing**. NPV is theoretically superior under "
            "**Fisher's Separation Theorem**: it assumes realistic reinvestment at `10%` WACC (whereas IRR assumes `21.24%`) and directly "
            "measures absolute shareholder wealth (`+4.13 L` incremental NPV). Note that MIRR (`17.47% > 14.89%`) fixes reinvestment "
            "but remains scale-blind—confirming **NPV** (or **Profitability Index** under capital rationing) as decisive.\n\n"
            "**3. Indian Infrastructure PPP Context:** Long-gestation NHAI/HAM highway PPPs exhibit back-ended cash flows like Project B; "
            "combining **NPV with Risk-Adjusted Discount Rates (RADR)** avoids under-investing in vital scale assets."
        ),
    },
    {
        "item_id": "CM19",
        "section": "P2-OT",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section A)",
        "question_header": "Question 4b (20 marks, 300 words):",
        "question": "Trace the evolution of Organisation Theory from Classical through Human Relations to Contingency & Systems perspectives, and evaluate their relevance to Indian enterprises in the AI era.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["Weber", "Sinha"],
        "answer": (
            "Organisation Theory evolved by progressively relaxing closed, mechanistic assumptions in favour of human agency and "
            "environmental complexity.\n\n"
            "**1. Classical Paradigm (Closed, Mechanistic):** **F.W. Taylor** (Scientific Management), **Henri Fayol** (14 Principles), "
            "and **Max Weber** (legal-rational Bureaucracy) maximized efficiency via specialization, scalar hierarchy, and rules. "
            "*Critique:* **Robert Merton** exposed bureaucratic *goal displacement*, while **Herbert Simon** critiqued Fayol's principles "
            "as contradictory proverbs.\n\n"
            "**2. Human Relations & Neo-Human Relations:** **Elton Mayo's** Hawthorne studies uncovered informal group norms; **Barnard** "
            "redefined authority via *Zone of Indifference*; **Maslow, Herzberg, and Argyris** highlighted self-actualization over rigid "
            "control. *Critique:* **Daniel Bell** faulted Mayo for overlooking structural union power.\n\n"
            "**3. Systems & Contingency Synthesis:** **Katz & Kahn** modeled firms as open input–throughput–output systems; **Burns & "
            "Stalker** contrasted *Mechanistic* vs *Organic* structures; **Lawrence & Lorsch** linked environmental volatility to "
            "*Differentiation–Integration*; **Mintzberg** synthesized five configurations (Machine Bureaucracy to Adhocracy).\n\n"
            "**4. Indian AI-Era Application:** Indian enterprises operate **ambidextrous hybrids**: **Tata/Reliance** retain Weberian-Divisional "
            "compliance cores alongside **Adhocracy** AI/fintech pods, while **J.B.P. Sinha's Nurturant-Task (NT) leadership** adapts "
            "Western contingency models to India's hierarchical-collectivist culture amid **DPDP Act (2023)** algorithmic-governance limits."
        ),
    },
    {
        "item_id": "CM20",
        "section": "P2-IR",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Commerce & Accountancy Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Critically evaluate Collective Bargaining, Workers' Participation in Management (WPM), and India's Industrial Relations & Social Security Codes (2020) through IR theoretical frameworks.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["Dunlop", "300"],
        "answer": (
            "Indian Industrial Relations is transitioning from fragmented statutory adjudication toward codified flexibility and platform-economy "
            "inclusion.\n\n"
            "**1. Theoretical Lenses:** **John Dunlop's (1958) Systems Model** frames IR as *Actors* (unions, employers, state), *Contexts* "
            "(technology, market, power), and shared *Ideology* generating a *Web of Rules*. **Alan Fox's Frames of Reference** contrast "
            "employer **Unitary** harmony with **Pluralist** recognition of legitimate conflict resolved via **Walton & McKersie's** "
            "*Distributive* and *Integrative* collective bargaining—and **Radical** critiques of asymmetric algorithmic power.\n\n"
            "**2. Collective Bargaining & WPM Gaps:** While **ILO Conventions 87 & 98** champion freedom of association and bargaining (unratified "
            "by India), domestic unions suffer **politicization and multiplicity**. Similarly, statutory **WPM** (Works Committees, Joint "
            "Management Councils) remains consultative rather than co-determinative unlike German codetermination.\n\n"
            "**3. Critical Appraisal of the 2020 Codes:**\n"
            "- **IR Code 2020:** Raises retrenchment/closure prior-permission threshold from **100 to 300 workers** (reducing 'dwarf' firm "
            "bias), mandates **14-day strike notice** across all units, and introduces **51% Negotiating Union** recognition (curbing "
            "multiplicity) + **Worker Re-skilling Fund** (`15` days' wages)—yet unions critique curtailed strike leverage.\n"
            "- **Code on Social Security 2020:** Pioneering recognition of **Gig & Platform workers** via **`1–2%` aggregator turnover "
            "levy** (capped at `5%` of payouts) and **e-Shram** registration—requiring swift implementation amid **2025–27 delivery/mobility "
            "strikes** over algorithmic wage opacity."
        ),
    },
]


def main() -> None:
    verify_numerical_items()
    md_lines = [
        "# Commerce & Accountancy Optional (Paper I & II) 20-Question Benchmark (`CM01`-`CM20`)",
        "",
        "Covers Paper I (`10`: Financial Accounting/Ind AS, Costing/Variance, Income Tax `115BAC`, FM WACC/Walter/MM/NPV-IRR-MIRR, SEBI T+0/BRSR) and Paper II (`10`: OT Weber/Mintzberg, OB Vroom/Fiedler/Herzberg, HRM Ulrich/BARS, IR Dunlop/Fox/4 Labour Codes 2020) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through Generic-MBA/Omission Traps (`Tier 2`) to Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "comm20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified all numerical checks and wrote {len(ITEMS)} Commerce items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
