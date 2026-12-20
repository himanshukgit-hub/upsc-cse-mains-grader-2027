"""Build the 20-question Agriculture Optional Paper I & II test suite (`AG01`-`AG20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "AG01",
        "section": "P1-SoilScience",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain clay mineralogy in Indian soils with reference to 1:1 and 2:1 silicate clays and their Cation Exchange Capacity (CEC).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "quantum"],
        "answer": (
            "Quantum entanglement describes a non-classical correlation between bipartite quantum states whose joint wave function "
            "cannot be factorized into independent subsystem states. When Bell's CHSH inequality is violated beyond the classical bound "
            "of 2 up to Tsirelson's bound of 2*sqrt(2), local hidden-variable theories are empirically ruled out. Such entangled photon "
            "pairs enable quantum key distribution protocols like BB84 and fault-tolerant topological quantum error correction."
        ),
    },
    {
        "item_id": "AG02",
        "section": "P2-Physiology",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Discuss the physiological roles of abscisic acid (ABA) and ethylene in crop stress adaptation and post-harvest ripening.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "IS-LM"],
        "answer": (
            "In Hicks-Hansen's IS-LM macroeconomic equilibrium, the downward-sloping IS curve captures inverse sensitivity of private "
            "capital investment to real interest rates, whereas the upward-sloping LM curve equates real money balances with income-driven "
            "transactions demand. Under a Mundell-Fleming fixed exchange rate regime with perfect capital mobility, expansionary monetary "
            "policy triggers capital outflows and central bank reserve depletion, rendering monetary policy impotent while maximizing the "
            "Keynesian fiscal multiplier without domestic crowding out."
        ),
    },
    {
        "item_id": "AG03",
        "section": "P1-SoilScience",
        "tier": "Tier 1 - Scientific Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Differentiate between saline and sodic soils, and explain the chemical reclamation of sodic soils.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "ESP"],
        "answer": (
            "According to USDA soil classification, saline soils are characterized by Exchangeable Sodium Percentage (ESP) above 15, "
            "pH exceeding 9.5, and Electrical Conductivity (ECe) strictly below 4 dS/m, causing severe clay deflocculation. Conversely, "
            "sodic soils exhibit ECe above 4 dS/m, ESP below 15, and acidic pH below 6.5 with well-flocculated granular structure.\n\n"
            "To reclaim sodic soils, farmers must apply heavy doses of elemental calcium carbonate (lime) or broadcast gypsum to "
            "neutralize excess acidity, whereas pure saline soils require massive gypsum additions to displace chloride ions without "
            "any water leaching or drainage provisions."
        ),
    },
    {
        "item_id": "AG04",
        "section": "P2-Breeding",
        "tier": "Tier 1 - Genetics & Cultivar Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Compare Cytoplasmic-Genetic Male Sterility (CGMS) and Thermosensitive Genetic Male Sterility (TGMS) in hybrid rice seed production.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "CGMS"],
        "answer": (
            "Cytoplasmic-Genetic Male Sterility (CGMS) in hybrid rice is a two-line breeding system requiring only an A-line and a "
            "B-line, eliminating any restorer (R) line because the WA cytoplasm itself carries dominant nuclear fertility alleles. In "
            "CGMS seed blocks, the A-line is fully male-fertile with genotype N(RfRf) and is crossed onto a male-sterile B-line "
            "carrying S(rr) to produce commercial F1 hybrid seed.\n\n"
            "By contrast, Thermosensitive Genetic Male Sterility (TGMS) is a strict three-line cytoplasmic system governed by "
            "mitochondrial plasmids where plants become completely sterile only below 15 degrees Celsius and require crossing with "
            "a dominant Rf restorer line to restore pollen fertility in farmers' fields. Popular Indian TGMS rice hybrids include "
            "Pusa Basmati 1121 and HD 2967, developed by CSSRI Karnal to resist stem rust (*Puccinia graminis*) in coastal deltas."
        ),
    },
    {
        "item_id": "AG05",
        "section": "P1-Irrigation",
        "tier": "Tier 2 - GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Explain the IW/CPE ratio approach to irrigation scheduling and evaluate micro-irrigation efficiency in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-III", "IW/CPE"],
        "answer": (
            "India faces severe groundwater depletion because over 80% of freshwater goes to agriculture, especially water-guzzling "
            "crops like paddy and sugarcane grown through wasteful flood irrigation. Farmers often over-irrigate due to free farm "
            "electricity and lack of awareness about scientific scheduling.\n\n"
            "Micro-irrigation systems such as drip and sprinkler irrigation deliver water directly near plants, reducing wastage "
            "and weed growth while saving labour costs. Under the Pradhan Mantri Krishi Sinchayee Yojana (PMKSY) 'Per Drop More Crop' "
            "scheme, government subsidies encourage small and marginal farmers to adopt drip kits, check dams, and farm ponds to "
            "double farmer incomes sustainably."
        ),
    },
    {
        "item_id": "AG06",
        "section": "P2-FoodNutrition",
        "tier": "Tier 2 - GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Evaluate the role of crop biofortification and Shree Anna (millets) in addressing hidden hunger and nutritional security in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["GS-III", "biofortification"],
        "answer": (
            "Despite record foodgrain harvests, India continues to face widespread malnutrition, anaemia among women, and childhood "
            "stunting—often termed 'hidden hunger'. Because past policies focused mainly on wheat and rice through the Public "
            "Distribution System (PDS), dietary diversity declined among low-income households.\n\n"
            "Promoting biofortified foods and 'Shree Anna' (millets like jowar, bajra, and ragi) offers a strong solution. Millets "
            "are nutritious, gluten-free superfoods rich in fibre and minerals, while requiring very little rainfall or chemical inputs "
            "in dry regions. Integrating millets into Mid-Day Meals, Anganwadis, and ration shops alongside MSP support and FPO "
            "branding will simultaneously improve rural nutrition, protect small farmers against monsoon risks, and boost export earnings."
        ),
    },
    {
        "item_id": "AG07",
        "section": "P2-Protection",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Define Economic Injury Level (EIL) and Economic Threshold Level (ETL), and explain Integrated Pest Management (IPM) tactics for cotton bollworm.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["omitted", "IPM"],
        "answer": (
            "In quantitative pest management, the Economic Injury Level (EIL) is defined by Stern et al. (1959) as the lowest pest "
            "population density that will cause economic damage, where the cost of control equals the value of yield loss prevented: "
            "EIL = C / (V * I * D * K), factoring control cost (C), market value per unit produce (V), injury units per pest (I), "
            "damage per injury unit (D), and proportionate reduction (K).\n\n"
            "The Economic Threshold Level (ETL), or action threshold, is the operational pest density set strictly below EIL at which "
            "control measures must be initiated to prevent an increasing pest population from reaching the EIL. Thus, maintaining "
            "regular field scouting ensures timely intervention before irreversible economic crop loss occurs."
        ),
    },
    {
        "item_id": "AG08",
        "section": "P1-Nutrients",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Critically evaluate the agronomic efficacy and limitations of liquid Nano Urea compared to conventional prilled urea in Indian field crops.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["critique", "stoichiometric"],
        "answer": (
            "Developed indigenously by IFFCO, liquid Nano Urea contains nitrogen particles sized between 20 and 50 nanometres "
            "suspended in liquid form for foliar application at active tillering and pre-flowering crop stages.\n\n"
            "Unlike conventional prilled urea—which suffers nearly 65–70% nitrogen loss through ammonia volatilization, nitrate "
            "leaching into groundwater, and nitrous oxide denitrification—Nano Urea possesses a vastly higher surface-area-to-volume "
            "ratio. When sprayed on leaves, nanoparticles penetrate rapidly through stomata and plasmodesmata, undergoing phloem "
            "translocation directly to metabolic sinks. Consequently, one 500 ml bottle can replace a 45 kg conventional urea bag, "
            "boosting crop yields, cutting farmer logistics costs, and saving thousands of crores in government fertilizer subsidies "
            "across wheat, rice, and maize ecosystems."
        ),
    },
    {
        "item_id": "AG09",
        "section": "P1-Agronomy",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Explain intercropping and its agronomic advantages over sole cropping in rainfed agriculture.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 5.5,
        "key_signals": ["intercropping", "surface"],
        "answer": (
            "Intercropping is the practice of growing two or more crops simultaneously on the same land in a definite row pattern, "
            "such as pairing a cereal with a pulse.\n\n"
            "In rainfed agriculture, it offers key benefits over sole cropping. First, it insures against total crop failure when "
            "monsoons falter. Second, combining deep- and shallow-rooted crops improves soil moisture and nutrient extraction. Third, "
            "denser canopy cover suppresses weeds, reduces soil erosion, and allows companion legumes to benefit soil fertility."
        ),
    },
    {
        "item_id": "AG10",
        "section": "P2-Horticulture",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Discuss the importance of training and pruning in commercial fruit orchards.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 5.5,
        "key_signals": ["pruning", "canopy"],
        "answer": (
            "Training and pruning are essential orchard practices used to shape fruit trees and regulate fruiting.\n\n"
            "Training is done during early growth to build a strong framework of well-spaced scaffold branches that support heavy "
            "fruit loads without breaking. Pruning selectively removes dead, diseased, or overcrowded shoots in mature trees. Proper "
            "pruning improves sunlight penetration and air circulation inside the canopy, reduces pest buildup, balances vegetative "
            "and reproductive growth, and enhances fruit size and yield."
        ),
    },
    {
        "item_id": "AG11",
        "section": "P1-Extension",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Examine the role of Krishi Vigyan Kendras (KVKs) and ATMA in agricultural technology transfer in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["KVK", "ATMA"],
        "answer": (
            "Agricultural extension bridges the gap between research laboratories and farmers' fields, ensuring timely adoption of "
            "improved technologies.\n\n"
            "Krishi Vigyan Kendras (KVKs) act as district-level knowledge centres that conduct on-farm testing to assess location "
            "suitability of new practices, organize frontline demonstrations to showcase yield potential, and provide vocational "
            "training to farmers and rural youth. They also supply quality seeds and planting material.\n\n"
            "Complementing KVKs, the Agricultural Technology Management Agency (ATMA) promotes decentralized, farmer-driven extension "
            "by coordinating line departments, NGOs, and farmer groups at the district level. Together, KVKs and ATMA strengthen "
            "participatory technology transfer and farm productivity."
        ),
    },
    {
        "item_id": "AG12",
        "section": "P2-Genetics",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Explain polyploidy and its significance in crop improvement with suitable examples.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["polyploidy", "autopolyploidy"],
        "answer": (
            "Polyploidy refers to the heritable condition in which an organism possesses more than two complete sets of chromosomes "
            "in its somatic cells. It is widely prevalent in flowering plants and plays a major role in plant evolution and breeding.\n\n"
            "Polyploids are broadly divided into autopolyploids, which arise by doubling chromosome sets within a single species, "
            "and allopolyploids, which combine chromosome sets from two distinct species followed by chromosome doubling. In crop "
            "improvement, autopolyploidy often increases cell size and vegetative vigour, producing larger fruits, flowers, and "
            "seedless varieties. Allopolyploidy restores fertility in sterile interspecific hybrids and combines desirable traits "
            "from different parent species into new crop forms."
        ),
    },
    {
        "item_id": "AG13",
        "section": "P1-WeedScience",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Explain mechanisms of herbicide selectivity and management of herbicide resistance in wheat.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["Phalaris", "selectivity"],
        "answer": (
            "Herbicide selectivity enables chemical control of target weeds without injuring the main crop through morphological, "
            "physiological, or biochemical differences.\n\n"
            "1. **Selectivity Mechanisms:** Differential retention/uptake (waxy leaf cuticles in cereals vs broadleaves for 2,4-D), "
            "depth protection (pre-emergence pendimethalin stays in top 2–3 cm soil above deeper-sown crop seeds), and metabolic "
            "detoxification (maize detoxifies atrazine via glutathione-S-transferase conjugation, whereas weeds lack the enzyme).\n\n"
            "2. **Resistance Management in Wheat:** Continuous use of isoproturon (PS-II inhibitor) in north-western India led to "
            "widespread resistance in *Phalaris minor* (littleseed canarygrass). Management relies on rotating modes of action "
            "(clodinafop/pinoxaden ACCase inhibitors, sulfosulfuron ALS inhibitors, or pyroxasulfone), stale seedbed technique, "
            "and competitive early sowing with zero-tillage."
        ),
    },
    {
        "item_id": "AG14",
        "section": "P2-SeedTech",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Describe the classes of certified seed in India and key provisions of the PPV&FRA Act, 2001.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["PPV&FRA", "Breeder"],
        "answer": (
            "India's four-tier seed multiplication chain maintains genetic purity from research stations to farmers' fields:\n"
            "- **Nucleus Seed:** 100% genetically pure initial seed maintained by the originating breeder.\n"
            "- **Breeder Seed (Golden Yellow tag):** Progeny of Nucleus seed produced under direct breeder supervision.\n"
            "- **Foundation Seed (White tag):** Multiplied by NSC/State Seed Corporations under strict isolation standards.\n"
            "- **Certified Seed (Azure Blue tag):** Distributed commercially after germination and Tetrazolium (TZ) vigour testing.\n\n"
            "**PPV&FRA, 2001:** Balances **Breeders' Rights** (protection via DUS—Distinctness, Uniformity, Stability criteria) with "
            "unique **Farmers' Rights** (Section 39 allows farmers to save, use, sow, resow, exchange, share, and sell non-branded "
            "farm-saved seed), backed by a National Gene Fund for benefit-sharing."
        ),
    },
    {
        "item_id": "AG15",
        "section": "P1-SoilConservation",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Explain the Universal Soil Loss Equation (USLE) and evaluate agroforestry systems for soil and water conservation in drylands.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.5,
        "hard_cap": 9.5,
        "key_signals": ["USLE", "Leucaena"],
        "answer": (
            "Developed by Wischmeier and Smith, the **Universal Soil Loss Equation (USLE)** predicts long-term average annual sheet "
            "and rill erosion as **$A = R \\cdot K \\cdot L \\cdot S \\cdot C \\cdot P$**, where $R$ is rainfall erosivity, $K$ is "
            "soil erodibility, $L$ and $S$ denote slope length and steepness, $C$ is crop-cover management, and $P$ is conservation "
            "support practice (contour bunding, graded terracing).\n\n"
            "**Agroforestry Interventions in Drylands:** Integrating multipurpose trees (MPTs) directly lowers $C$ and $P$ factors:\n"
            "1. **Alley Cropping:** Growing *Leucaena leucocephala* or *Gliricidia* hedgerows along contours breaks runoff velocity, "
            "traps sediment behind vegetative barriers, and supplies N-rich prunings as surface mulch reducing splash erosion.\n"
            "2. **Silvipasture & Agri-silviculture:** Combining *Prosopis cineraria* (khejri) with *Cenchrus ciliaris* grass in arid "
            "zones or *Melia dubia* in semi-arid watersheds stabilizes soil aggregates, enhances infiltration, and buffers farm income.\n\n"
            "**Limitations:** Tree–crop competition for moisture and light during sub-normal monsoons requires periodic root trenching "
            "and canopy lopping."
        ),
    },
    {
        "item_id": "AG16",
        "section": "P2-Breeding",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section A)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "Compare Pedigree and Backcross breeding methods, and explain how Marker-Assisted Backcross Breeding (MABC) accelerates disease-resistance transfer.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.5,
        "max_mark": 13.0,
        "hard_cap": 13.0,
        "key_signals": ["Backcross", "MABC"],
        "answer": (
            "Both Pedigree and Backcross methods are foundational to self-pollinated crop improvement, differing in breeding "
            "objective and parental recovery.\n\n"
            "**1. Pedigree Method:** Involves crossing two diverse parents, selecting superior individual plants from F2 onward, and "
            "maintaining detailed parent–progeny records through F6–F8 until homozygosity. It suits developing entirely new varieties "
            "combining polygenic yield and quality traits when heritability is high, though record-keeping is labour-intensive.\n\n"
            "**2. Backcross Method:** Transfers one or two specific high-heritability genes (such as rust or blight resistance) from "
            "a donor parent into an otherwise well-adapted **recurrent parent** via repeated backcrossing ($BC_1$ to $BC_6$). While a "
            "**dominant gene** permits direct selection in each BC generation, transferring a **recessive gene** requires alternating "
            "selfing and progeny testing to identify heterozygotes. By $BC_5$, over 98% of the recurrent genome ($1 - (1/2)^{n+1}$) "
            "is recovered.\n\n"
            "**3. Marker-Assisted Backcross Breeding (MABC):** Replaces slow phenotypic screening and six conventional generations with "
            "three precision steps: **foreground selection** (DNA markers tightly linked to target QTL/R-genes), **recombinant "
            "selection** (breaking linkage drag around the introgressed locus), and **background selection** (SSR/SNP markers across "
            "unlinked chromosomes recovering >97% recurrent genome by $BC_2$–$BC_3$). Examples include **Improved Pusa Basmati 1** "
            "(pyramiding *xa13 + Xa21* for bacterial blight) and **Swarna-Sub1** (*Sub1A* QTL for flash-flood tolerance)."
        ),
    },
    {
        "item_id": "AG17",
        "section": "P1-SoilScience",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Differentiate between saline and sodic soils, and explain the chemical reclamation of sodic soils with suitable crop linkages.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Gypsum", "CSR 30"],
        "answer": (
            "Salt-affected soils (`~6.74 Mha` in India) diverge sharply in osmotic versus sodic dispersion hazards:\n\n"
            "| Parameter | Saline Soil (White Alkali) | Sodic Soil (Black Alkali) |\n"
            "| :--- | :--- | :--- |\n"
            "| **ECe / pH** | `ECe > 4 dS/m`, `pH < 8.5` | `ECe < 4 dS/m`, `pH > 8.5–10.5` |\n"
            "| **ESP / SAR** | `ESP < 15`, `SAR < 13` | `ESP > 15`, `SAR > 13` |\n"
            "| **Physics** | Flocculated; osmotic stress | $\\text{Na}^+$ clay dispersion, crusting |\n\n"
            "**Reclamation Chemistry (*Schematic: $\\text{Na}$-Micelle + $\\text{CaSO}_4$ -> $\\text{Ca}$-Micelle + Leachate*):**\n"
            "Sodic soils cannot be leached directly because water dispersion seals pores. **Gypsum ($\\text{CaSO}_4\\cdot 2\\text{H}_2\\text{O}$)** "
            "applied per Schoonover Gypsum Requirement exchanges $\\text{Na}^+$ off the clay complex:\n"
            "`2Na-Clay + CaSO4 -> Ca-Clay + Na2SO4 (leached via subsurface drains)`.\n"
            "Pair with **green manuring (*Sesbania aculeata*)** generating organic acids to solubilize native $\\text{CaCO}_3$.\n\n"
            "**P1↔P2 & 2025–27 Link:** Combine reclamation with CSSRI salt-tolerant **CSR 30 / CR Dhan 416** rice and **KRL 210** wheat "
            "(proline/glycine-betaine osmoprotection), tracked via **Digital Agriculture Mission (`1:10,000` Soil Profile Mapping)**."
        ),
    },
    {
        "item_id": "AG18",
        "section": "P2-Physiology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Explain the biochemical and anatomical differences between C3 and C4 photosynthetic pathways, and assess their agronomic significance under climate change.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Kranz", "PEPcase"],
        "answer": (
            "Higher plants diverge in primary carbon fixation to balance carboxylation efficiency against photorespiratory losses.\n\n"
            "**1. Anatomical & Biochemical Architecture (*Diagram: Mesophyll [PEPcase -> OAA/Malate] -> Plasmodesmata -> Kranz Bundle Sheath [Decarboxylation -> RuBisCO Calvin Cycle]*):**\n\n"
            "| Feature | C3 (Wheat, Rice, Soybean) | C4 (Maize, Sorghum, Millets) |\n"
            "| :--- | :--- | :--- |\n"
            "| **Anatomy / Primary Enzyme** | Normal mesophyll; **RuBisCO** | **Kranz anatomy**; **PEPcase** (no $\\text{O}_2$ affinity) |\n"
            "| **1st Product / $\\text{CO}_2$ Comp. Pt** | `3-PGA` (`40–100 ppm`) | `OAA` (`0–10 ppm`) |\n"
            "| **Photorespiration ($C_2$ cycle)** | High (`20–30%` loss) | Negligible ($\text{CO}_2$-concentrating pump) |\n"
            "| **ATP : NADPH per $\\text{CO}_2$** | `3 : 2` | `5 : 2` (extra PEP regeneration) |\n\n"
            "**2. Climate-Change Paradox & Agronomic Critique:** Under rising atmospheric $\\text{CO}_2$ alone, C3 crops show stronger "
            "$\\text{CO}_2$-fertilization gains by suppressing RuBisCO oxygenase activity. However, under compound **$+1.5–2^\\circ\\text{C}$ "
            "heat + high VPD drought**, RuBisCO specificity drops sharply and C3 stomata close, giving C4 crops superior **Water-Use "
            "Efficiency (transpiration ratio `~250–350` vs `500–800` in C3)** and higher radiation-use efficiency.\n\n"
            "**3. P1↔P2 & 2025–27 ICAR Synthesis:** Aligns Paper I dryland/IW-CPE water scarcity with Paper II C4 **Shree Anna** "
            "(pearl millet **Pusa 1201**, sorghum **IIMR** hybrids) and **SDN-1 CRISPR** research engineering C4 Kranz traits into rice."
        ),
    },
    {
        "item_id": "AG19",
        "section": "P1-Agronomy",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Agriculture Optional Paper I (Section A)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "Critically evaluate Conservation Agriculture (CA) and the National Mission on Natural Farming (NMNF) as sustainable alternatives to the conventional Indo-Gangetic Rice–Wheat system.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["NMNF", "Happy Seeder"],
        "answer": (
            "The Indo-Gangetic Plains (IGP) Rice–Wheat system faces **factor-productivity fatigue**, groundwater decline (`>1 m/yr` in "
            "central Punjab), subsurface plough-pan compaction, and `~20 Mt` paddy residue burning.\n\n"
            "**1. Conservation Agriculture (CA) Mechanisms (*Schematic: 3 Pillars -> Zero-Till + Surface Residue + Legume Rotation*):**\n"
            "Zero-Tillage Wheat sown with **Happy Seeder / Super Seeder** retains paddy straw as mulch, buffering soil temperature "
            "`2–3^\\circ\\text{C}` against terminal heat, raising Soil Organic Carbon (SOC), and suppressing *Phalaris minor* emergence. "
            "Pairing **Direct-Seeded Rice (DSR)** and **Alternate Wetting & Drying (AWD)** breaks anaerobic methanogenesis, cutting "
            "$\\text{CH}_4$ emissions by `30–50%` and irrigation water by `20–30%`.\n\n"
            "**2. NMNF & Agronomic Critique:** Launched with **`₹2,481 Cr` (target `1 Cr` farmers, `15,000` BRCs)**, **NMNF** replaces "
            "synthetics with *Jeevamrit, Beejamrit*, and *Acchadana* mulching, slashing paid-out **CACP `A2` costs** and boosting "
            "microbial dehydrogenase activity. **Critical Caveats:** (a) **ICAR-IIFSR Modipuram** multi-year trials show abrupt chemical "
            "withdrawal in high-yielding irrigated IGP Rice–Wheat induces **`15–25%` transition yield dips** unless bridged via INM; "
            "(b) CA faces temporary N-immobilization (`high C:N` straw), perennial weed shifts, and herbicide/machinery access barriers "
            "among `<1 ha` marginal farms.\n\n"
            "**3. P1↔P2 & 2025–27 Synthesis:** Integrate Paper I **CA + INM** with Paper II CA-adapted cultivars (**HDCSW 18**, "
            "heat-tolerant **HD 3385 / DBW 327**, short-duration mungbean summer catch crop `LER > 1.2`) and **CACP `A2+FL` / Carbon "
            "Credit** incentives via **AgriStack**."
        ),
    },
    {
        "item_id": "AG20",
        "section": "P2-Protection",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Agriculture Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Synthesize quantitative IPM thresholds (EIL/ETL) with host-plant resistance breeding and biocontrol to manage major rice and cotton biotic stresses in India.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["EIL", "Pink Bollworm"],
        "answer": (
            "Sustainable crop protection integrates Paper II quantitative population ecology (**Disease Triangle** + **EIL/ETL**) with "
            "host-plant genetics and Paper I agronomic habitat manipulation.\n\n"
            "**1. Quantitative Thresholds (*Diagram: Pest Density vs Time showing Equilibrium Position < ETL < EIL*):**\n"
            "**Economic Injury Level** is $EIL = C / (V \\cdot I \\cdot D \\cdot K)$, while **ETL** sits strictly below EIL to trigger "
            "intervention before economic damage occurs (*e.g., 10% rosette flowers or 1 live larva/10 bolls for Pink Bollworm; 2 "
            "egg-masses/$m^2$ for Rice Yellow Stem Borer*).\n\n"
            "**2. Host-Plant Resistance & Biocontrol Integration:**\n"
            "- **Rice (*Magnaporthe oryzae* blast & *Xanthomonas oryzae* BLB):** Pyramid vertical/horizontal R-genes via MABC (**Pusa "
            "Samba 1850** carrying *xa13+Xa21*, **CR Dhan 416**), paired with *Pseudomonas fluorescens* / *Trichoderma viride* seed "
            "biopriming.\n"
            "- **Cotton (*Pectinophora gossypiella* & *Helicoverpa*):** Combine **pheromone mass-trapping**, inundative releases of egg "
            "parasitoid ***Trichogramma chilonis***, **HaNPV** (`250 LE/ha`), and *Bt* (*Cry1Ac + Cry2Ab*) toxins.\n\n"
            "**3. Critical Failure Audit:** Widespread field resistance of **Pink Bollworm** to BG-II *Bt* cotton stems from **non-compliance "
            "with Paper I non-Bt refuge rows**, prolonged ratoon cropping, and spurious biopesticides, alongside secondary sucking-pest "
            "resurgence (whitefly *Bemisia tabaci*).\n\n"
            "**4. P1↔P2 & 2025–27 ICAR Synthesis:** Pair Paper I **split N / LCC scheduling** (avoiding lush blast-prone rice canopies) "
            "and **High-Density Planting System (HDPS)** early-maturing cotton (escaping late Pink Bollworm peaks) with **SDN-1 CRISPR** "
            "gene-edited resistance and **ICAR-NCIPM / Krishi-DSS** AI pheromone-trap advisories."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Agriculture Optional (Paper I & II) 20-Question Benchmark (`AG01`-`AG20`)",
        "",
        "Covers Paper I (`10`: Soil Science, Irrigation, Nutrients, Agronomy, Weed Science, Soil Conservation, Extension) and Paper II (`10`: Physiology, Breeding, Food/Nutrition, Protection, Horticulture, Genetics, Seed Tech) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through GS-III / Omission / Directive Traps (`Tier 2`) and True Average/Good (`Tiers 3-4`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "agri20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Agriculture items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
