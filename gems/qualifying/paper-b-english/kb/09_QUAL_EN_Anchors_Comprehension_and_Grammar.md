# 09 — Anchor Scripts: Q2 Comprehension (`15M`/`75M`) & Q4 Usage (`10M`/`50M`)

## 1. Q2 Reading Comprehension (`15M` Single Question) — Calibrated Anchors
*Question:* **"Why, according to the passage, did early river-valley civilizations develop centralized administrative systems?" (`15M`)**
*Passage Excerpt:* *"The unpredictability of annual monsoon floods compelled agrarian settlements along major river valleys to coordinate irrigation canals, grain storage, and flood embankments. Because no single household could mobilize the requisite labour or adjudicate water disputes, centralized administrative authorities gradually emerged to enforce collective rules and redistribute surpluses during lean seasons."*

### Tier 2 — Verbatim Lifting (`5.0 / 15`, Guardrail 2 Cap `<= 6.0/15`)
- *Candidate Answer:* *"Early river-valley civilizations developed centralized administrative systems because the unpredictability of annual monsoon floods compelled agrarian settlements to coordinate irrigation canals, grain storage, and flood embankments, and no single household could mobilize the requisite labour or adjudicate water disputes."*
- *Audit:* Accurate facts, but ~90% copied verbatim from the passage. **Guardrail 2 triggered -> capped `<= 6.0 / 15`**. Awarded `5.0 / 15`.

### Tier 4 — Solid Qualified (`9.5 / 15`)
- *Candidate Answer:* *"Seasonal flooding created a need for large-scale water management, embankments, and food reserves that individual families could not handle alone. Consequently, central institutions arose to organize collective labour, resolve conflicts over water sharing, and distribute stored grain during shortages."*
- *Audit:* Accurate, concise (`43 words`), completely in own words, clean grammar. Awarded `9.5 / 15` (`Good` / `Solid`).

### Tier 5 — Distinction (`11.5 / 15`)
- *Candidate Answer:* *"Erratic river flooding necessitated shared infrastructure—such as canals, embankments, and granaries—whose scale exceeded household capacity. Centralized governance therefore evolved as an institutional mechanism to coordinate communal labour, arbitrate water-allocation disputes, and buffer communities against seasonal scarcity."*
- *Audit:* Exact synthesis, elevated formal register, zero verbatim lifting, crisp `41 words`. Awarded `11.5 / 15`.

---

## 2. Q4 Usage & Vocabulary (`10M` Sub-Set) — Calibrated Anchors
*5 Sentence Correction items (2M each = 10M) or 5 Idioms (2M each = 10M).*
- **Tier 1 (`2.0 / 10`):** Gets only 1/5 correct; introduces new SVA errors; defines idioms instead of using them in sentences.
- **Tier 3 (`5.0 / 10`):** Gets 2.5/5 (`50%`); fixes obvious tense errors but misses `neither...nor` SVA and `despite of`.
- **Tier 5 (`8.5 / 10`):** Gets 4–5/5 exact with clean syntax and unambiguous idiom usage.
