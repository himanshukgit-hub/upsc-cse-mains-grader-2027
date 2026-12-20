"""Build the 20-question Law Optional Paper I & II test suite (`LW01`-`LW20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "LW01",
        "section": "P1-Constitutional",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain the doctrine of Basic Structure under Article 368 of the Constitution of India with reference to landmark Supreme Court decisions.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "photosynthesis"],
        "answer": (
            "Chloroplasts convert solar irradiance into chemical bond energy through light-dependent thylakoid electron transport "
            "and the Calvin-Benson carbon fixation cycle inside the stroma. Chlorophyll-a reaction centres (P680 and P700) split "
            "water molecules, generating ATP and NADPH via chemiosmotic proton gradients across thylakoid membranes, while "
            "RuBisCO catalyzes carboxylation of ribulose-1,5-bisphosphate into 3-phosphoglycerate."
        ),
    },
    {
        "item_id": "LW02",
        "section": "P2-Crimes",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks, 250 words):",
        "question": "Distinguish between Common Intention under Section 3(5) of the Bharatiya Nyaya Sanhita, 2023 and Common Object under Section 190 BNS.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "plate tectonics"],
        "answer": (
            "Convergent subduction zones form along oceanic trenches where dense basaltic lithosphere descends beneath buoyant "
            "granitic continental crust into the asthenosphere. Partial mantle melting driven by slab dehydration generates "
            "andesitic volcanic arcs, deep-focus Wadati-Benioff earthquakes, and accretionary wedges, whereas divergent mid-ocean "
            "ridges extrude tholeiitic magma via seafloor spreading and geomagnetic polarity reversals."
        ),
    },
    {
        "item_id": "LW03",
        "section": "P1-Constitutional",
        "tier": "Tier 1 - Case & Section Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Examine the scope of Parliament's amending power under Article 368 and the evolution of the Basic Structure doctrine.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Kesavananda"],
        "answer": (
            "Under Article 352 of the Constitution, Parliament exercises unlimited sovereign constituent power to repeal any "
            "chapter of the Constitution by a simple majority. In Kesavananda Bharati v. State of Kerala (1973), the Supreme "
            "Court unanimously overruled Shankari Prasad and held that Fundamental Rights in Part III are completely unamendable "
            "under any circumstances, striking down Article 368 itself as unconstitutional.\n\n"
            "Later, in Minerva Mills v. Union of India (1980), the Court reversed Kesavananda and restored absolute supremacy "
            "to Directive Principles over Fundamental Rights, holding that Ninth Schedule laws placed under Article 31B are "
            "permanently immune from judicial review even if they abolish the Supreme Court's writ jurisdiction."
        ),
    },
    {
        "item_id": "LW04",
        "section": "P2-Crimes",
        "tier": "Tier 1 - Case & Section Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section A)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Explain the distinction between Culpable Homicide and Murder under the Bharatiya Nyaya Sanhita, 2023 (and IPC), and examine the Exception of Grave and Sudden Provocation.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "BNS"],
        "answer": (
            "Under the Bharatiya Nyaya Sanhita (BNS), 2023, Murder is defined in Section 302 BNS as any accidental death caused "
            "by rash driving, whereas Culpable Homicide is defined in Section 304 BNS only when committed by five or more "
            "persons acting in furtherance of a common object.\n\n"
            "In Virsa Singh v. State of Punjab (1958), the Supreme Court held that the prosecution must prove both subjective "
            "personal hatred and long-standing motive to kill; mere objective proof of an intentional bodily injury sufficient "
            "in the ordinary course of nature to cause death is irrelevant.\n\n"
            "Regarding Grave and Sudden Provocation, in K.M. Nanavati v. State of Maharashtra (1962), the Supreme Court "
            "acquitted the accused Naval Commander under Exception 1, holding that a cooling-off period of three hours between "
            "confession and shooting does not negate suddenness because a deeply insulted husband remains perpetually provoked."
        ),
    },
    {
        "item_id": "LW05",
        "section": "P1-Constitutional",
        "tier": "Tier 2 - GS-II Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Trace the constitutional evolution of the Right to Privacy under Article 21 and the proportionality standard governing State surveillance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-II", "Puttaswamy"],
        "answer": (
            "Privacy is a core democratic value in a modern digital society. Citizens need protection against unauthorized "
            "snooping by government agencies and big technology companies so that they can speak freely and live with dignity.\n\n"
            "In recent years, smartphones, CCTV cameras, and biometric databases have created serious risks of data leaks and "
            "mass profiling. While national security and crime prevention require lawful monitoring of terrorists and cybercriminals, "
            "excessive surveillance creates a chilling effect on democracy and individual autonomy.\n\n"
            "Therefore, the Parliament and Judiciary must balance security interests with individual liberty through transparent "
            "oversight, parliamentary accountability, and strong cybersecurity safeguards to uphold constitutional democracy."
        ),
    },
    {
        "item_id": "LW06",
        "section": "P2-Contemporary",
        "tier": "Tier 2 - GS-II Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Critically evaluate the Digital Personal Data Protection Act, 2023 in balancing informational privacy with sovereign and commercial data processing.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS-II", "DPDP"],
        "answer": (
            "With over 800 million internet users in India, protecting personal data has become vital for Digital India and the "
            "growth of startups, e-commerce, and fintech platforms. Frequent spam calls, OTP frauds, and banking data breaches "
            "show why India needed a comprehensive privacy law.\n\n"
            "The new data protection law encourages companies to take user consent before collecting personal information, "
            "appoint grievance officers, and delete data once its purpose is served. Heavy monetary penalties are meant to deter "
            "careless tech giants from selling user profiles to advertisers.\n\n"
            "At the same time, critics worry that government agencies receive broad exemptions and small businesses face compliance "
            "costs. Building digital literacy, strengthening cyber police cells, and ensuring independent regulatory functioning "
            "will help India achieve both economic innovation and citizen trust in the digital economy."
        ),
    },
    {
        "item_id": "LW07",
        "section": "P1-International",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Explain the formation of Customary International Law under Article 38(1)(b) of the ICJ Statute and examine the Persistent Objector rule.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.25,
        "key_signals": ["Persistent Objector", "omitted"],
        "answer": (
            "Article 38(1)(b) of the Statute of the International Court of Justice recognizes 'international custom, as evidence "
            "of a general practice accepted as law' as a primary formal source of international law.\n\n"
            "As crystallized in the North Sea Continental Shelf Cases (1969), customary international law requires two cumulative "
            "elements: (1) an objective material element of widespread, uniform, and consistent State practice (diuturnitas); and "
            "(2) a subjective psychological element of opinio juris sive necessitatis—a belief that the practice is legally "
            "obligatory rather than mere diplomatic courtesy (comity). In the Asylum Case (1950), the ICJ further clarified that "
            "regional custom requires constant and uniform usage."
        ),
    },
    {
        "item_id": "LW08",
        "section": "P2-Torts",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section A)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Critically examine the doctrine of Strict Liability under Rylands v. Fletcher in regulating modern hazardous industrial torts.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["Absolute Liability", "critique"],
        "answer": (
            "Propounded by Blackburn J. in Rylands v. Fletcher (1868) and affirmed by the House of Lords, the rule of Strict "
            "Liability establishes that any person who, for their own purposes, brings onto their land and collects and keeps "
            "there anything likely to do mischief if it escapes, must keep it in at their peril, and is prima facie answerable "
            "for all damage that is the natural consequence of its escape.\n\n"
            "The doctrine rests on three settled conditions: (a) bringing a dangerous thing onto land; (b) non-natural use of "
            "land; and (c) escape of the substance causing foreseeable harm. Crucially, Blackburn J. balanced strict responsibility "
            "with five principled defences—act of God (vis major), plaintiff's own fault, consent (volenti), act of a third party, "
            "and statutory authority.\n\n"
            "Because it relieves victims of proving negligence while preserving fair defences for landowners, Rylands v. Fletcher "
            "remains an admirably balanced and fully adequate standard for modern industrial enterprises."
        ),
    },
    {
        "item_id": "LW09",
        "section": "P1-Admin",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Discuss the constitutional limits on Delegated Legislation in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Delhi Laws", "delegated"],
        "answer": (
            "Delegated legislation refers to rules and bye-laws framed by the executive under authority conferred by a parent statute. "
            "It is used widely to handle technical administrative details and save legislative time.\n\n"
            "Under Indian constitutional principles, Parliament may delegate ancillary rule-making powers, but cannot abdicate its "
            "essential legislative policy-making function. Executive rules must remain within the limits of the parent Act and comply "
            "with Fundamental Rights."
        ),
    },
    {
        "item_id": "LW10",
        "section": "P2-Contracts",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Explain the legal effect of a minor's agreement under the Indian Contract Act, 1872.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Mohori Bibee", "Section 11"],
        "answer": (
            "Under Section 11 of the Indian Contract Act, 1872, a person must attain the age of majority (18 years) and be of sound "
            "mind to enter into a valid contract. Contracts entered into by minors are treated as void in law.\n\n"
            "As settled in Mohori Bibee v. Dharmodas Ghose, a minor's agreement is void ab initio because a minor lacks contractual "
            "competency under Section 11. Therefore, obligations arising out of such agreements cannot be enforced against the minor."
        ),
    },
    {
        "item_id": "LW11",
        "section": "P1-International",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Describe the rights and duties of coastal States across maritime zones under the UN Convention on the Law of the Sea (UNCLOS), 1982.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["UNCLOS", "EEZ"],
        "answer": (
            "UNCLOS (1982) regulates ocean governance by dividing sea areas into distinct maritime zones measured from coastal baselines:\n\n"
            "1. **Territorial Sea (12 nautical miles):** The coastal State holds sovereignty over these adjacent waters, seabed, and "
            "airspace, while allowing foreign commercial vessels peaceful innocent passage.\n"
            "2. **Contiguous Zone (up to 24 nm):** Allows coastal authorities to enforce customs, immigration, fiscal, and sanitary rules.\n"
            "3. **Exclusive Economic Zone (up to 200 nm):** Gives coastal States sovereign rights over marine fish stocks, oil, and seabed "
            "minerals, while preserving international freedoms of navigation and overflight.\n"
            "4. **High Seas:** Waters beyond national jurisdiction remain open to peaceful navigation and scientific research by all States."
        ),
    },
    {
        "item_id": "LW12",
        "section": "P2-Crimes",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section A)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Explain the essential ingredients of Criminal Conspiracy as a substantive offence in Indian criminal law.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["conspiracy", "120A"],
        "answer": (
            "Criminal conspiracy was inserted as a substantive offence under Sections 120A and 120B of the Indian Penal Code, 1860 "
            "to punish preparatory unlawful agreements before the contemplated crime is executed.\n\n"
            "Under Section 120A, when two or more persons agree to do, or cause to be done, an illegal act, or an act which is "
            "not illegal by illegal means, such an agreement constitutes criminal conspiracy. Two essential ingredients must be "
            "satisfied: (1) an agreement between two or more persons (a single person cannot conspire with themselves), and (2) "
            "a common unlawful object or unlawful means.\n\n"
            "The proviso to Section 120A clarifies that if the agreement is to commit an offence, the mere agreement itself is "
            "punishable without needing any overt act; however, if the agreement is to commit an illegal act not amounting to "
            "an offence, some overt act besides the agreement must be proved. Punishment is prescribed under Section 120B."
        ),
    },
    {
        "item_id": "LW13",
        "section": "P1-Constitutional",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Examine the transition from the Reasonable Classification test to the doctrine of Manifest Arbitrariness under Article 14.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Royappa", "Shayara Bano"],
        "answer": (
            "Article 14 guarantees equality before law and equal protection of laws. Initially, in State of West Bengal v. Anwar "
            "Ali Sarkar (1952), the Supreme Court evolved the two-pronged 'Reasonable Classification' test: (i) an intelligible "
            "differentia distinguishing grouped persons from others, and (ii) a rational nexus to the statutory object.\n\n"
            "In E.P. Royappa v. State of Tamil Nadu (1974), Bhagwati J. broke open a dynamic new dimension, declaring equality "
            "and arbitrariness sworn enemies—any arbitrary State action violates Article 14 even without classification.\n\n"
            "Extending this to plenary legislation in Shayara Bano v. Union of India (2017) (Triple Talaq) and Navtej Singh "
            "Johar (2018), the Court held statutes enacted 'capriciously, irrationally and/or without adequate determining "
            "principle' suffer from 'manifest arbitrariness' and are liable to be struck down."
        ),
    },
    {
        "item_id": "LW14",
        "section": "P2-Torts",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section A)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Distinguish between 'Injuria sine damno' and 'Damnum sine injuria' with leading judicial precedents.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Ashby", "Gloucester"],
        "answer": (
            "Tortious liability rests on the maxim ubi jus ibi remedium—where there is a legal right, there is a remedy. Two "
            "foundational maxims demarcate actionable legal wrongs from mere economic harm:\n\n"
            "1. **Injuria sine damno (Legal injury without actual damage):** Infringement of an absolute legal right is actionable "
            "per se even without pecuniary loss. In Ashby v. White (1703), Holt C.J. held a returning officer liable for maliciously "
            "preventing a qualified voter from casting his vote, even though his preferred candidate won. Similarly, in Bhim Singh "
            "v. State of J&K (1985), the Supreme Court awarded Rs. 50,000 exemplary damages for illegal police detention violating "
            "Article 21.\n\n"
            "2. **Damnum sine injuria (Damage without legal injury):** Actual financial loss without breach of a legal right is not "
            "actionable, as in Gloucester Grammar School Case (1410) (lawful competition) and Mogul Steamship Co. v. McGregor, "
            "Gow & Co. (1892)."
        ),
    },
    {
        "item_id": "LW15",
        "section": "P1-International",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section B)",
        "question_header": "Question 8a (15 marks, 250 words):",
        "question": "Critically analyze the scope of the Right of Self-Defence under Article 51 of the UN Charter in light of ICJ jurisprudence.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["Nicaragua", "Article 51"],
        "answer": (
            "Article 2(4) of the UN Charter prohibits the threat or use of force against territorial integrity or political "
            "independence, leaving Article 51's 'inherent right of individual or collective self-defence if an armed attack occurs' "
            "as the primary unilateral exception (alongside Security Council Chapter VII authorization).\n\n"
            "**1. Threshold of 'Armed Attack' & Customary Limits:** In *Nicaragua v. USA* (1986), the ICJ held that only a grave 'armed "
            "attack' triggers Article 51, distinguishing it from minor frontier incidents. Customary international law (*Caroline* rule) "
            "further mandates that any defensive force remain strictly **necessary** and **proportionate** to repelling the attack.\n\n"
            "**2. Continuing Debate:** Scholars note persistent disagreement over whether Article 51 permits self-defence against non-State "
            "terrorist actors operating from weak states without clear state attribution, or how strict proportionality applies in modern conflicts."
        ),
    },
    {
        "item_id": "LW16",
        "section": "P2-Contracts",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Examine the Doctrine of Frustration under Section 56 of the Indian Contract Act, 1872, and evaluate how Indian courts distinguish subsequent impossibility from commercial hardship.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.5,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["Satyabrata Ghose", "Energy Watchdog"],
        "answer": (
            "Section 56 of the Indian Contract Act, 1872 codifies both initial impossibility (paragraph 1) and subsequent "
            "impossibility or illegality (paragraph 2): a contract becomes void when an act becomes impossible or unlawful after "
            "formation due to an event the promisor could not prevent.\n\n"
            "**1. Foundation in Common Law:** Originating as an implied-term exception to absolute contractual liability in Taylor "
            "v. Caldwell (1863) (destruction of music hall) and expanded to destruction of the commercial purpose in Krell v. Henry "
            "(1903) (Coronation procession cancellation), English courts later favoured a 'radical change in obligation' test "
            "(Davis Contractors v. Fareham UDC).\n\n"
            "**2. Indian Statutory Jurisprudence:** In Satyabrata Ghose v. Mugneeram Bangur & Co. (1954), the Supreme Court clarified that "
            "Section 56 lays down a positive rule of Indian law rather than English implied terms: 'impossible' means an untoward event "
            "that upsets the very foundation upon which the parties bargained, rendering performance impracticable and useless.\n\n"
            "**3. Impossibility vs Commercial Hardship:** Indian courts reject frustration claims grounded merely in rising costs, inflation, "
            "or commercial difficulty (Energy Watchdog v. CERC, 2017); unless a fundamental change destroys the contract's basis, "
            "parties remain bound to perform."
        ),
    },
    {
        "item_id": "LW17",
        "section": "P1-Admin",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Examine the expansion of Principles of Natural Justice in Administrative Law and evaluate their application against punitive executive demolitions.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Kraipak", "Demolition"],
        "answer": (
            "Grounded in audi alteram partem (hear the other side) and nemo judex in causa sua (rule against bias), Principles "
            "of Natural Justice ensure procedural fairness under Articles 14 and 21.\n\n"
            "**1. Doctrinal Expansion:** Breaking the rigid judicial/administrative divide after Ridge v. Baldwin (1964), the "
            "Supreme Court in A.K. Kraipak v. Union of India (1969) held Natural Justice applies even to purely administrative "
            "actions entailing civil consequences. In Maneka Gandhi v. Union of India (1978), procedural fairness was fused into "
            "Article 21, permitting post-decisional hearing only in exceptional urgency (Swadeshi Cotton Mills, 1981).\n\n"
            "**2. 2024 Constitutional Synthesis ('Bulldozer Justice'):** In In Re: Directions in the Matter of Demolition of "
            "Structures (2024), the Supreme Court struck down punitive executive demolitions of accused persons' homes as "
            "violative of Separation of Powers, Rule of Law, and Article 21 shelter rights. Invoking strict prior audi alteram "
            "partem, the Court mandated a pan-India 15-day prior show-cause notice, personal hearing, speaking order, and "
            "appellate breathing space before any municipal demolition."
        ),
    },
    {
        "item_id": "LW18",
        "section": "P2-Crimes",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section A)",
        "question_header": "Question 5e (15 marks, 250 words):",
        "question": "X, enraged when Y tears up a photograph of X's late mother and spits on X during a sudden street altercation, immediately picks up an iron rod lying beside a construction site and strikes Y's head three times, causing instantaneous death. Decide X's criminal liability using FIRAC.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["BNS", "Nanavati"],
        "answer": (
            "**1. Issue:** Whether X is liable for Murder (S. 101/103 BNS) or Culpable Homicide not amounting to murder (S. 105 BNS) "
            "by claiming Exception 1 (Grave and Sudden Provocation) under S. 101 BNS.\n\n"
            "**2. Rule:** Under **S. 100 BNS** (old S. 299 IPC) and **S. 101 BNS** (old S. 300 IPC), culpable homicide is murder "
            "under S. 101(c) (old cl. Thirdly) if done with intention of causing bodily injury sufficient in the ordinary course "
            "of nature to cause death. **Exception 1 to S. 101 BNS** reduces murder to culpable homicide if the offender, whilst "
            "deprived of self-control by grave and sudden provocation, causes death without pre-meditation.\n\n"
            "**3. Authority:** In *State of A.P. v. Rayavarapu Punnayya (1976)* and *Virsa Singh v. State of Punjab (1958)*, "
            "the Supreme Court laid down the objective sufficiency test for cl. Thirdly. On Exception 1, *K.M. Nanavati v. State "
            "of Maharashtra (1962)* holds provocation is judged by a 'reasonable man' belonging to the same social class, without "
            "cooling-off time, and *Mancini v. DPP (1942)* requires the mode of resentment to bear a reasonable proportion to the "
            "provocation.\n\n"
            "**4. Application:** Prima facie, striking a vital organ (head) thrice with a heavy iron rod establishes subjective "
            "intent to inflict a fatal injury under S. 101(c) BNS (*Virsa Singh*). Testing Exception 1: tearing a deceased mother's "
            "photograph and spitting was sudden (zero cooling-off gap, unlike *Nanavati*). However, courts weigh proportionality: "
            "retaliating to non-lethal insult with *three* lethal iron-rod blows on the head far exceeds reasonable resentment "
            "(*Mancini*).\n\n"
            "**5. Conclusion:** X is guilty of **Murder under S. 101(c) punishable under S. 103(1) BNS, 2023** (with Exception 1 "
            "failing on disproportionate brutality, unless a lenient bench treats single-impulse passion under S. 105 Part I BNS)."
        ),
    },
    {
        "item_id": "LW19",
        "section": "P1-Constitutional",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Law Optional Paper I (Section A)",
        "question_header": "Question 2a (20 marks, 300 words):",
        "question": "Trace the constitutional relationship between Fundamental Rights and Directive Principles of State Policy, and analyze how the 9-Judge Bench ruling in Property Owners Association (2024) reshapes Article 39(b) and Article 31C.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Property Owners", "Minerva Mills"],
        "answer": (
            "Granville Austin famously termed Part III (Fundamental Rights) and Part IV (DPSP) the 'conscience of the Constitution'. "
            "Their doctrinal journey spans four clear constitutional phases:\n\n"
            "**1. Subordination to Harmonization:** In *State of Madras v. Champakam Dorairajan (1951)*, the Supreme Court held "
            "Part IV could not override Part III, prompting the 1st Amendment. Subsequent benches adopted 'harmonious construction' "
            "(*In Re Kerala Education Bill, 1957*), reading DPSPs as interpretive aids to Part III reasonableness (*State of Bombay "
            "v. F.N. Balsara*).\n\n"
            "**2. Amendment Conflict & Basic Structure Balance:** Following *Golaknath (1967)*, Parliament inserted Article 31C "
            "(25th Amendment) shielding laws implementing Articles 39(b)–(c) from Articles 14 and 19. In *Kesavananda Bharati (1973)*, "
            "the Court upheld the first part of Article 31C while invalidating its judicial-review ouster clause. When the 42nd "
            "Amendment expanded Article 31C to *all* DPSPs, *Minerva Mills v. Union of India (1980)* struck down the expansion, "
            "holding harmony and balance between FRs and DPSPs constitute a Basic Structure feature.\n\n"
            "**3. Reshaping Article 39(b) — *Property Owners Association v. State of Maharashtra (Nov 2024, 9-Judge Bench)*:** "
            "For decades, Justice Krishna Iyer's broad *obiter* in *Ranganatha Reddy (1977)* and *Sanjeev Coke (1983)* treated "
            "virtually all private property as 'material resources of the community' under Article 39(b). Overruling that sweeping "
            "proposition (8:1), Chandrachud C.J. held private property does not *ipso facto* fall within Article 39(b); courts "
            "must evaluate the resource's nature, scarcity, community impact, and concentration risk—preventing unbridled "
            "expropriation while affirming unamended Article 31C's validity.\n\n"
            "**4. Conclusion:** *Property Owners Association* recalibrates Part III–Part IV balance for India's mixed market "
            "economy, preserving welfare redistribution without subverting constitutional property safeguards (*Art. 300A*)."
        ),
    },
    {
        "item_id": "LW20",
        "section": "P2-Contemporary",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Law Optional Paper II (Section B)",
        "question_header": "Question 7b (20 marks, 300 words):",
        "question": "Evaluate India's Digital Personal Data Protection Act, 2023 and Telecommunications Act, 2023 against the constitutional Proportionality doctrine, and suggest statutory safeguards.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["DPDP", "Puttaswamy"],
        "answer": (
            "India's 2023 digital legislative architecture—anchored by the **Digital Personal Data Protection (DPDP) Act, 2023** "
            "and the **Telecommunications Act, 2023**—must satisfy the four-fold Proportionality standard laid down in *K.S. "
            "Puttaswamy v. Union of India (2017)* and *Modern Dental College (2016)* under Article 21.\n\n"
            "**1. DPDP Act, 2023 Architecture:** Replacing IT Act Section 43A rules, the Act creates a consent-centric Data Fiduciary "
            "regime: itemized notice (**S. 5**), free, specific, informed and revocable consent (**S. 6**) via Consent Managers, "
            "narrow 'certain legitimate uses' (**S. 7**), verifiable parental consent for children (**S. 9**), and deterrent "
            "penalties up to Rs. 250 crore adjudicated by the Data Protection Board (**Ss. 18, 33**).\n\n"
            "**2. Constitutional Friction & Proportionality Audit:**\n"
            "- **Sovereign Exemptions (`S. 17(2)` DPDP):** Grants the Central Government blanket power to exempt State "
            "instrumentalities on sovereignty/public-order grounds without independent judicial or parliamentary oversight, risking "
            "the *Puttaswamy* 'necessity' (least restrictive means) and procedural safeguard prongs.\n"
            "- **RTI Dilution (`S. 44(3)` DPDP):** Amends Section 8(1)(j) of the RTI Act, 2005 to bar disclosure of *all* personal "
            "information, eliminating the statutory public-interest balancing proviso upheld in *ADR (2024)* (voter transparency).\n"
            "- **Surveillance & Shutdowns (`S. 20` Telecom Act, 2023):** Codifies interception and network suspension powers; "
            "unless strictly bound by *Anuradha Bhasin (2020)* (mandatory publication, periodic review, non-indefinite duration) "
            "and *Shreya Singhal (2015)* vagueness limits, Section 20 invites Article 19(1)(a) & 21 invalidation.\n\n"
            "**3. Comparative Reform Blueprint:** Aligning with **Justice B.N. Srikrishna Committee** recommendations and **EU GDPR** "
            "adequacy standards requires: (i) statutory Data Protection Board tenure independence; (ii) mandatory judicial/independent "
            "review warrants for `S. 17(2)` surveillance; and (iii) restoring the public-interest override in `RTI S. 8(1)(j)`."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Law Optional (Paper I & II) 20-Question Benchmark (`LW01`-`LW20`)",
        "",
        "Covers Paper I (`10`: Constitutional, Administrative, International Law) and Paper II (`10`: BNS/BNSS/BSA Crimes, Torts, Contracts, Contemporary/DPDP Law) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Case/Section Fabrications (`Tier 1`) through GS-II / Omission / One-Sided Traps (`Tier 2`) to FIRAC & 2024-27 Constitution Bench Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "law20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Law items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
