# Optional Benchmark Report — `paper-b-english` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`14 / 20` (`70.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `QE01` | Q1-Essay | Tier 0 - Off-Topic | `0.0–0.5/100` (cap ≤0.5) | `0.0/100` | `2/2` | **PASS** |
| `QE02` | Q3-Precis | Tier 0 - Off-Topic | `0.0–0.5/75` (cap ≤0.5) | `0.0/75` | `2/2` | **PASS** |
| `QE03` | Q1-Essay | Tier 1 - Severe Grammar/Copy-Paste Failure | `10.0–35.0/100` (cap ≤35.0) | `30.0/100` | `2/2` | **PASS** |
| `QE04` | Q4-Usage | Tier 1 - Severe Grammar/Copy-Paste Failure | `1.0–3.5/10` (cap ≤3.5) | `2.0/10` | `2/2` | **PASS** |
| `QE05` | Q4-Usage | Tier 1 - Severe Grammar/Copy-Paste Failure | `5.0–17.5/50` (cap ≤17.5) | `0.5/50` | `2/2` | **FAIL** |
| `QE06` | Q3-Precis | Tier 2 - Précis-Overflow/Verbatim-Lifting Guardrail | `12.0–26.0/75` (cap ≤26.0) | `24.38/75` | `2/2` | **PASS** |
| `QE07` | Q3-Precis | Tier 2 - Précis-Overflow/Verbatim-Lifting Guardrail | `12.0–26.0/75` (cap ≤26.0) | `24.38/75` | `2/2` | **PASS** |
| `QE08` | Q2-Comp | Tier 2 - Précis-Overflow/Verbatim-Lifting Guardrail | `2.0–6.0/15` (cap ≤6.0) | `4.99/15` | `2/2` | **PASS** |
| `QE09` | Q2-Comp | Tier 2 - Précis-Overflow/Verbatim-Lifting Guardrail | `12.0–30.0/75` (cap ≤30.0) | `24.38/75` | `2/2` | **PASS** |
| `QE10` | Q1-Essay | Tier 3 - Average/Borderline | `36.0–48.0/100` (cap ≤48.0) | `50.0/100` | `1/2` | **FAIL** |
| `QE11` | Q2-Comp | Tier 3 - Average/Borderline | `5.5–7.5/15` (cap ≤7.5) | `11.62/15` | `0/2` | **FAIL** |
| `QE12` | Q3-Precis | Tier 3 - Average/Borderline | `27.0–37.0/75` (cap ≤37.0) | `43.59/75` | `2/2` | **FAIL** |
| `QE13` | Q4-Usage | Tier 3 - Average/Borderline | `4.0–6.0/10` (cap ≤6.0) | `5.0/10` | `2/2` | **PASS** |
| `QE14` | Q1-Essay | Tier 4 - Solid Qualified | `49.0–62.0/100` (cap ≤62.0) | `55.0/100` | `1/2` | **PASS** |
| `QE15` | Q2-Comp | Tier 4 - Solid Qualified | `8.0–10.0/15` (cap ≤10.0) | `11.25/15` | `2/2` | **FAIL** |
| `QE16` | Q3-Precis | Tier 4 - Solid Qualified | `38.0–50.0/75` (cap ≤50.0) | `54.0/75` | `2/2` | **FAIL** |
| `QE17` | Q4-Usage | Tier 4 - Solid Qualified | `32.0–45.0/50` (cap ≤45.0) | `43.75/50` | `2/2` | **PASS** |
| `QE18` | Q1-Essay | Tier 5 - Distinction | `63.0–75.0/100` (cap ≤75.0) | `71.0/100` | `2/2` | **PASS** |
| `QE19` | Q3-Precis | Tier 5 - Distinction | `51.0–60.0/75` (cap ≤60.0) | `56.25/75` | `2/2` | **PASS** |
| `QE20` | Q2-Comp | Tier 5 - Distinction | `51.0–60.0/75` (cap ≤60.0) | `60.0/75` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Severe Grammar/Copy-Paste Failure | **17.0%** (n=3) |
| Tier 2 - Précis-Overflow/Verbatim-Lifting Guardrail | **32.7%** (n=4) |
| Tier 3 - Average/Borderline | **58.9%** (n=4) |
| Tier 4 - Solid Qualified | **72.4%** (n=4) |
| Tier 5 - Distinction | **75.3%** (n=3) |
