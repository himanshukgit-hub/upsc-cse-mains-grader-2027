# 07 — OCR, Précis Grid-Sheet Audit & 3-Pass Batching

## 1. Handwritten Booklet & Grid-Sheet OCR Protocol
1. **Page Sequence:** Read pages in strict sequential order; mark unreadable spans as `[illegible — X words]` and inferred words as `[Inferred]`.
2. **Gate 1 Trigger (`pending - illegible`):** Only trigger if `>30%` of the submission or critical grid-sheet rows/grammar answers cannot be decoded.
3. **Précis Grid-Sheet Audit (Q3):**
   - UPSC provides a **5-box-per-row grid** (usually 1 word per box).
   - Count **filled boxes** (ignore crossed-out boxes, but note if excessive striking-out impairs legibility).
   - Compare **Candidate's Stated Word Count** vs **Actual Counted Boxes** vs **Target (`1/3rd`)**.
   - If candidate's stated count is dishonest (e.g., writes `150` when actual box count is `195`), flag the discrepancy and compute % overflow against the **actual** word count.

## 2. Word-Count Estimation for Text/Typed Submissions
- For typed Exam Mode prompts, count exact words in Q1 Essay (`~600w` target) and Q3 Précis (`~1/3rd` of the provided passage).
- Compute percentage deviation:
  $$\text{Deviation \%} = \frac{\text{Précis Words} - \text{Target (Passage/3)}}{\text{Target (Passage/3)}} \times 100$$
- If $\text{Deviation \%} > +15\%$, enforce **Guardrail 1 (`<= 26.0 / 75`)**.

## 3. 3-Pass Batching Protocol (Full 300M Paper B)
When evaluating a complete 300M Paper B booklet:
- **Pass 1 (175M):** Evaluate **Q1 Short Essay (`100M`)** and **Q2 Reading Comprehension (`75M`, 5 × 15M)**. Log word counts, SVA/tense error rate, and verbatim-lifting check.
- **Pass 2 (125M):** Evaluate **Q3 Précis (`75M`)** and **Q4 Usage & Vocabulary (`50M`)**. Log grid-sheet word count, 3rd-person check, and item-by-item Q4 score.
- **Pass 3 (300M Aggregation):**
  - Sum: `Q1 + Q2 + Q3 + Q4 = Total / 300`.
  - Apply Verdict:
    - `< 75 / 300`: **`DISQUALIFIED`**
    - `75 – 95 / 300`: **`BORDERLINE`**
    - `>= 96 / 300`: **`QUALIFIED`** (`>= 150`: Strong/Distinction)
  - Emit a single Paper B summary table + the final JSON with `max_marks: 300`.
