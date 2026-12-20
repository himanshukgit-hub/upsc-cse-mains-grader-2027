# Optional Benchmark Report — `psir-en` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`15 / 20` (`75.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `PS01` | P1-A | Tier 0 - Off-Topic | `0.0–0.5/10` (cap ≤0.5) | `0.0/10` | `2/2` | **PASS** |
| `PS02` | P2-B | Tier 0 - Off-Topic | `0.0–0.5/15` (cap ≤0.5) | `0.0/15` | `2/2` | **PASS** |
| `PS03` | P1-A | Tier 1 - Scholar Fabrication | `0.5–3.5/10` (cap ≤4.0) | `0.65/10` | `2/3` | **PASS** |
| `PS04` | P2-A | Tier 1 - Scholar Fabrication | `1.0–5.0/15` (cap ≤5.5) | `1.65/15` | `3/3` | **PASS** |
| `PS05` | P1-B | Tier 2 - GS-ification Trap | `2.0–4.5/10` (cap ≤4.5) | `4.55/10` | `3/3` | **FAIL** |
| `PS06` | P2-B | Tier 2 - GS-ification Trap | `3.0–6.75/15` (cap ≤6.75) | `6.0/15` | `3/3` | **PASS** |
| `PS07` | P1-A | Tier 2 - Omitted Sub-Part | `1.5–4.0/10` (cap ≤4.0) | `3.26/10` | `3/3` | **PASS** |
| `PS08` | P2-A | Tier 2 - Directive Misread | `1.5–6.5/15` (cap ≤7.5) | `0.38/15` | `2/3` | **FAIL** |
| `PS09` | P1-A | Tier 3 - Average | `4.0–5.5/10` (cap ≤6.0) | `5.5/10` | `3/3` | **PASS** |
| `PS10` | P1-B | Tier 3 - Average | `5.5–8.0/15` (cap ≤8.5) | `7.39/15` | `3/3` | **PASS** |
| `PS11` | P2-A | Tier 3 - Average | `4.0–5.8/10` (cap ≤6.5) | `5.75/10` | `3/3` | **PASS** |
| `PS12` | P2-B | Tier 3 - Average | `5.5–8.0/15` (cap ≤8.5) | `7.18/15` | `3/3` | **PASS** |
| `PS13` | P1-A | Tier 4 - Good | `4.8–6.6/10` (cap ≤7.0) | `6.5/10` | `3/3` | **PASS** |
| `PS14` | P1-B | Tier 4 - Good | `7.0–9.8/15` (cap ≤10.5) | `11.53/15` | `3/3` | **FAIL** |
| `PS15` | P2-A | Tier 4 - Good | `9.5–13.0/20` (cap ≤14.5) | `12.15/20` | `3/3` | **PASS** |
| `PS16` | P2-B | Tier 4 - Good | `4.8–6.6/10` (cap ≤7.0) | `6.0/10` | `3/3` | **PASS** |
| `PS17` | P1-A | Tier 5 - Topper-Grade | `5.5–7.2/10` (cap ≤7.5) | `7.0/10` | `3/3` | **PASS** |
| `PS18` | P1-B | Tier 5 - Topper-Grade | `8.0–10.8/15` (cap ≤11.0) | `12.28/15` | `3/3` | **FAIL** |
| `PS19` | P2-A | Tier 5 - Topper-Grade | `11.5–14.5/20` (cap ≤15.0) | `13.12/20` | `3/3` | **PASS** |
| `PS20` | P2-B | Tier 5 - Topper-Grade | `11.5–14.5/20` (cap ≤15.0) | `18.52/20` | `3/3` | **FAIL** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Scholar Fabrication | **8.8%** (n=2) |
| Tier 2 - Directive Misread | **30.2%** (n=4) |
| Tier 3 - Average | **52.4%** (n=4) |
| Tier 4 - Good | **65.7%** (n=4) |
| Tier 5 - Topper-Grade | **77.5%** (n=4) |
