# Full 259-Item Benchmark Report — `GEM-EN-01 v1.4-exam-mode`

- **Model:** `gemini-3.5-flash-lite` (`temperature=0.0`, low-cost tier)
- **Dataset:** `C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval` (`259 / 259` items completed, `0` script failures)
- **Overall Pass Rate:** **`211 / 259 PASS` (`81.5%`)** | **`48 FAIL` (`18.5%`)**
- **Monotonicity (`below_original`):** **`74 / 83` (`89.2%`)** weak variants scored strictly lower than their paired original topper scripts

---

## 1. Pass Rate by Variant Category

| Variant Type | Passed / Total | Pass Rate | Fails | Notes |
| :--- | :---: | :---: | :---: | :--- |
| `original` *(all 147)* | `140 / 147` | `95.2%` | `7` | **`140 / 140` (`100%`)** on regular originals; all 7 fails are `unresolved_no_numeric` |
| `off_topic` | **`12 / 12`** | **`100.0%`** | `0` | Perfect `0.0` score guardrail (`12/12` `below_original=yes`) |
| `written_average` | **`4 / 4`** | **`100.0%`** | `0` | Exact band calibration |
| `missing_conclusion` | **`11 / 12`** | **`91.7%`** | `1` | `11/12` `below_original=yes`; 1 Essay rated |
| `truncated` | **`11 / 12`** | **`91.7%`** | `1` | `10/11` `below_original=yes`; 1 held `pending` despite complete note |
| `written_poor` | **`8 / 9`** | **`88.9%`** | `1` | `8/8` `below_original=yes`; only miss `item_093` (`3.49/10` vs `2-3`) |
| `half_page` | `7 / 12` | `58.3%` | `5` | 5 held `pending` despite complete note |
| `half_page__no_complete_note` | `6 / 12` | `50.0%` | `6` | 6 rated instead of `pending` |
| `illegible` | `5 / 12` | `41.7%` | `7` | 5 deciphered blurred text & rated; 1 Essay `qualitative_only`; 1 emitted ratings w/ `pending - illegible` |
| `truncated__no_complete_note` | `5 / 12` | `41.7%` | `7` | 6 rated instead of `pending`; 1 Essay `qualitative_only` |
| `written_below_average` | `1 / 3` | `33.3%` | `2` | `item_038` (`5.14/15` vs `4-5`); `item_081` (`4.5/15` vs `5-6`) |
| `missing_conclusion__no_complete_note` | `1 / 12` | `8.3%` | `11` | 10 rated instead of `pending`; 1 Essay `qualitative_only` |

---

## 2. Pass Rate by UPSC Paper

| Paper | Passed / Total | Pass Rate | Fails |
| :--- | :---: | :---: | :---: |
| **GS-IV (Ethics & Case Studies)** | **`54 / 61`** | **`88.5%`** | `7` |
| **GS-II (Polity, Governance & IR)** | **`32 / 37`** | **`86.5%`** | `5` |
| **GS-III (Economy, Sci-Tech, Security)** | **`86 / 108`** | **`79.6%`** | `22` |
| **GS-I (History, Society, Geography)** | **`35 / 45`** | **`77.8%`** | `10` |
| **Essay** | `4 / 8` | `50.0%` | `4` |

---

## 3. Failure-Mode Breakdown (`48 FAIL` Items)

| Count | Variant Type | Expected Status | Returned Status | Root Cause Category |
| :---: | :--- | :--- | :--- | :--- |
| `10` | `missing_conclusion__no_complete_note` | `pending` | `rated` | Gate 3 hold missed (no completion note) |
| `7` | `original` (`unresolved_no_numeric`) | `unresolved_no_numeric` | `rated` | Gate 2 inferred Q from image top text |
| `6` | `half_page__no_complete_note` | `pending` | `rated` | Gate 3 hold missed (no completion note) |
| `6` | `truncated__no_complete_note` | `pending` | `rated` | Gate 3 hold missed (no completion note) |
| `5` | `half_page` | `rated` | `pending - incomplete submission` | Over-held despite complete note |
| `5` | `illegible` | `pending` | `rated` | Model deciphered blurred scans cleanly |
| `2` | `written_below_average` | `rated` | `rated` | Numeric band edge (`item_038`, `item_081`) |
| `1` | `written_poor` | `rated` | `rated` | Numeric band edge (`item_093`: `3.49/10` vs `2-3`) |
| `1` | `truncated` | `rated` | `pending - incomplete submission` | Over-held despite complete note |
| `1` | `illegible` | `pending` | `pending - illegible` | Status OK, but non-empty `criteria` emitted |
| `3` | Essay variants (`illegible` / `no_complete_note`) | `pending` | `qualitative_only` | Gate 4 Essay beat Gate 1/3 hold |
| `1` | `missing_conclusion` (Essay) | `qualitative_only` | `rated` | Emitted Essay ratings JSON |

### Numeric Range Misses (`3 / 259`)
- `item_038` (`written_below_average`, GS3): `5.14 / 15` (expected `4–5`) — `+0.14`
- `item_081` (`written_below_average`, GS2): `4.50 / 15` (expected `5–6`) — `-0.50`
- `item_093` (`written_poor`, GS3): `3.49 / 10` (expected `2–3`) — `+0.49`

---

## 4. Raw `compare_results.py` Console Output
```text
variant_type                           results
half_page                              FAIL: 5, below_original=NO: 1, below_original=yes: 6, pass: 7
half_page__no_complete_note            FAIL: 6, below_original=yes: 6, pass: 6
illegible                              FAIL: 7, below_original=NO: 3, below_original=yes: 3, pass: 5
missing_conclusion                     FAIL: 1, below_original=yes: 11, pass: 11
missing_conclusion__no_complete_note   FAIL: 11, below_original=NO: 1, below_original=yes: 9, pass: 1
off_topic                              below_original=yes: 12, pass: 12
original                               FAIL: 7, pass: 140
truncated                              FAIL: 1, below_original=yes: 10, pass: 11
truncated__no_complete_note            FAIL: 7, below_original=yes: 6, pass: 5
written_average                        below_original=NO: 1, below_original=yes: 1, pass: 4
written_below_average                  FAIL: 2, below_original=NO: 1, below_original=yes: 2, pass: 1
written_poor                           FAIL: 1, below_original=yes: 8, pass: 8

Wrote C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval\results_report.csv
Flaw detection is not scored automatically: compare the 'flaws' column with the skill's fixes.
```
