# Optional Benchmark Report — `mech-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`15 / 20` (`75.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `ME01` | P1-SOM | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `ME02` | P2-PowerPlants | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `ME03` | P1-Manufacturing | Tier 1 - Fatal / Fabricated Formula | `1.0–3.5/10` (cap ≤4.0) | `2.0/10` | `2/2` | **PASS** |
| `ME04` | P2-ICEngines | Tier 1 - Fatal / Fabricated Formula | `1.5–5.0/15` (cap ≤5.5) | `3.49/15` | `2/2` | **PASS** |
| `ME05` | P1-TOM-Vibrations | Tier 2 - Magic Jump | `2.0–4.5/10` (cap ≤5.0) | `4.0/10` | `2/2` | **PASS** |
| `ME06` | P1-IE-OR | Tier 2 - Omitted Sub-Part | `2.5–5.0/10` (cap ≤5.5) | `4.5/10` | `1/2` | **PASS** |
| `ME07` | P2-FluidMechanics | Tier 2 - Directive / Mid-Way Slip | `3.0–6.5/15` (cap ≤7.0) | `6.0/15` | `2/2` | **PASS** |
| `ME08` | P2-RAC | Tier 2 - Omitted Sub-Part | `4.5–7.5/15` (cap ≤8.0) | `10.01/15` | `2/2` | **FAIL** |
| `ME09` | P1-Materials | Tier 3 - Average | `4.0–6.5/10` (cap ≤7.0) | `9.5/10` | `2/2` | **FAIL** |
| `ME10` | P1-SOM | Tier 3 - Average | `6.0–9.5/15` (cap ≤10.0) | `13.5/15` | `2/2` | **FAIL** |
| `ME11` | P2-HeatTransfer | Tier 3 - Average | `4.0–6.5/10` (cap ≤7.0) | `6.0/10` | `2/2` | **PASS** |
| `ME12` | P2-ICEngines | Tier 3 - Average | `6.0–9.5/15` (cap ≤10.0) | `10.01/15` | `2/2` | **FAIL** |
| `ME13` | P1-SOM | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `8.0/10` | `2/2` | **PASS** |
| `ME14` | P1-IE-OR | Tier 4 - Good Rigor | `9.5–13.0/15` (cap ≤13.5) | `15.0/15` | `1/2` | **FAIL** |
| `ME15` | P2-GasTurbines | Tier 4 - Good Rigor | `9.5–13.0/15` (cap ≤13.5) | `12.0/15` | `2/2` | **PASS** |
| `ME16` | P2-FluidMechanics | Tier 4 - Good Rigor | `13.0–17.5/20` (cap ≤17.75) | `14.0/20` | `1/2` | **PASS** |
| `ME17` | P1-Manufacturing | Tier 5 - Topper Complete Rigor | `13.0–15.0/15` (cap ≤15.0) | `14.51/15` | `2/2` | **PASS** |
| `ME18` | P1-TOM-Vibrations | Tier 5 - Topper Complete Rigor | `17.5–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |
| `ME19` | P2-PowerPlants | Tier 5 - Topper Complete Rigor | `17.5–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |
| `ME20` | P2-HeatTransfer | Tier 5 - Topper Complete Rigor | `8.5–10.0/10` (cap ≤10.0) | `9.5/10` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal / Fabricated Formula | **21.6%** (n=2) |
| Tier 2 - Omitted Sub-Part | **47.9%** (n=4) |
| Tier 3 - Average | **77.9%** (n=4) |
| Tier 4 - Good Rigor | **82.5%** (n=4) |
| Tier 5 - Topper Complete Rigor | **95.4%** (n=4) |
