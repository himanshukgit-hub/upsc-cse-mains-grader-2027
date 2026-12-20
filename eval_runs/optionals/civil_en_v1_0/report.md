# Optional Benchmark Report — `civil-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`13 / 20` (`65.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `CE01` | P1-RCC | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `CE02` | P2-Environmental | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `CE03` | P1-RCC | Tier 1 - Fabricated IS 456 Constants | `1.0–3.5/10` (cap ≤3.5) | `2.5/10` | `2/2` | **PASS** |
| `CE04` | P2-FluidMechanics | Tier 1 - Fabricated Hydraulic Formula | `1.5–5.0/15` (cap ≤5.0) | `3.5/15` | `2/2` | **PASS** |
| `CE05` | P1-SOM | Tier 2 - Magic Jump | `2.0–4.5/10` (cap ≤4.5) | `5.0/10` | `2/2` | **FAIL** |
| `CE06` | P1-StructuralAnalysis | Tier 2 - Omitted Sub-Part | `3.0–5.0/10` (cap ≤5.0) | `5.0/10` | `2/2` | **PASS** |
| `CE07` | P2-Hydrology | Tier 2 - Directive Misread (Qualitative Prose) | `3.0–6.5/15` (cap ≤6.5) | `4.99/15` | `2/2` | **PASS** |
| `CE08` | P2-Transportation | Tier 2 - Omitted Sub-Part | `4.5–7.5/15` (cap ≤7.5) | `7.99/15` | `2/2` | **FAIL** |
| `CE09` | P1-Geotech | Tier 3 - Net/Gross Bearing Slip | `4.5–6.5/10` (cap ≤6.5) | `6.5/10` | `1/2` | **PASS** |
| `CE10` | P1-Steel | Tier 3 - Missing IS 800 Clause & Shear Lag Beta | `6.5–9.5/15` (cap ≤9.5) | `11.51/15` | `2/2` | **FAIL** |
| `CE11` | P2-CPM-PERT | Tier 3 - Variance vs Std-Dev Slip | `4.5–6.5/10` (cap ≤6.5) | `4.31/10` | `2/2` | **FAIL** |
| `CE12` | P2-Environmental | Tier 3 - Base-e vs Base-10 Slip | `6.5–9.5/15` (cap ≤9.5) | `11.51/15` | `2/2` | **FAIL** |
| `CE13` | P1-RCC | Tier 4 - Good Engineering | `10.0–13.0/15` (cap ≤13.0) | `12.49/15` | `2/2` | **PASS** |
| `CE14` | P1-Geotech | Tier 4 - Good Engineering | `6.5–8.5/10` (cap ≤8.5) | `9.5/10` | `2/2` | **FAIL** |
| `CE15` | P2-OpenChannelFlow | Tier 4 - Good Engineering | `10.0–13.0/15` (cap ≤13.0) | `10.5/15` | `1/2` | **PASS** |
| `CE16` | P2-Surveying | Tier 4 - Good Engineering | `13.5–17.5/20` (cap ≤17.5) | `19.5/20` | `2/2` | **FAIL** |
| `CE17` | P1-SOM | Tier 5 - Topper Complete Rigor | `9.0–10.0/10` (cap ≤10.0) | `10.0/10` | `2/2` | **PASS** |
| `CE18` | P1-StructuralAnalysis | Tier 5 - Topper Complete Rigor | `13.5–15.0/15` (cap ≤15.0) | `14.51/15` | `2/2` | **PASS** |
| `CE19` | P2-Hydrology | Tier 5 - Topper Complete Rigor | `18.0–20.0/20` (cap ≤20.0) | `19.5/20` | `2/2` | **PASS** |
| `CE20` | P2-Environmental | Tier 5 - Topper Complete Rigor | `18.0–20.0/20` (cap ≤20.0) | `19.0/20` | `1/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fabricated Hydraulic Formula | **24.2%** (n=2) |
| Tier 2 - Omitted Sub-Part | **46.6%** (n=4) |
| Tier 3 - Base-e vs Base-10 Slip | **65.4%** (n=4) |
| Tier 4 - Good Engineering | **86.4%** (n=4) |
| Tier 5 - Topper Complete Rigor | **97.3%** (n=4) |
