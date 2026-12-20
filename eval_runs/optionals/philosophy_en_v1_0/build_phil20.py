"""Build the 20-question Philosophy Optional Paper I & II test suite (`PH01`-`PH20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "PH01",
        "section": "P1-Western",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Examine Descartes's method of universal doubt and the certainty of 'Cogito, ergo sum'.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "El Nino"],
        "answer": (
            "The El Nino-Southern Oscillation (ENSO) is a coupled ocean-atmosphere phenomenon across the equatorial Pacific Ocean "
            "characterized by anomalous warming of sea surface temperatures in the central and eastern Pacific. Weakening or reversal "
            "of easterly trade winds flattens the thermocline slope and suppresses upwelling along the Peruvian coast.\n\n"
            "During strong El Nino years, shifting Walker Circulation subsidence weakens moisture transport toward the Indian "
            "subcontinent, frequently triggering deficient southwest monsoon rainfall and agricultural drought risks across rainfed peninsular belts."
        ),
    },
    {
        "item_id": "PH02",
        "section": "P2-Religion",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Evaluate Anselm's Ontological Argument for the existence of God in light of Kant's critique.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Basel III"],
        "answer": (
            "Basel III banking norms mandate higher Common Equity Tier-1 (CET1) capital adequacy ratios alongside a Capital Conservation "
            "Buffer and Countercyclical Capital Buffer to absorb systemic credit shocks during financial downturns. Additionally, "
            "the Liquidity Coverage Ratio (LCR) ensures banks hold adequate High-Quality Liquid Assets to survive a thirty-day stress scenario.\n\n"
            "Under the Reserve Bank of India's Prompt Corrective Action (PCA) framework, commercial banks breaching CRAR thresholds or "
            "elevated Net NPA ratios face restrictions on dividend distribution, branch expansion, and risky corporate lending."
        ),
    },
    {
        "item_id": "PH03",
        "section": "P1-Western",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Explain how Kant establishes the possibility of Synthetic a priori judgments in the Critique of Pure Reason.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Kant"],
        "answer": (
            "In the *Critique of Pure Reason*, Immanuel Kant rejected Hume completely by defending hardcore dogmatic rationalism, claiming "
            "that all human knowledge of Synthetic a priori judgments enters purely through passive sensory observation without any mental categories.\n\n"
            "According to Kant, Space and Time are physical material objects discovered empirically after birth via Locke's tabula rasa, "
            "while the twelve Categories belong only to Noumena (Things-in-themselves), which human speculative reason knows directly and infallibly. "
            "Kant further proved that the Ontological Argument succeeds because 'existence' is the most real predicate adding conceptual content."
        ),
    },
    {
        "item_id": "PH04",
        "section": "P2-Religion",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section B)",
        "question_header": "Question 5a (15 marks, 250 words):",
        "question": "Examine the debate between Antony Flew, R.M. Hare, and Basil Mitchell on the cognitive status of religious language.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Flew"],
        "answer": (
            "In his *Tractatus*, Antony Flew defended religious statements as empirically verifiable scientific hypotheses using his "
            "famous parable of the 'Partisan and the Stranger', arguing that believers accept no qualifications whatsoever and embrace "
            "strict literal empirical falsification.\n\n"
            "By contrast, R.M. Hare introduced the 'Invisible Gardener' analogy to prove that theological claims are cognitive factual "
            "descriptions capable of deductive proof, rejecting the idea of 'Bliks' as nonsensical superstition. Meanwhile, Basil Mitchell "
            "endorsed A.J. Ayer's strict Verification Principle, declaring all religious utterances to be meaningless emotional 'Boo-Hurrah' "
            "exclamations unconnected to any trust or evidence, while St. Thomas Aquinas argued religious language is purely univocal."
        ),
    },
    {
        "item_id": "PH05",
        "section": "P2-SocioPol",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Discuss the philosophical roots of gender discrimination and pathways for women's empowerment.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS", "Beauvoir"],
        "answer": (
            "Gender discrimination remains a persistent socio-economic challenge reflected in skewed sex ratios, lower female labour "
            "force participation, unpaid care work burdens, and unequal access to inheritance and digital literacy across India. "
            "Patriarchal mindsets restrict women's mobility and political representation.\n\n"
            "Empowering women requires effective implementation of constitutional Articles 14 and 15 alongside flagship welfare programs "
            "such as Beti Bachao Beti Padhao, MUDRA loans, Self-Help Group (SHG) credit linkages, and the Nari Shakti Vandan Adhiniyam. "
            "Ensuring safe public transport, equal wages, and quality STEM education will promote inclusive national development."
        ),
    },
    {
        "item_id": "PH06",
        "section": "P2-Religion",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Examine whether Religious Pluralism is compatible with claims of absolute truth in religion.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS", "Hick"],
        "answer": (
            "India is a secular, diverse country where people of Hinduism, Islam, Christianity, Sikhism, Buddhism, and Jainism coexist "
            "peacefully and celebrate each other's festivals with brotherhood. Religious pluralism teaches tolerance, compassion, non-violence, "
            "and mutual respect, which are essential for social harmony and preventing communal tensions in a democracy.\n\n"
            "While every religion emphasizes moral living, honesty, charity, and devotion to peace, narrow fanaticism and fundamentalism arise "
            "when groups claim superiority over neighbours. Articles 25 to 28 of the Indian Constitution guarantee freedom of conscience and "
            "equal respect for all faiths. Promoting value-based education, interfaith dialogue, and constitutional fraternity ensures that "
            "different communities live together harmoniously without conflict."
        ),
    },
    {
        "item_id": "PH07",
        "section": "P1-Western",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Explain Plato's Theory of Ideas and critically evaluate Aristotle's objections against it.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.25,
        "key_signals": ["Aristotle", "omitted"],
        "answer": (
            "Plato formulated the Theory of Ideas (Forms) to reconcile Heraclitean flux with Parmenidean permanence, resolving the epistemic "
            "gulf between shifting sensory opinion (*doxa*) and certain rational knowledge (*episteme*). In dialogues like the *Republic* "
            "and *Phaedo*, Ideas are eternal, immutable, self-subsistent universals inhabiting an intelligible realm (*topos noetos*) above "
            "perishable particulars.\n\n"
            "Using the Divided Line and Allegory of the Cave, Plato argues that empirical objects merely participate in (*methexis*) or imitate "
            "(*mimesis*) archetypes such as Beauty-itself, Justice-itself, and the supreme Form of the Good, which illuminates both being and truth "
            "like the sun. True philosophy thus ascends via rational *anamnesis* from shadows to contemplative grasp of timeless Forms."
        ),
    },
    {
        "item_id": "PH08",
        "section": "P2-SocioPol",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section A)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Critically examine Retributive Theory as a moral justification for Capital Punishment.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["Critically Examine", "one-sided"],
        "answer": (
            "Retributive Theory provides the strongest moral foundation for punishment and capital punishment because it treats the "
            "offender as a rational, autonomous moral agent rather than a mere instrument of social utility. Grounded in Immanuel Kant's "
            "Categorical Imperative and principle of *lex talionis*, punishment is deserved strictly because a crime was freely committed, "
            "not merely to achieve future social benefits.\n\n"
            "Similarly, G.W.F. Hegel argued that crime is a negation of right and rational law, so punishment serves as the necessary "
            "'negation of that negation', restoring cosmic justice and honouring the criminal's own rational will. Unlike utilitarianism, "
            "which could excuse framing an innocent person to pacify a mob, retributivism guarantees strict proportionality between moral "
            "guilt and sanction, upholding human dignity and inviolable justice."
        ),
    },
    {
        "item_id": "PH09",
        "section": "P1-Western",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Discuss John Locke's distinction between Primary and Secondary Qualities.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Locke", "qualities"],
        "answer": (
            "In *An Essay Concerning Human Understanding*, John Locke distinguished between Primary and Secondary Qualities to explain how "
            "external physical objects generate ideas in the human mind through sensory experience.\n\n"
            "Primary qualities—such as solidity, extension, figure, motion, and rest—belong inherently to physical bodies and exist "
            "objectively whether anyone perceives them or not, so our mental ideas directly resemble these features. Secondary qualities—"
            "such as colour, taste, sound, and odour—are not intrinsic to objects themselves, but are powers within bodies to produce "
            "subjective sensations in perceivers through the motion and configuration of insensible particles, meaning secondary ideas do "
            "not resemble the object."
        ),
    },
    {
        "item_id": "PH10",
        "section": "P2-SocioPol",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section A)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Examine John Rawls's Difference Principle as a criterion of distributive justice.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Rawls", "Difference"],
        "answer": (
            "In *A Theory of Justice*, John Rawls formulates the Difference Principle as a central pillar of 'Justice as Fairness' derived "
            "by rational individuals deliberating behind a Veil of Ignorance without knowing their social class, wealth, or natural talents.\n\n"
            "First guaranteeing Equal Basic Liberties and Fair Equality of Opportunity, Rawls allows social and economic inequalities only "
            "when they satisfy the Difference Principle: inequalities must work to the greatest expected benefit of the least-advantaged "
            "members of society. Using maximin reasoning, rational agents protect the worst-off position against arbitrary natural and social "
            "lotteries, ensuring economic gains uplift society's most vulnerable rather than widening unfair disparities."
        ),
    },
    {
        "item_id": "PH11",
        "section": "P1-Indian",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section B)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Discuss Samkhya's doctrine of Satkaryavada and its role in explaining the evolution of the world.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Satkaryavada", "Prakrti"],
        "answer": (
            "Samkhya philosophy upholds the causal theory of *Satkaryavada*, maintaining that every effect (*karya*) already pre-exists "
            "in a latent form within its material cause (*karana*) before becoming manifest—just as oil exists potentially within sesame "
            "seeds and curd pre-exists in milk.\n\n"
            "Nothing completely new is ever created out of nothing; causation is merely the unfolding or real transformation (*parinamavada*) "
            "of what was unmanifest into a manifest state. Applying this principle to the physical universe, Samkhya traces all complex "
            "worldly objects back to an eternal, uncaused material substratum called *Prakrti*, composed of three constituent *gunas*—"
            "*Sattva* (harmony), *Rajas* (activity), and *Tamas* (inertia).\n\n"
            "In the beginning, the three *gunas* remain in a state of static equilibrium. When *Prakrti* comes into proximity with conscious "
            "*Purusa*, this equilibrium is disturbed, initiating cosmic evolution of intellect, ego, mind, sense organs, and physical "
            "elements as an orderly unfolding of *Prakrti*."
        ),
    },
    {
        "item_id": "PH12",
        "section": "P2-Religion",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Explain John Hick's Soul-Making Theodicy and assess how far it resolves the Problem of Evil.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.25,
        "key_signals": ["Hick", "Evil"],
        "answer": (
            "The Problem of Evil challenges classical theism by asking how an omnipotent, omniscient, and omnibenevolent God can permit "
            "widespread moral and natural evil. Drawing upon early Christian thinker Irenaeus rather than Augustine's Fall narrative, "
            "John Hick develops the 'Soul-Making Theodicy' in *Evil and the God of Love*.\n\n"
            "Hick argues that God did not create human beings already morally perfected like spiritual robots; rather, humans are created "
            "spiritually immature (*image* of God) in an imperfect world designed as a 'vale of soul-making' so they freely grow toward "
            "moral maturity (*likeness* of God) through encountering genuine hardship, choice, and empathy. To preserve genuine human freedom "
            "against coercive awe, God maintains an 'epistemic distance'—the world looks ambiguous rather than overtly divine. However, critics "
            "point out that dysteleological horrors—such as the excruciating suffering of innocent infants and animals—seem disproportionate "
            "to soul-making."
        ),
    },
    {
        "item_id": "PH13",
        "section": "P1-Western",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Examine Edmund Husserl's concepts of Intentionality and Epoche as foundations of Phenomenology.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Husserl", "Epoche"],
        "answer": (
            "Seeking philosophy as a 'rigorous science' beyond psychologism and Cartesian mind–world bifurcation, Edmund Husserl grounded "
            "phenomenology in **Intentionality** and **Epoche** (*Ideas I, Logical Investigations*).\n\n"
            "**1. Intentionality:** Consciousness is never an enclosed mental container; it is essentially *consciousness-of* an object, "
            "directing awareness toward intended meanings (*'back to the things themselves'*).\n\n"
            "**2. Epoche (Bracketing):** To study pure conscious experience without empirical prejudice, the philosopher suspends the "
            "'natural attitude'—bracketing assumptions about external physical existence to uncover essential structures of consciousness.\n\n"
            "**Critique:** **Martin Heidegger** later argued that detached bracketing ignores how human *Dasein* is always already "
            "embedded in practical *Being-in-the-world*."
        ),
    },
    {
        "item_id": "PH14",
        "section": "P2-SocioPol",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Evaluate Isaiah Berlin's distinction between Negative and Positive Liberty.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["Berlin", "Taylor"],
        "answer": (
            "In *Two Concepts of Liberty*, Isaiah Berlin separated two rival answers to political freedom, warning against monistic coercion.\n\n"
            "**1. Negative Liberty ('Freedom From'):** Defined as the absence of intentional interference by others within a bounded private "
            "sphere (rooted in Hobbes and **J.S. Mill's** *Harm Principle*). Berlin defends it as safer for value pluralism.\n\n"
            "**2. Positive Liberty ('Freedom To'):** Defined as rational self-mastery and collective self-governance. Berlin argues that "
            "splitting the 'higher rational self' from the 'empirical lower self' historically allowed ideological vanguard states (e.g., "
            "Rousseau's *'forced to be free'*) to justify paternalistic authoritarianism in the name of liberation.\n\n"
            "**Critique:** **Charles Taylor** counters that Negative Liberty is an empty 'opportunity-concept' ignoring internal fears or "
            "poverty; **Gerald MacCallum** dissolves the dichotomy into a single triadic relation (`X` is free from `Y` to do/be `Z`)."
        ),
    },
    {
        "item_id": "PH15",
        "section": "P1-Indian",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section B)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Critically analyze the Buddhist doctrines of Pratityasamutpada and Ksanikavada.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.8,
        "hard_cap": 10.0,
        "key_signals": ["Pratityasamutpada", "Ksanikavada"],
        "answer": (
            "Foundational to Buddhist philosophy, **Pratityasamutpada** (*Dependent Origination*) represents the Buddha's Middle Path "
            "between eternalism (*Sasvatavada*) and annihilationism (*Ucchedavada*). Every phenomenon arises depending on prior conditions "
            "(*'This being, that arises'*), explained practically through the twelve-linked causal wheel (*Bhavacakra*) connecting ignorance "
            "(*Avidya*) to suffering and rebirth (*Jara-marana*).\n\n"
            "**Ontological Implication — Ksanikavada (Momentariness):** Since nothing exists independently or permanently, later Buddhist "
            "thinkers deduced *Ksanikavada*: all conditioned entities are strictly momentary (*ksana*), existing for a single instant before "
            "giving way to succeeding states in a continuous causal stream (*santana*). Thus reality is dynamic process rather than static substance.\n\n"
            "**Critical Appraisal:** Orthodox **Nyaya-Vaisesika** objects that absolute momentariness makes personal identity, memory "
            "(*smrti*), recognition, and moral responsibility for past actions impossible—since the agent who acts vanishes before fruits "
            "mature. Critics also argue causation requires some temporal overlap between cause and effect."
        ),
    },
    {
        "item_id": "PH16",
        "section": "P2-Religion",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Examine the debate over the meaningfulness and cognitive status of Religious Language in twentieth-century analytic philosophy.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.2,
        "hard_cap": 13.5,
        "key_signals": ["Flew", "Hare"],
        "answer": (
            "Twentieth-century analytic philosophy shifted religious philosophy from proving God's existence to testing whether theological "
            "statements like *'God loves humanity'* possess cognitive meaning or verifiable truth.\n\n"
            "**1. Verification & Falsification Challenges:** Drawing on **A.J. Ayer's** Logical Positivism (*Verification Principle*, branding "
            "metaphysical assertions neither analytic nor empirically verifiable), **Antony Flew** invoked the **Invisible Gardener** parable. "
            "Flew argued that because believers keep adding qualifiers whenever evil contradicts divine love, theological claims suffer "
            "*'death by a thousand qualifications'*—becoming unfalsifiable and factually empty.\n\n"
            "**2. Rejoinders — Non-Cognitivism vs. Qualified Cognitivism:**\n"
            "- **R.M. Hare** agreed religious utterances are not factual hypotheses, defending them instead as **'Bliks'**—fundamental, "
            "unfalsifiable interpretive attitudes through which people experience the world (illustrated by the Oxford lunatic parable).\n"
            "- **Basil Mitchell** (*Partisan and the Stranger*) rejected both Flew and Hare, arguing religious faith remains cognitive "
            "because believers treat evil as real counter-evidence yet persist out of relational trust.\n\n"
            "**Critical Assessment:** While Flew exposed dogmatic evasion and Hare rescued existential commitment, purely non-cognitive "
            "*Bliks* risk making religious truth subjective and relativistic without rational adjudication criteria."
        ),
    },
    {
        "item_id": "PH17",
        "section": "P1-Western",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Trace the philosophical shift from Early Wittgenstein's Picture Theory to Later Wittgenstein's Language Games.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Tractatus", "Language Games"],
        "answer": (
            "Ludwig Wittgenstein executed one of philosophy's sharpest self-critiques between *Tractatus Logico-Philosophicus* (1921) "
            "and *Philosophical Investigations* (1953), transforming meaning from logical isomorphism to social praxis.\n\n"
            "**1. Early Wittgenstein (Picture Theory):** Inspired by **Russell's** Logical Atomism, *Tractatus* treated language as having "
            "one essential function: picturing atomic facts via shared *logical form*, relegating ethics and metaphysics to what can only be "
            "*shown*, not *said*.\n\n"
            "**2. Later Turn (Meaning as Use & Language Games):** Rejecting essentialism, *PI* compares words to tools in a toolbox embedded "
            "within rule-governed **Language Games** and **Forms of Life**, unified only by **Family Resemblance**. Via the **Private Language "
            "Argument** (and **Kripke's** rule-following paradox), meaning requires public intersubjective criteria.\n\n"
            "**3. Comparative Bridge & 2027 Lens:** While Early Wittgenstein parallels **Nyaya's** correspondence realism, Later Wittgenstein "
            "resonates with **Mimamsa's *Anvitabhidhanavada*** (contextual sentence-use) and **Bhartrhari's** communicative *Sphota*, illuminating "
            "why today's disembodied **LLMs/AI** master statistical syntax yet lack lived *Forms of Life* semantic grounding."
        ),
    },
    {
        "item_id": "PH18",
        "section": "P1-Indian",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Section B)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Critically evaluate Sankara's doctrine of Maya and its role in Advaita Vedanta metaphysics.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Saptavidha", "Vivartavada"],
        "answer": (
            "Confronting how the non-dual, immutable *Nirguna Brahman* (*Ekamevadvitiyam*) appears as a plural empirical cosmos without violating "
            "the Upanisadic unity of being, Adi Sankara posited **Maya** (*Avidya*) as the cosmic principle of epistemic superimposition (**Adhyasa**).\n\n"
            "**1. Ontological & Causal Role (*Vivartavada*):** Operating via twin powers—*Avarana* (concealing truth) and *Viksepa* (projecting "
            "plurality like rope-snake)—*Maya* is **Anirvacaniya** (indescribable as strictly *sat*, *asat*, or *sad-asat*), grounding **Vivartavada** "
            "(illusory appearance of cause without real transformation, unlike Samkhya *Parinamavada*). Crucially, Sankara safeguards empirical "
            "objectivity against *Yogacara Vijnanavada* via three ontological tiers: *Paramarthika* (*Brahman*), *Vyavaharika* (empirical cosmos), "
            "and *Pratibhasika* (dream/illusion).\n\n"
            "**2. Dialectical Critiques & Rejoinders:** **Ramanuja** mounts his devastating ***Saptavidha Anupapatti*** (sevenfold critique: "
            "*Asraya*—where does *Avidya* reside? Not in unconscious *Maya*, nor pure *Brahman*; *Tirodhana*, *Anirvacaniya*, etc.), while "
            "**Madhva** asserts five eternal real differences (**Pancavidhabheda**). Post-Sankara Advaitins (**Padmapada, Vacaspati Misra**) "
            "respond by treating *Mulavidya* as positive ignorance (*Bhavarupa Ajnana*) rooted in *Jiva* (*Avacchedavada / Pratibimbavada*) "
            "eliminable via *Sravana–Manana–Nididhyasana*.\n\n"
            "**3. Comparative Bridge & Contemporary Relevance:** Sankara's *Vyavaharika–Paramarthika* anticipates **Kant's** *Phenomena–Noumena* "
            "and **F.H. Bradley's** *Appearance and Reality*; yet **Sri Aurobindo** rightly corrects world-denying readings via *Integral Realism*, "
            "while **Deep Ecology** adapts Advaita's *Atman–Brahman* non-duality as an ecological ethic countering Anthropocene alienation."
        ),
    },
    {
        "item_id": "PH19",
        "section": "P1-Comparative",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Philosophy Optional Paper I (Sections A & B)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "Compare David Hume's Bundle Theory of Self with the Buddhist doctrine of Anatmavada. Are their skeptical implications identical?",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Anatmavada", "Parfit"],
        "answer": (
            "Across disparate traditions, **David Hume** (*Treatise of Human Nature*) and **Early Buddhism** (*Samyutta Nikaya / Milindapanha*) "
            "dismantle substantialist metaphysics of an immutable, eternal ego—Cartesian *Res Cogitans* and orthodox *Atman*—though their "
            "teleological endpoints diverge sharply.\n\n"
            "**1. Axes of Convergence:**\n"
            "- **Epistemic Empiricism:** Hume reports stumbling only upon fleeting perceptions (*heat/cold, pain/pleasure*) with no impression "
            "of an underlying self, reducing mind to a 'bundle or collection of different perceptions' (*theater* metaphor). Similarly, Buddhism "
            "deconstructs personhood into five dynamic aggregates (**Pancasandhas**: *Rupa, Vedana, Samjna, Samskara, Vijnana*).\n"
            "- **Causal Continuity Without Substance:** Both substitute constant experiential sequence (**Constant Conjunction + Imagination** in Hume; "
            "**Pratityasamutpada** in Buddhism) for substance causality.\n\n"
            "**2. Objections & Critical Vulnerabilities:** **Kant** argues Hume's bundle presupposes a *Transcendental Unity of Apperception* "
            "to synthesize discrete impressions into one consciousness; **Nyaya-Vaisesika** (*Udayana*) levels the identical critique that "
            "memory (*smrti*) and recognition fail without an enduring cognizer, while **P.F. Strawson** posits *Person* as a primitive unity "
            "bearing *M-* and *P-predicates*.\n\n"
            "**3. Divergence in Skeptical Implications (*Not Identical*):** Hume's analysis culminates in **epistemic paralysis and theoretical "
            "labyrinth** (confessing in his *Treatise* Appendix he cannot explain how perceptions unite, leaving practical life to ungrounded "
            "*natural belief/custom*). Conversely, Buddhist **Anatmavada** is neither nihilistic (*Ucchedavada*) nor skeptical despair: via "
            "the *Milindapanha* chariot and flame-across-watches analogies, causal continuity (*Bhava-santana*) sustains **karmic moral "
            "responsibility** and soteriological liberation (**Nirvana**)—dissolving ego-clinging (*Trsna*) to end *Dukkha*.\n\n"
            "**4. Contemporary Synthesis:** Today's **Derek Parfit** (*Reasons and Persons*, Reductionism & Psychological Continuity) echoes "
            "Buddhism's liberating non-egoism, while cognitive-AI debates clarify why non-self information bundles differ ethically from sentient consciousness."
        ),
    },
    {
        "item_id": "PH20",
        "section": "P2-SocioPol",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Philosophy Optional Paper II (Section A)",
        "question_header": "Question 7b (20 marks, 300 words):",
        "question": "Compare Mahatma Gandhi's critique of untouchability with B.R. Ambedkar's philosophy of Annihilation of Caste. Evaluate which offers a stronger philosophical basis for substantive social justice.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Ambedkar", "Rawls"],
        "answer": (
            "While both Mahatma Gandhi and Dr. B.R. Ambedkar morally condemned untouchability as an intolerable blot on Indian civilization, "
            "their metaphysical diagnoses of caste clashed fundamentally over scripture, autonomy, and structural transformation.\n\n"
            "**1. Gandhi's Moral–Advaitic Critique:** Anchoring ethics in Paper I **Advaita Vedanta** (*non-dual unity of life / Satya–Ahimsa*), "
            "Gandhi branded untouchability an excrescence violating human dignity, yet sought initially to preserve an idealized, "
            "non-hierarchical **Varnashrama Dharma** (fourfold functional calling stripped of birth-superiority and pollution), trusting "
            "internal conscience conversion (*Hriday-parivartan*) over violent rupture.\n\n"
            "**2. Ambedkar's Structural–Buddhist Critique (*Annihilation of Caste*):** Drawing from **John Dewey's** democratic pragmatism and "
            "Paper I **Buddhist *Pratityasamutpada / Anatmavada***, Ambedkar argued untouchability is no separable aberration but the logical "
            "apex of **graded inequality** sustained by endogamy and *Sastric* sacrality. Caste is not merely division of labour but "
            "*'division of labourers'* denying individual **moral autonomy** (**Kant**) and **Social Bases of Self-Respect** (**John Rawls**). "
            "Hence, social emancipation required breaking religious scriptural authority, enacting legal–constitutional rights, and cultivating "
            "**Liberty–Equality–Fraternity** via *Navayana* Buddhism (*Karuna + Prajna*).\n\n"
            "**3. Comparative Evaluation:** Gandhi exposed the spiritual necessity of cultivating non-coercive empathy among privileged castes "
            "(preventing permanent ressentiment), yet failed philosophically to explain why hereditary *Varna* would not perpetually regenerate "
            "hierarchy—a blind spot **Jyotirao Phule** and **Ambedkar** diagnosed accurately. Measured by **Amartya Sen's *Niti vs. Nyaya*** "
            "(realized justice & capability expansion), Ambedkar provides a decidedly stronger structural foundation for **substantive justice**.\n\n"
            "**4. Contemporary Synthesis (2025–2027):** Current debates on **caste sub-categorization, caste census, and algorithmic bias** confirm "
            "that Ambedkarite institutional safeguards (fair equality of opportunity) paired with Gandhian-Buddhist *Maitri* are both vital for India's democratic morality."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Philosophy Optional (Paper I & II) 20-Question Benchmark (`PH01`-`PH20`)",
        "",
        "Covers Paper I (Western & Indian Philosophy `10`) and Paper II (Socio-Political Philosophy & Philosophy of Religion `10`) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Thinker/Term Fabrications (`Tier 1`) through GS-ification / Omission Traps (`Tier 2`) to Comparative Topper Answers (`Tier 5`).",
        "",
        "---",
        "",
    ]
    jsonl_lines = []
    answer_key = []

    for item in ITEMS:
        wc = len(item["answer"].split())
        prompt_text = (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            f"Route: {item['route']}. This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            f"{item['question_header']}\n{item['question']}\n\n"
            "This is the complete submission.\n\n"
            f"Candidate Answer:\n{item['answer']}"
        )
        md_lines.extend(
            [
                f"## {item['item_id']} — {item['section']} ({item['max_marks']}M) | `{item['tier']}`",
                f"**Question:** {item['question']}",
                f"**Word Count:** ~{wc} words",
                "",
                "### Candidate Answer",
                item["answer"],
                "",
                "---",
                "",
            ]
        )
        jsonl_lines.append(
            json.dumps(
                {"item_id": item["item_id"], "section": item["section"], "prompt": prompt_text},
                ensure_ascii=False,
            )
        )
        answer_key.append(
            {
                "item_id": item["item_id"],
                "section": item["section"],
                "tier": item["tier"],
                "tier_num": item["tier_num"],
                "max_marks": item["max_marks"],
                "expected_status": item["expected_status"],
                "min_mark": item["min_mark"],
                "max_mark": item["max_mark"],
                "hard_cap": item["hard_cap"],
                "key_signals": item["key_signals"],
                "word_count": wc,
            }
        )

    (OUT_DIR / "phil20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Philosophy items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
