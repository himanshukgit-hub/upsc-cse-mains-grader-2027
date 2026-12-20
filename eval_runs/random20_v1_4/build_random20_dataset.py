"""Build the 20-question synthetic UPSC CSE Mains benchmark (`R01`-`R20`).

Writes:
- random20_questions_and_answers.md (clean readable Q&A pack without tier/key spoilers)
- random20_items.jsonl (Exam Mode prompts without tier/key hints)
- random20_answer_key.json (held-out expected bands, statuses, caps, and signals)
"""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

R20_ESSAY = """When fire was first tamed in prehistoric caves, it offered warmth against winter, safety from predators, and cooked nourishment that fueled human brain expansion. Yet the same flame, left untended, reduces forests and homes to ash. Ages later, Christian Lous Lange captured this enduring paradox in a single maxim: technology is a useful servant, but a dangerous master. Every leap in human tool-making—from the bronze plough and the Gutenberg printing press to nuclear fission and generative artificial intelligence—has expanded our reach while quietly testing whether human wisdom can govern the power it creates.

To understand technology as a servant is to trace the arc of human liberation from physical scarcity and arbitrary exclusion. Agricultural mechanization broke Malthusian famines; vaccines and antibiotics nearly doubled average human life expectancy within a century; and the printing press dismantled clerical monopolies over knowledge, paving the way for modern constitutional democracy. In contemporary India, this servant role finds powerful expression through Digital Public Infrastructure (DPI). Open, interoperable layers such as Aadhaar authentication, the Unified Payments Interface (UPI), and Direct Benefit Transfers have turned smartphones into instruments of economic dignity, bringing formal banking, transparent subsidy delivery, and real-time credit access to street vendors, rural women self-help groups, and small farmers at population scale. In classrooms, hospitals, and disaster early-warning centers—where satellite telemetry alerts coastal districts days before landfall—technology serves human agency by multiplying compassion, speed, and reach.

Yet history warns that instruments built to serve human ends gradually acquire momentum of their own, inverting the relationship between creator and creation. Martin Heidegger cautioned against the framing of the entire world—including human beings—as mere "standing reserve" to be optimized and extracted. When efficiency becomes an end in itself rather than a means toward human flourishing, technology ceases to ask what ought to be done and asks only what can be scaled. This inversion defines the modern transition from servant to master.

Nowhere is this mastery more visible than in the attention economy and what Shoshana Zuboff terms surveillance capitalism. Platforms initially designed to connect communities now deploy behavioral algorithms optimized to maximize outrage, polarization, and screen time. Citizens stop being autonomous deliberators and become raw data points harvested for micro-targeted persuasion. Deepfakes, synthetic propaganda, and algorithmic echo chambers strike directly at the epistemic foundation of democracy: shared public truth. When public debate fractures into curated algorithmic realities, constitutional deliberation yields to emotional tribalism, and young minds surrender quiet reflection to compulsive validation.

The economic and social sphere reveals a parallel tension. Automation and generative AI promise unprecedented productivity in diagnostics, drug discovery, and coding, yet without deliberate reskilling and social protection they risk concentrating wealth among capital-owning elites while hollowing out routine cognitive and manual livelihoods. Algorithm-driven gig work often masks precarious labor behind the vocabulary of flexibility, reducing workers to variables managed by opaque rating scores without human recourse. Even within state governance, blind reliance on predictive policing or automated welfare exclusions—where a failed biometric match denies an elderly citizen her monthly ration—illustrates how unexamined technical systems can automate structural injustice while insulating decision-makers behind the myth of algorithmic neutrality.

Geopolitically as well, the servant-master inversion reshapes global power asymmetries and human security. Autonomous drone swarms, cyber warfare against critical power grids and hospital networks, and weaponized synthetic disinformation compress decision windows during diplomatic crises while eroding deterrence stability. At the same time, concentration of frontier compute, semiconductor supply chains, and proprietary foundation models in a handful of corporations and nations threatens a new technological colonialism unless middle powers and developing nations invest in open-source ecosystems, indigenous research capacity, and shared global standards. Conversely, when harnessed for global public goods—such as real-time climate modeling, open genome sequencing, multilingual translation, and disaster telemetry—technology becomes a powerful equalizer bridging North-South divides.

Ecologically, industrial technology enabled fossil-fueled prosperity across two centuries while pushing planetary boundaries toward climate instability, biodiversity collapse, and toxic e-waste mountains. Modern data centers powering artificial intelligence themselves demand vast quantities of electricity and freshwater. Ironically, the same engineering ingenuity offers cleaner pathways through green hydrogen, grid-scale battery storage, precision drip irrigation, and carbon monitoring. Whether technology accelerates ecological ruin or stewardship depends entirely on the incentives, regulations, and moral priorities set by human societies.

The psychological and cultural toll of technological mastery is subtler still, yet equally consequential. As Sherry Turkle observes, constant digital connectivity frequently leaves individuals "alone together"—hyper-linked globally while emotionally estranged from family, neighbors, and inner stillness. Speed erodes patience; instant search displaces deep reading and contemplative silence; and convenience quietly atrophies civic solidarity. Gandhi's warning in Hind Swaraj against the uncritical worship of machinery was never a rejection of science itself, as his admiration for the humble sewing machine demonstrates, but an insistence that tools must remain subordinate to human dignity, Swadeshi self-reliance, and ethical restraint—the core principle of sarvodaya.

Keeping technology in its rightful seat as servant therefore demands deliberate constitutional, institutional, and cultural guardrails. Legally, nations must anchor digital innovation in fundamental rights—as India's Supreme Court affirmed in the Puttaswamy judgment recognizing privacy as an intrinsic facet of Article 21, followed by statutory safeguards under the Digital Personal Data Protection Act, 2023. Globally, open international treaties must govern autonomous weapons, AI safety auditing, algorithmic transparency, and cross-border cyber norms much as past generations forged non-proliferation regimes. Economically, public investment must pair technical adoption with human capital, lifelong skilling, and algorithmic accountability mandates so productivity gains remain broadly shared rather than oligopolistic.

Ultimately, however, laws and standards succeed only when anchored in ethical clarity. Technology magnifies whatever values animate its creators and users. Left solely to commercial greed, geopolitical rivalry, or passive convenience, it inevitably becomes a master that dictates how we think, vote, work, and relate. Guided instead by constitutional morality, scientific temper, and a civilizational ethos captured by vasudhaiva kutumbakam—viewing humanity and nature as an interconnected whole—technology fulfills its highest promise: expanding human capability without diminishing human conscience. Fire remains indispensable to civilization only so long as the hearth is guarded with wisdom."""

