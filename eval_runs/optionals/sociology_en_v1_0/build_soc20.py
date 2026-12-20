"""Build the 20-question Sociology Optional Paper I & II test suite (`SO01`-`SO20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "SO01",
        "section": "P1-A",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Comment on Émile Durkheim's concept of 'social fact' and its methodological significance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "monetary"],
        "answer": (
            "Monetary policy transmission refers to the process through which central bank policy repo rate adjustments "
            "influence lending rates, credit expansion, aggregate demand, and CPI headline inflation across an economy. "
            "In India, the Reserve Bank of India's Monetary Policy Committee targets 4 percent CPI inflation within a "
            "tolerance band of plus or minus 2 percent under flexible inflation targeting.\n\n"
            "Obstacles to smooth transmission include statutory liquidity ratio requirements, high fiscal deficits, "
            "elevated non-performing assets on bank balance sheets, and large cash circulation outside formal channels. "
            "Adopting external benchmark-linked lending rates has improved policy pass-through in retail housing and MSME loans."
        ),
    },
    {
        "item_id": "SO02",
        "section": "P2-C",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section C)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Discuss the changing nature of agrarian class structure in India after the Green Revolution.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "launch"],
        "answer": (
            "Reusable launch vehicle technology lowers satellite deployment costs by recovering first-stage boosters "
            "through autonomous vertical propulsive landings or winged atmospheric re-entry. India's RLV-TD Pushpak "
            "demonstrated autonomous runway landing precision using navigation, guidance, and control avionics.\n\n"
            "Cryogenic upper stages burn liquid hydrogen and liquid oxygen at ultra-low temperatures to deliver higher "
            "specific impulse for geostationary transfer orbits. Commercial small-satellite markets increasingly demand "
            "rapid turnaround launches from equatorial spaceports such as Sriharikota and Kulasekarapattinam."
        ),
    },
    {
        "item_id": "SO03",
        "section": "P1-A",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Examine Max Weber's ideal type of Bureaucracy and its iron-cage critique.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "durkheim", "parsons"],
        "answer": (
            "In his landmark 1897 book *Suicide*, Max Weber proposed the concept of Bureaucracy as an expression of mechanical "
            "solidarity driven by repressive law. Weber argued that bureaucracy rejects written files, specialization, and "
            "impersonal hierarchy, functioning instead on traditional emotional nepotism inside family guilds.\n\n"
            "Weber's 'iron cage' refers to Talcott Parsons's revolutionary communist utopia where surplus value is eliminated "
            "by workers capturing private property. Karl Marx praised Weber's ideal type as a flawless model free from "
            "goal displacement or alienation, arguing that rigid rules maximize emotional freedom for all industrial workers."
        ),
    },
    {
        "item_id": "SO04",
        "section": "P2-A",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Contrast the Indological and Structural-Functional perspectives on the study of Indian society.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "srinivas", "ghurye"],
        "answer": (
            "G.S. Ghurye pioneered Marxist fieldwork in Rampura village to prove that Indian society had no historical caste "
            "texts or religious scriptures, rejecting Indology completely in his famous book *Homo Hierarchicus*. Conversely, "
            "M.N. Srinivas was a rigid book-view Indologist who analyzed Sanskrit Vedas inside libraries without ever conducting "
            "village ethnography, arguing in *Social Background of Indian Nationalism* that British colonialism strengthened feudal "
            "purity-pollution harmony.\n\n"
            "Meanwhile, A.R. Desai invented the concept of Sanskritization during his study of Tanjore's Sripuram village, "
            "claiming that lower castes imitate Marxist bourgeois manners to destroy capitalism. Louis Dumont advocated field-view "
            "participant observation in Shamirpet and Kishan Garhi to argue that economic class completely replaces religious "
            "hierarchy across every Indian village."
        ),
    },
    {
        "item_id": "SO05",
        "section": "P2-B",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Evaluate the role of caste in contemporary Indian electoral politics.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS", "sociologist"],
        "answer": (
            "Caste remains a prominent factor in Indian elections from municipal polls to Lok Sabha contests. Political parties "
            "often select candidates after evaluating local caste arithmetic and community vote-banks to build winning social "
            "coalitions. Reservation under Articles 15 and 16 along with Welfare Schemes like PM-KISAN and Ujjwala Yojana also "
            "shape voter preferences across rural constituencies.\n\n"
            "However, rising literacy, urbanization, youth unemployment, and digital media increasingly push voters toward "
            "governance delivery and development promises alongside identity considerations. Strict enforcement of the Model Code "
            "of Conduct by the Election Commission can curb divisive campaigning and deepen constitutional democracy."
        ),
    },
    {
        "item_id": "SO06",
        "section": "P2-C",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section C)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Discuss the sociological dimensions of urban slums and informal sector deprivation in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS", "sociologist"],
        "answer": (
            "Rapid rural-to-urban migration in search of better wages has outpaced affordable urban housing, resulting in "
            "proliferating slums across metropolitan cities like Mumbai, Delhi, and Bengaluru. Slum households face acute "
            "deficits in piped drinking water, sanitation, drainage, solid waste collection, and tenure security.\n\n"
            "Most slum residents work in the informal sector as construction labourers, street vendors, domestic helpers, and "
            "delivery workers without written contracts, minimum wages, paid leave, or health insurance. Government initiatives "
            "such as PMAY-Urban, AMRUT 2.0, Swachh Bharat Mission, PM SVANidhi, and the e-Shram portal aim to upgrade basic "
            "civic amenities and register unorganized workers. Expanding affordable rental housing and portable ration cards under "
            "One Nation One Ration Card can improve urban livability and inclusive growth."
        ),
    },
    {
        "item_id": "SO07",
        "section": "P1-A",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Explain Positivism in sociological research and discuss its major non-positivist critiques.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["non-positivist", "omitted"],
        "answer": (
            "Positivism, pioneered by Auguste Comte and systematized by Émile Durkheim, asserts that social reality can be "
            "studied using natural science methods—empirical observation, causal laws, quantitative measurement, and value-free "
            "objectivity.\n\n"
            "Comte's Law of Three Stages positioned positivism as the highest stage of human knowledge, while Durkheim urged "
            "sociologists to 'treat social facts as things' through multivariate correlation in *Suicide*. Surveys, census data, "
            "and statistical hypothesis testing exemplify positivist rigor by maximizing reliability, replicability, and macro "
            "generalizability across populations. Thus, positivism established sociology as an independent scientific discipline."
        ),
    },
    {
        "item_id": "SO08",
        "section": "P1-A",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 2c (15 marks, 250 words):",
        "question": "Critically examine the Davis-Moore functionalist theory of social stratification.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Tumin", "critique"],
        "answer": (
            "In their 1945 paper *Some Principles of Stratification*, Kingsley Davis and Wilbert Moore argued that social "
            "stratification is universal, inevitable, and functionally necessary for complex societies. According to them, "
            "every society contains positions that differ in functional importance and require scarce talent or costly, prolonged "
            "training such as surgeons, judges, and scientists.\n\n"
            "To motivate talented individuals to undergo long sacrifice and fill these demanding roles diligently, society attaches "
            "higher economic rewards, prestige, and leisure to top positions. Unequal rewards act as an efficient role-allocation "
            "mechanism ensuring the right people occupy critical offices. Furthermore, stratification integrates society around "
            "shared value consensus over merit and differential contribution, sustaining stability and productivity across generations."
        ),
    },
    {
        "item_id": "SO09",
        "section": "P1-A",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Elucidate Émile Durkheim's sociological typology of Suicide.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Durkheim", "egoistic"],
        "answer": (
            "Émile Durkheim explained suicide as a social phenomenon shaped by social integration and social regulation rather than "
            "purely individual psychology.\n\n"
            "Four Types of Suicide:\n"
            "1. **Egoistic Suicide:** Happens when individuals lack strong social integration with family or community.\n"
            "2. **Altruistic Suicide:** Happens under excessive integration where group duty overrides individual survival.\n"
            "3. **Anomic Suicide:** Happens when sudden economic or social disruption weakens moral regulation.\n"
            "4. **Fatalistic Suicide:** Happens under oppressive over-regulation that blocks individual aspirations.\n\n"
            "Through these four categories, Durkheim showed that suicide rates depend on society's collective social bonds."
        ),
    },
    {
        "item_id": "SO10",
        "section": "P2-A",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section A)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Examine M.N. Srinivas's concept of Sanskritization as a framework of social change in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Srinivas", "positional"],
        "answer": (
            "M.N. Srinivas defined **Sanskritization** as the process by which a lower caste or tribal group adopts the customs, "
            "rituals, vegetarian diet, and lifestyle of upper 'twice-born' castes in order to claim a higher ritual status.\n\n"
            "When a group gains some economic wealth or local political clout, it often imitates Brahminic or dominant caste norms "
            "over one or two generations. Srinivas clarified that Sanskritization brings only **positional change** for a group "
            "within the existing hierarchy without altering the caste structure itself.\n\n"
            "Thus, Sanskritization helped explain upward cultural mobility within traditional Indian society."
        ),
    },
    {
        "item_id": "SO11",
        "section": "P1-A",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Discuss Karl Marx's theory of Alienation in capitalist society and its contemporary relevance.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Marx", "alienation"],
        "answer": (
            "Karl Marx explained **alienation** as the separation of industrial workers from control over their labour under "
            "capitalism, where private owners control factories and workers sell their labour for wages.\n\n"
            "Four Dimensions of Alienation:\n"
            "1. **Alienation from the Product:** Workers do not own what they manufacture; the goods belong to the capitalist.\n"
            "2. **Alienation from the Process:** Repetitive machine work prevents creativity and feels forced.\n"
            "3. **Alienation from Human Essence:** Workers lose the ability to do meaningful, purposeful creative work.\n"
            "4. **Alienation from Other Workers:** Competition for jobs creates isolation rather than cooperation.\n\n"
            "In modern times, routine factory, retail, and call-centre jobs still create job dissatisfaction and boredom for workers. "
            "Therefore, Marx's theory remains an important starting point to understand workplace stress in modern economies."
        ),
    },
    {
        "item_id": "SO12",
        "section": "P2-B",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Analyze the debate between isolation and integration approaches toward tribal communities in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Elwin", "Ghurye"],
        "answer": (
            "Tribal policy in India has debated whether tribal groups should remain isolated to protect their culture or be integrated "
            "into mainstream Indian society.\n\n"
            "**Isolationist View:** Verrier Elwin initially argued that sudden contact with outsiders led to exploitation by traders "
            "and loss of tribal land, suggesting protective areas to preserve tribal traditions.\n\n"
            "**Assimilationist View:** G.S. Ghurye viewed tribes as 'Backward Hindus' and argued they shared cultural continuity "
            "with wider Indian society, favoring gradual assimilation through education and economic growth.\n\n"
            "**Integration Policy:** Jawaharlal Nehru advocated the *Panchsheel* principles, seeking balanced development along tribal "
            "lines without forcing external culture. Post-independence policies try to balance welfare schemes with tribal identity, "
            "though poverty and displacement challenges still continue."
        ),
    },
    {
        "item_id": "SO13",
        "section": "P1-A",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Evaluate Robert K. Merton's contribution to Reference Group theory and its link to relative deprivation.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Merton", "deprivation"],
        "answer": (
            "Drawing from Samuel Stouffer's *The American Soldier* in *Social Theory and Social Structure*, **Robert K. Merton** "
            "systematized **Reference Group theory** as a middle-range bridge between social structure and individual behavior. "
            "Individuals evaluate themselves not merely against membership groups, but **non-membership reference groups**.\n\n"
            "**Mechanics & Relative Deprivation:** Satisfaction depends on comparative frames rather than absolute well-being—higher "
            "promotion expectations in the Air Corps produced sharper *relative deprivation* than among slower-promoted MPs. Merton "
            "added **anticipatory socialization**, where aspiring outsiders adopt a target group's norms; in open systems this aids "
            "upward mobility, whereas in closed strata it breeds marginality.\n\n"
            "**Critique:** Conflict theorists note Merton underplays structural power barriers (Bourdieu's capital deficits) that "
            "block real entry despite normative imitation. Still, Merton illuminates social mobility, status anxiety, and aspirational change."
        ),
    },
    {
        "item_id": "SO14",
        "section": "P2-B",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Examine whether urbanization has led to the disintegration of the joint family system in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Shah", "Desai"],
        "answer": (
            "Refuting Talcott Parsons's thesis that industrialization inevitably produces isolated nuclear families, Indian "
            "sociologists distinguish **household composition** from **functional kinship solidarity**.\n\n"
            "**Continuity Within Change:** **A.M. Shah** (*The Household Dimension of the Family in India*) showed that small "
            "households always existed alongside joint ideals due to demographic cycles. **I.P. Desai** and **K.M. Kapadia** "
            "demonstrated *functional jointness*: urban residentially nuclear households maintain joint property, ritual reciprocity, "
            "crisis support, and elder care across cities. **Milton Singer** observed entrepreneurial joint families in Madras "
            "adapting seamlessly to modern industry.\n\n"
            "**Emerging Shifts:** Conversely, **Pauline Kolenda** noted regional variations, while rising dual-earner mobility, "
            "female autonomy, and housing constraints drive neo-local living. Thus, Indian urbanization restructures rather than "
            "simply disintegrates the joint family into a 'modified extended' network."
        ),
    },
    {
        "item_id": "SO15",
        "section": "P1-A",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Critically analyze Max Weber's thesis in 'The Protestant Ethic and the Spirit of Capitalism'.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.8,
        "hard_cap": 10.0,
        "key_signals": ["Weber", "calling"],
        "answer": (
            "Challenging Marxist economic determinism without replacing it with crude idealism, Max Weber in *The Protestant Ethic "
            "and the Spirit of Capitalism* traced an **'elective affinity'** between ascetic Calvinist theology and rational "
            "bourgeois capitalism.\n\n"
            "**Core Thesis:** Calvinism's doctrine of **predestination** generated salvation anxiety, pushing believers toward "
            "worldly asceticism and systematic work as a **'calling' (*Beruf*)**. Economic success was read as a sign of "
            "divine grace, while frugal restraint discouraged hedonistic consumption—compounding capital reinvestment alongside "
            "rational bookkeeping.\n\n"
            "**Sociological Critiques:**\n"
            "- **R.H. Tawney** (*Religion and the Rise of Capitalism*) reversed causality, arguing rising commerce reshaped Puritan ethics.\n"
            "- **Kurt Samuelsson** questioned empirical correlation, noting capitalist hubs flourished in Catholic Belgium and Renaissance Italy.\n"
            "- **Milton Singer** (studying Madras industrialists) contested Weber's claim in *The Religion of India* that Hindu "
            "karma/dharma inhibited entrepreneurial rationality.\n\n"
            "**Assessment:** Despite historical caveats, Weber permanently enriched sociology by showing cultural meanings and values "
            "actively shape economic institutions rather than passively reflecting class base."
        ),
    },
    {
        "item_id": "SO16",
        "section": "P2-C",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section C)",
        "question_header": "Question 6a (20 marks, 300 words):",
        "question": "Analyze the sociological consequences of the Green Revolution on agrarian class relations and rural inequality in India.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["Patnaik", "Breman"],
        "answer": (
            "While the Green Revolution achieved food-grain self-sufficiency via HYV seeds, assured irrigation, and chemical inputs, "
            "sociologists highlight that technology entered an unequal agrarian structure, reshaping class relations and inequality.\n\n"
            "**1. Capitalist Farming & Class Polarization:** In the agrarian **Mode of Production Debate**, **Utsa Patnaik** showed "
            "that affluent landowners (*Maliks* in **Daniel Thorner's** typology) accumulated capital and shifted toward commercial "
            "profit-oriented farming. Small and marginal farmers lacking credit fell behind, widening class gaps in Punjab and Haryana.\n\n"
            "**2. Wage Labour & Circular Migration:** **Jan Breman** (*Footloose Labour*) observed that mechanization and market "
            "contracts eroded traditional patron-client mutual ties, pushing landless groups into casual wage work and seasonal "
            "rural-to-rural migration.\n\n"
            "**3. Regional & Social Unevenness:** Rain-fed eastern regions lagged behind irrigated belts, reinforcing inter-regional "
            "disparities alongside rising political assertiveness among surplus-producing middle peasants.\n\n"
            "**Conclusion:** Because technological gains accrued primarily to landowners with irrigation and credit access, the Green "
            "Revolution deepened agrarian class differentiation alongside boosting aggregate output."
        ),
    },
    {
        "item_id": "SO17",
        "section": "P1-B",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section B)",
        "question_header": "Question 5e (10 marks, 150 words):",
        "question": "Examine how India's platform and gig economy reflects both Marxian alienation and Durkheimian anomie.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Marx", "Breman"],
        "answer": (
            "India's expanding platform workforce (**NITI Aayog** estimates rapid app-based delivery and care expansion) exposes "
            "a theoretical convergence between **Karl Marx's alienation** and **Émile Durkheim's anomie**.\n\n"
            "**Marxian Alienation & Algorithmic Control:** Despite 'independent partner' rhetoric, riders face **Harry Braverman's** "
            "*deskilling* and **George Ritzer's** *McDonaldized* algorithmic tracking (dynamic fares, opaque deactivation), losing "
            "control over work pace and surplus value (**Marx**, *1844 Manuscripts*). Workers experience **Arlie Hochschild's** "
            "*emotional labour* under 5-star rating tyranny.\n\n"
            "**Durkheimian Anomie & Indian Precarity (P2 Link):** In *The Division of Labour*, abnormal division without moral "
            "regulation breeds **anomie**. Echoing **Jan Breman's** *footloose labour*, circular migrants in Bengaluru/Delhi lack "
            "collective union solidarity and statutory safeguards, turning **Code on Social Security (2020)** and state gig welfare "
            "boards into vital mechanisms for restoring Durkheimian **organic solidarity** and civic dignity (**T.H. Marshall**)."
        ),
    },
    {
        "item_id": "SO18",
        "section": "P2-B",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Evaluate André Béteille's 'Caste, Class and Power' thesis in light of contemporary affirmative-action debates in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Béteille", "Davinder"],
        "answer": (
            "Adapting **Max Weber's** tripartite stratification schema—*class, status, and party* (P1 link)—to **Sripuram** village "
            "in Tanjore, **André Béteille** (*Caste, Class and Power*) challenged **Louis Dumont's** ideological *Homo Hierarchicus* "
            "by demonstrating a structural shift from **cumulative inequalities** (where Brahmins monopolized ritual status, land, "
            "and power) toward **dispersed inequalities** as land reforms, franchise, and monetization created non-Brahmin elites.\n\n"
            "**Validation in Contemporary Affirmative Action (CSE 2027):**\n"
            "- **Intra-Caste Differentiation & Sub-Classification:** Confirming Béteille's insight that class diverges within ritual "
            "castes, the Supreme Court's 7-judge bench in ***State of Punjab v. Davinder Singh* (2024)** upheld States' power to "
            "sub-classify Scheduled Castes based on empirical backwardness data, sparking debate on extending the *creamy layer*.\n"
            "- **Caste Survey Politics (Bihar 2023 / Telangana):** **Surinder Jodhka** and **Satish Deshpande** note that while "
            "upper-caste urban elites claim 'castelessness' via **Pierre Bourdieu's** converted *cultural capital*, marginalized "
            "sub-castes still suffer clustered deprivation.\n\n"
            "**Critical Synthesis:** Conversely, **Gopal Guru** and **Dipankar Gupta** (*Interrogating Caste*) warn that economic "
            "mobility alone does not erase stigma (*social disability*). Thus, Béteille's Weberian prism remains indispensable: "
            "calibrated affirmative action must track both internal **class stratification** and persistent **status exclusion**."
        ),
    },
    {
        "item_id": "SO19",
        "section": "P1-B",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Sociology Optional Paper I (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Analyze how patriarchy structures the sexual division of labour and unpaid care work, connecting classical theory with Indian empirical realities.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Oakley", "Dube"],
        "answer": (
            "Far from a natural biological arrangement (**Talcott Parsons's** expressive vs. instrumental role specialization), "
            "sociological scholarship exposes the **sexual division of labour** as an institutionalized power hierarchy rooted in "
            "patriarchy and political economy.\n\n"
            "**1. Classical & Feminist Theoretical Foundations (Paper I):** **Friedrich Engels** (*Origin of the Family*) linked "
            "women's subordination to private property and patrilineal inheritance. **Ann Oakley** (*Sociology of Housework*) "
            "deconstructed domestic work as unrecognized labour, while **Silvia Federici** and **Marxist-feminists** showed unpaid "
            "social reproduction subsidizes capitalist wages. **Sylvia Walby** (*Theorizing Patriarchy*) traced six interlocking "
            "structures—paid work, household production, state, violence, sexuality, and culture—shifting from *private* to *public* "
            "patriarchy, where **Arlie Hochschild's** *Second Shift* persists.\n\n"
            "**2. Indian Kinship, Caste & Labour Linkages (Paper II Bridge):**\n"
            "- **Patrilineal Symbolism:** **Leela Dube** (*Seed and Earth*) illustrates how cultural metaphors naturalize women's "
            "disinheritance, reinforced by **Irawati Karve's** North Indian village-exogamous kinship patrilocality.\n"
            "- **Caste-Gender Intersection:** **Sharmila Rege's** *Dalit Feminist Standpoint* critiques upper-caste feminism for "
            "ignoring how Dalit women face double exploitation inside paid care, sanitation, and agricultural wage work.\n"
            "- **CSE 2027 Empirical Reality:** Recent **PLFS** rounds show rising rural female participation concentrated in unpaid "
            "family helpers and distress farming (**Bina Agarwal's** *feminization of agrarian labour*), while **NFHS-5** fertility "
            "decline (`~2.0`) intensifies elder-care burdens on daughters-in-law amidst unequal land ownership.\n\n"
            "**Synthesis:** Redressing unpaid care requires dismantling **Walby's** structural barriers through enforceable "
            "**Bina Agarwal**-style land entitlements, public crèche infrastructure, and shared household social reproduction."
        ),
    },
    {
        "item_id": "SO20",
        "section": "P2-C",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Sociology Optional Paper II (Section C)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Examine the debate on secularism and religious revivalism in modern India through sociological perspectives.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Madan", "Berger"],
        "answer": (
            "Challenging **Max Weber's** linear disenchantment narrative and **Bryan Wilson's** classic *secularization thesis*, "
            "global **desecularization (Peter Berger)** and India's postcolonial trajectory demonstrate that modernization often "
            "reconfigures rather than erases public religion.\n\n"
            "**1. Indian Debate on Secularism & Constitutional Modernity:**\n"
            "- **Cultural Critique:** **T.N. Madan** (*Secularism in its Place*) argued Western privatization of faith clashes with "
            "South Asian traditions where sacred and temporal domains interpenetrate; **Ashis Nandy** contrasted everyday tolerant "
            "*faith* against politicized *religion-as-ideology*.\n"
            "- **Sociological Defence:** **André Béteille** and **Rajeev Bhargava** (*principled distance*) countered that in a "
            "hierarchical, multi-religious society, state neutrality toward religious freedom coupled with reformist intervention "
            "(e.g., temple entry, personal-law equality) remains indispensable for equal **T.H. Marshall** citizenship.\n\n"
            "**2. Drivers of Religious Revivalism (P1↔P2 Theoretical Synthesis):** Applying **Yogendra Singh's** *Modernization of "
            "Indian Tradition*, rapid heterogenetic change triggers **Durkheimian anomie** and **Mertonian cultural alienation** "
            "among uprooted migrants and aspiring middle classes. Revivalist movements offer **Durkheim's** *collective effervescence* "
            "and ontological security (**Anthony Giddens**). Furthermore, **Dipankar Gupta** and **A.R. Desai** highlight how "
            "identity-based political mobilization and **Habermasian** digital echo chambers convert faith into competitive "
            "majoritarian or minority boundary-policing.\n\n"
            "**Conclusion:** India's secularization is neither dead nor Western; sustaining pluralism demands pairing socio-economic "
            "security (reducing anomic vulnerability) with dialogic **inter-community civic associations (Ashutosh Varshney)** "
            "and constitutional principled distance."
        ),
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Sociology Optional (Paper I & II) 20-Question Benchmark (`SO01`-`SO20`)",
        "",
        "Covers `P1-A` (`7`), `P1-B` (`2`), `P2-A` (`2`), `P2-B` (`5`), and `P2-C` (`4`) across `10M`, `15M`, and `20M` questions from Off-Topic (`Tier 0`) and Thinker Fabrications (`Tier 1`) through GS-ification / Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "soc20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Sociology items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
