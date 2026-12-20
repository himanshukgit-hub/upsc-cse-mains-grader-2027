# Optional Benchmark Report — `physics-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`15 / 20` (`75.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `PY01` | P1-ClassicalMechanics | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `PY02` | P2-QuantumMechanics | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `PY03` | P1-Mechanics | Tier 1 - Fatal Conceptual / Fabricated Law | `1.0–3.0/10` (cap ≤3.5) | `1.5/10` | `2/2` | **PASS** |
| `PY04` | P2-QuantumMechanics | Tier 1 - Fatal Conceptual / Fabricated Law | `1.5–4.5/15` (cap ≤5.0) | `3.0/15` | `2/2` | **PASS** |
| `PY05` | P1-SpecialRelativity | Tier 2 - Magic Jump | `2.0–5.0/10` (cap ≤5.5) | `4.5/10` | `2/2` | **PASS** |
| `PY06` | P2-Electronics | Tier 2 - Sign Slip | `5.0–9.5/15` (cap ≤10.0) | `9.49/15` | `2/2` | **PASS** |
| `PY07` | P1-Optics | Tier 2 - Omitted Sub-Part | `2.5–5.5/10` (cap ≤6.0) | `5.0/10` | `2/2` | **PASS** |
| `PY08` | P2-NuclearPhysics | Tier 2 - Omitted Sub-Part | `4.5–8.5/15` (cap ≤9.0) | `10.01/15` | `2/2` | **FAIL** |
| `PY09` | P1-SpecialRelativity | Tier 3 - Partial Step-Credit | `4.0–6.5/10` (cap ≤7.0) | `5.8/10` | `1/2` | **PASS** |
| `PY10` | P2-AtomicPhysics | Tier 3 - Partial Step-Credit | `4.0–6.5/10` (cap ≤7.0) | `7.5/10` | `2/2` | **FAIL** |
| `PY11` | P1-ThermalPhysics | Tier 3 - Partial Step-Credit | `5.5–9.5/15` (cap ≤10.0) | `9.49/15` | `1/2` | **PASS** |
| `PY12` | P2-SolidStatePhysics | Tier 3 - Partial Step-Credit | `5.5–9.5/15` (cap ≤10.0) | `10.5/15` | `1/2` | **FAIL** |
| `PY13` | P1-Optics | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `10.0/10` | `2/2` | **FAIL** |
| `PY14` | P2-QuantumMechanics | Tier 4 - Good Rigor | `6.5–8.5/10` (cap ≤8.75) | `9.0/10` | `2/2` | **FAIL** |
| `PY15` | P1-Electromagnetism | Tier 4 - Good Rigor | `9.5–13.0/15` (cap ≤13.5) | `11.51/15` | `1/2` | **PASS** |
| `PY16` | P2-Electronics | Tier 4 - Good Rigor | `13.0–17.0/20` (cap ≤17.5) | `15.75/20` | `2/2` | **PASS** |
| `PY17` | P1-EMWaves | Tier 5 - Topper Complete Rigor | `8.0–10.0/10` (cap ≤10.0) | `10.0/10` | `2/2` | **PASS** |
| `PY18` | P1-StatisticalPhysics | Tier 5 - Topper Complete Rigor | `12.5–15.0/15` (cap ≤15.0) | `14.51/15` | `2/2` | **PASS** |
| `PY19` | P2-NuclearPhysics | Tier 5 - Topper Complete Rigor | `16.5–20.0/20` (cap ≤20.0) | `19.0/20` | `2/2` | **PASS** |
| `PY20` | P2-QuantumMechanics | Tier 5 - Topper Complete Rigor | `16.5–20.0/20` (cap ≤20.0) | `19.0/20` | `1/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Fatal Conceptual / Fabricated Law | **17.5%** (n=2) |
| Tier 2 - Omitted Sub-Part | **56.2%** (n=4) |
| Tier 3 - Partial Step-Credit | **66.6%** (n=4) |
| Tier 4 - Good Rigor | **86.4%** (n=4) |
| Tier 5 - Topper Complete Rigor | **96.7%** (n=4) |
