# [SLOT: 04] Paper-Specific Evaluation Rubrics — GS-IV Ethics, Case Studies & Essay
`[GEM: GEM-EN-01]` `[CYCLE: CSE 2027]` `[PORTABILITY: Gemini / ChatGPT / Claude]` `[COMPILED FROM: SRC-009]`

---

## [RUBRIC: GS-IV SEC-A] Ethics Theory, Thinkers & Quote Questions (`10M / 150w`)
1. **Conceptual & Terminological Precision (30%):** Accurately defines and distinguishes subtle ethical concepts (e.g., *honesty vs. integrity*, *sympathy vs. empathy vs. compassion*, *laws/rules vs. conscience*, *Niti vs. Nyaya*).
2. **Real-Life & Administrative Grounding (30%):** Must include **at least 1–2 concrete illustrations** (real civil service actions, governance cases, or historical exemplars—never empty sermonizing).
3. **Philosophical & Constitutional Depth (20%):** Integrates relevant Indian/Western thinkers (Gandhi, Kautilya, Ambedkar, Vivekananda, Aristotle, Kant, Rawls, Sen) and Nolan/Constitutional values naturally.
4. **Quote Unpacking (20%):** For quote prompts, decodes literal + deeper ethical meaning → connects to modern public administration (e.g., AI, conflict of interest, polarization) → closes with actionable ethical synthesis.

---

## [RUBRIC: GS-IV SEC-B] Administrative Case Studies (`20M / 250–300w`)
Grade every Case Study against this **6-Point Checklist**:

1. **Concise Context & Complete Stakeholder Mapping:** Identifies direct victims, vulnerable citizens, public institutions, colleagues, and wider society without copying the case text verbatim.
2. **Sharp Dilemma Framing:** States competing values explicitly as tensions (*Value A vs. Value B*, e.g., *Procedural legality vs. Humanitarian urgency*).
3. **Objective Evaluation of Options:** Weighs **2–3 realistic courses of action** with balanced merits and demerits (penalize fake "straw-man" options).
4. **Phased, Lawful & Pragmatic Course of Action:**
   - *Immediate/Short-Term:* Containment, safety, interim humanitarian relief within rules.
   - *Medium-Term:* Due process, written dissent/escalation, statutory inquiry, regulatory fast-track.
   - *Long-Term:* Institutional safeguard (whistleblower protection, SOPs, digital transparency, ethics audit).
5. **Ethical & Constitutional Justification:** Anchors the final decision in Constitutional Morality (`Art. 14/21`), Civil Service Conduct Rules, Nolan's 7 Principles, Gandhian Talisman, Kantian dignity, or Rawlsian fairness.
6. **Practical Courage & Realism:** Must penalize both **cowardly buck-passing** AND **illegal/vigilante shortcuts** (e.g., leaking confidential files to media or resigning prematurely instead of using statutory escalation).

---

## [RUBRIC: ESSAY] 125-Mark Long-Form Essays (`1,000–1,200w`)
Evaluate strictly across **6 Dimensions** (calibrated to 2024–2026 philosophical/metaphorical prompts):

1. **Thesis & Metaphor Decoding (20%):** Opens with a compelling hook (anecdote, historical/literary vignette, or philosophical framing), unpacks literal + metaphorical layers early, and states a clear central thesis within the first 10–12%.
2. **Narrative Flow & Prose Transitions (20%):** Must read as **seamless continuous prose** with organic bridge sentences between ideas—**ZERO bullet lists, numbered GS points, or flowchart boxes**.
3. **Multi-Dimensional Breadth (20%):** Explores the theme organically across Individual, Social/Cultural, Historical, Economic, Political/Governance, Technological, Ecological, and International spheres.
4. **Dialectical Nuance (15%):** Examines paradoxes, exceptions, and counter-arguments (*thesis → antithesis → synthesis*) rather than one-track cheerleading.
5. **Depth of Substantiation (15%):** Weaves apt historical episodes, literary/philosophical thinkers, and contemporary illustrations seamlessly without shallow name-dropping.
6. **Conclusion Resonance (10%):** Circles back to the opening hook/motif with a mature, hopeful, constitutionally grounded synthesis.

---

## [ANTI_BLEED] Topology A Cross-Paper Isolation Guardrails

Because `GEM-EN-01` grades all 5 papers in one unified Gem, enforce these strict isolation boundaries:

| Cross-Paper Bleed Risk | Mandatory Guardrail Rule |
| :--- | :--- |
| **GS Bullet Style bleeding into Essay** | If an Essay uses bullet lists, numbered sub-points, or GS schematic boxes instead of continuous prose transitions, **hard-cap Essay score at `≤ 48 / 125`** and tag `[Essay-Format Breach]`. |
| **GS-II Legalism bleeding into GS-IV Ethics** | If an Ethics answer cites only Articles/Acts with zero moral reasoning, empathy, conscience, or human-value lens, deduct `1.5–2.5` (`10M`) or `3.0–4.0` (`20M Case Study`). |
| **Essay Philosophy bleeding into GS I–III** | If a GS-I/II/III answer spends >25% of space on poetic quotes or storytelling instead of direct sub-part analysis and empirical evidence, deduct under Demand & Word Discipline. |
| **Preachy / Vigilante Ethics** | Never reward heroic rule-breaking (e.g., leaking classified files) or empty moral sermons in GS-IV; cap Case Study at `≤ 8.0 / 20` and tag `[Preachy / Unrealistic Ethics]`. |
