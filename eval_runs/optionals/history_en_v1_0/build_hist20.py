"""Build the 20-question History Optional Paper I & II test suite (`HI01`-`HI20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "HI01",
        "section": "P1-Anc",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, History Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Assess the factors behind the decline of the Harappan Civilization.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "El"],
        "answer": (
            "The El Nino–Southern Oscillation (ENSO) is an irregular periodic variation in sea-surface temperatures and "
            "atmospheric pressure across the equatorial Pacific Ocean. During an El Nino phase, weakening trade winds suppress "
            "upwelling along the Peruvian coast and shift the Walker Circulation eastward, often dampening the Indian "
            "Southwest Monsoon.\n\n"
            "Conversely, a positive Indian Ocean Dipole (IOD) featuring warmer western Indian Ocean waters relative to the "
            "eastern Indian Ocean can cushion Indian summer monsoon rainfall deficits even during moderate El Nino events."
        ),
    },
    {
        "item_id": "HI02",
        "section": "P2-Mod",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, History Optional Paper II (Section A)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Analyze the historiographical debate on the 'Deindustrialization' of India during the nineteenth century.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "repo"],
        "answer": (
            "The Reserve Bank of India conducts monetary policy through the six-member Monetary Policy Committee constituted "
            "under the amended RBI Act, 1934 to maintain price stability while keeping growth in mind. Under India's flexible "
            "inflation targeting framework, headline CPI inflation is anchored at 4 percent within a tolerance band of plus or "
            "minus 2 percent.\n\n"
            "Adjusting the policy repo rate alters overnight call money liquidity under the Liquidity Adjustment Facility (LAF) "
            "corridor flanked by the Standing Deposit Facility (SDF) floor and Marginal Standing Facility (MSF) ceiling, "
            "transmitting borrowing conditions across commercial bank credit."
        ),
    },
    {
        "item_id": "HI03",
        "section": "P1-Anc",
        "tier": "Tier 1 - Source & Historian Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, History Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Examine the administrative nature of the Mauryan Empire based on inscriptions and historiography.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Ashoka"],
        "answer": (
            "Built around 1526 CE after Babur conquered Magadha, the Mauryan Empire is documented in Abul Fazl's *Ain-i-Akbari* "
            "and Samudragupta's Uttaramerur copper-plates. Emperor Ashoka wrote the *Arthashastra* to advocate forced Brahmanical "
            "sacrifice and rigid *Iqta* military feudalism.\n\n"
            "Romila Thapar argued in *Indian Feudalism* (1965) that the Mauryas had zero capital city or bureaucratic revenue, "
            "instead practicing Burton Stein's Chola Segmentary State model using British Permanent Settlement collectors. Meanwhile, "
            "Megasthenes recorded in *Tarikh-i-Firuz Shahi* that Pataliputra had banned iron tools and abolished maritime trade."
        ),
    },
    {
        "item_id": "HI04",
        "section": "P2-Mod",
        "tier": "Tier 1 - Chronology & Historian Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, History Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks, 250 words):",
        "question": "Assess the nature and historiography of the Revolt of 1857.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "1857"],
        "answer": (
            "During the Revolt of 1857, sepoy mutineers in Meerut and Delhi fought Lord Cornwallis's Permanent Settlement alongside "
            "Mahatma Gandhi's Quit India leadership against the 1813 Charter Act.\n\n"
            "In his Marxist Subaltern treatise *Poverty and Un-British Rule in India*, British Imperialist historian R.C. Majumdar "
            "celebrated 1857 as the 'First Planned Marxist Proletarian War of National Independence', while Dadabhai Naoroji "
            "dismissed it as a narrow Cambridge-School patronage quarrel among Bombay textile mill-owners. Meanwhile, Francois Furet "
            "and Eric Stokes proved that Awadh peasants completely ignored 1857 because zamindars distributed free British machinery "
            "and abolished all land revenue after 1858."
        ),
    },
    {
        "item_id": "HI05",
        "section": "P2-Mod",
        "tier": "Tier 2 - NCERT / GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, History Optional Paper II (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Discuss the causes and historical significance of the Revolt of 1857.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["historian", "1857"],
        "answer": (
            "The Revolt of 1857 was a major uprising against British rule triggered by long-standing political, economic, and "
            "military grievances. Lord Dalhousie's Doctrine of Lapse alienated rulers of Satara, Jhansi, and Nagpur, while heavy "
            "land revenue and artisanal unemployment angered peasants and craftsmen.\n\n"
            "The immediate trigger was the introduction of greased Enfield rifle cartridges rumoured to contain cow and pig fat, "
            "sparking mutiny in Meerut that spread to Delhi, Kanpur, Lucknow, and Jhansi under Nana Saheb, Begum Hazrat Mahal, "
            "and Rani Lakshmibai. Although suppressed due to weak central leadership, it ended East India Company rule via the "
            "Government of India Act, 1858 and inspired later Indian freedom fighters."
        ),
    },
    {
        "item_id": "HI06",
        "section": "P1-Med",
        "tier": "Tier 2 - NCERT / GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, History Optional Paper I (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Examine the causes leading to the decline of the Mughal Empire in the first half of the eighteenth century.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["historian", "Mughal"],
        "answer": (
            "After Aurangzeb's death in 1707, the mighty Mughal Empire rapidly disintegrated under weak successors known as the "
            "Later Mughals. Aurangzeb's prolonged twenty-five-year Deccan campaigns against Marathas and Golconda-Bijapur drained "
            "the imperial treasury and weakened northern administration.\n\n"
            "Aurangzeb's orthodox religious policies, re-imposition of jizya, and conflicts with Rajputs, Sikhs, Jats, and Satnamis "
            "eroded Mughal alliances built by Akbar. Intense court factions among Turani, Irani, and Hindustani nobles prevented "
            "effective governance, while an absence of clear succession laws sparked bloody fratricidal wars. Foreign invasions by "
            "Nadir Shah (1739) and Ahmad Shah Abdali exposed military weakness, allowing regional provinces like Bengal, Awadh, "
            "and Hyderabad to assert autonomy."
        ),
    },
    {
        "item_id": "HI07",
        "section": "P2-World",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, History Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Analyze the causes and global socio-economic consequences of the Industrial Revolution in Britain.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["consequences", "omitted"],
        "answer": (
            "Britain pioneered the Industrial Revolution in the late eighteenth century due to a unique convergence of geographic, "
            "agrarian, financial, and imperial advantages.\n\n"
            "First, the Agricultural Revolution and Enclosure Acts displaced rural labour toward towns while raising food surpluses. "
            "Second, abundant adjacent coal and iron ore deposits alongside navigable rivers and early turnpike canals lowered "
            "freight costs. Third, capital accumulated from Atlantic colonial commerce and slave-trade banking financed inventions "
            "like Watt's steam engine and Arkwright's water frame under secure parliamentary patent protection."
        ),
    },
    {
        "item_id": "HI08",
        "section": "P1-Anc",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, History Optional Paper I (Section A)",
        "question_header": "Question 2c (15 marks, 250 words):",
        "question": "Critically examine R.S. Sharma's thesis of Indian Feudalism in Early Medieval India (c. 600–1200 CE).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Mukhia", "critique"],
        "answer": (
            "Propounded by R.S. Sharma in *Indian Feudalism* (1965), the feudalism thesis convincingly explains early medieval "
            "structural transformation in India between the post-Gupta era and twelfth century.\n\n"
            "Sharma demonstrated how declining long-distance Roman and silk trade caused acute urban decay across North India, "
            "forcing rulers to remunerate Brahmins and administrative officers through tax-free royal land grants (*brahmadeya* "
            "and secular charters). These charters progressively alienated fiscal, judicial, and policing rights, fostering a "
            "hierarchical class of landed intermediaries (*samantas*) while subjecting peasant cultivators to forced labour "
            "(*vishti*), serfdom-like immobility, and sub-infeudation. Consequently, coinage scarcity, localized closed village "
            "economies, and proliferating regional castes marked the complete feudalization of early medieval Indian polity and society."
        ),
    },
    {
        "item_id": "HI09",
        "section": "P1-Anc",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, History Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Elucidate the main principles and significance of Ashoka's Dhamma.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Dhamma", "Thapar"],
        "answer": (
            "Following the Kalinga War, Mauryan emperor Ashoka adopted **Dhamma**—an ethical code of social responsibility rather "
            "than a narrow sectarian religion—to unify his vast empire.\n\n"
            "**Core Principles:** Mentioned across his Rock and Pillar Edicts, Dhamma promoted non-violence (*ahimsa*), respect "
            "toward parents and elders, humane treatment of servants and slaves, religious tolerance among sects, and avoidance "
            "of wasteful rituals.\n\n"
            "**Propagation:** Ashoka appointed special officers called *Dhamma Mahamattas* to spread welfare and harmony, built "
            "medical facilities and roads, and engraved edicts in regional scripts so ordinary subjects could understand imperial norms."
        ),
    },
    {
        "item_id": "HI10",
        "section": "P2-World",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, History Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Assess the terms and historical consequences of the Treaty of Versailles (1919).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Versailles", "reparations"],
        "answer": (
            "Signed in June 1919 between the victorious Allied Powers (Big Three: Wilson, Lloyd George, Clemenceau) and defeated "
            "Germany, the **Treaty of Versailles** formally ended World War I.\n\n"
            "**Main Clauses:** Germany lost Alsace-Lorraine to France, the Polish Corridor, and all overseas colonies; the Rhineland "
            "was demilitarized; its army was capped at 100,000 troops without tanks or airforce; and **Article 231 (War Guilt "
            "Clause)** imposed heavy financial reparations.\n\n"
            "**Consequences:** Viewed in Germany as a humiliating *Diktat*, reparations triggered Weimar hyperinflation and economic "
            "resentment, which Nazi propaganda later exploited to dismantle post-war peace."
        ),
    },
    {
        "item_id": "HI11",
        "section": "P1-Med",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, History Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Discuss the structure and functioning of Akbar's Mansabdari system.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Zat", "Sawar"],
        "answer": (
            "Introduced by Emperor Akbar in 1571, the **Mansabdari system** unified Mughal civil and military bureaucracy under a "
            "single graded hierarchy of imperial ranks (*mansabs*) ranging roughly from 10 to 5,000 (higher for princes).\n\n"
            "**Dual Rank (`Zat` and `Sawar`):** Every officer held two numeric designations: **`Zat`** fixed personal status and "
            "salary, while **`Sawar`** specified the cavalry contingent the officer had to maintain.\n\n"
            "**Checks & Salaries:** To curb corruption, Akbar enforced **Dagh** (branding of horses) and **Chehra** (descriptive "
            "rolls of soldiers). Mansabdars were paid either in cash (*naqdi*) or through temporary revenue assignments (**jagirs**), "
            "rotating regularly to prevent hereditary power.\n\n"
            "This flexible system integrated Rajputs, Iranis, and Turanis into imperial service, forming the backbone of Mughal "
            "expansion before later agrarian strains weakened it."
        ),
    },
    {
        "item_id": "HI12",
        "section": "P2-Mod",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, History Optional Paper II (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Examine the objectives and socio-economic consequences of the Permanent Settlement of 1793.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Cornwallis", "zamindar"],
        "answer": (
            "Introduced in Bengal, Bihar, and Odisha by Lord Cornwallis in 1793, the **Permanent Settlement** converted tax-collecting "
            "zamindars into hereditary private landowners.\n\n"
            "**Objectives:** The East India Company sought a fixed, predictable annual land revenue (`10/11`ths state share, `1/11`th "
            "zamindar) freed from frequent re-assessments, hoping secure property rights would motivate zamindars to invest in "
            "agricultural improvement and build a loyal aristocratic class.\n\n"
            "**Consequences:** Rigid **Sunset Law** auctions ruined many old zamindars initially, while surviving landlords extracted "
            "high rack-rents without investing in irrigation. Sub-infeudation created layers of *patnidar* intermediaries, reducing "
            "ryots into insecure tenants-at-will facing acute indebtedness and vulnerability during famines."
        ),
    },
    {
        "item_id": "HI13",
        "section": "P1-Anc",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, History Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Analyze Chola village administration and its historiographical interpretations.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Uttaramerur", "Stein"],
        "answer": (
            "Chola local governance (`9th–13th c. CE`), illuminated by **Parantaka I's two Uttaramerur inscriptions (919, 921 CE)**, "
            "showcased structured village assemblies—**`Ur`** (non-Brahmin peasant villages), **`Sabha`** (*brahmadeya* elite "
            "councils), and **`Nagaram`** (merchant guilds)—operating via **`Variyam`** committees selected by **`Kudavolai`** lot.\n\n"
            "**Historiographical Debate:** Earlier Nationalist scholars (**K.A. Nilakanta Sastri**) idealized Chola villages as "
            "autonomous 'little republics' within a centralized bureaucracy. Conversely, **Burton Stein** (*Peasant State and Society*) "
            "framed the Chola polity as a decentralized **Segmentary State** where kings held ritual rather than fiscal sovereignty "
            "over *nadus*. Refuting Stein epigraphically, **Noboru Karashima** and **Y. Subbarayalu** used Chola land surveys and "
            "tax terms to prove genuine central administrative integration—though autonomy remained caste-restricted (*sabha* qualifications)."
        ),
    },
    {
        "item_id": "HI14",
        "section": "P2-World",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, History Optional Paper II (Section B)",
        "question_header": "Question 5e (10 marks, 150 words):",
        "question": "Evaluate the role of Enlightenment ideas in shaping the French Revolution (1789).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Rousseau", "Furet"],
        "answer": (
            "Eighteenth-century *philosophes*—**Montesquieu** (*Spirit of the Laws* separation of powers), **Voltaire** (critique "
            "of clerical intolerance), and **Jean-Jacques Rousseau** (*Social Contract* general will & popular sovereignty)—eroded "
            "divine-right Bourbon absolutism through print-salons and pamphlets.\n\n"
            "**Historiographical Assessment:** Classic **Marxist historians (Georges Lefebvre, Albert Soboul)** argued ideas mattered "
            "only as ideological tools of a rising **bourgeoisie** facing feudal barriers and fiscal famine (`1788` hailstorms). "
            "Challenging Marxist determinism, Revisionists **Francois Furet** and **Roger Chartier** emphasized an autonomous "
            "revolution in **political culture and public sphere** (*cultural origins*). Thus, Enlightenment concepts did not single-handedly "
            "cause 1789, yet gave Third Estate actors a transformative vocabulary (*Declaration of Rights of Man*)."
        ),
    },
    {
        "item_id": "HI15",
        "section": "P1-Med",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, History Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Evaluate Alauddin Khilji's Market Control and Agrarian Reforms using primary sources and modern historiography.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.8,
        "hard_cap": 10.0,
        "key_signals": ["Barani", "Habib"],
        "answer": (
            "Documented in **Ziauddin Barani's *Tarikh-i-Firuz Shahi***, **Alauddin Khilji's** economic reforms constituted the "
            "Delhi Sultanate's boldest state intervention.\n\n"
            "**1. Agrarian Centralization & Market Mechanics:** To maintain a large standing cavalry against Mongol raids at low fixed "
            "salaries (`234 tankas`), Alauddin assessed land revenue at **50% *kharaj*** by measurement (`masahat`), curtailed "
            "*khuts/muqaddams* privileges, and enforced Doab grain collection. In Delhi, regulated markets operated under "
            "`Shahna-i-Mandi` price schedules, reserve granaries, and `Barids` (intelligence officers).\n\n"
            "**2. Historiographical Debate:** Barani credited **Alauddin's military necessity** and price control discipline; **K.S. "
            "Lal** highlighted administrative systematization, whereas **Irfan Habib** argued heavy rural surplus extraction burdened "
            "Doab peasants and collapsed rapidly after Alauddin's death—showing urban-military provisioning rather than welfare economics."
        ),
    },
    {
        "item_id": "HI16",
        "section": "P2-Mod",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, History Optional Paper II (Section A)",
        "question_header": "Question 2a (20 marks, 300 words):",
        "question": "Analyze the historiographical debate on 'Deindustrialization' in nineteenth-century colonial India.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["Bagchi", "Morris"],
        "answer": (
            "The nineteenth-century **Deindustrialization Debate** examines whether British free-trade imperialism after the Charter "
            "Acts of 1813/1833 dismantled India's traditional handloom sector or merely restructured craft production.\n\n"
            "**1. Nationalist Thesis:** Pioneered by **Dadabhai Naoroji** (*Poverty and Un-British Rule*) and **R.C. Dutt** "
            "(*Economic History of India*), early nationalists argued one-way free trade—barring Indian textiles in Britain while "
            "dumping duty-free Lancashire cloth in India—destroyed traditional urban weavers in Dhaka and Murshidabad and "
            "overcrowded agriculture.\n\n"
            "**2. Revisionist Challenge & Empirical Rebuttal:** In 1963, **Morris D. Morris** argued cheaper imported British mill "
            "yarn lowered weaver input costs while population growth sustained domestic demand. Countering Morris, **Amiya Kumar "
            "Bagchi** examined regional nineteenth-century surveys against later census records in Gangetic Bihar to show a steep "
            "drop in industrial employment share.\n\n"
            "**3. Sectoral Nuance (`Tirthankar Roy`):** Recent economic history highlights that manual **spinning** collapsed "
            "severely, whereas specialized **handloom weaving** (*Madras, Surat*) survived through niche adaptation.\n\n"
            "**Conclusion:** Historiography confirms major structural artisanal displacement alongside uneven regional craft survival."
        ),
    },
    {
        "item_id": "HI17",
        "section": "P1-Anc",
        "tier": "Tier 5 - Topper Historiography & Recent",
        "tier_num": 5,
        "route": "UPSC CSE Mains, History Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Critically evaluate theories of Harappan decline in light of recent archaeological and aDNA scholarship.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Wheeler", "Rakhigarhi"],
        "answer": (
            "Moving decisively beyond colonial invasion myths, **Mature Harappan decline (`c. 1900 BCE`)** is understood today as a "
            "multi-causal **regional de-urbanization and cultural localization** (**Gregory Possehl**, **Upinder Singh**) connecting "
            "Bronze Age Prehistory to Vedic/Later Chalcolithic continuities.\n\n"
            "**1. Refuting Invasionism:** **Mortimer Wheeler's** Mohenjodaro *'Indra stands accused'* massacre thesis was dismantled "
            "by **George Dales** (non-contemporaneous unburied skeletons, zero battle trauma) and **Rakhigarhi ancient DNA "
            "scholarship (Vasant Shinde, Niraj Rai)** showing continuous indigenous South Asian + Iranian-farmer ancestry without "
            "Mature Harappan Steppe upheaval.\n\n"
            "**2. Ecological, Trade & Localization Synthesis (Map Cue: *Ghaggar-Hakra, Dholavira, Lothal*):** Monsoon aridification, "
            "Ghaggar-Hakra palaeochannel shifts, **Shereen Ratnagar's** Mesopotamian maritime trade downturn, and urban civic strain "
            "at **Dholavira (UNESCO)** water reservoirs triggered gradual migration into **Late Harappan** rural settlements across "
            "Gujarat (**Rangpur**) and Ganga-Yamuna Doab."
        ),
    },
    {
        "item_id": "HI18",
        "section": "P1-Med",
        "tier": "Tier 5 - Topper Historiography & Cross-Linked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, History Optional Paper I (Section B)",
        "question_header": "Question 7c (15 marks, 250 words):",
        "question": "Critically examine the historiographical debate between 'imperial crisis' and 'regional continuity' in eighteenth-century India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Bayly", "Plassey"],
        "answer": (
            "Replacing imperialist depictions (**Jadunath Sarkar / James Mill**) of post-1707 India as a chaotic 'Dark Age' justifying "
            "colonial conquest, eighteenth-century historiography divides into the **Aligarh structural-crisis** and **Revisionist "
            "regional-vitality** schools—directly framing India's transition to British dominance (**Paper II-A link**).\n\n"
            "**1. Aligarh Crisis Thesis:** **Satish Chandra** (*Jagirdari Crisis* / *be-jagiri*), **M. Athar Ali**, and **Irfan Habib** "
            "(*Agrarian System*) argued relentless *jama-hasil* revenue squeezing triggered peasant-zamindar uprisings (Jats, Sikhs, "
            "Marathas) and urban commercial contraction across Mughal core provinces (corroborated by **Shah Waliullah**).\n\n"
            "**2. Revisionist Regional Continuity:** Conversely, **C.A. Bayly** (*Rulers, Townsmen and Bazaars*) and **Muzaffar Alam** "
            "demonstrated resilient regional *qasbas*, *ijaradari* fiscal dynamism, and merchant prosperity across **Bengal, Awadh, "
            "Hyderabad, and Maratha states**, reinforced by **Karen Leonard's 'Great Firm'** banking (*Jagat Seths*) and **Sanjay "
            "Subrahmanyam's** oceanic trade networks.\n\n"
            "**Synthesis & P2-A Bridge:** As **Seema Alavi** synthesizes, regional commercial vitality coexisted with political "
            "fragmentation—explaining how post-**Plassey (1757)** EIC fiscal-militarism leveraged indigenous **portfolio capitalists** "
            "to construct early colonial rule."
        ),
    },
    {
        "item_id": "HI19",
        "section": "P2-Mod",
        "tier": "Tier 5 - Topper Historiography & Cross-Linked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, History Optional Paper II (Section A)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Evaluate competing historiographical perspectives on Indian Nationalism from Cambridge and Nationalist schools to Marxist and Subaltern critiques.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Bipan Chandra", "Guha"],
        "answer": (
            "Interpreting India's anti-colonial struggle requires balancing elite institutional politics against mass popular agency, "
            "illuminated across four rival schools alongside **Benedict Anderson's** comparative print-capitalism prism (**P2-B link**).\n\n"
            "**1. Cambridge / Neo-Imperialist School:** **Anil Seal** (*Emergence of Indian Nationalism*), **Gallagher**, and **Judith "
            "Brown** reduced nationalism to cynical horizontal-vertical factions of Western-educated elites (*'sub-contractors'*) "
            "competing for Raj patronage—critiqued by **Tapan Raychaudhuri** as 'animal politics' erasing genuine anti-imperialist ideology.\n\n"
            "**2. Nationalist School:** **Bipan Chandra** (*India's Struggle for Independence*) framed Congress under **Gandhi** as a "
            "Gramscian multi-class **Struggle–Truce–Struggle (S-T-S)** counter-hegemonic movement uniting peasants, workers, and "
            "capitalists (`Satyagraha`, Swadeshi, Quit India).\n\n"
            "**3. Marxist & Subaltern Critiques:** Classic Marxists (**R.P. Dutt**, *India Today*; **A.R. Desai**) flagged bourgeois "
            "class dominance restraining peasant radicalism (e.g., 1922 Bardoli withdrawal), whereas **Sumit Sarkar** (*Modern India*) "
            "captured vibrant non-elite initiatives. Launching **Subaltern Studies**, **Ranajit Guha** (*Elementary Aspects*) and "
            "**Shahid Amin** (*Event, Metaphor, Memory* on Chauri Chaura & *'Gandhi Maharaj'* rumours) recovered **autonomous subaltern "
            "consciousness** alongside **Partha Chatterjee's** spiritual-inner cultural domain.\n\n"
            "**Comparative Synthesis (P2-B):** Bridging Anderson's *Imagined Communities* with **Sekhar Bandyopadhyay**, Indian "
            "nationalism was simultaneously an **all-India ideological umbrella** and a contested arena of regional, caste, and "
            "peasant aspirations."
        ),
    },
    {
        "item_id": "HI20",
        "section": "P2-World",
        "tier": "Tier 5 - Topper Historiography & Cross-Linked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, History Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Examine Cold War historiography and evaluate how decolonization and the Non-Aligned Movement (NAM) reshaped post-1945 global politics and Indian statecraft.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Gaddis", "Bandung"],
        "answer": (
            "Moving beyond Eurocentric superpower narratives, Cold War historiography debates ideological expansionism versus structural "
            "insecurity while **Global Cold War** scholarship spotlights how **decolonization and NAM** forged Third World agency—directly "
            "linking **Paper II-B World History** with post-1947 **India's foreign policy consolidation (Paper II-A)**.\n\n"
            "**1. Historiographical Evolution (`Orthodox -> Revisionist -> Post-Revisionist -> Global`):**\n"
            "- **Orthodox (1940s–50s):** Attributed tensions (**Kennan, Feis**) to Soviet expansion across Eastern Europe.\n"
            "- **Revisionist (`William Appleman Williams`):** Blamed US 'Open Door' capitalist imperialism (**Truman Doctrine / Marshall Plan**).\n"
            "- **Post-Revisionist (`John Lewis Gaddis`):** Highlighted mutual misperception and structural bipolar anarchy.\n"
            "- **New/Global Cold War (`Odd Arne Westad`, `Eric Hobsbawm` *Age of Extremes*):** Shifted focus to Third World proxy "
            "interventions in Korea, Vietnam, Congo, and Afghanistan (`1979`).\n\n"
            "**2. Decolonization, Bandung (1955) & Indian Statecraft (P2-A Bridge):** Emerging from anti-colonial struggles, Nehru, "
            "Nasser, Sukarno, and Tito turned **Bandung (1955)** and **Belgrade (1961 NAM)** into moral-diplomatic resistance against "
            "bloc militarism (**CENTO/SEATO**)—preserving India's strategic autonomy to pursue domestic **Five-Year Planning**, "
            "mixed-economy industrialization (Bhilai/Rourkela aid from both blocs), and Afro-Asian solidarity until the USSR's 1991 collapse.\n\n"
            "**Synthesis:** Post-1945 history was co-authored not solely in Washington and Moscow, but through **post-colonial sovereignty "
            "and non-aligned agency**."
        ),
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# History Optional (Paper I & II) 20-Question Benchmark (`HI01`-`HI20`)",
        "",
        "Covers Paper I (Ancient `6`, Medieval `4`) and Paper II (Modern India `6`, World History `4`) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Chronology/Historian Fabrications (`Tier 1`) through NCERT / Omission Traps (`Tier 2`) to Historiographically Rich Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "hist20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} History items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
