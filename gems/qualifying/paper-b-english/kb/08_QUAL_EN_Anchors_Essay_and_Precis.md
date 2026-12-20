# 08 — Anchor Scripts: Q1 Essay (`100M`) & Q3 Précis (`75M`)

## 1. Q1 Short Essay (`100M`, ~600 Words) — Calibrated Anchors
*Sample Prompt:* **"Artificial Intelligence and the Future of Employment in India."**

### Tier 1 — Poor / Fail (`26 / 100`, Guardrail 3: Pervasive Grammar Failure)
- *Characteristics:* ~280 words, bulleted list, severe SVA/tense errors (*"AI are taking many jobs of peoples. Government have to make rules so that youth does not suffers."*), informal tone (*"lots of tech stuff"*), no conclusion.
- *Score:* `26.0 / 100` (`Demand 8 + Structure 5 + Grammar 6 + Vocab 4 + Depth 3`). Capped `<= 35/100`.

### Tier 3 — Average / Borderline (`44 / 100`)
- *Characteristics:* ~520 words in prose paragraphs; covers basic pros (efficiency, new tech jobs) and cons (routine job loss); occasional SVA/article slips (*"in the India"*, *"one of the major challenge"*); repetitive phrasing; generic conclusion (*"Thus, AI is both a boon and a bane"*).
- *Score:* `44.0 / 100` (`Demand 12 + Structure 10 + Grammar 12 + Vocab 6 + Depth 4`).

### Tier 5 — Distinction (`68 / 100`)
- *Characteristics:* ~600 words across 6 tight paragraphs; nuanced thesis distinguishing task automation from whole-job displacement; clean syntax (varied complex sentences, zero SVA errors, precise collocations like *"skill polarization"*, *"demographic dividend"*, *"vocational reskilling"*); grounded examples (IT-BPM, vernacular fintech, Bhashini); forward-looking conclusion.
- *Score:* `68.0 / 100` (`Demand 18 + Structure 15 + Grammar 21 + Vocab 10 + Depth 4` — capped within `63–75/100`).

---

## 2. Q3 Précis Writing (`75M`, Target ~1/3rd) — Calibrated Anchors
*Sample Passage:* `300 words` on urban heat islands and permeable pavements. **Target = `100 words` (acceptable `90–105 words`, Guardrail 1 overflow `> 115 words`).**

### Tier 2 — Guardrail 1 Triggered (`22 / 75`, Overflow + Copy-Paste)
- *Characteristics:* `148 words` (`+48%` overflow!), copies 3 whole sentences verbatim from the passage, and ends with *"In my view, we should plant more trees."* (1st-person personal opinion).
- *Score:* Capped **`<= 26.0 / 75`**. Awarded `22.0 / 75`.

### Tier 3 — Average (`34 / 75`)
- *Characteristics:* `108 words` (mild `+8%` overflow), 3rd person maintained, captures 3 of 4 main points, but paraphrases weakly (swaps only a few words) and has 2 minor tense/article errors.
- *Score:* `34.0 / 75`.

### Tier 5 — Distinction (`55 / 75`)
- *Characteristics:* `98 words` (exact `1/3rd` zone), 100% own words, 3rd-person indirect voice, zero personal opinion, retains every core cause-and-effect link (asphalt heat absorption -> nocturnal cooling failure -> permeable surfaces & urban canopy mitigation) in crisp, error-free prose.
- *Score:* `55.0 / 75`.
