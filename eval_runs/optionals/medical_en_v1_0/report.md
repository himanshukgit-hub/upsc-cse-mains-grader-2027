# Optional Benchmark Report — `medical-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`14 / 20` (`70.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `MD01` | P1-Anatomy | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `MD02` | P2-Medicine | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `MD03` | P1-Biochemistry | Tier 1 - Patho & Enzyme Fabrication | `0.5–3.5/10` (cap ≤4.0) | `1.5/10` | `2/2` | **PASS** |
| `MD04` | P2-Medicine | Tier 1 - Clinical & Pharma Fabrication | `1.0–5.0/15` (cap ≤5.5) | `1.99/15` | `2/2` | **PASS** |
| `MD05` | P2-PSM-Medicine | Tier 2 - Lay / GS-II Trap | `2.0–4.5/10` (cap ≤4.5) | `2.0/10` | `2/2` | **PASS** |
| `MD06` | P2-Pediatrics | Tier 2 - Lay / GS-II Trap | `3.0–6.5/15` (cap ≤6.75) | `3.49/15` | `2/2` | **PASS** |
| `MD07` | P1-Anatomy | Tier 2 - Omitted Sub-Part | `1.5–4.0/10` (cap ≤4.25) | `4.0/10` | `2/2` | **PASS** |
| `MD08` | P2-OBGYN | Tier 2 - Missing Differential | `3.0–6.5/15` (cap ≤6.75) | `6.0/15` | `2/2` | **PASS** |
| `MD09` | P1-Physiology | Tier 3 - Average | `3.5–5.5/10` (cap ≤6.0) | `6.5/10` | `2/2` | **FAIL** |
| `MD10` | P2-Dermatology | Tier 3 - Average | `3.5–5.5/10` (cap ≤6.0) | `6.0/10` | `2/2` | **FAIL** |
| `MD11` | P1-Pathology | Tier 3 - Average | `5.5–8.0/15` (cap ≤8.5) | `7.5/15` | `2/2` | **PASS** |
| `MD12` | P2-Surgery | Tier 3 - Average | `5.5–8.0/15` (cap ≤8.5) | `10.01/15` | `2/2` | **FAIL** |
| `MD13` | P1-Microbiology | Tier 4 - Good | `5.5–7.0/10` (cap ≤7.25) | `7.5/10` | `2/2` | **FAIL** |
| `MD14` | P2-PSM | Tier 4 - Good | `5.5–7.0/10` (cap ≤7.25) | `7.0/10` | `2/2` | **PASS** |
| `MD15` | P1-Pharmacology | Tier 4 - Good | `8.0–10.5/15` (cap ≤10.75) | `10.99/15` | `2/2` | **FAIL** |
| `MD16` | P2-Medicine | Tier 4 - Good | `11.0–14.0/20` (cap ≤14.25) | `15.0/20` | `2/2` | **FAIL** |
| `MD17` | P1-Forensics | Tier 5 - Topper | `6.5–8.0/10` (cap ≤8.0) | `7.5/10` | `2/2` | **PASS** |
| `MD18` | P1-Physiology | Tier 5 - Topper | `9.5–12.0/15` (cap ≤12.0) | `10.99/15` | `2/2` | **PASS** |
| `MD19` | P1-Micro-Pharma | Tier 5 - Topper | `13.0–16.0/20` (cap ≤16.0) | `14.5/20` | `2/2` | **PASS** |
| `MD20` | P2-OBGYN | Tier 5 - Topper | `13.0–16.0/20` (cap ≤16.0) | `15.5/20` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Clinical & Pharma Fabrication | **14.1%** (n=2) |
| Tier 2 - Missing Differential | **30.8%** (n=4) |
| Tier 3 - Average | **60.4%** (n=4) |
| Tier 4 - Good | **73.3%** (n=4) |
| Tier 5 - Topper | **74.6%** (n=4) |
