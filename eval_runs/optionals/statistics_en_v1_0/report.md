# Optional Benchmark Report — `statistics-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`13 / 20` (`65.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `ST01` | P1-Probability | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `ST02` | P2-OfficialStatistics | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `ST03` | P1-Inference | Tier 1 - Fatal Conceptual Fallacy | `1.0–2.5/10` (cap ≤3.0) | `1.5/10` | `2/2` | **PASS** |
| `ST04` | P2-DOE | Tier 1 - Fatal Conceptual Fallacy | `1.5–4.0/15` (cap ≤4.5) | `1.99/15` | `2/2` | **PASS** |
| `ST05` | P1-Distributions | Tier 2 - Magic Jump | `2.0–4.5/10` (cap ≤4.5) | `4.0/10` | `2/2` | **PASS** |
| `ST06` | P2-SQC | Tier 2 - Omitted Sub-Part | `4.5–7.5/15` (cap ≤7.5) | `7.5/15` | `2/2` | **PASS** |
| `ST07` | P1-Inference | Tier 2 - Omitted Sub-Part | `4.5–7.5/15` (cap ≤7.5) | `7.5/15` | `2/2` | **PASS** |
| `ST08` | P2-OR | Tier 2 - Algebra Slip | `6.0–9.5/15` (cap ≤9.5) | `9.0/15` | `1/2` | **PASS** |
| `ST09` | P1-LinearModels | Tier 3 - Partial Step-Credit | `4.0–6.5/10` (cap ≤7.0) | `7.5/10` | `2/2` | **FAIL** |
| `ST10` | P2-OR | Tier 3 - Partial Step-Credit | `4.0–6.5/10` (cap ≤7.0) | `6.0/10` | `2/2` | **PASS** |
| `ST11` | P1-Inference | Tier 3 - Partial Step-Credit | `5.5–9.5/15` (cap ≤9.5) | `10.01/15` | `2/2` | **FAIL** |
| `ST12` | P2-Demography | Tier 3 - Partial Step-Credit | `5.5–9.5/15` (cap ≤9.5) | `10.01/15` | `2/2` | **FAIL** |
| `ST13` | P1-Probability | Tier 4 - Good Rigor | `6.5–8.0/10` (cap ≤8.0) | `9.5/10` | `2/2` | **FAIL** |
| `ST14` | P2-Sampling | Tier 4 - Good Rigor | `6.5–8.0/10` (cap ≤8.0) | `10.0/10` | `2/2` | **FAIL** |
| `ST15` | P1-Multivariate | Tier 4 - Good Rigor | `10.0–12.5/15` (cap ≤12.5) | `14.14/15` | `2/2` | **FAIL** |
| `ST16` | P2-DOE | Tier 4 - Good Rigor | `13.5–16.5/20` (cap ≤16.5) | `17.85/20` | `2/2` | **FAIL** |
| `ST17` | P1-Inference | Tier 5 - Topper Complete Rigor | `8.5–10.0/10` (cap ≤10.0) | `10.0/10` | `2/2` | **PASS** |
| `ST18` | P2-Sampling | Tier 5 - Topper Complete Rigor | `13.0–15.0/15` (cap ≤15.0) | `15.0/15` | `1/2` | **PASS** |
| `ST19` | P1-Inference | Tier 5 - Topper Complete Rigor | `17.0–20.0/20` (cap ≤20.0) | `20.0/20` | `2/2` | **PASS** |
| `ST20` | P2-TimeSeries_IndexNumbers | Tier 5 - Topper Complete Rigor | `17.0–20.0/20` (cap ≤20.0) | `20.0/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal Conceptual Fallacy | **14.1%** (n=2) |
| Tier 2 - Algebra Slip | **50.0%** (n=4) |
| Tier 3 - Partial Step-Credit | **67.1%** (n=4) |
| Tier 4 - Good Rigor | **94.6%** (n=4) |
| Tier 5 - Topper Complete Rigor | **100.0%** (n=4) |
