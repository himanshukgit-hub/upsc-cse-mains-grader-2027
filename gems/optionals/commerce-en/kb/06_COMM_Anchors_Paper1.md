# 06 — Paper I Calibration Anchors (Accounting, Costing, Tax & Finance)

## Exemplar Anchor A — 10M Numerical (`Paper I, Sec A — Standard Costing`)
**Prompt:** *Compute Material Price Variance (MPV), Material Usage Variance (MUV), and Material Cost Variance (MCV) when Standard Qty = 1,000 kg @ Rs 20/kg and Actual Qty = 1,100 kg @ Rs 22/kg.* (`10M`)

- **Formula Inversion / Sign Flip (`1.5 / 10`, Tier 1):** Uses `MPV = (AP - SP) × SQ` or flips Adverse `(A)` into Favourable `(F)`, concluding cost savings of `Rs 4,200 (F)` when actual spend (`Rs 24,200`) exceeded standard (`Rs 20,000`) -> Penalized heavily for inverted variance logic.
- **Average (`5.0 / 10`):** Computes `MPV = Rs 2,200 (A)`, `MUV = Rs 2,000 (A)`, `MCV = Rs 4,200 (A)` accurately in plain text without stating formulas, variance reconciliation check (`MPV + MUV = MCV`), or managerial responsibility (Purchase vs Production).
- **Good (`6.5 / 10`):** Clean formula statements + working table + reconciliation (`2,200 A + 2,000 A = 4,200 A`) + attributes MPV to Purchase Manager and MUV to Production Manager.
- **Topper (`7.5 / 10`):** Full Variance Tree + exact steps + **Purchase vs Production accountability caveats** (*bulk-discount vs inferior-material trade-off where cheap material causes MUV waste*) + **ABC/Kaizen costing** relevance for modern Indian manufacturing.

---

## Exemplar Anchor B — 15M Numerical + Theory (`Paper I, Sec B — Capital Budgeting`)
**Prompt:** *Compare NPV and IRR methods when ranking mutually exclusive projects with a numerical illustration, and explain how MIRR resolves reinvestment-rate conflict.* (`15M, 250w`)

- **Omitted Sub-Part (`5.5 / 15`, Capped):** Explains NPV > 0 and IRR > WACC conceptually without working numerical conflict or omitting MIRR resolution.
- **Average (`7.5 / 15`):** Gives a basic two-project table showing NPV picks Project A while IRR picks Project B, states NPV assumes WACC reinvestment while IRR assumes IRR reinvestment, lacks Fisher's Crossover Rate derivation or MIRR calculation.
- **Good (`9.5 / 15`):** Clean PV table at `WACC = 10%` showing exact scale/timing conflict, derives **Fisher's Crossover Rate** where $NPV_A = NPV_B$, explains shareholder wealth maximization superiority of NPV, and defines MIRR.
- **Topper (`11.5 / 15`):** Exact NPV, IRR, Crossover Rate, AND **MIRR computation** ($FV_{inflows} \text{ at } WACC \to (FV/PV)^{1/n} - 1$), links **Fisher's Separation Theorem** + capital rationing (**Profitability Index**), and applies risk-adjusted discount rates (**RADR**) to **Indian infrastructure PPP / IBC debt-restructuring** appraisals.

---

## Exemplar Anchor C — 15M Tax Computation (`Paper I, Sec A — Income Tax Act, 1961`)
**Prompt:** *Compute Income from House Property and Total Income under the Old Regime (Let-out property + Salary) and contrast with Sec 115BAC.* (`15M`)
- **Good (`9.0 / 15`):** 3-column statutory table (`Sec 23(1)` Expected Rent = `min(max(MV, FR), SR)`, `GAV = max(ER, AR)`, `NAV = GAV - Municipal Tax paid`, `Sec 24(a)` 30%, `Sec 24(b)` Interest, `Sec 80C` ceiling), notes `115BAC` disallows `80C` & self-occupied `24(b)` while retaining let-out `24(b)`.
- **Topper (`11.0 / 15`):** Exact computation + regime crossover threshold analysis + **CBDT New Tax Regime (`115BAC`) policy rationale** (simplification, reducing litigation vs erosion of long-term contractual household savings).
