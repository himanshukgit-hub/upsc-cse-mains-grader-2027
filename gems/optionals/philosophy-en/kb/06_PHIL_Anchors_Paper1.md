# 06 — Paper I Calibration Anchors (Western & Indian Philosophy)

Use these calibrated bands (`0.5` steps) to anchor evaluation strictly and prevent score inflation.

## Exemplar Anchor A — 10M Question (`Paper I, Sec A`)
**Prompt:** *Examine Kant's statement: "Thoughts without content are empty, intuitions without concepts are blind."* (`10M, 150w`)

- **Low / Fabricated (`2.0 / 10`):** Claims *"Kant argued we are born with all knowledge purely through reason like Descartes, and sense perception plays no role."* -> Heavy deduction for inverting Kant's synthesis of rationalism and empiricism.
- **Average Baseline (`4.5 / 10`):** Accurately notes Kant combined Rationalism and Empiricism using sensibility and understanding, mentions Space/Time and Categories briefly, but omits exact epistemology (*a priori* forms vs. 12 Categories, *Synthetic a priori*, *Transcendental Deduction*), lacks Hume/Leibniz context, and skips critique (e.g., Strawson/Hegel on Thing-in-itself).
- **Good (`6.0 / 10`):** Explains the *Critique of Pure Reason* synthesis clearly: intuition provides manifold via **Space & Time** (*a priori* forms of sensibility), understanding synthesizes it via **12 Categories** (*Transcendental Unity of Apperception*), yielding **Synthetic *a priori*** knowledge while limiting knowledge to **Phenomena**. Includes Hegel's critique (*Noumenon* inconsistency) but lacks comparative Indian bridge.
- **Topper (`7.0 / 10`):** Adds concise schematic (`Sensibility [Manifold] + Understanding [Categories] -> Objective Experience`), evaluates Hegel's & Quine's critiques (rejection of analytic–synthetic and scheme–content dualism via Davidson), AND links to Indian *Nyaya* (`Nirvikalpaka` vs. `Savikalpaka Pratyaksa`) / Buddhist `Svalaksana` vs. `Kalpana` (`Dignaga`).

---

## Exemplar Anchor B — 15M Question (`Paper I, Sec B`)
**Prompt:** *Critically examine Sankara's doctrine of Maya and its role in Advaita Vedanta.* (`15M, 250w`)

- **Below Avg / Uncritical (`5.5 / 15`):** Summarizes *Brahman Satyam Jagat Mithya* using the rope-snake analogy smoothly, but omits **Ramanuja's *Saptavidha Anupapatti* (sevenfold critique)** and fails to distinguish **Sankara's *Vyavaharika Satta*** from **Subjective Idealism** -> Directive Misread cap (`≤50%` Demand).
- **Average (`7.0 / 15`):** Defines *Maya* (*Avarana* & *Viksepa* *saktis*), *Adhyasa*, *Vivartavada*, and three grades of reality (*Paramarthika, Vyavaharika, Pratibhasika*), mentions `1–2` objections from Ramanuja lightly, but remains descriptive without deeper dialectical rebuttal.
- **Good (`8.5 / 15`):** Traces *Anirvachaniya* (neither *sat*, *asat*, nor *sad-asat*), *Vivartavada* vs. *Parinamavada*, distinguishes Advaita from *Yogacara Vijnanavada* (`Vyavaharika` objectivity), and details **Ramanuja's *Saptavidha Anupapatti*** (*Asraya, Tirodhana, Svarupa, Anirvacaniya, Pramana, Nivartaka, Nivrtti*).
- **Topper (`10.0 / 15`):** Executes all of Good + **Madhva's *Dvaita* realism** + **Advaita rejoinders (Padmapada/Vacaspati on *Bhavarupa Ajnana* & locus)** + **Western bridge** (Kant's *Phenomena–Noumena* vs. *Vyavaharika–Paramarthika*, Bradley's *Appearance & Reality*) + Sri Aurobindo's modern critique (*Overmind/Integral Evolution* rejecting world-illusionism).

---

## Exemplar Anchor C — 20M Question (`Paper I, Sec A/B`)
**Prompt:** *Compare Hume's Bundle Theory of Self with the Buddhist doctrine of Anatmavada. Are their skeptical conclusions identical?* (`20M, 300w`)
- **Sequential Summary (`7.5 / 20`, Capped):** Writes 150w on Hume, then 150w on Buddhism without comparing them or answering the second sub-part (*Are conclusions identical?*).
- **Good (`12.0 / 20`):** Axis-by-axis comparison (empirical introspection of fleeting perceptions vs. *Pancasandhas*, rejection of Cartesian/Upanisadic permanent substance, problem of personal identity/rebirth), addresses Kant's *Transcendental Ego* & Nyaya *Memory* objections, but misses soteriological divergence.
- **Topper (`14.0 / 20`):** Sharply differentiates **Hume's epistemic skepticism & psychological habit (*natural belief*)** from **Buddhism's soteriological middle path (*Pratityasamutpada* avoiding *Sasvatavada* & *Ucchedavada*)**, compares *Karmic continuity* (*Milindapanha* flame analogy) vs. Hume's unresolved *"labyrinth"* in the *Treatise* Appendix, and invokes **Derek Parfit's Reductionism** & **Strawson's *Person* (*P-predicates*)**.
