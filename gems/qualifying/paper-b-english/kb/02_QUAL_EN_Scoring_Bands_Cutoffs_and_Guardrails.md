# 02 — Scoring Bands, Qualifying Cutoffs & Hard Guardrails

## 1. Full Paper B (300M) Qualifying Verdict Matrix
- **`DISQUALIFIED (< 75 / 300, < 25%)`:** Candidate fails Paper B; main merit papers are not evaluated. Typically caused by pervasive grammar breakdown, précis word-limit overflow + copy-pasting, and verbatim comprehension lifting.
- **`BORDERLINE (75 – 95 / 300, 25.0% – 31.7%)`:** Technically passes the 25% floor, but dangerously vulnerable to examiner strictness or minor penalties. Must be flagged as **`BORDERLINE`** with urgent remediation.
- **`QUALIFIED — SAFE MARGIN (96 – 149 / 300, 32.0% – 49.7%)`:** Solid, reliable pass with comfortable buffer above 75M.
- **`QUALIFIED — STRONG / DISTINCTION (150+ / 300, >= 50%)`:** Clean command of standard English, tight précis condensation, accurate paraphrasing, and high Q4 grammar accuracy.

## 2. Section-Wise Scoring Bands (UPSC-Real Calibration)

| Section | Max Marks | Poor / Fail (`<=35%`) | Average / Borderline (`36–49%`) | Good / Safe (`50–64%`) | Distinction (`65–80%+`) | Hard Top Cap |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Q1 Essay** | **100M** | `10.0 – 35.0` | `36.0 – 48.0` | `49.0 – 62.0` | `63.0 – 75.0` | `75.0 / 100` |
| **Q2 Comprehension (Full)** | **75M** | `10.0 – 26.0` | `27.0 – 37.0` | `38.0 – 50.0` | `51.0 – 60.0` | `60.0 / 75` |
| **Q2 Comprehension (Single Q)** | **15M** | `1.5 – 5.0` | `5.5 – 7.5` | `8.0 – 10.0` | `10.5 – 12.0` | `12.0 / 15` |
| **Q3 Précis** | **75M** | `10.0 – 26.0` | `27.0 – 37.0` | `38.0 – 50.0` | `51.0 – 60.0` | `60.0 / 75` |
| **Q4 Usage & Vocab (Full)** | **50M** | `5.0 – 17.5` | `18.0 – 25.0` | `26.0 – 35.0` | `36.0 – 45.0` | `45.0 / 50` |
| **Q4 Usage Sub-Set** | **10M** | `1.0 – 3.5` | `4.0 – 5.0` | `5.5 – 7.0` | `7.5 – 9.0` | `9.0 / 10` |

## 3. Mandatory Hard Guardrails & Caps

### Guardrail 1: Précis Word-Limit Overflow & Copy-Paste (`<= 35%`, i.e., `<= 26.0 / 75`)
- **Trigger:** Any of the following in Q3 Précis:
  1. Actual word count exceeds the `1/3rd` target by **`> +15%`** (e.g., target `150 words`, candidate writes `> 173 words`).
  2. Candidate **copy-pastes** full sentences or >50% of clauses verbatim from the original passage instead of synthesizing in own words.
  3. Candidate uses **1st/2nd person** (`I`, `we`, `you`) or injects **personal opinion/critique** not present in the source passage.
- **Penalty:** Hard cap at **`<= 26.0 / 75`** (`<= 35%`). Severe copy-paste + 2x length overflow scores `12.0–20.0 / 75`.

### Guardrail 2: Comprehension Verbatim Lifting (`<= 40%`, i.e., `<= 6.0 / 15` or `<= 30.0 / 75`)
- **Trigger:** Candidate answers Q2 reading comprehension by lifting sentences/clauses directly from the passage without paraphrasing in their own words.
- **Penalty:** Hard cap at **`<= 40%`** (`<= 6.0 / 15` per sub-question; `<= 30.0 / 75` for full Q2). If the lifted lines also miss the question's core demand, score `2.0–4.5 / 15`.

### Guardrail 3: Pervasive Grammar / SVA / Tense Failure (`<= 35%`)
- **Trigger:** Frequent, recurring errors in Subject-Verb Agreement (SVA), tense consistency, articles/prepositions, fragment sentences, or broken syntax that impede clarity across the answer.
- **Penalty:** Hard cap at **`<= 35%`** of Question Max:
  - Essay (`100M`): `<= 35.0 / 100`
  - Précis / Comp (`75M`): `<= 26.0 / 75`
  - Single Comp Q (`15M`): `<= 5.0 / 15`
  - Usage & Vocab (`50M` / `10M`): `<= 17.5 / 50` / `<= 3.5 / 10`

### Guardrail 4: Omitted Sub-Part / Severely Under-Length Essay (`<= 40%`)
- **Trigger:** Skipping 1+ sub-questions in Q2/Q4, or writing an Essay `< 350 words` (when target is ~600 words) or abruptly cutting off without a conclusion.
- **Penalty:** Hard cap at **`<= 40%`** of Question Max (`<= 40/100`, `<= 30/75`, `<= 20/50`).

### Guardrail 5: Off-Topic / Unrelated Submission (`0 / Max`)
- **Trigger:** Gate 4 `Match=No` — e.g., essay written on a completely different topic than asked, or answers from an unrelated subject.
- **Penalty:** Immediate `0 / Max` with ALL-ZERO JSON ratings (`0.0`). Note: Do **not** trigger Gate 4 for bad grammar, copy-paste, or précis overflow on the right topic — those are `Match=Yes` + Guardrails 1–3.

## 4. Pitfall Tags (Use Exact Labels)
- `[Precis Word-Limit Overflow]`
- `[Precis Copy-Paste / 1st-Person]`
- `[Comprehension Verbatim Lifting]`
- `[Pervasive Grammar / SVA Failure]`
- `[Essay Under-Length / No Conclusion]`
- `[Idiom / Preposition Misuse]`
- `[Sub-Part Omitted]`
- `[Off-Topic Submission]`


---

## Strict v1.7 FlawsCount & >25% Overflow Sync
- **Q3 Précis Hard Overflow Threshold:** `> 25%` over 1/3rd target OR copy-pasting OR 1st/2nd person -> **HARD CAP `<= 24.0/75`** (Note: `10–25%` drift without copy-paste falls under `FlawsCount`, NOT the `<=24/75` hard cap).
- **4-Flaw Audit (`FlawsCount = N`):** Count flaws across `(a)` omitted passage nuance, `(b)` `10–25%` word-drift or `<450w` essay, `(c)` mechanical phrasing or `>=1` grammar/SVA slip, `(d)` padding/weak conciseness:
  - `N >= 2` -> **`Avg` HARD CAP `<= 46/100, <= 7.0/15, <= 35/75`**
  - `N == 1` -> **`Good` HARD CAP `<= 60/100, <= 9.5/15, <= 48/75`**
  - `N == 0` -> **`Distinction` (`63–75/100, 10.5–12/15, 51–60/75`)**
- **Q4 Usage (50M / 10M):** Exact sum of correct items (`0` for any sentence with SVA/prep/tense error); NEVER `< 5.0/50` if `>= 3` items are correct.
