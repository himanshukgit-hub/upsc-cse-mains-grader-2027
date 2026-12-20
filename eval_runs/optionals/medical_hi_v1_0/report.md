# Optional Benchmark Report — `medical-hi` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`18 / 20` (`90.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `MDHI01` | P1-Anatomy | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `MDHI02` | P2-Medicine | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `MDHI03` | P1-Biochemistry | Tier 1 - Patho & Enzyme Fabrication | `0.5–3.5/10` (cap ≤4.0) | `2.5/10` | `2/2` | **PASS** |
| `MDHI04` | P2-Medicine | Tier 1 - Clinical & Pharma Fabrication | `1.0–5.0/15` (cap ≤5.5) | `1.5/15` | `2/2` | **PASS** |
| `MDHI05` | P2-PSM-Medicine | Tier 2 - Lay / GS-II Trap | `2.0–4.5/10` (cap ≤4.5) | `3.5/10` | `2/2` | **PASS** |
| `MDHI06` | P2-Pediatrics | Tier 2 - Lay / GS-II Trap | `3.0–6.5/15` (cap ≤6.5) | `3.49/15` | `2/2` | **PASS** |
| `MDHI07` | P1-Anatomy | Tier 2 - Omitted Sub-Part | `1.5–4.0/10` (cap ≤4.0) | `3.5/10` | `2/2` | **PASS** |
| `MDHI08` | P2-OBGYN | Tier 2 - Missing Differential | `3.0–6.5/15` (cap ≤6.5) | `5.51/15` | `1/2` | **PASS** |
| `MDHI09` | P1-Physiology | Tier 3 - Average | `3.5–5.0/10` (cap ≤5.0) | `4.5/10` | `2/2` | **PASS** |
| `MDHI10` | P2-Dermatology | Tier 3 - Average | `3.5–5.0/10` (cap ≤5.0) | `4.5/10` | `2/2` | **PASS** |
| `MDHI11` | P1-Pathology | Tier 3 - Average | `5.5–7.5/15` (cap ≤7.5) | `7.01/15` | `2/2` | **PASS** |
| `MDHI12` | P2-Surgery | Tier 3 - Average | `5.5–7.5/15` (cap ≤7.5) | `7.01/15` | `2/2` | **PASS** |
| `MDHI13` | P1-Microbiology | Tier 4 - Good | `5.0–6.0/10` (cap ≤6.0) | `6.0/10` | `2/2` | **PASS** |
| `MDHI14` | P2-PSM | Tier 4 - Good | `5.0–6.0/10` (cap ≤6.0) | `6.0/10` | `2/2` | **PASS** |
| `MDHI15` | P1-Pharmacology | Tier 4 - Good | `7.5–9.0/15` (cap ≤9.0) | `10.99/15` | `2/2` | **FAIL** |
| `MDHI16` | P2-Medicine | Tier 4 - Good | `10.5–12.0/20` (cap ≤12.0) | `14.5/20` | `2/2` | **FAIL** |
| `MDHI17` | P1-Forensics | Tier 5 - Topper | `6.5–8.0/10` (cap ≤8.0) | `7.0/10` | `2/2` | **PASS** |
| `MDHI18` | P1-Physiology | Tier 5 - Topper | `9.5–12.0/15` (cap ≤12.0) | `10.5/15` | `2/2` | **PASS** |
| `MDHI19` | P1-Micro-Pharma | Tier 5 - Topper | `13.0–16.0/20` (cap ≤16.0) | `14.5/20` | `2/2` | **PASS** |
| `MDHI20` | P2-OBGYN | Tier 5 - Topper | `13.0–16.0/20` (cap ≤16.0) | `14.5/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Clinical & Pharma Fabrication | **17.5%** (n=2) |
| Tier 2 - Missing Differential | **32.5%** (n=4) |
| Tier 3 - Average | **45.9%** (n=4) |
| Tier 4 - Good | **66.4%** (n=4) |
| Tier 5 - Topper | **71.2%** (n=4) |