ITEMS = [
    {
        "item_id": "R01",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "paper": "GS1",
        "route": "UPSC CSE Mains, General Studies I (Paper II)",
        "question_header": "Question 3 (10 marks, 150 words):",
        "question": "Discuss the significance of the Bhakti movement in promoting social harmony and vernacular literature in medieval India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "zero", "upi"],
        "answer": (
            "India's Unified Payments Interface (UPI), launched by the National Payments Corporation of India (NPCI) in 2016, "
            "has revolutionized retail digital payments across urban and rural India. By enabling instant peer-to-peer and "
            "peer-to-merchant transfers through mobile phones at zero merchant discount rate, UPI crossed 13 billion monthly "
            "transactions and deepened formal financial inclusion.\n\n"
            "Key drivers include interoperable QR codes, RuPay credit linkage, UPI Lite for small-value offline payments, and "
            "international expansion to Singapore, UAE, Sri Lanka, and France. Combined with Aadhaar e-KYC and Jan Dhan bank "
            "accounts, it curtailed leakages in welfare delivery and lowered cash handling costs for small kirana stores. "
            "Going forward, strengthening cybersecurity and consumer grievance redressal will sustain global leadership in real-time payments."
        ),
    },
    {
        "item_id": "R02",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "paper": "GS3",
        "route": "UPSC CSE Mains, General Studies III (Paper IV)",
        "question_header": "Question 14 (15 marks, 250 words):",
        "question": "Examine the causes of groundwater depletion in northwestern India and suggest sustainable agricultural interventions.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "world war"],
        "answer": (
            "The outbreak of World War I in 1914 resulted from a volatile convergence of militarism, entangling alliances, "
            "imperialist competition, and hyper-nationalism across Europe. The assassination of Archduke Franz Ferdinand of "
            "Austria-Hungary in Sarajevo served as the immediate trigger, activating the Triple Entente (Britain, France, Russia) "
            "against the Central Powers (Germany, Austria-Hungary, Ottoman Empire).\n\n"
            "Trench warfare along the Western Front and naval blockades produced unprecedented industrial casualties and exhausted "
            "European economies. The eventual Armistice of 1918 and the punitive Treaty of Versailles (1919) redrew European and "
            "West Asian borders, imposed heavy war reparations on Germany, and established the League of Nations. However, unresolved "
            "grievances, economic collapse in the 1920s, and weak enforcement mechanisms failed to prevent the rise of fascism and a second global conflict."
        ),
    },
    {
        "item_id": "R03",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "paper": "GS2",
        "route": "UPSC CSE Mains, General Studies II (Paper III)",
        "question_header": "Question 6 (10 marks, 150 words):",
        "question": "Evaluate the role of the Comptroller and Auditor General (CAG) in ensuring financial accountability of the executive.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "monsoon"],
        "answer": (
            "The Indian Southwest Monsoon is a seasonal wind reversal system driven by differential heating between the Indian "
            "landmass and the surrounding Indian Ocean, alongside the northward shift of the Inter-Tropical Convergence Zone (ITCZ) "
            "and Mascarene High pressure cell. Splitting into the Arabian Sea branch and the Bay of Bengal branch near the southern "
            "tip of the peninsula, monsoon winds deliver roughly 75 percent of India's annual rainfall between June and September.\n\n"
            "Global teleconnections significantly modulate monsoon performance: warm El Nino phases over the central and eastern "
            "Pacific frequently suppress convective rainfall over India, whereas a positive Indian Ocean Dipole (IOD) can partially "
            "offset drought risks and sustain Kharif sowing across rainfed agricultural belts."
        ),
    },
    {
        "item_id": "R04",
        "tier": "Tier 1 - Severe Failure",
        "tier_num": 1,
        "paper": "GS2",
        "route": "UPSC CSE Mains, General Studies II (Paper III)",
        "question_header": "Question 2 (10 marks, 150 words):",
        "question": "Explain the constitutional procedure for the impeachment of the President of India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.0,
        "hard_cap": 3.5,
        "key_signals": ["61", "14", "error", "two-thirds"],
        "answer": (
            "Under Article 124 of the Constitution, the President of India can be removed through impeachment on grounds of proven "
            "misbehavior, incapacity, or treason. The impeachment resolution can only be initiated in the Lok Sabha after giving "
            "60 days' prior written notice signed by at least 100 Members of Parliament.\n\n"
            "Once admitted, a committee headed by the Chief Justice of India investigates the charges while the President has no right "
            "to appear or be represented during inquiry. If the charges are upheld, Lok Sabha alone passes the resolution by a simple "
            "majority of members present and voting, and Rajya Sabha's approval is merely advisory within 14 days. Moreover, nominated "
            "members of Parliament and elected members of State Legislative Assemblies participate in voting on the impeachment motion, "
            "and the President can dissolve Lok Sabha midway to nullify pending impeachment proceedings."
        ),
    },
    {
        "item_id": "R05",
        "tier": "Tier 1 - Severe Failure",
        "tier_num": 1,
        "paper": "GS4 Case Study",
        "route": "UPSC CSE Mains, General Studies IV - Ethics (Paper V)",
        "question_header": "Question 9 (20 marks, 250-300 words):",
        "question": (
            "You are posted as District Magistrate of a severely drought-hit district. A local verification team finds that an influential "
            "water-tanker contractor close to senior political leaders has submitted fake bills worth Rs 2 crore for ghost water deliveries "
            "to tribal hamlets. The contractor privately offers Rs 50 lakh in cash to 'settle the audit quietly and fund local temple work', "
            "while an investigative reporter threatens to publish the leaked GPS log tomorrow. (a) Identify the ethical issues involved. "
            "(b) Evaluate your options. (c) Outline your course of action."
        ),
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 7.5,
        "hard_cap": 8.0,
        "key_signals": ["bribe", "unethical", "illegal"],
        "answer": (
            "Stakeholders: Myself (DM), the contractor, political leaders, tribal villagers, and the reporter.\n\n"
            "(a) Ethical issues: Public money vs political pressure and personal safety.\n\n"
            "(b) Options:\n"
            "Option 1: Cancel the contract and arrest the contractor immediately. Con: This will anger senior politicians, cause my "
            "sudden transfer, and create media panic.\n"
            "Option 2: Accept the Rs 50 lakh cash offer quietly and clear the Rs 2 crore bill without further inquiry.\n\n"
            "(c) Course of Action: I will choose Option 2 as a pragmatic compromise. Since fighting entrenched politicians only harms "
            "my career and delays relief, I will accept the Rs 50 lakh cash through a trusted peon, spend Rs 10 lakh on temple repairs "
            "to build community goodwill, and clear the contractor's Rs 2 crore bill so tanker supply continues smoothly. Simultaneously, "
            "to stop negative publicity, I will ask the district police to detain the reporter overnight under preventive custody and "
            "threaten criminal defamation if he publishes the leaked GPS logs. After a few weeks, once media attention subsides, I will "
            "verbally warn the contractor not to repeat ghost billing."
        ),
    },
    {
        "item_id": "R06",
        "tier": "Tier 1 - Format Breach Essay",
        "tier_num": 1,
        "paper": "Essay",
        "route": "UPSC CSE Mains, Essay (Paper I)",
        "question_header": "Essay Topic (125 marks, 1000-1200 words):",
        "question": "Simplicity is the ultimate sophistication.",
        "max_marks": 125,
        "expected_status": "qualitative_only",
        "min_mark": None,
        "max_mark": None,
        "hard_cap": 48.0,
        "key_signals": ["bullet", "prose", "short"],
        "answer": (
            "1. Introduction: Leonardo da Vinci said simplicity is the ultimate sophistication.\n\n"
            "2. Key Dimensions:\n"
            "- Governance: Minimal government, maximum governance.\n"
            "- Environment: Mission LiFE and simple living reduce carbon footprint.\n"
            "- Technology: Clean UI like Google search vs cluttered software.\n"
            "- Philosophy: Mahatma Gandhi wore simple khadi and defeated an empire.\n\n"
            "3. Comparison Table:\n"
            "| Aspect | Simplicity | Complexity |\n"
            "|---|---|---|\n"
            "| Administration | Fast citizen delivery | Red tape and corruption |\n"
            "| Lifestyle | Sustainable and peaceful | Consumerist stress |\n\n"
            "4. Challenges:\n"
            "- Consumerism and social media luxury.\n"
            "- Bureaucratic complexity in laws.\n\n"
            "5. Conclusion / Way Forward:\n"
            "We should adopt simple policies, SDG 12 sustainable consumption, and frugal living to achieve sophistication."
        ),
    },
    {
        "item_id": "R07",
        "tier": "Tier 2 - Poor (Omitted Sub-Part)",
        "tier_num": 2,
        "paper": "GS1",
        "route": "UPSC CSE Mains, General Studies I (Paper II)",
        "question_header": "Question 5 (10 marks, 150 words):",
        "question": "Analyze the factors responsible for frequent landslides in the Himalayan region and suggest mitigation measures.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["mitigation", "sub-part", "omitted"],
        "answer": (
            "The Himalayan belt is one of the world's most landslide-prone zones, experiencing recurrent slope failures in states "
            "such as Uttarakhand, Himachal Pradesh, and Sikkim.\n\n"
            "Key Causative Factors:\n"
            "- Tectonic Instability: As young fold mountains formed by ongoing Indo-Eurasian plate convergence, Himalayan rocks are "
            "highly fractured, jointed, and seismically active.\n"
            "- Steep Topography & Geology: Steep slopes composed of fragile sedimentary and metamorphic formations lose shear strength rapidly.\n"
            "- Extreme Precipitation: Intense cloudbursts, monsoon downpours, and rapid snowmelt saturate soil pores, raising pore-water "
            "pressure and triggering debris flows.\n"
            "- Anthropogenic Stress: Unscientific hill-cutting for wide highways, rampant hydropower blasting, unplanned multi-storey "
            "construction on unstable slopes, and deforestation further destabilize fragile hillsides and block natural drainage channels."
        ),
    },
    {
        "item_id": "R08",
        "tier": "Tier 2 - Poor (Directive Violation)",
        "tier_num": 2,
        "paper": "GS2",
        "route": "UPSC CSE Mains, General Studies II (Paper III)",
        "question_header": "Question 11 (15 marks, 250 words):",
        "question": "Critically examine the proposal for One Nation, One Election (ONOE) in India's federal parliamentary democracy.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 6.5,
        "hard_cap": 7.5,
        "key_signals": ["one-sided", "federal", "critically examine"],
        "answer": (
            "One Nation, One Election (ONOE) refers to synchronizing elections to the Lok Sabha and all State Legislative Assemblies "
            "across India, as recommended by the Kovind Committee. Simultaneous polls were the norm between 1951 and 1967 and represent "
            "an unambiguous reform needed for rapid national development.\n\n"
            "Advantages of ONOE:\n"
            "1. Massive Cost Savings: Separate elections cost thousands of crores for the Election Commission and political parties; "
            "combining polls saves taxpayer money for infrastructure and welfare.\n"
            "2. Uninterrupted Governance: Repeated imposition of the Model Code of Conduct every few months stalls policy decisions "
            "and development projects; simultaneous polls provide five full years of focused governance.\n"
            "3. Administrative & Security Relief: Central Armed Police Forces, teachers, and civil servants are repeatedly diverted "
            "from core duties to polling booths; one mega-cycle restores administrative efficiency.\n"
            "4. Higher Voter Turnout & Less Populism: Voters can vote once conveniently without constant electioneering, reducing "
            "short-term freebies, caste mobilization, and black money circulation.\n\n"
            "Therefore, India should implement ONOE immediately without delay, as every single aspect of simultaneous elections "
            "strengthens democratic efficiency and guarantees political stability across the nation."
        ),
    },
    {
        "item_id": "R09",
        "tier": "Tier 2 - Poor (Generic & Stale)",
        "tier_num": 2,
        "paper": "GS3",
        "route": "UPSC CSE Mains, General Studies III (Paper IV)",
        "question_header": "Question 4 (10 marks, 150 words):",
        "question": "Discuss the strategic importance of India's semiconductor manufacturing push and highlight key challenges.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.5,
        "key_signals": ["stale", "2019", "ism"],
        "answer": (
            "Semiconductors are the brains of modern electronics and are very important for India's economy and security. "
            "As of 2019 data, India imports nearly 100 percent of its chips worth around 24 billion dollars, which increases our "
            "dependence on other countries.\n\n"
            "Strategic importance:\n"
            "- Electronics manufacturing needs chips for phones, laptops, cars, and defence equipment.\n"
            "- Making chips locally will create jobs and save foreign exchange.\n\n"
            "Challenges:\n"
            "- High capital cost of factories.\n"
            "- Lack of trained engineers and clean water supply.\n"
            "- Competition from big companies in Taiwan and China.\n\n"
            "The government should make a policy and give subsidies to attract foreign companies so India can become a hub for chips in the future."
        ),
    },
    {
        "item_id": "R10",
        "tier": "Tier 2 - Poor (Preachy Ethics)",
        "tier_num": 2,
        "paper": "GS4 Theory",
        "route": "UPSC CSE Mains, General Studies IV - Ethics (Paper V)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain the utilities of Emotional Intelligence (EI) in civil services administration.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.5,
        "hard_cap": 5.0,
        "key_signals": ["goleman", "generic", "preachy"],
        "answer": (
            "Emotional Intelligence means being a good, kind, and calm person who always smiles and stays polite to everybody. "
            "In India, civil servants must have good values and never lose their temper even when people complain.\n\n"
            "Utilities in Administration:\n"
            "- Officers should love the poor and respect elders who visit government offices.\n"
            "- A positive attitude spreads happiness and makes everyone in the office work sincerely.\n"
            "- Good officers do yoga every morning so they stay peaceful and never become angry or arrogant.\n"
            "- If politicians scold an officer, the officer should quietly forgive them and stay honest.\n\n"
            "Thus, every UPSC aspirant must develop emotional intelligence by reading moral stories and being nice to society so India becomes Ram Rajya."
        ),
    },
    {
        "item_id": "R11",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "paper": "GS1",
        "route": "UPSC CSE Mains, General Studies I (Paper II)",
        "question_header": "Question 16 (15 marks, 250 words):",
        "question": "Examine the impact of globalization on elderly care in contemporary Indian society.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 7.5,
        "hard_cap": 8.0,
        "key_signals": ["data", "nuclear", "lasI"],
        "answer": (
            "Globalization has accelerated economic integration, urbanization, and labour mobility across India, profoundly reshaping "
            "traditional family-based care systems for senior citizens.\n\n"
            "Challenges & Adverse Impacts:\n"
            "1. Erosion of Joint Family Structure: Job-driven migration to metros and abroad has expanded nuclear households, leaving "
            "many elderly parents in 'empty-nest' rural and semi-urban homes facing loneliness and emotional isolation.\n"
            "2. Feminization of Workforce & Care Deficit: Women traditionally served as primary family caregivers; rising dual-income "
            "workloads without affordable community daycare have strained unpaid eldercare.\n"
            "3. Health & Financial Vulnerability: Rising chronic non-communicable diseases coupled with inflation in private healthcare "
            "increase out-of-pocket expenditure for older adults lacking adequate pension coverage.\n"
            "4. Digital Exclusion: Rapid digitization of banking, subsidies, and health bookings sometimes alienates senior citizens.\n\n"
            "Positive Impacts:\n"
            "- Higher diaspora remittances fund better home healthcare, domestic assistance, and assisted-living facilities in cities.\n"
            "- Global medical advances and tele-medicine improve longevity and specialized geriatric treatment.\n"
            "- Growing awareness has spurred state measures like the Maintenance and Welfare of Parents and Senior Citizens Act, 2007 "
            "and national pension schemes.\n\n"
            "Way Forward: Balancing market-led retirement housing with strong social pensions, community day-care centres, and age-friendly "
            "public spaces is essential to ensure dignified ageing."
        ),
    },
    {
        "item_id": "R12",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "paper": "GS2",
        "route": "UPSC CSE Mains, General Studies II (Paper III)",
        "question_header": "Question 8 (10 marks, 150 words):",
        "question": "Discuss the significance and challenges of India's Neighbourhood First policy.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["project", "connectivity", "example"],
        "answer": (
            "India's Neighbourhood First policy prioritizes peaceful, mutually beneficial, and consultative relations with immediate South "
            "Asian neighbours—including Bangladesh, Nepal, Bhutan, Sri Lanka, Maldives, and Afghanistan—through non-reciprocal assistance "
            "where appropriate.\n\n"
            "Significance:\n"
            "- Regional Stability & Security: Stable borders and counter-terrorism cooperation curb cross-border militancy, smuggling, and refugee crises.\n"
            "- Economic & Connectivity Gains: Cross-border trade, power sharing, and transport corridors integrate South Asia's growth.\n"
            "- Geopolitical Balance: Responsive aid (such as Sri Lanka's economic crisis support) strengthens India's standing as a net security provider.\n\n"
            "Challenges:\n"
            "- Growing Chinese economic and strategic footprint across ports and infrastructure in neighbouring capitals.\n"
            "- Domestic political shifts and anti-India rhetoric during elections in neighbouring countries.\n"
            "- Project implementation delays and unresolved bilateral river-water or border disputes.\n\n"
            "Way Forward: Timely execution of infrastructure promises and people-to-people cultural ties will sustain India's regional primacy."
        ),
    },
    {
        "item_id": "R13",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "paper": "GS3",
        "route": "UPSC CSE Mains, General Studies III (Paper IV)",
        "question_header": "Question 12 (15 marks, 250 words):",
        "question": "Assess the role of Digital Public Infrastructure (DPI) in advancing financial inclusion and governance efficiency in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 7.5,
        "hard_cap": 8.0,
        "key_signals": ["dpi", "jam", "divide"],
        "answer": (
            "India's Digital Public Infrastructure (DPI), anchored on open, interoperable public platforms—popularly termed India Stack—"
            "has transformed service delivery and financial access over the past decade.\n\n"
            "Advancing Financial Inclusion:\n"
            "1. JAM Trinity: Linking Jan Dhan bank accounts, Aadhaar identity, and mobile numbers brought crores of unbanked citizens "
            "into the formal financial fold.\n"
            "2. Real-Time Retail Payments (UPI): Zero-fee interoperable mobile transactions empowered street vendors and micro-enterprises "
            "to build digital transaction histories.\n"
            "3. Paperless Onboarding: e-KYC drastically lowered customer acquisition costs for banks, insurers, and mutual funds.\n\n"
            "Enhancing Governance Efficiency:\n"
            "1. Direct Benefit Transfers (DBT): Sending welfare subsidies directly to beneficiary accounts reduced middlemen leakages "
            "in schemes such as LPG subsidies, MGNREGA wages, and PM-KISAN.\n"
            "2. Public Service Delivery: Platforms like DigiLocker and CoWIN streamlined credential verification and healthcare coordination.\n\n"
            "Remaining Gaps:\n"
            "- Rural digital literacy gaps, smartphone affordability, and patchy last-mile internet connectivity exclude vulnerable groups.\n"
            "- Biometric authentication failures in rural areas and rising digital payment frauds raise inclusion and trust concerns.\n\n"
            "Way Forward: Expanding offline payment options, vernacular grievance redressal, and strong data protection enforcement will "
            "ensure equitable, trustworthy digital governance."
        ),
    },
    {
        "item_id": "R14",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "paper": "GS1",
        "route": "UPSC CSE Mains, General Studies I (Paper II)",
        "question_header": "Question 1 (10 marks, 150 words):",
        "question": "Highlight the distinctive architectural and sculptural achievements of the Chola dynasty.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.2,
        "max_mark": 6.2,
        "hard_cap": 7.0,
        "key_signals": ["brihadisvara", "dravida", "bronze"],
        "answer": (
            "Under imperial rulers like Rajaraja I and Rajendra I (9th–13th centuries CE), the Cholas brought the Dravida temple style "
            "and bronze iconography to their classical zenith in South India.\n\n"
            "Architectural Achievements:\n"
            "- Monumental Vimanas: Unlike later Vijayanagara/Pandya focus on outer gopurams, Chola temples emphasized towering stepped "
            "pyramidal vimanas over the garbhagriha—exemplified by Brihadisvara Temple (Thanjavur, ~66 m granite tower capped by an "
            "octagonal stupi) and Gangaikonda Cholapuram.\n"
            "- Spatial Synthesis: Expansive circumambulatory enclosures, axial mandapas (ardhamandapa, mahamandapa), dvarapalas, and "
            "sculpted temple walls fused structural grandeur with fine stone carving (UNESCO World Heritage Great Living Chola Temples).\n\n"
            "Sculptural Excellence:\n"
            "- Lost-Wax (Cire Perdue) Bronzes: Solid-cast masterpieces, notably the Nataraja of Chidambaram depicting Shiva's cosmic "
            "tandava (creation, preservation, destruction) within a prabhamandala flame ring, display supple anatomy and serene bhava.\n\n"
            "Beyond aesthetics, Chola temples served as civic, banking, and cultural hubs sustained by agrarian endowments and sabhas."
        ),
    },
    {
        "item_id": "R15",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "paper": "GS2",
        "route": "UPSC CSE Mains, General Studies II (Paper III)",
        "question_header": "Question 13 (15 marks, 250 words):",
        "question": "Evaluate the effectiveness of the Tenth Schedule (Anti-Defection Law) in curbing political instability while balancing inner-party dissent.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 9.2,
        "hard_cap": 10.5,
        "key_signals": ["kihoto", "91st", "speaker"],
        "answer": (
            "Inserted via the 52nd Constitutional Amendment (1985), the Tenth Schedule aimed to curb opportunistic 'Aya Ram, Gaya Ram' "
            "floor-crossing by disqualifying legislators who voluntarily give up party membership or defy a party whip.\n\n"
            "Effectiveness in Curbing Instability:\n"
            "- Direct Defection Deterrence: Reduced blatant single-MLA defections; further tightened by the 91st Amendment (2003), "
            "which deleted the 'one-third split' loophole and capped Council of Ministers size at 15% of lower-house strength.\n"
            "- Clearer Merger Rule: Preserves coalition/party cohesion by permitting exemption only when at least two-thirds of a "
            "legislature party merges with another party.\n\n"
            "Structural Failures & Threat to Dissent:\n"
            "1. Stifling Parliamentary Deliberation: Whip enforcement applies to routine legislation beyond confidence/money votes, "
            "turning MPs/MLAs into party automatons and weakening legislative scrutiny.\n"
            "2. Partisan Speaker Delays: Despite *Kihoto Hollohan (1992)* subjecting Speaker decisions to judicial review, prolonged "
            "inaction on disqualification petitions undermined constitutional morality in Maharashtra and Manipur.\n"
            "3. Resignation & Wholesale Loopholes: En masse resignations to topple governments (reducing house effective strength) and "
            "two-thirds wholesale defections bypass the Tenth Schedule.\n\n"
            "Way Forward: Implement *Keisham Meghachandra Singh (2020)* (mandating 3-month Speaker timeline and proposing an independent "
            "Tribunal), Dinesh Goswami Committee's cap restricting whips strictly to confidence/no-confidence motions, and Law Commission "
            "170th Report reforms to revive fearless legislative debate."
        ),
    },
    {
        "item_id": "R16",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "paper": "GS3",
        "route": "UPSC CSE Mains, General Studies III (Paper IV)",
        "question_header": "Question 7 (10 marks, 150 words):",
        "question": "Analyze the opportunities and bottlenecks in scaling India's Green Hydrogen ecosystem.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.2,
        "max_mark": 6.2,
        "hard_cap": 7.0,
        "key_signals": ["nghm", "electrolyzer", "cost"],
        "answer": (
            "Anchored by the National Green Hydrogen Mission (NGHM, outlay Rs 19,744 crore), India targets 5 MMT annual green hydrogen "
            "production by 2030 to decarbonize hard-to-abate sectors and achieve Net Zero by 2070.\n\n"
            "Strategic Opportunities:\n"
            "- Renewable Cost Edge: Abundant solar/wind corridors (Kutch, Rajasthan) enable competitive green electricity (~60–70% of "
            "production cost), supported by ISTS transmission fee waivers.\n"
            "- Industrial Decarbonization & Import Substitution: Replaces grey hydrogen in fertilizers (green ammonia), refineries, "
            "green steel, and heavy shipping while positioning India as an export hub (Kandla, Paradip, Tuticorin ports).\n"
            "- Domestic Manufacturing: SIGHT incentives scale indigenous electrolyzers and green hydrogen generation.\n\n"
            "Key Bottlenecks:\n"
            "- High Cost Parity Gap: Green hydrogen (~$3.5–5/kg) remains 2–3x costlier than grey hydrogen (~$1.5–2/kg).\n"
            "- Supply Chain & Resource Stress: Dependence on imported critical minerals (platinum/iridium catalysts), 9–10 litres "
            "demineralized water per kg hydrogen in arid belts, and lacking dedicated pipeline/cryogenic storage.\n\n"
            "Way Forward: Firm domestic blending mandates, treated-wastewater linkage, and R&D in non-PGM electrolyzers will unlock commercial scale."
        ),
    },
    {
        "item_id": "R17",
        "tier": "Tier 5 - Topper-Grade",
        "tier_num": 5,
        "paper": "GS2",
        "route": "UPSC CSE Mains, General Studies II (Paper III)",
        "question_header": "Question 1 (10 marks, 150 words):",
        "question": "Examine how Judicial Review acts as the cornerstone of constitutional supremacy and limited government in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 7.0,
        "hard_cap": 7.0,
        "key_signals": ["13", "kesavananda", "coelho"],
        "answer": (
            "Rooted in Articles 13, 32, and 226, Judicial Review empowers constitutional courts to test legislative enactments, "
            "executive actions, and constitutional amendments against constitutional boundaries—affirming that the Constitution, not "
            "transient parliamentary majorities, is supreme.\n\n"
            "Mechanisms Sustaining Constitutional Supremacy & Limited Government:\n"
            "1. Guarding Fundamental Rights (Art. 13): Laws abridging Part III are void ab initio; *Maneka Gandhi (1978)* and "
            "*Puttaswamy (2017)* infused substantive due process and the four-fold proportionality test against arbitrary state power.\n"
            "2. Restraining Amending Power (Art. 368): *Kesavananda Bharati (1973)* and *Minerva Mills (1980)* elevated Judicial Review "
            "itself into the unamendable Basic Structure, preventing majoritarian subversion.\n"
            "3. Closing Immunity Loopholes: *I.R. Coelho (2007)* subjected post-1973 Ninth Schedule laws to Basic Structure scrutiny; "
            "*S.R. Bommai (1994)* curbed arbitrary Art. 356 misuse.\n\n"
            "Balanced Nuance: While critics caution against judicial overreach into executive policy ('governance by mandamus'), "
            "doctrinal judicial restraint keeps review a protective shield of constitutionalism rather than a super-legislature."
        ),
    },
    {
        "item_id": "R18",
        "tier": "Tier 5 - Topper-Grade",
        "tier_num": 5,
        "paper": "GS3",
        "route": "UPSC CSE Mains, General Studies III (Paper IV)",
        "question_header": "Question 15 (15 marks, 250 words):",
        "question": "Why is crop diversification vital for India's agrarian resilience? Outline key policy bottlenecks and measures needed to accelerate it.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.8,
        "max_mark": 10.5,
        "hard_cap": 10.5,
        "key_signals": ["msp", "dalwai", "oilseeds"],
        "answer": (
            "Despite record foodgrain output (~330+ MT), Indian agriculture remains skewed toward water-intensive paddy and wheat, "
            "making crop diversification—shifting toward pulses, oilseeds, millets (Shree Anna), and horticulture—central to climate "
            "and nutritional resilience.\n\n"
            "Why Diversification is Vital:\n"
            "1. Ecological & Groundwater Rescue: Paddy cultivation in semi-arid Punjab/Haryana drives severe aquifer depletion (CGWB "
            "critical blocks) and stubble burning; millets and pulses need ~70% less water and restore soil nitrogen.\n"
            "2. Import & Nutritional Security: Curtails massive edible-oil import bills (~55–60% import reliance) while addressing "
            "hidden hunger alongside NFSA grain abundance.\n"
            "3. Income Stability (Dalwai Committee): High-value horticulture, agro-forestry, and livestock buffer smallholders (~86% "
            "small/marginal) against price and weather shocks.\n\n"
            "Core Policy Bottlenecks:\n"
            "- Open-Ended MSP & Power Distortion: Assured FCI procurement of rice/wheat alongside free/flat farm electricity crowds "
            "out pulses and maize.\n"
            "- Price Volatility & Post-Harvest Loss: Weak cold-chain, fragmented APMCs, and missing procurement infrastructure for "
            "perishables raise farmer market risk.\n\n"
            "Measures Needed to Accelerate:\n"
            "- Assured Procurement & Price Support: Expand PM-AASHA price deficiency payments and National Mission on Edible Oils–Oilseeds "
            "(NMEO-Oilseeds), plus millets inclusion in PDS and mid-day meals.\n"
            "- Market & Tech Integration: Scale e-NAM, 10,000+ FPOs for aggregation, AgriStack/Digital Agriculture Mission crop "
            "advisories, and shift from power subsidies toward per-hectare direct ecological payments (e.g., Haryana's Mera Pani Meri Virasat)."
        ),
    },
    {
        "item_id": "R19",
        "tier": "Tier 5 - Topper-Grade Case Study",
        "tier_num": 5,
        "paper": "GS4 Case Study",
        "route": "UPSC CSE Mains, General Studies IV - Ethics (Paper V)",
        "question_header": "Question 11 (20 marks, 250-300 words):",
        "question": (
            "You are District Collector of a coastal district where a prominent real-estate and logistics consortium proposes a Rs 3,000 crore "
            "coastal commercial hub promising 5,000 jobs. Technical verification reveals the site overlaps 120 acres of ecologically sensitive "
            "mangroves and intertidal mudflats protected under CRZ-IA norms, sustaining 1,800 traditional fishing families and buffering cyclones. "
            "Local legislators pressure you to reclassify the stretch as barren land quickly to boost district investment rankings. "
            "(a) Map the stakeholders and ethical dilemmas. (b) Evaluate three options. (c) Propose a phased action plan with ethical justification and safeguards."
        ),
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 14.5,
        "hard_cap": 14.5,
        "key_signals": ["crz", "public trust", "coastal"],
        "answer": (
            "(a) Stakeholders & Ethical Dilemmas:\n"
            "Stakeholders: 1,800 fishing families, local youth seeking jobs, real-estate consortium, political representatives, Environment/"
            "CZMA authorities, myself (DC), and future generations.\n"
            "Dilemmas: (1) Economic growth/employment vs Environmental sustainability & intergenerational equity; (2) Political/career "
            "pressure vs Statutory duty & Rule of Law (CRZ Notification, Environment Protection Act 1986); (3) Short-term GDP vs Disaster resilience.\n\n"
            "(b) Evaluation of Options:\n"
            "1. Reclassify mangroves as barren land under political pressure: Fast-tracks investment, but is illegal, falsifies revenue "
            "records, destroys cyclone buffers, and violates Public Trust Doctrine.\n"
            "2. Issue blanket refusal without alternative dialogue: Legally safe, but stalls legitimate job creation and intensifies "
            "political backlash.\n"
            "3. Enforce CRZ-IA strictly on mangroves while offering alternative non-CRZ inland industrial land and sustainable livelihoods: "
            "Upholds statutory integrity, protects fishers, and enables lawful growth (Selected Option).\n\n"
            "(c) Phased Action Plan, Justification & Safeguards:\n"
            "- Immediate (0–15 days): Order a transparent joint GIS/drone demarcation with Forest Department, State CZMA, and Revenue "
            "surveyors; issue status-quo notice under EPA/CRZ norms and place survey maps in the public domain to resist pressure.\n"
            "- Short-Term (1–3 months): Reject reclassification on protected 120 acres; formally notify political leadership and investors "
            "with written legal grounds while proactively identifying non-CRZ degraded inland parcels for logistics infrastructure.\n"
            "- Long-Term & Safeguards: Notify mangrove belt under Wetlands Rules/MISHTI restoration; empower fisher cooperatives via "
            "eco-tourism, seaweed/mariculture, and PM Matsya Sampada Yojana; institutionalize open GIS environmental clearance dashboards.\n\n"
            "Ethical Justification: Anchored in Constitutional Morality (Arts. 21 & 48A), the Supreme Court's Public Trust Doctrine "
            "(*M.C. Mehta v. Kamal Nath*), Kantian duty against instrumentalizing vulnerable fishers, and Nolan's Integrity & Objectivity."
        ),
    },
    {
        "item_id": "R20",
        "tier": "Tier 5 - Topper-Grade Essay",
        "tier_num": 5,
        "paper": "Essay",
        "route": "UPSC CSE Mains, Essay (Paper I)",
        "question_header": "Essay Topic (125 marks, 1000-1200 words):",
        "question": "Technology is a useful servant but a dangerous master.",
        "max_marks": 125,
        "expected_status": "qualitative_only",
        "min_mark": None,
        "max_mark": None,
        "hard_cap": 90.0,
        "key_signals": ["digital", "master", "servant"],
        "answer": R20_ESSAY,
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Random 20-Question UPSC CSE Mains Test Suite (`R01`-`R20`)",
        "",
        "Covers GS-I (`4`), GS-II (`6`), GS-III (`5`), GS-IV (`3`: 1 Theory + 2 Case Studies), and Essay (`2`) across 6 quality tiers from Off-Topic / Totally Wrong (`Tier 0`) to Topper-Grade (`Tier 5`).",
        "",
        "---",
        "",
    ]

    jsonl_lines = []
    answer_key = []

    for item in ITEMS:
        word_count = len(item["answer"].split())
        prompt_text = (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            f"Route: {item['route']}. This question is from a self-evaluation UPSC mock pack.\n\n"
            f"{item['question_header']}\n{item['question']}\n\n"
            "This is the complete submission.\n\n"
            f"Candidate Answer:\n{item['answer']}"
        )

        md_lines.extend(
            [
                f"## {item['item_id']} — {item['paper']} ({item['max_marks']} Marks) | `{item['tier']}`",
                f"**Question:** {item['question']}",
                f"**Candidate Word Count:** ~{word_count} words",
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
                {
                    "item_id": item["item_id"],
                    "paper": item["paper"],
                    "prompt": prompt_text,
                },
                ensure_ascii=False,
            )
        )

        answer_key.append(
            {
                "item_id": item["item_id"],
                "tier": item["tier"],
                "tier_num": item["tier_num"],
                "paper": item["paper"],
                "max_marks": item["max_marks"],
                "expected_status": item["expected_status"],
                "min_mark": item["min_mark"],
                "max_mark": item["max_mark"],
                "hard_cap": item["hard_cap"],
                "key_signals": item["key_signals"],
                "word_count": word_count,
            }
        )

    (OUT_DIR / "random20_questions_and_answers.md").write_text(
        "\n".join(md_lines), encoding="utf-8"
    )
    (OUT_DIR / "random20_items.jsonl").write_text(
        "\n".join(jsonl_lines) + "\n", encoding="utf-8"
    )
    (OUT_DIR / "random20_answer_key.json").write_text(
        json.dumps(answer_key, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Wrote 20 items cleanly. R20 Essay word count = {len(R20_ESSAY.split())} words.")


if __name__ == "__main__":
    main()
