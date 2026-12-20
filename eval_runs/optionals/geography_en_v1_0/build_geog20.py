"""Build the 20-question Geography Optional Paper I & II test suite (`GE01`-`GE20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "GE01",
        "section": "P1-Phys",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Compare Airy's and Pratt's views on Isostasy.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "cryptography"],
        "answer": (
            "Post-quantum cryptography develops public-key encryption algorithms engineered to withstand cryptanalysis by large-scale "
            "fault-tolerant quantum computers running Shor's and Grover's algorithms. Unlike RSA and elliptic-curve cryptography based "
            "on integer factorization, lattice-based cryptography and hash-based signatures offer quantum resistance.\n\n"
            "Standardization bodies including NIST have finalized module-lattice key encapsulation and digital signature standards to "
            "secure banking, defence communications, and TLS certificates against harvest-now-decrypt-later threats across global telecom "
            "backbones."
        ),
    },
    {
        "item_id": "GE02",
        "section": "P2-Ind",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Analyze regional imbalances in India and evaluate spatial convergence strategies.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "356"],
        "answer": (
            "Article 356 of the Indian Constitution authorizes the President to proclaim President's Rule in a State upon receipt of "
            "a Governor's report or otherwise if the constitutional machinery has broken down. Under Article 356(3), the proclamation "
            "must be approved by both Houses of Parliament within two months by a simple majority.\n\n"
            "In S.R. Bommai v. Union of India (1994), a nine-judge Supreme Court bench subjected presidential proclamations to judicial "
            "review, mandated floor tests to prove legislative majorities, and held that a dissolved assembly cannot be terminated before "
            "parliamentary approval. This jurisprudence strengthened Indian parliamentary federalism against arbitrary dismissals."
        ),
    },
    {
        "item_id": "GE03",
        "section": "P1-Human",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Examine Alfred Weber's Theory of Industrial Location and its Material Index.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Weber"],
        "answer": (
            "Proposed in 1750 by Walter Christaller inside his *Isolated State*, Alfred Weber's industrial location theory argued "
            "that industries ignore transport costs and choose sites exclusively using agricultural frost lines.\n\n"
            "Weber defined the Material Index (MI) as finished product weight divided by localized raw material weight. When MI is below "
            "1 (such as iron smelting losing 80 percent ore weight), the plant always locates inside the urban CBD market, whereas "
            "MI above 1 (soft-drink bottling using ubiquitous water) forces factories directly beside distant iron mines. Weber also "
            "rejected isodapanes and labor-cost savings completely in favor of Mackinder's Heartland rim."
        ),
    },
    {
        "item_id": "GE04",
        "section": "P2-Ind",
        "tier": "Tier 1 - Model Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Discuss Koppen's climatic classification of India and the role of jet streams in Indian monsoon.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Koppen"],
        "answer": (
            "Under Koppen's scheme, India's entire Thar desert is classified as Af (tropical wet rainforest) due to heavy summer "
            "cyclonic rainfall, while Tamil Nadu's Coromandel coast receives type ET polar tundra snow during June southwest monsoon "
            "months. The Indo-Gangetic plain falls under BWh cold permafrost classification.\n\n"
            "According to W.M. Davis's Geographical Cycle, the Tibetan Plateau acts as an intense surface cold high-pressure sink in "
            "July, driving the Tropical Easterly Jet southward to freeze the Arabian Sea and halt southwest monsoon onset. Meanwhile, "
            "Western Disturbances travel northward from Antarctica as warm equatorial air masses to trigger Coromandel floods in July."
        ),
    },
    {
        "item_id": "GE05",
        "section": "P2-Ind",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Evaluate regional imbalances in India and measures to promote balanced regional development.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS", "geographer"],
        "answer": (
            "Regional imbalance refers to unequal economic growth, per-capita income, literacy, and infrastructure across Indian "
            "states and districts. States like Maharashtra, Gujarat, and Tamil Nadu show higher industrial output and urbanization "
            "compared to lagging regions in Bihar, Uttar Pradesh, Jharkhand, and the Northeast.\n\n"
            "Historical differences in education, poor roads, electricity shortages, and natural disasters slow growth in backward "
            "districts. The Government of India launched NITI Aayog's Aspirational Districts Programme, Finance Commission grants, "
            "PM Gati Shakti, and MGNREGA to improve health, education, and rural roads. Greater private investment and skill training "
            "will bridge regional disparities."
        ),
    },
    {
        "item_id": "GE06",
        "section": "P2-Ind",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Discuss contemporary patterns of urbanization in India and challenges of Smart Cities.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS", "geographer"],
        "answer": (
            "India is witnessing rapid urban population growth driven by rural-to-urban migration in search of jobs, education, and "
            "better living standards. Big cities like Delhi, Mumbai, Bengaluru, and Hyderabad face heavy pressure on housing, traffic "
            "congestion, waste management, air pollution, and clean drinking water.\n\n"
            "To address urban challenges, the government launched the Smart Cities Mission, AMRUT 2.0, Swachh Bharat Mission-Urban, "
            "PMAY-Urban, and metro rail projects. However, Smart Cities often suffer from project implementation delays, weak municipal "
            "finances, lack of affordable housing for poor migrants, and limited citizen participation. Empowering city mayors, "
            "mobilizing municipal bonds, and expanding public transport will build inclusive and sustainable Indian cities."
        ),
    },
    {
        "item_id": "GE07",
        "section": "P1-Human",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Compare Environmental Determinism and Possibilism in Human Geography.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["Possibilism", "omitted"],
        "answer": (
            "Environmental Determinism asserts that the physical environment—climate, terrain, soil, and relief—strictly dictates "
            "human physiology, cultural habits, economic livelihoods, and political history.\n\n"
            "Rooted in Friedrich Ratzel's *Anthropogeographie* and popularized by Ellen Churchill Semple (*Influences of Geographic "
            "Environment*), this school viewed humans as passive creatures of nature shaped by temperature and soil fertility. "
            "Ellsworth Huntington similarly linked climatic energy cycles to rise of civilizations in temperate belts. Determinism "
            "dominated nineteenth-century geography by attributing human social variation directly to physical geography."
        ),
    },
    {
        "item_id": "GE08",
        "section": "P1-Phys",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section A)",
        "question_header": "Question 2c (15 marks, 250 words):",
        "question": "Critically examine W.M. Davis's Geographical Cycle of Erosion.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Penck", "critique"],
        "answer": (
            "Proposed by William Morris Davis in 1899, the Geographical Cycle of Erosion revolutionized geomorphology by framing "
            "landforms as a sequential function of structure, process, and time (Davis's Trio).\n\n"
            "According to Davis, a landmass undergoes rapid initial tectonic uplift followed by a prolonged period of crustal stability "
            "during which fluvial erosion sculptures the landscape through three progressive stages. In the Youthful stage, steep "
            "gradients drive intense vertical downcutting, V-shaped valleys, waterfalls, and interstream divides. During Maturity, "
            "lateral erosion widens valleys, floodplains develop, and relief peaks before gradually declining. Finally, in Old Age, "
            "valley slopes flatten into an undulating low-relief peneplain dotted with resistant monadnock hills near base level. "
            "Davis's elegant evolutionary sequence provides an intuitive, universally applicable framework for landscape analysis."
        ),
    },
    {
        "item_id": "GE09",
        "section": "P1-Phys",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Compare Airy's and Pratt's concepts of Isostasy.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Airy", "Pratt"],
        "answer": (
            "Isostasy refers to gravitational equilibrium between the Earth's lighter crustal blocks and denser underlying mantle.\n\n"
            "**1. Airy's Concept:** G.B. Airy proposed that crustal blocks have **uniform density** (`~2.67 g/cm³`) but **varying thickness**. "
            "Like wooden blocks floating in water, higher mountains sink deeper roots into the denser substratum for balance.\n\n"
            "**2. Pratt's Concept:** J.H. Pratt proposed **varying crustal density** above a **uniform level of compensation**. Higher "
            "landforms consist of lighter rocks while low ocean basins consist of denser material, balancing equal weight at the "
            "compensation depth.\n\n"
            "Both hypotheses help explain mountain root support and glacial rebound."
        ),
    },
    {
        "item_id": "GE10",
        "section": "P2-Ind",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section A)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Outline Koppen's climatic classification of India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Koppen", "Cwg"],
        "answer": (
            "Wladimir Koppen classified India's climates empirically using mean monthly temperature and rainfall patterns:\n\n"
            "1. **Amw (Monsoon with short dry winter):** Konkan and Malabar western coast.\n"
            "2. **As (Monsoon with dry summer):** Tamil Nadu Coromandel coast receiving retreating northeast monsoon rain.\n"
            "3. **Aw (Tropical Savannah):** Most of Peninsular plateau south of the Tropic of Cancer.\n"
            "4. **BWhw & BShw (Hot Desert & Steppe):** Western Rajasthan Thar and rain-shadow Deccan interior.\n"
            "5. **Cwg (Monsoon with dry winter):** Indo-Gangetic plains.\n"
            "6. **Dfc & Et (Cold Humid & Tundra):** Arunachal Pradesh and higher Himalayan ranges.\n\n"
            "This simple scheme captures India's broad thermal and precipitation diversity."
        ),
    },
    {
        "item_id": "GE11",
        "section": "P1-Human",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Explain Von Thunen's Model of Agricultural Land Use and its relevance today.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Von Thunen", "rings"],
        "answer": (
            "J.H. von Thunen's 1826 model in *The Isolated State* explained rural land-use zoning around a single central market city "
            "on a uniform, isolated plain where transport cost increases linearly with distance.\n\n"
            "**Six Concentric Rings:**\n"
            "1. **Zone 1 (Market Gardening & Dairy):** Highly perishable vegetables and milk needing rapid daily transport.\n"
            "2. **Zone 2 (Forestry):** Heavy firewood and timber near the city due to high weight-to-transport costs.\n"
            "3. **Zone 3 (Intensive Crop Farming):** Rye without fallow.\n"
            "4. **Zone 4 (Arable with Fallow & Pasture):** Mixed crop-livestock farming.\n"
            "5. **Zone 5 (Three-Field System):** Extensive cereal cultivation.\n"
            "6. **Zone 6 (Extensive Livestock Ranching):** Animals walk to market, surviving distant transport costs.\n\n"
            "**Modern Relevance:** Although refrigeration, highways, and global trade relax isolated assumptions, peri-urban vegetable "
            "and dairy belts around large cities still echo Von Thunen's distance-decay logic."
        ),
    },
    {
        "item_id": "GE12",
        "section": "P2-Ind",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Examine the geographical factors controlling the location of the Iron and Steel industry in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Chota Nagpur", "raw material"],
        "answer": (
            "The iron and steel industry in India relies heavily on bulky raw materials, making transport cost minimization a key "
            "locational determinant.\n\n"
            "**Primary Locational Factors:**\n"
            "1. **Iron Ore & Coking Coal Proximity:** Most integrated steel plants—Jamshedpur, Bokaro, Rourkela, Burnpur, and "
            "Durgapur—cluster in the Chota Nagpur Plateau (Jharkhand–Odisha–West Bengal–Chhattisgarh) near Jharia/Raniganj coking coal "
            "and Singhbhum/Mayurbhanj iron ore.\n"
            "2. **Limestone, Dolomite & Manganese:** Supplied locally from Sundergarh and Madhya Pradesh.\n"
            "3. **Water & Power:** Perennial rivers (Subarnarekha, Damodar, Brahmani) supply cooling water.\n"
            "4. **Rail & Port Connectivity:** Railways link eastern plants to national markets, while coastal plants like Visakhapatnam "
            "import high-grade coking coal.\n\n"
            "Thus, resource localization shaped India's heavy industrial belt."
        ),
    },
    {
        "item_id": "GE13",
        "section": "P1-Phys",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Compare Charles Darwin's Subsidence Theory with R.A. Daly's Glacial Control Theory on the origin of coral reefs.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Darwin", "Daly"],
        "answer": (
            "Explaining how shallow-water reef-building corals (*zooxanthellae* needing `<50m` depth and `20–27°C`) produce "
            "atolls in deep oceans, **Darwin (1842)** and **Daly (1915)** emphasized contrasting sea-floor vs. sea-level shifts.\n\n"
            "**1. Darwin's Subsidence Theory:** Gradual subsidence of volcanic islands converts a **fringing reef** -> widening "
            "**barrier reef** -> circular **atoll** enclosing a lagoon as upward coral growth keeps pace with sinking.\n"
            "**2. Daly's Glacial Control Theory:** Pleistocene glaciation locked ocean water in ice sheets, lowering sea level by "
            "`~100m`, killing older reefs and wave-planing platforms. Post-glacial melting raised sea levels, allowing upward reef "
            "growth along platform rims—explaining uniform shallow lagoon depths.\n\n"
            "**Critique:** **John Murray** noted non-subsiding submarine platforms; deep drilling at Bikini/Eniwetok (~1,200m coral) "
            "vindicated Darwin for deep oceanic subsidence alongside Daly's Pleistocene lagoon shaping."
        ),
    },
    {
        "item_id": "GE14",
        "section": "P2-Ind",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Evaluate Agro-Climatic and Agro-Ecological regionalization schemes in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Planning Commission", "NBSS"],
        "answer": (
            "Overcoming uniform blanket agricultural policies, spatial regionalization tailors cropping and water management to local "
            "endowments.\n\n"
            "**1. Planning Commission (1989) — 15 Agro-Climatic Zones:** Demarcated India into 15 macro zones (73 sub-zones) from the "
            "Western Himalayan to Island Region using physiography, rainfall, soil, and irrigation status. While guiding decentralized "
            "farming, it relied partly on district boundaries and broad climatic averages.\n\n"
            "**2. ICAR / NBSS&LUP (Sehgal et al., 1992) — 20 Agro-Ecological Regions (60 Sub-Regions):** Added **bioclimate**, "
            "soil water-holding capacity, and **Length of Growing Period (LGP)**, mapping finer moisture stress gradients. Complementary "
            "productivity work by **Jasbir Singh** and **Bhalla & Alagh** highlighted regional cropping distortions.\n\n"
            "**Assessment:** Institutional coordination between district administration and ecological boundaries remains limited despite "
            "strong scientific classification."
        ),
    },
    {
        "item_id": "GE15",
        "section": "P1-Human",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Critically analyze Walter Christaller's Central Place Theory and August Losch's modifications.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.8,
        "hard_cap": 10.0,
        "key_signals": ["Christaller", "Losch"],
        "answer": (
            "Formulated in 1933 based on southern Germany, **Walter Christaller's Central Place Theory (CPT)** explains the number, size, "
            "and spatial spacing of service-providing settlements on a uniform isotropic plain.\n\n"
            "**Core Mechanics:** Using **threshold** (minimum demand population to sustain a good) and **range** (maximum distance "
            "consumers travel), circular market areas pack efficiently into **nested hexagons** governed by fixed hierarchical ratios: "
            "**`K=3` (Marketing)**, **`K=4` (Transport)**, and **`K=7` (Administrative)**.\n\n"
            "**August Losch's Modification (1940/54):** Instead of Christaller's top-down fixed `K` from lowest-order goods upward, Losch "
            "built bottom-up **demand cones** minimizing transport cost and maximizing profit, allowing variable `K` values rotated "
            "around a common metropolis to generate alternating **'city-rich' and 'city-poor' sectors**—better modeling secondary manufacturing.\n\n"
            "**Critiques:** Both assume flat isotropic terrain, uniform income, and single-purpose trips—violated by resource localization, "
            "e-commerce, and multi-purpose urban journeys. Nevertheless, CPT remains foundational to spatial service-centre hierarchy."
        ),
    },
    {
        "item_id": "GE16",
        "section": "P2-Ind",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section A)",
        "question_header": "Question 2a (20 marks, 300 words):",
        "question": "Analyze the upper-air and oceanic-atmospheric mechanisms governing the Indian Monsoon and its spatial variability.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["Koteswaram", "IOD"],
        "answer": (
            "Moving beyond Halley's simple differential thermal land-sea breeze hypothesis, modern monsoon meteorology demonstrates "
            "that India's monsoon is a planetary-scale, thermally and dynamically coupled ocean–atmosphere system.\n\n"
            "**1. Upper-Air Jet & Tibetan Plateau Mechanism:** Building on **Flohn** and **Yin**, **P. Koteswaram (1958)** proved that "
            "intense summer heating of the elevated **Tibetan Plateau** (`>4,000m`) establishes an upper-tropospheric thermal anticyclone, "
            "generating the **Tropical Easterly Jet (TEJ)** (`14–16 km`). Simultaneous northward migration of the **Sub-Tropical Westerly "
            "Jet (STWJ)** north of the Himalayas clears dynamic subsidence, pulling the **ITCZ** over the Gangetic trough and triggering "
            "sudden June 'burst'. Cross-equatorial flow strengthens via the Mascarene High and the **Findlater / Somali Low-Level Jet**.\n\n"
            "**2. Teleconnections & Spatial Variability:** Inter-annual variability reflects **El Nino–Southern Oscillation (ENSO)** "
            "(warming central Pacific suppressing Walker ascent over India), offset by a positive **Indian Ocean Dipole (IOD)** and "
            "convective **Madden–Julian Oscillation (MJO)** pulses. Orography creates stark spatial contrasts—`>400 cm` along Western "
            "Ghats windward slopes vs. rain-shadow semi-arid interior (**BShw**) and Coromandel winter NE monsoon (**As**).\n\n"
            "**Conclusion:** Monsoon dynamics illustrate how regional topography, upper-air jets, and Pacific–Indian Ocean teleconnections "
            "jointly govern India's hydro-climatic rhythms."
        ),
    },
    {
        "item_id": "GE17",
        "section": "P1-Phys",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Examine Urban Heat Island (UHI) formation and evaluate mitigation strategies in Indian metropolitan cities.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Oke", "Sponge"],
        "answer": (
            "Defined in **T.R. Oke's** urban boundary-layer climatology, an **Urban Heat Island (UHI)** occurs when metropolitan cores "
            "record `2–6°C` higher surface and night-time canopy temperatures than surrounding rural hinterlands (diagram cue: *Thermal "
            "dome curve peaking over high-rise CBD*).\n\n"
            "**Physical Mechanisms (P1):** Low surface albedo asphalt/concrete, reduced evaporative cooling from **wetland/vegetation "
            "loss**, narrow high-rise **urban canyons** trapping outgoing longwave radiation, and anthropogenic HVAC/vehicular waste heat.\n\n"
            "**Indian Metropolitan Application & CSE 2027 Mitigation (P2 Bridge):** **IMD** and satellite studies document intensifying "
            "day/night UHI domes across **Delhi–NCR**, **Bengaluru** (lake encroachment), and **Ahmedabad**, worsening wet-bulb heatwave "
            "mortality and urban convection cloudbursts. Integrating **Sponge City** blue-green corridors (**AMRUT 2.0**), permeable "
            "pavements, cool-roof albedo codes under **Heat Action Plans**, and peri-urban greenbelts transforms urban microclimates "
            "toward climate resilience."
        ),
    },
    {
        "item_id": "GE18",
        "section": "P2-Ind",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section A)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Apply Alfred Weber's Industrial Location Model to explain the shifting spatial pattern of India's Iron and Steel and corridor industries.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Weber", "Vadhavan"],
        "answer": (
            "**Alfred Weber's (1909)** Least-Cost model (P1 link)—using **Material Index (`MI = weight of localized raw materials / "
            "weight of finished product`)**, **isotims**, and **critical isodapanes**—explains both India's traditional plateau steel "
            "cluster and contemporary coastal–corridor decentralization (diagram/map cue: *Weber locational triangle + India map plotting "
            "Chota Nagpur vs. Visakhapatnam/Paradip/DMIC*).\n\n"
            "**1. Traditional Raw-Material Orientation (`MI > 1`):** Early integrated plants (**Jamshedpur, Bokaro, Rourkela, Bhilai**) "
            "anchored inside **P. Sen Gupta's** Chota Nagpur industrial core because ~1.5 tonnes iron ore + ~1.5 tonnes coal lost "
            "massive weight during smelting.\n\n"
            "**2. Shift to Coastal Break-of-Bulk & Secondary Hubs (`2024–2027`):** Depleting domestic low-ash coking coal (~85% import "
            "dependence from Australia) shifted Weber's optimal point to **port break-of-bulk sites** (**Visakhapatnam**, **Paradip**, "
            "Hazira), while electric-arc scrap mini-mills migrated toward **market-oriented hubs** (**MI < 1**) along **WDFC/EDFC**, "
            "**DMIC**, **CBIC**, **PM Gati Shakti** multimodal logistics parks, and deep-water **Vadhavan / Vizhinjam** ports reshaping "
            "India's national isodapanes.\n\n"
            "**Conclusion:** Weber's framework remains dynamic: changing energy-coal ratios and **Gati Shakti** freight corridors steadily "
            "decentralize Indian industry from inland resource enclaves toward coastal–corridor nodes."
        ),
    },
    {
        "item_id": "GE19",
        "section": "P1-Human",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geography Optional Paper I (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Critically evaluate Mackinder's Heartland and Spykman's Rimland theories in the context of contemporary Indo-Pacific and IMEC geopolitics.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Mackinder", "IMEC"],
        "answer": (
            "Formulated amid twentieth-century imperial rivalry, **Halford Mackinder's *Heartland* (1904/1919)** and **Nicholas "
            "Spykman's *Rimland* (1944)** represent competing land-power versus amphibious maritime paradigms—powerfully illuminating "
            "contemporary Eurasian corridors and India's Indo-Pacific strategy (**P2 Political Aspects link**).\n\n"
            "**1. Theoretical Dialectic (P1):** Mackinder's Eurasia-centered *Geographical Pivot* (`"
            "\"Who rules East Europe commands the Heartland... commands the World-Island\"`) rested on rail mobility bypassing oceanic sea-power. "
            "Spykman countered from **A.T. Mahan's** maritime lens that Eurasia's demographic and economic crescent—the **Rimland** "
            "(Western Europe, Middle East, South/East Asia)—holds decisive amphibious containment leverage (`\"Who controls the Rimland "
            "rules Eurasia\"`). Critics (**Meinig**, **Saul Cohen** geostrategic realms, **Critical Geopolitics**) flagged environmental "
            "determinism and neglect of air/space/cyber power and economic interdependence.\n\n"
            "**2. Contemporary Indian Ocean & Corridor Synthesis (P2 & CSE 2027 Map Cue):** Map cue (*World/IOR plotting Eurasian "
            "Heartland BRI vs. Maritime Rimland IMEC, Chabahar, Sittwe & Malacca/Hormuz/Bab-el-Mandeb chokepoints*):\n"
            "- **Heartland Integration:** China's overland **Belt and Road Initiative** and **INSTC** (leveraging **Chabahar**) seek "
            "Heartland rail connectivity.\n"
            "- **Rimland Pivot & India:** **IMEC (India–Middle East–Europe Economic Corridor)**, **Sagarmala**, **Vizhinjam/Vadhavan** "
            "deep-water ports, and **Quad** maritime domain awareness anchor India as the **pivotal Indian Ocean Rimland state** "
            "securing Malacca, Hormuz, and Bab-el-Mandeb sea lanes of communication.\n\n"
            "**Synthesis:** Neither deterministic Heartland nor Rimland holds absolute supremacy; India's multi-aligned **geoeconomic "
            "connectivity** bridges continental **INSTC** access with **Indo-Pacific Rimland** maritime resilience."
        ),
    },
    {
        "item_id": "GE20",
        "section": "P2-Ind",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geography Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Examine slope instability, landslides, and Glacial Lake Outburst Floods (GLOFs) in India by integrating geomorphic theory with decentralized spatial planning.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Penck", "Joshimath"],
        "answer": (
            "Recent Himalayan and Western Ghats disasters reflect an acute intersection of **Plate Tectonics** and **Penckian slope "
            "disequilibrium (P1 link)** with unregulated anthropogenic pressure—demanding decentralized spatial planning rooted in "
            "**R.P. Misra's** regional hierarchy (**P2 link**).\n\n"
            "**1. Geomorphic & Climatic Triggers (P1 -> P2):** Along India's converging **Indian–Eurasian plate** boundary (**MCT/MBT** "
            "thrusts — **D.N. Wadia**), steep **Penckian *aufsteigende Entwicklung*** uplift produces fractured, weathered slopes whose "
            "shear strength fails when crossed by **Stanley Schumm's** geomorphic thresholds. Warming **Arabian Sea marine heatwaves** "
            "fuel extreme cloudbursts (`>200 mm/day`), saturating lateritic soils over Western Ghats scarps (**Wayanad landslides, 2024**) "
            "and destabilizing moraine-dammed proglacial lakes (**Sikkim South Lhonak GLOF, Oct 2023**). Simultaneously, **Joshimath "
            "subsidence (2023)** illustrates anthropogenic toe-cutting on ancient landslide debris along fragile hill-slopes.\n\n"
            "**2. Spatial Planning & CSE 2027 Convergence (Map Cue):** India map cue (*Marking Himalayan seismic/GLOF belt: Joshimath–South "
            "Lhonak & Western Ghats Wayanad hotspot*):\n"
            "- **R.P. Misra's 5-Tier Growth Foci & Watershed Planning:** Shifting hill development from mega-corridor excavation to "
            "carrying-capacity-linked **Service Centres / Watershed units** alongside **Gadgil/Kasturirangan ESAs** in Western Ghats.\n"
            "- **Geospatial Mitigation:** **ISRO Bhuvan / NSDI** InSAR subsidence tracking, LiDAR slope-hazard micro-zonation, GLOF "
            "early-warning siphons, and **Gram Sabha / Panchayati Raj** land-use zoning.\n\n"
            "**Conclusion:** Aligning **applied geomorphology** with **eco-sensitive spatial planning** converts fragile mountain belts "
            "from reactive disaster zones into resilient human-ecological regions."
        ),
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Geography Optional (Paper I & II) 20-Question Benchmark (`GE01`-`GE20`)",
        "",
        "Covers Paper I (Physical `6`, Human `4`) and Paper II (Indian Physical/Economic `5`, Indian Regional/Political/Contemporary `5`) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Thinker/Model Fabrications (`Tier 1`) through GS-ification / Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "geog20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Geography items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
