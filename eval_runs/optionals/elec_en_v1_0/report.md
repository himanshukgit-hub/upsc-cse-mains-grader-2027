# Optional Benchmark Report — `elec-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`11 / 20` (`55.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `EL01` | P1-Circuits | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `EL02` | P2-Control | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `EL03` | P1-Circuits | Tier 1 - Fatal Conceptual / Fabrication | `1.0–3.5/10` (cap ≤3.5) | `2.5/10` | `1/2` | **PASS** |
| `EL04` | P2-PowerSystems | Tier 1 - Fatal Conceptual / Fabrication | `1.5–5.0/15` (cap ≤5.0) | `3.49/15` | `2/2` | **PASS** |
| `EL05` | P1-Signals | Tier 2 - Unjustified Step / Surface | `2.0–4.5/10` (cap ≤5.0) | `1.96/10` | `2/2` | **FAIL** |
| `EL06` | P2-Control | Tier 2 - Directive Misread / No Plot | `3.0–6.5/15` (cap ≤7.0) | `6.53/15` | `2/2` | **FAIL** |
| `EL07` | P1-PowerElectronics | Tier 2 - Omitted Sub-Part | `2.5–5.0/10` (cap ≤5.5) | `5.0/10` | `2/2` | **PASS** |
| `EL08` | P2-Protection_HVDC | Tier 2 - Directive Misread / One-Sided | `3.0–6.5/15` (cap ≤7.0) | `7.7/15` | `2/2` | **FAIL** |
| `EL09` | P1-AnalogElectronics | Tier 3 - Average / Sign Slip | `4.0–6.5/10` (cap ≤7.0) | `5.6/10` | `2/2` | **PASS** |
| `EL10` | P2-Measurement | Tier 3 - Average / Factor Slip | `4.0–6.5/10` (cap ≤7.0) | `6.5/10` | `1/2` | **PASS** |
| `EL11` | P1-Machines | Tier 3 - Average / Unit Slip | `6.0–9.5/15` (cap ≤10.0) | `11.74/15` | `2/2` | **FAIL** |
| `EL12` | P2-DigitalComm | Tier 3 - Average / Surface Derivation | `6.0–9.5/15` (cap ≤10.0) | `10.01/15` | `2/2` | **FAIL** |
| `EL13` | P1-Circuits | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `10.0/10` | `2/2` | **FAIL** |
| `EL14` | P2-Control_StateSpace | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `9.5/10` | `2/2` | **FAIL** |
| `EL15` | P1-Machines | Tier 4 - Good Rigor | `10.0–13.0/15` (cap ≤13.5) | `14.51/15` | `2/2` | **FAIL** |
| `EL16` | P2-PowerSystems | Tier 4 - Good Rigor | `13.5–17.0/20` (cap ≤17.5) | `18.5/20` | `2/2` | **FAIL** |
| `EL17` | P1-Circuits | Tier 5 - Topper Complete Rigor | `8.5–10.0/10` (cap ≤10.0) | `10.0/10` | `1/2` | **PASS** |
| `EL18` | P1-PowerElectronics | Tier 5 - Topper Complete Rigor | `13.0–15.0/15` (cap ≤15.0) | `15.0/15` | `2/2` | **PASS** |
| `EL19` | P2-Control | Tier 5 - Topper Complete Rigor | `17.0–20.0/20` (cap ≤20.0) | `20.0/20` | `2/2` | **PASS** |
| `EL20` | P2-PowerSystems | Tier 5 - Topper Complete Rigor | `17.0–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal Conceptual / Fabrication | **24.1%** (n=2) |
| Tier 2 - Directive Misread / One-Sided | **41.1%** (n=4) |
| Tier 3 - Average / Surface Derivation | **66.5%** (n=4) |
| Tier 4 - Good Rigor | **96.1%** (n=4) |
| Tier 5 - Topper Complete Rigor | **98.8%** (n=4) |
