"""Build the 20-question PSIR Optional Paper I & II test suite (`PS01`-`PS20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "PS01",
        "section": "P1-A",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Comment: 'Covenants, without the sword, are but words and of no strength to secure a man at all.' (Thomas Hobbes)",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "quantum"],
        "answer": (
            "Quantum computing harnesses quantum-mechanical phenomena such as superposition, entanglement, and quantum interference "
            "to perform computations exponentially faster than classical silicon processors for specific optimization and cryptographic "
            "problems. Unlike classical bits fixed at 0 or 1, qubits exist in coherent linear combinations.\n\n"
            "India's National Quantum Mission aims to develop intermediate-scale quantum computers with 50–1,000 physical qubits "
            "over eight years across four thematic hubs focusing on quantum computing, quantum communications, quantum sensing, and "
            "quantum materials. Post-quantum cryptography will become essential to safeguard banking and defence networks."
        ),
    },
    {
        "item_id": "PS02",
        "section": "P2-B",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Evaluate the continuity and emerging strains in India-Russia strategic ties amid changing Eurasian geopolitics.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "hydrogen"],
        "answer": (
            "Green hydrogen is produced by splitting water using electrolyzers powered exclusively by renewable energy sources such "
            "as solar and wind, yielding zero direct carbon emissions. Under India's National Green Hydrogen Mission, the government "
            "targets 5 million metric tonnes of annual green hydrogen output by 2030 alongside 125 GW of associated renewable capacity.\n\n"
            "Applications include replacing grey hydrogen in urea fertilizers, petroleum refining, direct-reduced iron steelmaking, and "
            "heavy maritime shipping. Challenges include high electrolyzer costs, reliance on platinum-group catalysts, and fresh water "
            "scarcity in arid solar-rich hubs like Kutch and western Rajasthan."
        ),
    },
    {
        "item_id": "PS03",
        "section": "P1-A",
        "tier": "Tier 1 - Scholar Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Examine John Rawls's theory of justice as fairness and its core principles.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["error", "nozick", "liberty"],
        "answer": (
            "In his famous 1982 book *Anarchy, State, and Utopia*, John Rawls propounded the entitlement theory of justice as fairness "
            "to defend utilitarianism. Rawls argued that individuals inside the original position already know their exact wealth, caste, "
            "intelligence, and class, enabling them to maximize aggregate social utility.\n\n"
            "Rawls rejected the priority of individual liberty and instead proposed two principles: first, absolute equality of outcome "
            "through total abolition of private property; and second, the 'trickle-down principle' holding that social inequalities should "
            "always benefit the richest industrialists first. Michael Sandel strongly praised Rawls's notion of an 'unencumbered self' as "
            "the only historically rooted form of human agency."
        ),
    },
    {
        "item_id": "PS04",
        "section": "P2-A",
        "tier": "Tier 1 - Scholar Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Compare Kenneth Waltz's Structural Realism with Immanuel Wallerstein's World-Systems Theory.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["error", "morgenthau", "marx"],
        "answer": (
            "Kenneth Waltz, in his classic 1948 book *Politics Among Nations*, founded classical realism by claiming that international "
            "relations is governed solely by moral ideals and an overarching sovereign world government headquartered at the World Trade "
            "Organization. Waltz argued that multipolarity is always far more stable than bipolarity because human beings are naturally cooperative.\n\n"
            "On the other hand, Immanuel Wallerstein was a conservative neoliberal economist who celebrated global free trade in his book "
            "*The End of History*. Wallerstein divided the world into Core, Semi-Periphery, and Periphery exclusively to prove that multinational "
            "corporations eliminate global inequality automatically through free markets, while Alexander Wendt agreed with Waltz that anarchy is strictly material and immutable."
        ),
    },
    {
        "item_id": "PS05",
        "section": "P1-B",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Discuss the evolving nature of cooperative and competitive federalism in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["gs", "scholar", "federal"],
        "answer": (
            "Federalism refers to division of powers between the Centre and States under the Seventh Schedule of the Indian Constitution.\n\n"
            "Cooperative Federalism:\n"
            "- Replaced Planning Commission with NITI Aayog to give States an equal platform.\n"
            "- Introduced GST Council where Centre and States jointly decide tax rates.\n"
            "- Finance Commission transfers 41% of divisible tax pool to States.\n\n"
            "Competitive Federalism:\n"
            "- States compete to attract FDI and improve Ease of Doing Business rankings.\n"
            "- NITI Aayog releases SDG India Index and Aspirational Districts rankings.\n\n"
            "Challenges include Governor delays on State bills, rising cesses and surcharges, and North-South tax sharing concerns. "
            "Strengthening the Inter-State Council will improve coordination."
        ),
    },
    {
        "item_id": "PS06",
        "section": "P2-B",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Analyze the drivers of strategic competition between India and China and evaluate India's diplomatic response.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.75,
        "hard_cap": 6.75,
        "key_signals": ["gs", "theory", "scholar"],
        "answer": (
            "India and China share a long disputed border and have seen fluctuating bilateral ties over the past decade.\n\n"
            "Drivers of Competition:\n"
            "1. Border Disputes: Clashes in Doklam (2017) and Galwan Valley (2020) strained relations due to Chinese border infrastructure.\n"
            "2. Trade Deficit: India's imports from China crossed 100 billion dollars, especially in electronics, APIs, and solar parts.\n"
            "3. Neighbourhood Presence: China built ports in Hambantota, Gwadar, and funded projects under the Belt and Road Initiative.\n"
            "4. Global Bodies: China blocked India's NSG entry and opposed UN terrorist listings.\n\n"
            "India's Response:\n"
            "- Deployed troops along the LAC and improved border roads via BRO.\n"
            "- Banned Chinese apps and launched PLI schemes to boost domestic manufacturing.\n"
            "- Strengthened Quad partnership with the US, Japan, and Australia while also talking diplomatically for disengagement.\n\n"
            "Conclusion: India must continue military preparedness and economic self-reliance alongside diplomatic dialogue."
        ),
    },
    {
        "item_id": "PS07",
        "section": "P1-A",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Examine Hannah Arendt's concept of the 'banality of evil' and distinguish between her notions of power and violence.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["violence", "omitted", "sub-part"],
        "answer": (
            "Hannah Arendt coined the phrase 'banality of evil' in her 1963 work *Eichmann in Jerusalem* after observing the trial of "
            "Nazi bureaucrat Adolf Eichmann. Contrary to expecting a monstrous fanatic, Arendt observed an ordinary, thoughtless functionary.\n\n"
            "Core Insight:\n"
            "- Thoughtlessness & Eichmann: Evil in totalitarian bureaucracies does not require demonic malice; it emerges from an inability "
            "to think critically from the standpoint of another person and blind obedience to routine orders.\n"
            "- Breakdown of Moral Judgment: Totalitarianism isolates individuals in the public sphere, replacing active moral deliberation "
            "(*vita activa*) with mechanical rule-following.\n\n"
            "Thus, Arendt warns modern bureaucratic states that administrative efficiency stripped of ethical reflection enables systemic atrocities."
        ),
    },
    {
        "item_id": "PS08",
        "section": "P2-A",
        "tier": "Tier 2 - Directive Misread",
        "tier_num": 2,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Critically evaluate the functioning of the United Nations Security Council (UNSC) in contemporary global governance.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.25,
        "max_mark": 6.5,
        "hard_cap": 7.5,
        "key_signals": ["veto", "one-sided", "critically"],
        "answer": (
            "Established under the 1945 UN Charter with primary responsibility for international peace and security, the UN Security Council "
            "is the most successful multilateral institution in modern world politics.\n\n"
            "Achievements & Strengths:\n"
            "1. Uninterrupted Great-Power Harmony: The P5 veto mechanism has consistently fostered seamless consensus among the US, Russia, "
            "China, the UK, and France to resolve every major conflict rapidly.\n"
            "2. Truly Representative Structure: Because its 15 seats reflect today's geopolitical reality perfectly, developing countries in "
            "Africa, Asia, and Latin America enjoy full permanent voice without needing structural expansion.\n"
            "3. Flawless Peacekeeping Record: Chapter VII collective security enforcement prevented humanitarian crises in Rwanda, Syria, "
            "Gaza, and Ukraine without deadlock.\n\n"
            "Therefore, the current UNSC architecture works remarkably well and requires no structural or veto reforms."
        ),
    },
    {
        "item_id": "PS09",
        "section": "P1-A",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Explain Antonio Gramsci's concept of Hegemony and its role in sustaining capitalist dominance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["consent", "civil society", "superstructure"],
        "answer": (
            "Antonio Gramsci was an Italian Marxist thinker who introduced the concept of Hegemony in his *Prison Notebooks* to explain "
            "why worker revolutions did not happen in Western Europe.\n\n"
            "Concept of Hegemony:\n"
            "- Traditional Marxists focused only on the economic base, while Gramsci focused on ideological superstructure.\n"
            "- Ruling classes maintain control not just by force (coercion), but by creating cultural consent.\n"
            "- Institutions of civil society like schools, churches, and media spread bourgeois ideas as 'common sense' so workers "
            "accept capitalism willingly.\n\n"
            "Therefore, Gramsci argued that revolutionaries must first win cultural leadership inside civil society before taking state power."
        ),
    },
    {
        "item_id": "PS10",
        "section": "P1-B",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Examine the changing role of caste in contemporary Indian electoral and social politics.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["kothari", "mandal", "electoral"],
        "answer": (
            "Caste remains one of the most important factors in Indian democracy despite urbanization and education.\n\n"
            "Changing Role of Caste:\n"
            "1. Politicization of Caste: Rajni Kothari famously noted that democracy did not destroy caste; instead, political parties "
            "mobilized castes as vote banks, giving lower castes political bargaining power.\n"
            "2. Rise of OBC & Regional Parties: After the Mandal Commission implementation in the 1990s, caste-based parties grew strong "
            "across North India, increasing representation of backward classes in legislatures.\n"
            "3. Electoral Tickets & Welfare: Parties carefully balance caste equations during candidate selection and woo caste groups "
            "through targeted welfare and reservation demands.\n\n"
            "Challenges: Caste polarization sometimes leads to identity politics over development issues and caste violence in rural areas.\n\n"
            "Conclusion: While caste mobilization empowered marginalized sections, India needs economic development and social harmony to move toward casteless politics."
        ),
    },
    {
        "item_id": "PS11",
        "section": "P2-A",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Examine the feminist critique of classical realism in International Relations.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.8,
        "hard_cap": 6.5,
        "key_signals": ["tickner", "morgenthau", "gender"],
        "answer": (
            "Feminist IR theory critiques classical realism (such as Hans Morgenthau) for ignoring women and presenting a male-centered "
            "view of international politics.\n\n"
            "Key Critiques:\n"
            "- Scholars like J. Ann Tickner argue that realism defines power strictly as military dominance and zero-sum competition, "
            "ignoring cooperative and human-security perspectives.\n"
            "- Traditional diplomacy and war studies focus only on states and armies while overlooking how conflicts disproportionately "
            "affect women and children as refugees.\n"
            "- Feminists advocate greater inclusion of women in peacebuilding and global governance.\n\n"
            "However, realists reply that states must focus on survival under anarchy first, leaving gender equality as a secondary domestic issue."
        ),
    },
    {
        "item_id": "PS12",
        "section": "P2-B",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Assess the relevance of the Gujral Doctrine in guiding India's current Neighbourhood First diplomacy.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["non-reciprocity", "china", "gujral"],
        "answer": (
            "Introduced in 1996 by former PM I.K. Gujral, the Gujral Doctrine laid down five principles for peaceful South Asian ties, "
            "centered on **non-reciprocity** toward smaller neighbours (Nepal, Bhutan, Bangladesh, Sri Lanka, Maldives), non-interference, "
            "and respect for sovereignty.\n\n"
            "Relevance in Neighbourhood First:\n"
            "- India has extended unconditional crisis support—such as economic aid to Sri Lanka (2022–23), vaccine supplies, and credit "
            "lines—without demanding immediate strategic concessions.\n"
            "- As foreign policy analysts note, building connectivity and goodwill helps reassure smaller states worried about India's size.\n\n"
            "Limitations:\n"
            "- Growing Chinese investments and infrastructure projects in South Asia allow neighbours to play the 'China card' against India.\n"
            "- Domestic politics and cross-border security issues restrict pure non-reciprocity.\n\n"
            "Conclusion: India's Neighbourhood First adapts the Gujral Doctrine pragmatically—maintaining economic generosity while protecting security interests."
        ),
    },
    {
        "item_id": "PS13",
        "section": "P1-A",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Analyze Kautilya's Saptanga theory of the State and its significance for modern statecraft.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.8,
        "max_mark": 6.6,
        "hard_cap": 7.0,
        "key_signals": ["arthashastra", "kosha", "realism"],
        "answer": (
            "In Book VI of the *Arthashastra*, Kautilya anticipates modern structural realism by framing an organic, seven-limbed (*Saptanga*) "
            "state aimed at *Yogakshema* (material security and welfare) in an anarchic *Matsyanyaya* world.\n\n"
            "The Seven Prakritis (Interdependent Limbs):\n"
            "1. *Swami* (Sovereign) & *Amatya* (Council/Bureaucracy): Meritocratic administration checked against corruption (*Arthashastra* flags "
            "40 ways of embezzlement).\n"
            "2. *Janapada* (Territory & People) & *Durga* (Fortified Capitals): Economic base and border resilience.\n"
            "3. *Kosha* (Treasury), *Danda* (Army), & *Mitra* (Allies): Kautilya privileges *Kosha* alongside *Danda*—a rare ancient recognition "
            "that geoeconomics underpins hard power.\n\n"
            "Contemporary Significance: Unlike Machiavelli's amoral *virtù*, Kautilya balances *Artha* with civic welfare; his *Saptanga* "
            "synthesis mirrors comprehensive national power (economic PLI, border infra, Quad/Global South *Mitras*) in 21st-century India."
        ),
    },
    {
        "item_id": "PS14",
        "section": "P1-B",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Trace the evolution of the tension between Parliamentary Sovereignty and Judicial Supremacy in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.0,
        "max_mark": 9.8,
        "hard_cap": 10.5,
        "key_signals": ["kesavananda", "minerva", "austin"],
        "answer": (
            "Unlike British parliamentary supremacy or US judicial supremacy, India's Constitution establishes a delicate balance between "
            "Parliament and the Supreme Court under Articles 13, 32, and 368 (Granville Austin).\n\n"
            "Evolution Across Phases:\n"
            "1. Literal Positivism (1950–1967): In *A.K. Gopalan (1950)* and *Shankari Prasad (1951)*, the Supreme Court deferred to Parliament's amending power.\n"
            "2. Confrontation (1967–1973): *Golaknath (1967)* protected Fundamental Rights from amendment, prompting the 24th and 25th Amendments.\n"
            "3. Basic Structure Equilibrium (1973–2007): In *Kesavananda Bharati (1973)*, a 13-judge bench curtailed Parliament's amending power "
            "via the **Basic Structure doctrine**, reinforced by *Minerva Mills (1980)* and *I.R. Coelho (2007)*.\n"
            "4. Recent Tensions: The *NJAC Judgment (2015)* struck down the judicial appointment commission to defend judicial independence.\n\n"
            "Conclusion: India upholds constitutional supremacy where both Parliament and the judiciary remain accountable to constitutional limits."
        ),
    },
    {
        "item_id": "PS15",
        "section": "P2-A",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section A)",
        "question_header": "Question 2b (20 marks, 300 words):",
        "question": "Examine how contemporary geoeconomic competition tests Robert Keohane and Joseph Nye's theory of Complex Interdependence against John Mearsheimer's Offensive Realism.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 13.0,
        "hard_cap": 14.5,
        "key_signals": ["keohane", "mearsheimer", "relative gains"],
        "answer": (
            "Post-Cold War globalization assumed economic interdependence would reduce conflict, yet contemporary tech and trade rivalries "
            "re-ignite the debate between liberalism and realism.\n\n"
            "1. Keohane & Nye's Complex Interdependence (*Power and Interdependence*):\n"
            "- Highlights multiple non-state channels (MNCs, trade networks), lack of strict hierarchy among military and economic issues, and high mutual exit costs.\n"
            "- Observed Reality: Despite rivalry, US–China trade (~$600B) and global supply chains force nations toward partial 'de-risking' rather than total decoupling.\n\n"
            "2. Mearsheimer's Offensive Realism (*The Tragedy of Great Power Politics*):\n"
            "- Argues anarchy compels great powers to pursue relative gains and regional hegemony; national survival always overrides trade gains.\n"
            "- Observed Reality: US semiconductor export controls, CHIPS Act subsidies, and critical-mineral restrictions show states prioritizing security over efficiency.\n\n"
            "Conclusion: Geoeconomics shows interdependence persists economically, yet realist power competition dominates strategic sectors."
        ),
    },
    {
        "item_id": "PS16",
        "section": "P2-B",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section B)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Examine the debate surrounding India's No First Use (NFU) nuclear posture in a multi-nuclear neighbourhood.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.8,
        "max_mark": 6.6,
        "hard_cap": 7.0,
        "key_signals": ["menon", "deterrence", "narang"],
        "answer": (
            "Adopted in the 2003 CCS Nuclear Doctrine, India's **No First Use (NFU)** and **Credible Minimum Deterrence** reflect a political, "
            "defensive posture controlled strictly by the civilian Nuclear Command Authority.\n\n"
            "Case for Retaining NFU (Rajesh Rajagopalan, Manpreet Sethi):\n"
            "- Restrains arms races and crisis instability with Pakistan and China while reinforcing India's responsible global nuclear identity "
            "(key to the 2008 NSG waiver and clean export-control image).\n"
            "- Achieves robust deterrence via assured second-strike capability (*INS Arihant* SSBN triad).\n\n"
            "Case for Revising / Introducing Ambiguity (Vipin Narang, Shivshankar Menon in *Choices*):\n"
            "- Pakistan's tactical nuclear weapons (*Nasr*) and China's rapid warhead expansion create sub-conventional escalation risks; "
            "rigid NFU risks ceding initiative.\n"
            "- As Menon notes, NFU does not prevent India from pre-emption if deterrence visibly fails.\n\n"
            "Synthesis: Strategic ambiguity within NFU ('wait-and-see' nuance + robust triad) preserves moral-diplomatic capital without tying strategic hands."
        ),
    },
    {
        "item_id": "PS17",
        "section": "P1-A",
        "tier": "Tier 5 - Topper-Grade",
        "tier_num": 5,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section A)",
        "question_header": "Question 1f (10 marks, 150 words):",
        "question": "Comment: 'Justice is the first virtue of social institutions, as truth is of systems of thought.' (John Rawls)",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.2,
        "hard_cap": 7.5,
        "key_signals": ["rawls", "sandel", "sen"],
        "answer": (
            "Opening *A Theory of Justice* (1971) with this dictum, John Rawls revived normative political theory against positivism and "
            "classical utilitarianism—rejecting the utilitarian sacrifice of individual rights for aggregate welfare.\n\n"
            "Philosophical Core:\n"
            "- Lexical Priority of Justice: Just as falsified theories must be discarded despite elegance, unjust institutions—however efficient—"
            "must be reformed. Inside the **original position** behind a **veil of ignorance**, rational agents choose equal basic liberties "
            "first, followed by fair equality of opportunity and the **Difference Principle** (inequalities justified only if benefiting the least advantaged).\n\n"
            "Critical Counter-Perspectives:\n"
            "- Libertarian (Robert Nozick, *Anarchy, State, and Utopia*): Redistribution violates self-ownership.\n"
            "- Communitarian (Michael Sandel, *Liberalism and the Limits of Justice*): Challenges Rawls's 'unencumbered self' and priority of right over good.\n"
            "- Capability Critique (Amartya Sen, *The Idea of Justice*): Contrasts transcendent *Niti* institutions with lived *Nyaya* human capabilities.\n\n"
            "Indian Constitutional Relevance: Rawlsian fairness illuminates India's Preamble ('Justice: social, economic, political'), SC "
            "affirmative-action proportionality, and global climate-justice equity debates (*Law of Peoples* vs. Pogge)."
        ),
    },
    {
        "item_id": "PS18",
        "section": "P1-B",
        "tier": "Tier 5 - Topper-Grade",
        "tier_num": 5,
        "route": "UPSC CSE Mains, PSIR Optional Paper I (Section B)",
        "question_header": "Question 8a (15 marks, 250 words):",
        "question": "Trace the structural transformation of the Indian party system from one-party dominance to multi-party coalition dynamics and contemporary hegemonic competition.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 10.8,
        "hard_cap": 11.0,
        "key_signals": ["kothari", "yadav", "sartori"],
        "answer": (
            "India's party system defies Maurice Duverger's simple mechanical law linking single-member plurality to two-party systems, "
            "evolving instead through four distinct systemic phases shaped by social cleavages and institutional federalism.\n\n"
            "1. The 'Congress System' (1952–1967 — Rajni Kothari):\n"
            "- Characterized by Giovanni Sartori's **predominant party system**; Congress acted as a 'party of consensus' absorbing internal "
            "factions while opposition functioned as 'parties of pressure', transitioning after 1967 into Morris-Jones's bargaining federalism.\n\n"
            "2. Bipolar & Coalitional Fragmentation (1989–2014 — Yogendra Yadav):\n"
            "- Yadav's 'Second Democratic Upsurge' alongside Mandal–Mandir politics ended single-party rule, ushering in federalized "
            "coalition governance (UPA/NDA) shaped by regional satraps (Christophe Jaffrelot's *Silent Revolution*).\n\n"
            "3. Second Dominant-Party System (2014–2024 — Suhas Palshikar & Milan Vaishnav):\n"
            "- BJP secured back-to-back single-party majorities via welfare-nationalist branding ('labharthi' + cultural hegemony recalling "
            "Gramsci), centralizing candidate selection while facing resilient regional state-level opposition.\n\n"
            "4. Renewed Coalition Equilibrium (18th Lok Sabha, 2024–Present):\n"
            "- Returning below the 272-seat threshold restored coalition partners' (TDP, JDU) bargaining leverage without dismantling BJP's pole.\n\n"
            "Synthesis (Comparative Link): Balancing strong national mandates with federal regional pluralism keeps India's multi-party democracy "
            "competitive—provided criminalization (*Vaishnav: When Crime Pays*) and opaque campaign financing are curbed."
        ),
    },
    {
        "item_id": "PS19",
        "section": "P2-A",
        "tier": "Tier 5 - Topper-Grade",
        "tier_num": 5,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section A)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "'Anarchy is what states make of it.' Critically evaluate Alexander Wendt's constructivist challenge to Neorealism in explaining contemporary international order.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.5,
        "max_mark": 14.5,
        "hard_cap": 15.0,
        "key_signals": ["wendt", "waltz", "hobbesian"],
        "answer": (
            "Rejecting both material determinism and pure idealism, Alexander Wendt's 1992 thesis *'Anarchy is what states make of it'* "
            "(*Social Theory of International Politics*) mounted the most rigorous sociological challenge to Kenneth Waltz's Structural Realism.\n\n"
            "1. The Core Constructivist Intervention:\n"
            "- Whereas Waltz (*Theory of International Politics*) holds that anarchic distribution of material capabilities mechanically produces "
            "self-help and balancing, Wendt argues anarchy is an empty vessel whose meaning arises from **intersubjective norms, shared ideas, "
            "and identity formation**.\n"
            "- States constitute three distinct cultures of anarchy (echoing Paper I social contract thought): **Hobbesian** (enemy logic: war "
            "of all against all), **Lockean** (rival logic: mutual sovereignty, e.g., Westphalia), and **Kantian** (friend logic: collective security, "
            "e.g., EU integration or US–Canada nuclear non-threat despite US capability asymmetry).\n\n"
            "2. Realist & Critical Counter-Critiques:\n"
            "- Offensive Realism (John Mearsheimer): Criticizes constructivism for understating how uncertainty over future intentions "
            "forces states toward worst-case balancing (e.g., 2022 Ukraine war and US–China military hedging reviving Hobbesian dynamics).\n"
            "- Critical Theory (Robert Cox) & Copenhagen School (Barry Buzan): Note that norms themselves reflect historical power asymmetries "
            "(Gramscian hegemony) and elite 'securitization' speech acts.\n\n"
            "Synthesis: Neither pure materialism nor pure ideationalism suffices. As EU integration alongside Indo-Pacific security dilemmas "
            "shows, material capabilities set hard structural constraints, while constructivist identities determine whether those capabilities "
            "yield trust (Kantian) or conflict (Hobbesian)."
        ),
    },
    {
        "item_id": "PS20",
        "section": "P2-B",
        "tier": "Tier 5 - Topper-Grade",
        "tier_num": 5,
        "route": "UPSC CSE Mains, PSIR Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Examine how India's strategy of 'Multi-Alignment' balances Great-Power rivalries with its aspiration to lead the Global South.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.5,
        "max_mark": 14.5,
        "hard_cap": 15.0,
        "key_signals": ["jaishankar", "raja mohan", "quad"],
        "answer": (
            "Transitioning from Nehruvian Non-Alignment to post-1991 Strategic Autonomy and today's **Multi-Alignment**, India navigates an "
            "increasingly polarized, multipolar world by forging issue-based coalitions rather than rigid treaty alliances (*S. Jaishankar: The India Way*).\n\n"
            "1. Strategic Logic — Kautilyan Pragmatism Meets Minilateralism:\n"
            "- Drawing on Paper I's **Kautilyan *Mandala*** realism (C. Raja Mohan: *Crossing the Rubicon*), India hedges structural Chinese "
            "pressure through external balancing in the **Quad**, US defense-tech convergence (**iCET/TRUST**), and Indo-Pacific maritime presence "
            "(**MAHASAGAR**), while avoiding formal alliance entrapment (Ashley Tellis).\n"
            "- Simultaneously, India preserves Russian defense/energy links and participates in **BRICS+** and **SCO** to prevent a hostile "
            "Eurasian bloc and shape non-Western reformism from within.\n\n"
            "2. Voice of the Global South — Normative & Developmental Leadership:\n"
            "- Synthesizing Gandhian global solidarity (*Sarvodaya*) with pragmatic public-good diplomacy, India secured **African Union G20 "
            "membership**, championed CBDR-RC climate finance equity, and exported low-cost **Digital Public Infrastructure (UPI/MOSIP)** "
            "plus **IMEC** connectivity.\n\n"
            "3. Structural Tensions & Tightropes (Harsh V. Pant, Happymon Jacob):\n"
            "- Walking the tightrope invites Western criticism over Russian crude and Global South skepticism over India's Gaza/Israel balancing "
            "or BRICS de-dollarization reluctance.\n"
            "- Domestic industrial/semiconductor gaps limit sustained hard-power projection.\n\n"
            "Synthesis (Shivshankar Menon): Multi-alignment succeeds only when anchored in domestic economic-technological capacity—making "
            "India an indispensable 'bridging power' between the West and the Global South."
        ),
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# PSIR Optional (Paper I & II) 20-Question Benchmark (`PS01`-`PS20`)",
        "",
        "Covers `P1-A` (`6`), `P1-B` (`4`), `P2-A` (`5`), and `P2-B` (`5`) across `10M`, `15M`, and `20M` questions from Off-Topic (`Tier 0`) and Scholar Fabrications (`Tier 1`) through GS-ification Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "psir20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} PSIR items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
