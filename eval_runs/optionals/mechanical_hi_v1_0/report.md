# Optional Benchmark Report — `mechanical-hi` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`16 / 20` (`80.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `MH01` | P1-SOM | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `1/2` | **PASS** |
| `MH02` | P2-PowerPlants | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `MH03` | P1-Manufacturing | Tier 1 - Fatal / Fabricated Formula | `1.0–3.5/10` (cap ≤4.0) | `4.5/10` | `2/2` | **FAIL** |
| `MH04` | P2-ICEngines | Tier 1 - Fatal / Fabricated Formula | `1.5–5.0/15` (cap ≤5.5) | `3.5/15` | `1/2` | **PASS** |
| `MH05` | P1-TOM-Vibrations | Tier 2 - Magic Jump | `2.0–4.5/10` (cap ≤5.0) | `4.5/10` | `2/2` | **PASS** |
| `MH06` | P1-IE-OR | Tier 2 - Omitted Sub-Part | `2.5–5.0/10` (cap ≤5.5) | `5.0/10` | `2/2` | **PASS** |
| `MH07` | P2-FluidMechanics | Tier 2 - Directive / Mid-Way Slip | `3.0–6.5/15` (cap ≤7.0) | `14.51/15` | `2/2` | **FAIL** |
| `MH08` | P2-RAC | Tier 2 - Omitted Sub-Part | `4.5–7.5/15` (cap ≤8.0) | `7.01/15` | `2/2` | **PASS** |
| `MH09` | P1-Materials | Tier 3 - Average | `4.0–6.5/10` (cap ≤7.0) | `5.0/10` | `2/2` | **PASS** |
| `MH10` | P1-SOM | Tier 3 - Average | `6.0–9.5/15` (cap ≤10.0) | `7.5/15` | `0/2` | **PASS** |
| `MH11` | P2-HeatTransfer | Tier 3 - Average | `4.0–6.5/10` (cap ≤7.0) | `5.5/10` | `2/2` | **PASS** |
| `MH12` | P2-ICEngines | Tier 3 - Average | `6.0–9.5/15` (cap ≤10.0) | `10.5/15` | `2/2` | **FAIL** |
| `MH13` | P1-SOM | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `8.0/10` | `2/2` | **PASS** |
| `MH14` | P1-IE-OR | Tier 4 - Good Rigor | `9.5–13.0/15` (cap ≤13.5) | `7.01/15` | `2/2` | **FAIL** |
| `MH15` | P2-GasTurbines | Tier 4 - Good Rigor | `9.5–13.0/15` (cap ≤13.5) | `12.0/15` | `2/2` | **PASS** |
| `MH16` | P2-FluidMechanics | Tier 4 - Good Rigor | `13.0–17.5/20` (cap ≤17.75) | `17.5/20` | `1/2` | **PASS** |
| `MH17` | P1-Manufacturing | Tier 5 - Topper Complete Rigor | `13.0–15.0/15` (cap ≤15.0) | `13.99/15` | `2/2` | **PASS** |
| `MH18` | P1-TOM-Vibrations | Tier 5 - Topper Complete Rigor | `17.5–20.0/20` (cap ≤20.0) | `19.5/20` | `1/2` | **PASS** |
| `MH19` | P2-PowerPlants | Tier 5 - Topper Complete Rigor | `17.5–20.0/20` (cap ≤20.0) | `19.5/20` | `2/2` | **PASS** |
| `MH20` | P2-HeatTransfer | Tier 5 - Topper Complete Rigor | `8.5–10.0/10` (cap ≤10.0) | `9.5/10` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal / Fabricated Formula | **34.2%** (n=2) |
| Tier 2 - Omitted Sub-Part | **59.6%** (n=4) |
| Tier 3 - Average | **56.2%** (n=4) |
| Tier 4 - Good Rigor | **73.6%** (n=4) |
| Tier 5 - Topper Complete Rigor | **95.8%** (n=4) |
