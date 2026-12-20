# 08 — Paper I Verified Bank: Ind AS, Costing, Income Tax & Financial Management

## 1. Key Indian Accounting Standards (`Ind AS` vs Legacy `AS`)
- **Ind AS 115 (Revenue from Contracts with Customers):** Replaces `AS 9`; **5-Step Model**: (1) Identify contract, (2) Identify performance obligations, (3) Determine transaction price, (4) Allocate price to obligations, (5) Recognize revenue when/as **control** transfers (point-in-time vs over-time).
- **Ind AS 116 (Leases):** Replaces `AS 19`; eliminates operating vs finance lease split for **lessees**—recognizes **Right-of-Use (ROU) Asset** + **Lease Liability** (PV of lease payments) on Balance Sheet (exemptions: `<12` months or low-value assets). *Impact:* raises EBITDA (rent replaced by depreciation + interest) and debt-equity ratio (aviation/retail).
- **Ind AS 109 (Financial Instruments):** Classification (Amortized Cost, FVOCI, FVTPL) via SPPI & business-model test; forward-looking **Expected Credit Loss (ECL)** model replacing `AS` incurred-loss provisioning.
- **Ind AS 16 (PPE):** Mandatory **componentization** depreciation; cost model vs revaluation model (surplus to OCI).
- **Ind AS 2 (Inventories):** Lower of Cost and Net Realizable Value (`NRV`); LIFO prohibited; FIFO or Weighted Average allowed.
- **Ind AS 7 (Cash Flow):** Operating, Investing, Financing; interest/dividend paid = Financing (non-financial entities).

## 2. Standard Costing & Marginal Costing Formulas
- **Material Variances:**
  - `MCV = (SQ × SP) - (AQ × AP)` = `MPV + MUV`
  - `MPV = (SP - AP) × AQ` (Purchase responsibility)
  - `MUV = (SQ - AQ) × SP` (Production responsibility); splits into `MMV` (Mix) + `MYV` (Yield).
- **Labour Variances:** `LCV = (SH × SR) - (AH_paid × AR)`; `LRV = (SR - AR) × AH_paid`; `LEV = (SH - AH_worked) × SR`; `Idle Time Variance = Idle Hours × SR (always Adverse)`.
- **CVP / Marginal Costing:** `Contribution (C) = S - V`; `P/V Ratio = C / S`; `BEP (Units) = FC / C_per_unit`; `BEP (Rs) = FC / (P/V)`; `Margin of Safety = Actual Sales - BEP Sales = Profit / (P/V)`. *Key Factor rule:* Maximize **Contribution per unit of limiting factor**.

## 3. Income Tax Act, 1961 Verification Rules
- **House Property (`Sec 22–27`):** `Expected Rent (ER) = min(max(Municipal Value, Fair Rent), Standard Rent)`. For let-out property: `GAV = max(ER, Actual Rent received/receivable)`. `NAV = GAV - Municipal Taxes actually paid by owner`. Deductions: `Sec 24(a)` = `30% of NAV`; `Sec 24(b)` = Interest on borrowed capital (no `Rs 2L` cap on let-out; `Rs 2L` cap on self-occupied in Old Regime; NIL for self-occupied in `115BAC`).
- **New Tax Regime (`Sec 115BAC` Default from AY 2024–25 / FY 2023–24 onwards):** Concessional slabs; **Standard Deduction `Rs 75,000`** for salaried (`Budget 2024–25`, up from `Rs 50,000`; `Rs 50,000` under Old Regime); **87A rebate**; disallows `Sec 80C, 80D, HRA, LTA, 24(b)` self-occupied; allows `80CCD(2)` employer NPS (`14%` in Budget 2024–25 for private/central under `115BAC`).

## 4. Financial Management Formulas & Theorems
- **WACC:** $K_o = w_e K_e + w_d K_d(1-t) + w_p K_p$ (prefer **Market Value weights** over Book Value weights).
- **Capital Structure (Modigliani–Miller):**
  - *No Tax (1958):* Prop I: $V_L = V_U$ (Arbitrage proof); Prop II: $K_e = K_0 + (K_0 - K_d)(D/E)$.
  - *With Corporate Tax (1963):* $V_L = V_U + t_c D$ (100% debt limit -> offset by **Trade-Off Theory** financial distress + **Jensen–Meckling** agency costs + **Myers–Majluf Pecking Order**: Retained Earnings > Debt > Equity).
- **Dividend Models:**
  - *Walter:* $P = \frac{D + \frac{r}{K_e}(E - D)}{K_e}$ ($r > K_e \implies 0\%$ payout; $r < K_e \implies 100\%$ payout).
  - *Gordon:* $P_0 = \frac{E_1(1 - b)}{K_e - br}$ ($g = br < K_e$).
  - *MM Irrelevance (1961):* $P_0 = \frac{D_1 + P_1}{1 + K_e}$; value depends on investment policy, not dividend split.
- **CAPM & Cash:** $E(R_i) = R_f + \beta_i(R_m - R_f)$; **Baumol Cash** $C^* = \sqrt{\frac{2bT}{i}}$; **EOQ** $Q^* = \sqrt{\frac{2AO}{C}}$.
