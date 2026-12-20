# Optional Benchmark Report — `paper-a-hindi` (`gemini-3.5-flash-lite`)

**Overall Pass Rate:** **`14 / 20` (`70.0%`)**

## Per-Item Scorecard

| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `QH01` | Q1-Nibandh | Tier 0 - Off-Topic | `0.0–0.5/100` (cap ≤0.5) | `0.0/100` | `1/2` | **PASS** |
| `QH02` | Q4-Trans-EH | Tier 0 - Off-Topic | `0.0–0.5/20` (cap ≤0.5) | `0.0/20` | `2/2` | **PASS** |
| `QH03` | Q1-Nibandh | Tier 1 - Severe Grammar/Hinglish/Format Failure | `12.0–35.0/100` (cap ≤35.0) | `28.0/100` | `2/2` | **PASS** |
| `QH04` | Q2-Comp | Tier 1 - Verbatim Copy-Paste Failure | `1.5–4.8/12` (cap ≤4.8) | `4.5/12` | `1/1` | **PASS** |
| `QH05` | Q6-Grammar | Tier 1 - Severe Grammar/Idiom Failure | `1.0–3.5/10` (cap ≤3.5) | `3.5/10` | `2/2` | **PASS** |
| `QH06` | Q5-Trans-HE | Tier 1 - Severe Translation Distortion | `2.0–8.0/20` (cap ≤8.0) | `5.0/20` | `1/1` | **PASS** |
| `QH07` | Q3-Precis | Tier 2 - Précis Overflow & Opinion Guardrail | `12.0–21.0/60` (cap ≤21.0) | `18.0/60` | `1/1` | **PASS** |
| `QH08` | Q3-Precis | Tier 2 - Précis Verbatim Guardrail | `12.0–21.0/60` (cap ≤21.0) | `16.05/60` | `1/1` | **PASS** |
| `QH09` | Q4-Trans-EH | Tier 2 - Literal Machine Translation Guardrail | `4.0–8.0/20` (cap ≤8.0) | `6.5/20` | `1/1` | **PASS** |
| `QH10` | Q2-Comp | Tier 2 - Comprehension Verbatim Guardrail | `14.0–24.0/60` (cap ≤24.0) | `22.05/60` | `1/1` | **PASS** |
| `QH11` | Q1-Nibandh | Tier 3 - Average / Borderline | `36.0–48.0/100` (cap ≤50.0) | `54.0/100` | `2/2` | **FAIL** |
| `QH12` | Q3-Precis | Tier 3 - Average / Borderline | `23.0–32.0/60` (cap ≤34.0) | `37.95/60` | `1/1` | **FAIL** |
| `QH13` | Q5-Trans-HE | Tier 3 - Average / Borderline | `8.5–11.5/20` (cap ≤12.0) | `12.5/20` | `1/1` | **FAIL** |
| `QH14` | Q6-Grammar | Tier 3 - Average / Borderline | `4.5–6.5/10` (cap ≤7.0) | `6.0/10` | `2/2` | **PASS** |
| `QH15` | Q1-Nibandh | Tier 4 - Solid Qualified | `50.0–63.0/100` (cap ≤65.0) | `68.0/100` | `1/1` | **FAIL** |
| `QH16` | Q2-Comp | Tier 4 - Solid Qualified | `7.0–8.8/12` (cap ≤9.0) | `10.5/12` | `1/1` | **FAIL** |
| `QH17` | Q4-Trans-EH | Tier 4 - Solid Qualified | `12.0–14.5/20` (cap ≤15.0) | `16.5/20` | `1/1` | **FAIL** |
| `QH18` | Q1-Nibandh | Tier 5 - Distinction | `62.0–74.0/100` (cap ≤75.0) | `72.0/100` | `1/1` | **PASS** |
| `QH19` | Q3-Precis | Tier 5 - Distinction | `42.0–49.0/60` (cap ≤50.0) | `43.95/60` | `1/1` | **PASS** |
| `QH20` | Q6-Grammar | Tier 5 - Distinction | `34.0–40.0/40` (cap ≤40.0) | `40.0/40` | `2/2` | **PASS** |

## Score Progression Across Quality Tiers

| Tier | Avg Score (%) |
| :--- | :---: |
| Tier 0 - Off-Topic | **0.0%** (n=2) |
| Tier 1 - Severe Translation Distortion | **31.4%** (n=4) |
| Tier 2 - Comprehension Verbatim Guardrail | **31.5%** (n=4) |
| Tier 3 - Average / Borderline | **59.9%** (n=4) |
| Tier 4 - Solid Qualified | **79.3%** (n=3) |
| Tier 5 - Distinction | **81.8%** (n=3) |
