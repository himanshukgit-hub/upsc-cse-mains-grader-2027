# Optional Benchmark Report — `electrical-hi` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`17 / 20` (`85.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `EH01` | P1-Circuits | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `EH02` | P2-Control | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `EH03` | P1-Circuits | Tier 1 - Fatal Conceptual / Fabrication | `1.0–3.5/10` (cap ≤3.5) | `2.5/10` | `1/2` | **PASS** |
| `EH04` | P2-PowerSystems | Tier 1 - Fatal Conceptual / Fabrication | `1.5–5.0/15` (cap ≤5.0) | `3.49/15` | `1/2` | **PASS** |
| `EH05` | P1-Signals | Tier 2 - Unjustified Step / Surface | `2.0–4.5/10` (cap ≤5.0) | `4.0/10` | `2/2` | **PASS** |
| `EH06` | P2-Control | Tier 2 - Directive Misread / No Plot | `3.0–6.5/15` (cap ≤7.0) | `4.99/15` | `2/2` | **PASS** |
| `EH07` | P1-PowerElectronics | Tier 2 - Omitted Sub-Part | `2.5–5.0/10` (cap ≤5.5) | `5.0/10` | `2/2` | **PASS** |
| `EH08` | P2-Protection_HVDC | Tier 2 - Directive Misread / One-Sided | `3.0–6.5/15` (cap ≤7.0) | `7.5/15` | `2/2` | **FAIL** |
| `EH09` | P1-AnalogElectronics | Tier 3 - Average / Sign Slip | `4.0–6.5/10` (cap ≤7.0) | `5.5/10` | `2/2` | **PASS** |
| `EH10` | P2-Measurement | Tier 3 - Average / Factor Slip | `4.0–6.5/10` (cap ≤7.0) | `5.5/10` | `2/2` | **PASS** |
| `EH11` | P1-Machines | Tier 3 - Average / Unit Slip | `6.0–9.5/15` (cap ≤10.0) | `7.99/15` | `2/2` | **PASS** |
| `EH12` | P2-DigitalComm | Tier 3 - Average / Surface Derivation | `6.0–9.5/15` (cap ≤10.0) | `10.01/15` | `1/2` | **FAIL** |
| `EH13` | P1-Circuits | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `7.5/10` | `2/2` | **PASS** |
| `EH14` | P2-Control_StateSpace | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `7.0/10` | `2/2` | **PASS** |
| `EH15` | P1-Machines | Tier 4 - Good Rigor | `10.0–13.0/15` (cap ≤13.5) | `7.5/15` | `2/2` | **FAIL** |
| `EH16` | P2-PowerSystems | Tier 4 - Good Rigor | `13.5–17.0/20` (cap ≤17.5) | `14.0/20` | `2/2` | **PASS** |
| `EH17` | P1-Circuits | Tier 5 - Topper Complete Rigor | `8.5–10.0/10` (cap ≤10.0) | `10.0/10` | `2/2` | **PASS** |
| `EH18` | P1-PowerElectronics | Tier 5 - Topper Complete Rigor | `13.0–15.0/15` (cap ≤15.0) | `14.51/15` | `2/2` | **PASS** |
| `EH19` | P2-Control | Tier 5 - Topper Complete Rigor | `17.0–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |
| `EH20` | P2-PowerSystems | Tier 5 - Topper Complete Rigor | `17.0–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal Conceptual / Fabrication | **24.1%** (n=2) |
| Tier 2 - Directive Misread / One-Sided | **43.3%** (n=4) |
| Tier 3 - Average / Surface Derivation | **57.5%** (n=4) |
| Tier 4 - Good Rigor | **66.2%** (n=4) |
| Tier 5 - Topper Complete Rigor | **96.7%** (n=4) |
