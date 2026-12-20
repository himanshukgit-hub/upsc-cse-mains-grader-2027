# Optional Benchmark Report — `civil-hi` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`16 / 20` (`80.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `CEH01` | P1-RCC | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `CEH02` | P2-Environmental | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `CEH03` | P1-RCC | Tier 1 - Fabricated IS 456 Constants | `1.0–3.5/10` (cap ≤3.5) | `2.5/10` | `2/2` | **PASS** |
| `CEH04` | P2-FluidMechanics | Tier 1 - Fabricated Hydraulic Formula | `1.5–5.0/15` (cap ≤5.0) | `3.5/15` | `2/2` | **PASS** |
| `CEH05` | P1-SOM | Tier 2 - Magic Jump | `2.0–4.5/10` (cap ≤4.5) | `4.0/10` | `2/2` | **PASS** |
| `CEH06` | P1-StructuralAnalysis | Tier 2 - Omitted Sub-Part | `3.0–5.0/10` (cap ≤5.0) | `5.0/10` | `2/2` | **PASS** |
| `CEH07` | P2-Hydrology | Tier 2 - Directive Misread (Qualitative Prose) | `3.0–6.5/15` (cap ≤6.5) | `6.5/15` | `2/2` | **PASS** |
| `CEH08` | P2-Transportation | Tier 2 - Omitted Sub-Part | `4.5–7.5/15` (cap ≤7.5) | `7.01/15` | `2/2` | **PASS** |
| `CEH09` | P1-Geotech | Tier 3 - Net/Gross Bearing Slip | `4.5–6.5/10` (cap ≤6.5) | `5.5/10` | `2/2` | **PASS** |
| `CEH10` | P1-Steel | Tier 3 - Missing IS 800 Clause & Shear Lag Beta | `6.5–9.5/15` (cap ≤9.5) | `11.34/15` | `2/2` | **FAIL** |
| `CEH11` | P2-CPM-PERT | Tier 3 - Variance vs Std-Dev Slip | `4.5–6.5/10` (cap ≤6.5) | `5.5/10` | `2/2` | **PASS** |
| `CEH12` | P2-Environmental | Tier 3 - Base-e vs Base-10 Slip | `6.5–9.5/15` (cap ≤9.5) | `13.99/15` | `2/2` | **FAIL** |
| `CEH13` | P1-RCC | Tier 4 - Good Engineering | `10.0–13.0/15` (cap ≤13.0) | `10.78/15` | `2/2` | **PASS** |
| `CEH14` | P1-Geotech | Tier 4 - Good Engineering | `6.5–8.5/10` (cap ≤8.5) | `10.0/10` | `2/2` | **FAIL** |
| `CEH15` | P2-OpenChannelFlow | Tier 4 - Good Engineering | `10.0–13.0/15` (cap ≤13.0) | `12.49/15` | `2/2` | **PASS** |
| `CEH16` | P2-Surveying | Tier 4 - Good Engineering | `13.5–17.5/20` (cap ≤17.5) | `18.5/20` | `2/2` | **FAIL** |
| `CEH17` | P1-SOM | Tier 5 - Topper Complete Rigor | `9.0–10.0/10` (cap ≤10.0) | `9.5/10` | `2/2` | **PASS** |
| `CEH18` | P1-StructuralAnalysis | Tier 5 - Topper Complete Rigor | `13.5–15.0/15` (cap ≤15.0) | `14.51/15` | `2/2` | **PASS** |
| `CEH19` | P2-Hydrology | Tier 5 - Topper Complete Rigor | `18.0–20.0/20` (cap ≤20.0) | `19.5/20` | `2/2` | **PASS** |
| `CEH20` | P2-Environmental | Tier 5 - Topper Complete Rigor | `18.0–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fabricated Hydraulic Formula | **24.2%** (n=2) |
| Tier 2 - Omitted Sub-Part | **45.0%** (n=4) |
| Tier 3 - Base-e vs Base-10 Slip | **69.7%** (n=4) |
| Tier 4 - Good Engineering | **86.9%** (n=4) |
| Tier 5 - Topper Complete Rigor | **96.1%** (n=4) |
