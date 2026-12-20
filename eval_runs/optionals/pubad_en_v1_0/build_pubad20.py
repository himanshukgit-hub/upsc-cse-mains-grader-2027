"""Build the 20-question Public Administration Optional Paper I & II test suite (`PA01`-`PA20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "PA01",
        "section": "P1-Theory",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Examine Woodrow Wilson's politics-administration dichotomy and its contemporary relevance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "tectonic"],
        "answer": (
            "Plate tectonics explains how the Earth's rigid lithosphere is divided into major and minor tectonic plates floating "
            "over the plastic asthenosphere driven by mantle convection currents, ridge push, and slab pull. At convergent plate "
            "margins, denser oceanic crust subducts beneath continental margins to create deep ocean trenches, volcanic arcs, and "
            "fold mountain chains like the Himalayas.\n\n"
            "Divergent boundaries along mid-oceanic ridges generate new basaltic seafloor via upwelling magma, whereas transform "
            "faults like the San Andreas accommodate lateral strike-slip motion without crustal creation or destruction."
        ),
    },
    {
        "item_id": "PA02",
        "section": "P2-India",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Discuss the evolution and accountability challenges of Regulatory Commissions in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "CRISPR"],
        "answer": (
            "CRISPR-Cas9 genome editing employs a synthetic guide RNA complexed with the Cas9 endonuclease to introduce targeted "
            "double-strand breaks at specific DNA loci. Subsequent non-homologous end joining or homology-directed repair allows "
            "researchers to silence defective genes or insert corrective sequences in plant, animal, and human somatic cells.\n\n"
            "Clinical applications include ex-vivo sickle-cell disease therapies and drought-tolerant crop engineering. Off-target "
            "cleavage risks, delivery vector immunogenicity, and germline editing bioethics remain key regulatory concerns under "
            "biomedical research frameworks."
        ),
    },
    {
        "item_id": "PA03",
        "section": "P1-Theory",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Analyze Fred W. Riggs's Prismatic-Sala Model in Comparative Public Administration.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Riggs"],
        "answer": (
            "Published in his 1911 classic *The Principles of Scientific Management*, Fred W. Riggs introduced the 'Sala' model "
            "exclusively to praise nineteenth-century Prussian military bureaucracy for zero corruption and complete formalism-free "
            "rule enforcement.\n\n"
            "According to Riggs, a 'Fused' society is an ultra-modern digitized silicon-valley economy governed by bounded rationality, "
            "whereas a 'Diffracted' society relies purely on tribal magic and traditional hereditary monarchy. Riggs coined 'clects' "
            "to describe Elton Mayo's Hawthorne Relay Assembly workers demanding differential piece-rate wages, arguing that developing "
            "nations achieve economic growth only by rejecting ecological factors completely."
        ),
    },
    {
        "item_id": "PA04",
        "section": "P2-India",
        "tier": "Tier 1 - ARC & SC Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 5a (15 marks, 250 words):",
        "question": "Evaluate the Second Administrative Reforms Commission (2nd ARC) vision for citizen-centric governance and ethics.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "ARC"],
        "answer": (
            "Chaired by Sardar Vallabhbhai Patel in 1966, the Second Administrative Reforms Commission submitted 30 volumes proposing "
            "abolition of the Comptroller and Auditor General and complete secrecy under an expanded Official Secrets Act to halt "
            "all Right to Information disclosures.\n\n"
            "In its 1st Report (*Public Order*), 2nd ARC created the 'Sevottam' military command system for border policing, while its "
            "12th Report (*Combating Terrorism*) ordered state police stations to arrest citizens without warrants. Meanwhile, its 4th "
            "Report (*Financial Management Systems*) recommended permanent lifelong political tenure for District Collectors without "
            "Civil Services Boards, overturning the Supreme Court's 2013 *T.S.R. Subramanian* ruling that banned written orders."
        ),
    },
    {
        "item_id": "PA05",
        "section": "P2-India",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Examine the changing role of the District Collector in India's evolving federal and developmental setup.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS", "ARC"],
        "answer": (
            "The District Collector serves as the chief administrative officer of an Indian district, coordinating revenue collection, "
            "magisterial law and order, elections, and disaster relief operations under state governments. Following the 73rd "
            "Constitutional Amendment, Panchayati Raj Institutions took over several local development functions.\n\n"
            "Nevertheless, the Collector continues to anchor central welfare schemes such as MGNREGA, PM Awas Yojana, Jal Jeevan "
            "Mission, and Ayushman Bharat while facilitating citizen grievance redressal and public distribution monitoring. "
            "Reducing unnecessary meetings, preventing frequent transfers, and strengthening coordination with elected panchayat "
            "representatives can enhance district governance efficiency."
        ),
    },
    {
        "item_id": "PA06",
        "section": "P2-India",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Discuss how e-governance and digital platforms are reshaping citizen-administration interface in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS", "ARC"],
        "answer": (
            "India's e-governance drive under Digital India aims to deliver transparent, contactless public services through platforms "
            "like UMANG, DigiLocker, Aadhaar Direct Benefit Transfer (DBT), Common Service Centres (CSCs), and e-District portals. "
            "Citizens can access birth certificates, land records, passport applications, and pension disbursements online without "
            "visiting government offices or paying middlemen.\n\n"
            "Online portals also improve speed, reduce paper usage, and ensure welfare subsidies reach beneficiary bank accounts "
            "directly. However, rural internet connectivity gaps, digital illiteracy among elderly citizens, server downtime, and "
            "cybersecurity risks still exclude vulnerable groups. Expanding broadband under BharatNet, simplifying vernacular user "
            "interfaces, and training local CSC operators will make digital governance inclusive."
        ),
    },
    {
        "item_id": "PA07",
        "section": "P1-Theory",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Contrast New Public Management (NPM) with the New Public Service (NPS) paradigm.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["NPS", "omitted"],
        "answer": (
            "Coined by Christopher Hood (1991) and popularized by David Osborne and Ted Gaebler (*Reinventing Government*, 1992), "
            "**New Public Management (NPM)** seeks to import private-sector managerial efficiency into bloated public bureaucracies.\n\n"
            "Core tenets include 'steering rather than rowing', treating citizens as 'customers', contracting out non-core services, "
            "performance-linked incentives, decentralization, and competitive marketization. Inspired by Public Choice economics, NPM "
            "aims to replace rigid procedural compliance with measurable results, fiscal economy, and entrepreneurial agility across "
            "government agencies."
        ),
    },
    {
        "item_id": "PA08",
        "section": "P1-Theory",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 2c (15 marks, 250 words):",
        "question": "Critically examine F.W. Taylor's Scientific Management Theory in modern administration.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["critique", "Mayo"],
        "answer": (
            "Propounded by Frederick Winslow Taylor in *The Principles of Scientific Management* (1911), Scientific Management aimed to "
            "replace arbitrary 'rule-of-thumb' workshop practices with empirical engineering methods to maximize organizational "
            "productivity and harmony.\n\n"
            "Taylor's four foundational principles advocated developing a true science for every task via time-and-motion studies, "
            "scientific selection and progressive training of workmen, hearty cooperation between management and labour through "
            "'Mental Revolution', and equal division of work between planning managers and executing workers. Furthermore, Taylor "
            "introduced functional foremanship (eight specialized bosses) and the differential piece-rate wage system to reward "
            "high performers handsomely. Scientific Management dramatically boosted industrial efficiency, lowered costs, and "
            "established systematic workflow planning as the enduring foundation of modern operations management."
        ),
    },
    {
        "item_id": "PA09",
        "section": "P1-Theory",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Elucidate Woodrow Wilson's contribution to the evolution of Public Administration.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Wilson", "dichotomy"],
        "answer": (
            "Woodrow Wilson's 1887 essay *The Study of Administration* is regarded as the founding milestone of Public Administration "
            "as a distinct academic discipline.\n\n"
            "**Core Contributions:**\n"
            "1. **Politics–Administration Dichotomy:** Argued administration lies outside the sphere of politics; politicians set broad "
            "policy goals while neutral, trained administrators execute them efficiently.\n"
            "2. **Science of Administration:** Urged studying European administrative techniques comparatively to improve American civil "
            "service efficiency ('It is getting harder to run a constitution than to frame one').\n"
            "3. **Public Opinion Role:** Viewed public opinion as an authoritative critic rather than a meddler in daily details.\n\n"
            "Thus, Wilson laid the intellectual basis for professional, merit-based administration."
        ),
    },
    {
        "item_id": "PA10",
        "section": "P2-India",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section A)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Examine the role and functions of the Cabinet Secretariat in the Union Government.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Cabinet", "Secretariat"],
        "answer": (
            "Functioning directly under the Prime Minister and headed by the Cabinet Secretary (the senior-most civil servant), the "
            "**Cabinet Secretariat** serves as the chief staff and coordinating agency of the Union Council of Ministers.\n\n"
            "**Key Functions:**\n"
            "1. Prepares agendas, circulates cabinet notes under Transaction of Business Rules, and records Cabinet decisions.\n"
            "2. Coordinates inter-ministerial disputes through Committees of Secretaries to preserve consensus.\n"
            "3. Tracks policy implementation and manages crisis coordination during disasters or emergencies.\n\n"
            "By bridging line ministries and the Cabinet, the Cabinet Secretariat ensures collective responsibility and administrative "
            "coherence at the apex of Union governance."
        ),
    },
    {
        "item_id": "PA11",
        "section": "P1-Theory",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Discuss Chester I. Barnard's Acceptance Theory of Authority and Zone of Indifference.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Barnard", "indifference"],
        "answer": (
            "In *The Functions of the Executive* (1938), Chester I. Barnard conceptualized organizations as cooperative social systems "
            "requiring willingness to cooperate, common purpose, and communication—reversing top-down classical views of authority.\n\n"
            "**1. Acceptance Theory of Authority:** Authority resides not in the superior issuing orders, but in the subordinate who "
            "decides whether to accept them. A directive is accepted when four conditions hold: it is understood, consistent with "
            "organizational purpose, compatible with personal interest, and mentally/physically executable.\n\n"
            "**2. Zone of Indifference:** Orders falling within a neutral acceptance range—built through material and non-material "
            "inducements (**Contribution–Satisfaction Equilibrium**)—are obeyed without questioning authority.\n\n"
            "Barnard's model highlighted informal group dynamics and executive leadership as vital pillars of organizational cooperation."
        ),
    },
    {
        "item_id": "PA12",
        "section": "P2-India",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Analyze the role of the Comptroller and Auditor General (CAG) and Parliament in ensuring financial accountability in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["CAG", "PAC"],
        "answer": (
            "Financial accountability in India ensures that public funds withdrawn from the Consolidated Fund of India under "
            "Article 266 are spent strictly as authorized by Parliament.\n\n"
            "**Role of CAG (Article 148–151):** As guardian of the public purse, the CAG conducts regularity, propriety, and performance "
            "audits of Union and State accounts, submitting reports to the President or Governor for tabling before legislatures.\n\n"
            "**Parliamentary Oversight:** Parliament exercises pre-budget scrutiny during Demands for Grants and post-expenditure "
            "accountability through **Financial Committees**—principally the **Public Accounts Committee (PAC)**, assisted by CAG "
            "reports, and the **Estimates Committee** and Committee on Public Undertakings.\n\n"
            "While CAG audits expose leakages, post-mortem timing and weak action-taken follow-up remain persistent limitations."
        ),
    },
    {
        "item_id": "PA13",
        "section": "P1-Theory",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Evaluate Mary Parker Follett's concepts of Constructive Conflict and Integration.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Follett", "integration"],
        "answer": (
            "Bridging Classical structure and Human Relations in *Creative Experience*, **Mary Parker Follett** reframed workplace "
            "conflict from organizational pathology into a creative resource (*constructive conflict*).\n\n"
            "**Three Modes of Resolution:** Rejecting **Domination** (one side wins, creating resentment) and **Compromise** (both "
            "sacrifice, leaving dissatisfaction), Follett advocated **Integration**—synthesizing a novel third solution where both "
            "parties' core desires are fulfilled without sacrifice. Paired with **Depersonalized Authority (*Law of the Situation*)** "
            "and *power-with*, orders flow from objective facts rather than personal whim.\n\n"
            "**Critique:** Realists like **Simon** and conflict theorists note integration fails under genuine zero-sum budget or class "
            "antagonisms and lacks empirical measurement. Yet Follett pioneered participative conflict resolution."
        ),
    },
    {
        "item_id": "PA14",
        "section": "P2-India",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Assess the relevance of Kautilya's Arthashastra to contemporary Indian public administration.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Kautilya", "embezzlement"],
        "answer": (
            "Written around 3rd century BCE, **Kautilya's *Arthashastra*** offers an indigenous treatise on statecraft (*Saptanga* "
            "elements, *Yogakshema* public welfare) and merit-based bureaucratic accountability.\n\n"
            "**Enduring Administrative Insights:**\n"
            "- **Integrity & Vigilance:** Identifying **40 ways of embezzlement** (*"
            "\"just as it is impossible not to taste honey at the tip of the tongue\"*), Kautilya stressed periodic audits, transfers, "
            "and whistleblower rewards.\n"
            "- **Personnel & Treasury (*Kosha*):** Advocated clear departmental hierarchy (*Tirthas / Adhyakshas*), merit tests, and "
            "balanced taxation avoiding over-extraction.\n\n"
            "**Limitations:** Kautilya's monarchical surveillance state (*Gudhapurushas*) contrasts with modern constitutional privacy "
            "and democratic accountability (**Ramesh Arora**). Still, his emphasis on anti-corruption vigilance and citizen-centric "
            "*Yogakshema* endures."
        ),
    },
    {
        "item_id": "PA15",
        "section": "P1-Theory",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Critically analyze Herbert Simon's critique of Classical 'Proverbs' and his Bounded Rationality model.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.8,
        "hard_cap": 10.0,
        "key_signals": ["Simon", "proverbs"],
        "answer": (
            "In *Administrative Behavior* (1947), **Herbert Simon** catalyzed the Behavioural Revolution by attacking classical "
            "principles (Fayol, Gulick, Urwick) as mutually contradictory **'proverbs'** lacking scientific validity.\n\n"
            "**1. Critique of Classical Proverbs:** Simon demonstrated that principles contradict one another—*Unity of Command* "
            "clashes with *Specialization*, while narrow *Span of Control* conflicts with minimizing hierarchical levels. Grounding "
            "science in **Logical Positivism**, he distinguished empirically verifiable *fact premises* from normative *value premises*.\n\n"
            "**2. Bounded Rationality & Satisficing:** Replacing the omniscient 'Economic Man', Simon's **'Administrative Man'** faces "
            "cognitive, informational, and time constraints, executing **Intelligence–Design–Choice** to arrive at **'satisficing'** "
            "(good-enough) choices.\n\n"
            "**Critiques:** **Dwight Waldo** attacked Simon's rigid fact–value separation for side-lining equity and ethics; **Chris "
            "Argyris** argued narrow bureaucratic routines stunt human growth; **Charles Lindblom** stressed political bargaining "
            "shapes real decisions more than bounded optimization."
        ),
    },
    {
        "item_id": "PA16",
        "section": "P2-India",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 6a (20 marks, 300 words):",
        "question": "Analyze structural bottlenecks in Indian police administration and evaluate reforms post-Prakash Singh (2006).",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["Prakash Singh", "ARC"],
        "answer": (
            "Rooted in the colonial **Police Act, 1861** designed for regime coercion rather than citizen service (**S.R. Maheshwari / "
            "Ramesh Arora**), Indian police administration suffers structural tensions between operational autonomy and democratic "
            "accountability under the Seventh Schedule (State List).\n\n"
            "**Core Bottlenecks:** Political control over postings/transfers, heavy constabulary vacancies and stress, acute lack of "
            "forensic/investigative specialization, and weak custodial accountability flagged by the **National Police Commission "
            "(1979–81)** and **Padmanabhaiah Committee**.\n\n"
            "**Reform Architecture & Compliance Deficits:**\n"
            "- ***Prakash Singh v. Union of India* (2006):** The Supreme Court issued **7 binding directives**—constituting State "
            "Security Commissions, 2-year minimum DGP/SP tenures, Police Establishment Boards, Police Complaints Authorities, and "
            "separating **law-and-order from investigation**.\n"
            "- **2nd ARC (5th Report — *Public Order*):** Urged replacing the 1861 Act with a citizen-friendly Model Police Act, "
            "outsourcing non-core traffic/summons duties, and upgrading forensic policing.\n\n"
            "**Assessment:** State non-compliance has watered down Security Commissions and Complaints Authorities into paper bodies. "
            "Without enforceable statutory insulation alongside independent civilian oversight, structural police reform remains "
            "incomplete."
        ),
    },
    {
        "item_id": "PA17",
        "section": "P1-Theory",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section B)",
        "question_header": "Question 5e (10 marks, 150 words):",
        "question": "Apply Fred W. Riggs's concept of Formalism in Prismatic-Sala societies to explain local governance deficits in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Riggs", "Subsidiarity"],
        "answer": (
            "In *Administration in Developing Countries*, **Fred W. Riggs** defined **Formalism** inside the **Prismatic–Sala** system "
            "(visual cue: *Fused <-> Prismatic [Formalism/Clects/Overlapping] <-> Diffracted*) as the wide divergence between "
            "prescriptive constitutional law and actual administrative behaviour.\n\n"
            "**Indian Local Governance Manifestation (P2 & CSE 2027 Bridge):** Despite the **73rd & 74th CAAs (1992)** mandating grassroots "
            "self-government, state reluctance creates textbook Riggsian formalism:\n"
            "- **3Fs Paralysis & Overlapping:** Discretionary *'may'* wording in **Art. 243G/243W** and parallel parastatals/MP-MLA "
            "funds bypass elected PRIs/ULBs and defunct **DPCs (Art. 243ZD)**.\n"
            "- **2nd ARC (6th Report) & 16th FC:** Persistent delays in **State Finance Commissions (Art. 243I)** flagged by the "
            "**16th Finance Commission (2026–31)** force reliance on tied grants—requiring strict operationalization of **2nd ARC's "
            "Principle of Subsidiarity** and untied transfers."
        ),
    },
    {
        "item_id": "PA18",
        "section": "P2-India",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Evaluate India's transition from traditional Weberian civil services toward Mission Karmayogi and Lateral Entry.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Weber", "Karmayogi"],
        "answer": (
            "India's higher civil services—built on **Max Weber's legal-rational** hierarchy and **Macaulay's** generalist cadre—face "
            "post-Weberian dysfunctions (**Merton's ritualism**, rigid seniority), motivating **2nd ARC (10th Report)** and **CSE "
            "2027** personnel reforms anchored in **Chris Argyris** and **Douglas McGregor (P1 link)**.\n\n"
            "**1. Mission Karmayogi & Behavioural Theory:** Shifting from *rule-based* compliance to **role-based competency (`FRAC`)** via "
            "**iGOT Karmayogi**, the mission operationalizes **Argyris's double-loop learning** and **McGregor's Theory Y** trust, "
            "complementing **Hota Committee** mid-career specialization and **2nd ARC 10th Report** performance benchmarks.\n\n"
            "**2. Lateral Entry & Political-Administrative Tension:** Following **2nd ARC 10th Report** calls for Joint Secretary-level "
            "domain specialists, lateral induction brings private/academic expertise. Yet debates over **reservation parity**, "
            "conflict of interest, and **Woodrow Wilson's neutrality** persist—demanding compliance with ***T.S.R. Subramanian "
            "(2013)*** (fixed tenures, written orders) and **Civil Services Boards**.\n\n"
            "**Synthesis:** Integrating **iGOT** continuous learning with transparent, tenure-protected lateral domain induction balances "
            "**Weberian constitutional impartiality** with modern technocratic agility."
        ),
    },
    {
        "item_id": "PA19",
        "section": "P1-Theory",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Public Administration Optional Paper I (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Compare Rational, Incremental, and Normative-Optimum models of public policy and evaluate how DPI and NITI Aayog reshape Indian policy-making.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Lindblom", "PRAGATI"],
        "answer": (
            "Public policy scholarship hinges on reconciling analytical optimality with political feasibility—best understood by bridging "
            "**Simon, Lindblom, Dror, and Etzioni (P1)** with India's contemporary **NITI Aayog / DPI architecture (P2 & CSE 2027)**.\n\n"
            "**1. Theoretical Spectrum (Diagram Cue: *Rational-Comprehensive -> Incremental -> Mixed Scanning -> Normative-Optimum*):**\n"
            "- **Herbert Simon:** *Bounded Rationality* & satisficing replace unachievable pure economic optimality.\n"
            "- **Charles Lindblom (*Science of Muddling Through*):** *Disjointed incrementalism* privileges marginal consensus over "
            "radical blueprints, though critiqued for conservative status-quo bias (**Kuldeep Mathur**).\n"
            "- **Yehezkel Dror:** *Normative-Optimum Model* blends empirical rational analysis with **extra-rational** intuition and value "
            "judgment; **Amitai Etzioni** pairs macro framework decisions with incremental fine-tuning (*Mixed Scanning*).\n\n"
            "**2. Indian Application (`2024–2027`):** Replacing Planning Commission's incremental Five-Year Plans, **NITI Aayog's** "
            "real-time **Aspirational Districts/Blocks** rankings, **PRAGATI** multimodal monitoring, **Digital Public Infrastructure "
            "(Aadhaar-DBT, GeM)**, and **2nd ARC 14th Report Outcome Budgeting** operationalize **Dror's** feedback-driven optimization "
            "while **Wildavsky's** coalition federal politics (**GST Council**) governs resource bargaining.\n\n"
            "**Conclusion:** India achieves *Etzionian Mixed Scanning*—combining **DPI-enabled rational monitoring** with **cooperative "
            "federal accommodation**."
        ),
    },
    {
        "item_id": "PA20",
        "section": "P2-India",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Public Administration Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Evaluate how India balances Digital Era Governance, Sevottam, and Social Accountability to build citizen-centric administration.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Sevottam", "Dunleavy"],
        "answer": (
            "Moving from **NPM's market-customer framing (Osborne–Gaebler)** through **Denhardt's New Public Service** (*serving "
            "citizens*) toward **Patrick Dunleavy's Digital Era Governance (DEG — P1 link)**, India's administrative reforms integrate "
            "technological reintegration with participatory accountability anchored in **2nd ARC Reports**.\n\n"
            "**1. DEG & 2nd ARC 11th/12th Reports (`2024–2027`):** Operationalizing **2nd ARC 11th Report (*e-Governance*)** business "
            "process re-engineering and **12th Report's *Sevottam* triad** (Citizens' Charters, Public Grievance Redressal, Service "
            "Capability — schematic cue), platforms like **CPGRAMS** AI grievance triage, **GeM**, **DigiLocker**, and **DBT** cut "
            "**Riggsian Sala formalism** and discretionary rent-seeking. Yet **DPDP Act** privacy governance and digital divides "
            "challenge uncritical digitization.\n\n"
            "**2. Participatory Social Accountability & Anti-Corruption:** Operationalizing **Denhardt's NPS** and **2nd ARC 1st Report "
            "(RTI)** & **4th Report (Ethics)**, **Meghalaya's Social Audit Act** and Rajasthan's *Jansunwai* institutionalize "
            "citizen audits alongside statutory **Lokpal / CVC (*Vineet Narain 1997*)** and **BNS/BNSS** digitized accountability.\n\n"
            "**Conclusion:** Combining **Dunleavy's DPI/DEG speed** with enforceable **Sevottam charters** and statutory **Social Audits** "
            "transforms citizens from passive petitioners into active co-governors."
        ),
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Public Administration Optional (Paper I & II) 20-Question Benchmark (`PA01`-`PA20`)",
        "",
        "Covers Paper I (Administrative Theory `10`) and Paper II (Indian Administration `10`) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Thinker/ARC Fabrications (`Tier 1`) through GS-II / Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "pubad20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Public Administration items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
