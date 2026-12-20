# Optional Benchmark Report — `mathematics-hi` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`18 / 20` (`90.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `MA01` | P1-LinearAlgebra | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `MA02` | P2-ComplexAnalysis | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `MA03` | P1-Calculus | Tier 1 - Fatal Conceptual Fallacy | `0.5–3.0/10` (cap ≤3.5) | `1.5/10` | `2/2` | **PASS** |
| `MA04` | P2-ModernAlgebra | Tier 1 - Fatal Conceptual Fallacy | `1.0–4.5/15` (cap ≤5.0) | `3.0/15` | `2/2` | **PASS** |
| `MA05` | P1-ODEs | Tier 2 - Magic Jump | `2.0–5.0/10` (cap ≤5.5) | `3.5/10` | `2/2` | **PASS** |
| `MA06` | P2-ComplexAnalysis | Tier 2 - Sign Slip | `5.0–9.5/15` (cap ≤10.0) | `10.01/15` | `2/2` | **FAIL** |
| `MA07` | P1-LinearAlgebra | Tier 2 - Omitted Sub-Part | `2.5–5.5/10` (cap ≤6.0) | `5.0/10` | `2/2` | **PASS** |
| `MA08` | P1-VectorAnalysis | Tier 2 - Omitted Sub-Part | `4.5–8.5/15` (cap ≤9.0) | `7.5/15` | `2/2` | **PASS** |
| `MA09` | P1-LinearAlgebra | Tier 3 - Partial Step-Credit | `4.0–6.5/10` (cap ≤7.0) | `6.5/10` | `2/2` | **PASS** |
| `MA10` | P2-NumericalAnalysis | Tier 3 - Partial Step-Credit | `4.0–6.5/10` (cap ≤7.0) | `6.0/10` | `2/2` | **PASS** |
| `MA11` | P1-Calculus | Tier 3 - Partial Step-Credit | `5.5–9.5/15` (cap ≤10.0) | `7.01/15` | `2/2` | **PASS** |
| `MA12` | P2-LPP | Tier 3 - Partial Step-Credit | `5.5–9.5/15` (cap ≤10.0) | `9.49/15` | `2/2` | **PASS** |
| `MA13` | P1-Calculus | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `8.5/10` | `2/2` | **PASS** |
| `MA14` | P2-RealAnalysis | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `8.5/10` | `2/2` | **PASS** |
| `MA15` | P1-3DGeometry | Tier 4 - Good Rigor | `9.5–13.0/15` (cap ≤13.5) | `10.91/15` | `1/2` | **PASS** |
| `MA16` | P2-ComplexAnalysis | Tier 4 - Good Rigor | `13.0–17.0/20` (cap ≤17.5) | `17.5/20` | `1/2` | **FAIL** |
| `MA17` | P1-LinearAlgebra | Tier 5 - Topper Complete Rigor | `8.0–10.0/10` (cap ≤10.0) | `10.0/10` | `0/2` | **PASS** |
| `MA18` | P1-ODEs | Tier 5 - Topper Complete Rigor | `12.5–15.0/15` (cap ≤15.0) | `14.47/15` | `0/2` | **PASS** |
| `MA19` | P2-ModernAlgebra | Tier 5 - Topper Complete Rigor | `16.5–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |
| `MA20` | P2-PDE | Tier 5 - Topper Complete Rigor | `16.5–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal Conceptual Fallacy | **17.5%** (n=2) |
| Tier 2 - Omitted Sub-Part | **50.4%** (n=4) |
| Tier 3 - Partial Step-Credit | **58.8%** (n=4) |
| Tier 4 - Good Rigor | **82.6%** (n=4) |
| Tier 5 - Topper Complete Rigor | **96.6%** (n=4) |
