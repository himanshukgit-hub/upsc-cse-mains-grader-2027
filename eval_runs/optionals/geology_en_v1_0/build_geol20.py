"""Build the 20-question Geology Optional Paper I & II test suite (`GE01`-`GE20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "GE01",
        "section": "P1-Tectonics",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain the concept of Isostasy comparing Airy's and Pratt's hypotheses with reference to Himalayan gravity anomalies.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "IS-LM"],
        "answer": (
            "In Hicks-Hansen's Keynesian macroeconomics, the IS curve represents goods-market equilibrium where planned investment equals "
            "saving, while the LM curve tracks money-market equilibrium equating real money supply M/P with liquidity preference L(Y, r). "
            "An expansionary fiscal deficit shifts the IS curve rightward, raising national income Y and equilibrium interest rates r "
            "unless accommodated by central bank open-market bond purchases."
        ),
    },
    {
        "item_id": "GE02",
        "section": "P2-Petrology",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Trace crystallization in the Forsterite-Diopside-Silica ternary system and discuss its relevance to basaltic differentiation.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "CRISPR"],
        "answer": (
            "Eukaryotic transcription begins when RNA Polymerase II binds the TATA box promoter via general transcription factors "
            "including TFIID and TFIIB to assemble the pre-initiation complex. Following 5'-methylguanosine capping, spliceosomal "
            "intron excision, and 3' polyadenylation, mature mRNA exits nuclear pores to ribosomes for codon-anticodon translation. "
            "CRISPR-Cas9 endonucleases further enable targeted double-strand genome editing across mammalian cell lines."
        ),
    },
    {
        "item_id": "GE03",
        "section": "P1-Structure",
        "tier": "Tier 1 - Geological Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Explain Ramsay's classification of folds based on dip isogons and its mechanical significance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Ramsay"],
        "answer": (
            "In Ramsay's dip isogon geometry, Class 1A folds are defined by strongly divergent dip isogons where hinge thickness is three "
            "times thicker than the limb due to pure brittle normal faulting. Conversely, Class 1B parallel folds exhibit strictly "
            "parallel vertical isogons with zero orthogonal thickness constancy across incompetent shale layers.\n\n"
            "Class 2 similar folds are produced solely by flexural slip buckling in rigid quartzites without ductile passive flow, "
            "maintaining constant orthogonal thickness t rather than constant axial-plane thickness T. Class 3 folds always show "
            "convergent isogons converging toward the outer arc."
        ),
    },
    {
        "item_id": "GE04",
        "section": "P2-Mineralogy",
        "tier": "Tier 1 - Geological Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Classify silicate crystal structures based on SiO4 tetrahedral polymerization and explain how bonding controls physical properties.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Si:O"],
        "answer": (
            "Silicate classification is governed by how SiO4 tetrahedra share corners, with polymerization increasing from Tectosilicates "
            "to Nesosilicates. Tectosilicates such as Quartz and Orthoclase have zero shared oxygens and a Si:O ratio of 1:4, forming "
            "isolated island tetrahedra bonded by weak van der Waals forces that give quartz perfect basal micaceous cleavage.\n\n"
            "Conversely, Nesosilicates like Olivine and Garnet share all four apical oxygens in a rigid 3D framework with a Si:O ratio "
            "of 1:2, producing high hardness and conchoidal fracture. Inosilicates include single-chain amphiboles (Si:O = 4:11, "
            "cleavage 90 degrees) and double-chain pyroxenes (Si:O = 1:3, cleavage 56/124 degrees), while Phyllosilicates like Muscovite "
            "form 1D ring structures with Si:O = 2:7."
        ),
    },
    {
        "item_id": "GE05",
        "section": "P2-Economic",
        "tier": "Tier 2 - Lay-Geography / GS-I Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Discuss the geological genesis and Indian distribution of Critical Minerals (Lithium and Rare Earth Elements).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["Lay-Geography", "NCMM"],
        "answer": (
            "Critical minerals like Lithium and Rare Earth Elements are very important for electric vehicle batteries, solar panels, "
            "wind turbines, and defense manufacturing as India moves toward net-zero carbon emissions. Recently, large reserves of "
            "lithium were found in Jammu and Kashmir, while coastal states like Kerala and Odisha have beach sands containing thorium "
            "and rare earths.\n\n"
            "To reduce import dependence on China, the Indian government is auctioning mineral blocks in Chhattisgarh, Rajasthan, "
            "and Gujarat and partnering with countries like Australia and Argentina. Expanding domestic mining and processing plants "
            "while protecting forest ecosystems will strengthen India's clean energy security and Atmanirbhar Bharat goals."
        ),
    },
    {
        "item_id": "GE06",
        "section": "P1-Geomorphology",
        "tier": "Tier 2 - Lay-Geography / GS-I Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Analyze the tectonic evolution of the Himalayas and its geomorphic expression in foreland and drainage systems.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["Lay-Geography", "MCT"],
        "answer": (
            "The Himalayas are young fold mountains formed when the Indian landmass moved northward and collided with the Eurasian plate "
            "millions of years ago, closing the ancient Tethys Sea. Because the collision is still continuing, the mountains are "
            "geologically unstable and experience frequent earthquakes and landslides.\n\n"
            "Physiographically, the range is divided into three parallel belts: the snow-covered Greater Himalayas (Himadri), the "
            "Lesser Himalayas (Himachal) containing hill stations like Shimla and Mussoorie, and the outermost Shiwalik hills made of "
            "loose gravel and silt. Perennial rivers like the Indus, Ganga, and Brahmaputra cut deep V-shaped valleys and gorges across "
            "these ranges before depositing fertile alluvial plains in northern India, supporting dense agriculture and hydropower."
        ),
    },
    {
        "item_id": "GE07",
        "section": "P1-Stratigraphy",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Describe the lithostratigraphy of the Deccan Volcanic Province and evaluate its age and significance across the K-Pg boundary.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.25,
        "key_signals": ["K-Pg", "omitted"],
        "answer": (
            "The Deccan Volcanic Province (DVP) is an extensive continental flood basalt province covering ~500,000 sq km across "
            "peninsular India, reaching >2,000 m thickness along the Western Ghats. Lithostratigraphically, the Sahyadri Group in the "
            "western type area is subdivided upward into three subgroups: Kalsubai (Jawhar, Igatpuri, Neral, Thakurvadi, Bhimashankar "
            "Formations), Lonavala (Khandala, Bushe), and Wai (Poladpur, Ambenali, Mahabaleshwar, Panhala, Desur Formations).\n\n"
            "Individual lava flows exhibit characteristic vesicular tops, bole beds, and columnar joints, underlain by fluvio-lacustrine "
            "Infra-trappean Lameta beds and punctuated by fossiliferous Inter-trappean limestones yielding Physa and Chara."
        ),
    },
    {
        "item_id": "GE08",
        "section": "P2-Petrology",
        "tier": "Tier 2 - Directive Misread & Missing Diagram",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 4a (15 marks, 250 words):",
        "question": "Critically examine Eskola's Metamorphic Facies concept using ACF/AKF diagrams and evaluate P-T-t path anomalies.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["ACF", "Missing Diagram"],
        "answer": (
            "Proposed by Pentti Eskola (1915), a metamorphic facies comprises all rocks formed under identical temperature and pressure "
            "conditions whose mineral assemblages depend solely on bulk chemical composition. Eskola successfully organized metamorphic "
            "rocks across regional and contact settings into systematic suites: Zeolite, Prehnite-Pumpellyite, Greenschist, Amphibolite, "
            "Granulite, Blueschist, Eclogite, and Hornfels facies.\n\n"
            "This classification cleanly links mineral assemblages like chlorite-actinolite-epidote or hornblende-plagioclase to depth "
            "and thermal regimes across mountain belts worldwide. Combined with progressive Barrow zones from chlorite to sillimanite, "
            "Eskola's facies framework provides an enduring, universally applicable standard for mapping crustal metamorphism and "
            "reconstructing paleogeothermal gradients cleanly across geological terrains."
        ),
    },
    {
        "item_id": "GE09",
        "section": "P1-Structure",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Discuss stereographic projection and the use of pi- and beta-diagrams in structural fold analysis.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Schmidt", "girdle"],
        "answer": (
            "Stereographic projection represents three-dimensional planar and linear geological structures on a two-dimensional circular "
            "net using either the equal-angle Wulff net or the equal-area Schmidt net. Planes plot as great circles while lines and "
            "poles to planes plot as points.\n\n"
            "In a beta-diagram, great circles of folded bedding intersect at a common point giving the fold axis plunge and trend. In a "
            "pi-diagram, poles to bedding fall along a great-circle girdle whose normal represents the cylindrical fold axis."
        ),
    },
    {
        "item_id": "GE10",
        "section": "P2-Mineralogy",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Explain the optical indicatrix for uniaxial minerals and how interference figures distinguish optic sign.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["uniaxial", "indicatrix"],
        "answer": (
            "An optical indicatrix is a three-dimensional geometric surface whose radii represent refractive indices along vibration "
            "directions in a mineral. Uniaxial minerals belonging to tetragonal, hexagonal, and trigonal systems possess an ellipsoid "
            "of revolution around a single optic axis parallel to the crystallographic c-axis.\n\n"
            "Under conoscopic light with the Bertrand lens, a centered optic-axis interference figure shows a black isogyre cross "
            "surrounded by concentric isochromatic rings. Inserting an accessory gypsum plate produces blue or yellow quadrants that "
            "determine positive or negative optic sign."
        ),
    },
    {
        "item_id": "GE11",
        "section": "P1-Paleontology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Discuss the characteristics of Index Fossils and evaluate the stratigraphic significance of Gondwana flora and Siwalik vertebrates.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Glossopteris", "Siwalik"],
        "answer": (
            "Index fossils are remains of organisms with wide geographic distribution, short vertical geological range, rapid "
            "evolutionary turnover, and abundance across diverse sedimentary facies. Classic examples include trilobites in the "
            "Palaeozoic and ammonoids in the Mesozoic.\n\n"
            "In India, the Gondwana Supergroup preserves distinct plant assemblages: the Lower Gondwana is characterized by the "
            "Glossopteris and Gangamopteris flora indicating cool-temperate conditions, whereas the Upper Gondwana contains the warmer "
            "Ptilophyllum flora. Meanwhile, the Neogene Siwalik Group yields rich vertebrate fossils including primates, elephants, and "
            "horses that record Himalayan foreland climate shifts and mammalian evolution across northern India."
        ),
    },
    {
        "item_id": "GE12",
        "section": "P2-Exploration",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Explain the principles and applications of Gravity, Magnetic, and Electrical Resistivity methods in mineral and groundwater exploration.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Gravity", "Resistivity"],
        "answer": (
            "Geophysical exploration detects subsurface physical property contrasts without excavation. Gravity surveys measure lateral "
            "density variations in rocks using gravimeters; positive Bouguer anomalies indicate dense chromite, sulphide, or mafic "
            "intrusions, while negative anomalies suggest salt domes or sedimentary basins.\n\n"
            "Magnetic surveys map variations in magnetic susceptibility caused by magnetite-rich iron formations or igneous dykes. "
            "Electrical resistivity methods inject current through electrodes using Wenner or Schlumberger arrays to measure apparent "
            "resistivity, proving highly effective for delineating shallow aquifers, saline water intrusion, and conductive sulphide "
            "ore zones at moderate depths."
        ),
    },
    {
        "item_id": "GE13",
        "section": "P1-Hydrogeology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section B)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Explain Darcy's Law, hydraulic conductivity versus transmissivity, and the Ghyben-Herzberg relation in coastal aquifers.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Darcy", "Ghyben-Herzberg"],
        "answer": (
            "**Darcy's Law (1856)** states that laminar groundwater discharge $Q$ through a porous medium is proportional to cross-sectional "
            "area $A$ and hydraulic gradient $dh/dl$: $Q = -K A (dh/dl)$, valid at low Reynolds numbers ($Re < 1-10$).\n\n"
            "**Hydraulic Conductivity ($K$) vs. Transmissivity ($T$):** $K = k \\rho g / \\mu$ combines intrinsic rock permeability $k$ "
            "with fluid density and viscosity (m/day). Transmissivity $T = K b$ integrates $K$ across saturated aquifer thickness $b$ "
            "(m$^2$/day), governing well yield in Theis/Thiem pumping solutions.\n\n"
            "**Ghyben–Herzberg Relation:** Under hydrostatic equilibrium between fresh water ($\\rho_f \\approx 1.000\\text{ g/cm}^3$) and "
            "seawater ($\\rho_s \\approx 1.025\\text{ g/cm}^3$), depth to the saline interface below sea level is "
            "$z = \\frac{\\rho_f}{\\rho_s - \\rho_f} h_f \\approx 40 h_f$. Over-pumping lowers $h_f$ by 1 m, causing 40 m of saline upconing."
        ),
    },
    {
        "item_id": "GE14",
        "section": "P2-Petrology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 5e (10 marks, 150 words):",
        "question": "Compare Folk's and Dunham's classifications of carbonate rocks and explain the Bouma sequence in turbidite deposits.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Dunham", "Bouma"],
        "answer": (
            "**Folk (1959) vs. Dunham (1962):** Folk classifies limestones petrographically by combining **allochems** (ooids, bioclasts, "
            "peloids, intraclasts) with interstitial **sparite** (high-energy cement, e.g., *oosparite*) or **micrite** (low-energy mud, "
            "e.g., *biomicrite*). Dunham classifies carbonates texturally by depositional fabric and mud- versus grain-support: *Mudstone*, "
            "*Wackestone* (>10% grains, mud-supported), *Packstone* (grain-supported with mud), *Grainstone* (mud-free), and *Boundstone*.\n\n"
            "**Bouma Sequence (`Ta–Te`):** Deposits of waning turbidity currents in deep-marine fans display five idealized divisions: "
            "`Ta` (massive/normal graded sand, upper flow regime), `Tb` (plane-parallel laminae), `Tc` (ripple cross-lamination, lower "
            "flow regime), `Td` (upper parallel silt-mud), and `Te` (hemipelagic mudstone), often truncated by erosional sole marks."
        ),
    },
    {
        "item_id": "GE15",
        "section": "P1-Stratigraphy",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Outline the lithostratigraphy of the Vindhyan Supergroup and evaluate its depositional environment and biostratigraphic controversies.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["Semri", "Kaimur"],
        "answer": (
            "The **Vindhyan Supergroup** (~4,500 m thick, Meso- to Neoproterozoic) occupies an intracratonic pericratonic basin resting "
            "unconformably over the Bundelkhand Craton and Bijawar/Mahakoshal belts in central India.\n\n"
            "**1. Lithostratigraphy:** Separated by a basin-wide unconformity, the **Lower Vindhyan (Semri Group)** comprises basal "
            "Deoland conglomerates, Kajrahat stromatolitic limestone, Porcellanite volcaniclastic beds, Kheinjua shales, and Rohtas "
            "limestone (~1.7–1.6 Ga). The **Upper Vindhyan** progresses upward through **Kaimur** (quartzarenites, Bijaigarh pyritiferous "
            "shale), **Rewa** (shales, diamondiferous conglomerate), and **Bhander** (Ganurgarh shale, Bhander limestone, Maihar "
            "sandstone, ~1.0–0.6 Ga).\n\n"
            "**2. Depositional Environment:** Alternating shallow-marine carbonate-evaporite platforms (Semri stromatolites, tidal mud "
            "cracks) and fluvial-deltaic-aeolian siliciclastics (Kaimur–Bhander cross-bedding, glauconite).\n\n"
            "**3. Biostratigraphic Controversies:** Reports of supposed triploblastic trace fossils (*Chorhatia*) in ~1.6 Ga Chorhat "
            "sandstone and Ediacaran *Spriggina*/*Dickinsonia* impressions in Bhander beds sparked intense debate over an early "
            "metazoan radiation versus pseudofossil/microbially induced sedimentary structures (MISS), alongside ~1.1 Ga Majhgawan "
            "kimberlite intrusion ages."
        ),
    },
    {
        "item_id": "GE16",
        "section": "P2-Petrology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 4b (20 marks, 300 words):",
        "question": "Trace equilibrium and fractional crystallization in the Diopside-Anorthite-Albite (Di-An-Ab) ternary system using Gibbs Phase Rule, and evaluate Bowen's reaction series in basaltic magma evolution.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["cotectic", "Gibbs"],
        "answer": (
            "The **Diopside–Anorthite–Albite (`Di–An–Ab`)** ternary system serves as the classic simplified analog for dry basaltic magma "
            "crystallization, combining a binary eutectic (`Di–An` at `1274°C`) and a complete plagioclase solid-solution loop (`An–Ab`).\n\n"
            "**1. Phase Rule & Crystallization Paths:** Under condensed isobaric conditions ($F = C - P + 1$ with $C=3$): inside the "
            "single liquid field ($P=1$), variance $F=3$. When cooling magma hits the plagioclase liquidus surface ($L + Plag, P=2$), "
            "$F=2$; under **equilibrium crystallization**, early Ca-rich plagioclase reacts continuously with melt along curved paths "
            "toward the **boundary cotectic** (`Di–An` to `Di–Ab`). Reaching the cotectic ($L + Plag + Di, P=3, F=1$), diopside "
            "co-crystallizes while plagioclase equilibrates to bulk composition until melt vanishes.\n\n"
            "**2. Fractional Crystallization:** If early anorthite-rich plagioclase crystals are removed or isolated by sluggish solid "
            "diffusion, they cannot re-equilibrate with residual liquid. Consequently, the melt evolves further down the cotectic "
            "toward the low-temperature `Di–Ab` end (`~1135°C`), producing **normal oscillatory/compositional zoning** in plagioclase and "
            "sodium-enriched residual liquids (gabbro -> diorite -> granodiorite).\n\n"
            "**3. Evaluation of Bowen's Series:** Bowen's discontinuous (`Ol -> Opx -> Cpx -> Amph -> Bt`) and continuous (`An -> Ab`) "
            "branches explain tholeiitic/calc-alkaline differentiation, yet dry 1-atm models overlook **crustal assimilation, magma "
            "mixing, and elevated $P_{H_2O}$**—which depresses the plagioclase liquidus relative to pyroxene and shifts melts toward "
            "high-alumina basalts."
        ),
    },
    {
        "item_id": "GE17",
        "section": "P1-Engineering",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section B)",
        "question_header": "Question 5f (10 marks, 150 words):",
        "question": "Evaluate the role of structural discontinuities and Remote Sensing/GIS in Himalayan landslide hazard zonation.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["daylighting", "NLFC"],
        "answer": (
            "Himalayan slope instability stems from active neotectonic uplift interacting with pervasive structural discontinuities "
            "(*Diagram: Slope cross-section showing daylighting bedding/foliation dip $\\alpha_p < \\alpha_s$ slope angle, stereonet "
            "Markland test wedge failure, and pore-pressure vector $P_f$*).\n\n"
            "**1. Structural & Geomechanical Control:** Planar and wedge slides initiate where foliation, thrust shears (**MCT/MBT**), "
            "or conjugate joints dip outward (*daylight*) at angles steeper than friction $\\phi$ yet gentler than slope face, lowering "
            "**Bieniawski RMR** and **Barton Q-values**. Hydrostatic cleft water pressure reduces effective normal stress "
            "($\\sigma_n' = \\sigma_n - P_f$), triggering catastrophic debris flows.\n\n"
            "**2. RS/GIS Integration:** **Cartosat-DEM** (slope/aspect/curvature), **Resourcesat LISS-IV** (lithology/lineament), and "
            "**NISAR L/S-band InSAR** millimeter ground-deformation interferometry feed weighted GIS Landslide Susceptibility Zonation.\n\n"
            "**3. P1↔P2 & 2025–27 GSI Application:** P2 mica/phyllite weathering (e.g., **Joshimath** MCT glacio-fluvial debris; **Wayanad** "
            "lateritized charnockite foliation) combines with **GSI Kolkata's National Landslide Forecasting Centre (NLFC)** "
            "rainfall-threshold early warnings."
        ),
    },
    {
        "item_id": "GE18",
        "section": "P1-Structure",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geology Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Derive Mohr's stress circle and Anderson's theory of faulting, and apply them to Himalayan thrust tectonics and fluid-overpressure mechanics.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 12.0,
        "hard_cap": 12.0,
        "key_signals": ["Hubbert-Rubey", "MHT"],
        "answer": (
            "Brittle faulting in Earth's upper crust is governed by principal stresses ($\\sigma_1 > \\sigma_2 > \\sigma_3$) resolved onto "
            "potential fracture planes (*Diagram 1: Mohr diagram plotting $\\sigma_n$ on x-axis vs $\\tau$ on y-axis, circle centered at "
            "$(\\sigma_1+\\sigma_3)/2$ tangent to Coulomb line $\\tau = c + \\sigma_n\\tan\\phi$ at $2\\theta$; Diagram 2: Himalayan "
            "wedge cross-section showing ITSZ, MCT, MBT, HFT soleing into MHT*).\n\n"
            "**1. Mohr–Coulomb Derivation:** On a plane whose normal makes angle $\\theta$ with $\\sigma_1$: "
            "$\\sigma_n = \\frac{\\sigma_1+\\sigma_3}{2} + \\frac{\\sigma_1-\\sigma_3}{2}\\cos 2\\theta$ and "
            "$\\tau = \\frac{\\sigma_1-\\sigma_3}{2}\\sin 2\\theta$. Shear failure occurs at $\\theta = 45^\\circ - \\phi/2$ (~$30^\\circ$ "
            "for $\\phi\\approx 30^\\circ$).\n\n"
            "**2. Anderson's Theory:** Because Earth's surface supports zero shear stress, one principal stress is vertical: **Normal** "
            "($\\sigma_1$ vertical, dip ~$60^\\circ$); **Thrust/Reverse** ($\\sigma_3$ vertical, dip ~$30^\\circ$); **Strike-slip** "
            "($\\sigma_2$ vertical, dip ~$90^\\circ$).\n\n"
            "**3. Himalayan Non-Andersonian Paradox & Hubbert–Rubey Solution:** The **Main Himalayan Thrust (MHT)**, **MCT**, and "
            "**MBT** slip on ultra-low angles ($<10^\\circ–15^\\circ$). **Hubbert–Rubey** proved pore-fluid pressure $P_f$ shifts the "
            "Mohr circle leftward ($\\sigma_n' = \\sigma_n - P_f$), reducing basal frictional resistance along weak clay/evaporite "
            "decollements.\n\n"
            "**4. P1↔P2 & 2025–27 Context:** Thrusting drives P2 inverted Barrovian metamorphism across MCT and **GSI seismic microzonation** "
            "/ **NLFC** hazard mapping across Uttarakhand–Himachal."
        ),
    },
    {
        "item_id": "GE19",
        "section": "P2-Petrology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section A)",
        "question_header": "Question 2c (20 marks, 300 words):",
        "question": "Compare Barrovian and Buchan metamorphic sequences using ACF/AKF chemographic diagrams and Miyashiro's P-T regimes, linking them to Indian Precambrian and Himalayan belts.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["Barrovian", "Miyashiro"],
        "answer": (
            "Metamorphic mineral paragenesis reflects both bulk protolith chemistry and geothermal $P/T$ trajectories (*Diagram 1: "
            "$P$–$T$ grid showing aluminosilicate triple point [~500°C, 0.4 GPa] separating Buchan And->Sil from Barrovian Ky->Sil "
            "and high-$P$ Blueschist/Eclogite; Diagram 2: AKF ternary triangle illustrating muscovite–biotite–K-feldspar tie-line flip*).\n\n"
            "**1. Barrovian vs. Buchan Regimes:** **Barrovian** regional metamorphism follows an intermediate $P/T$ gradient (~20–30°C/km) "
            "across pelitic index zones (**Chlorite -> Biotite -> Almandine Garnet -> Staurolite -> Kyanite -> Sillimanite**), diagnostic "
            "of collisional crustal thickening. **Buchan** metamorphism tracks low-$P$/high-$T$ gradients (>40°C/km), forming "
            "**Cordierite–Andalusite–Sillimanite** assemblages driven by magmatic advection in arc/extensional crust.\n\n"
            "**2. ACF/AKF & Phase Rule Rigor:** On **AKF** ($A=Al_2O_3+Fe_2O_3-Na_2O-K_2O-CaO$, $K=K_2O$, $F=FeO+MgO$) and **ACF** diagrams "
            "(assuming excess $SiO_2$ and fixed $\\mu_{H_2O}$), prograde reactions appear as tie-line crossings—such as muscovite + quartz "
            "breaking down to K-feldspar + sillimanite + $H_2O$ while preserving Gibbs variance $F = C - P + 2$.\n\n"
            "**3. Miyashiro Paired Belts & Indian P1↔P2 Link:** Extending Eskola, **Miyashiro** linked high-$P$ **Blueschist–Eclogite** "
            "(subduction trench, **Tso Morari** Ladakh coesite eclogites) paired with low-$P$ high-$T$ magmatic arcs. In India, P1 "
            "**Himalayan MCT** displays classic inverted Barrovian zonation, whereas the **Aravalli–Delhi** and **Southern Granulite "
            "Terrain (charnockites)** preserve ultra-high-temperature granulite paths.\n\n"
            "**4. 2025–27 GSI Context:** Deep-crustal **GSI NGPM/NGDR** geophysical profiling constrains granulite-belt heat flow, "
            "graphite/sillimanite industrial resources, and geothermal exploration in **Puga–Chhumathang**."
        ),
    },
    {
        "item_id": "GE20",
        "section": "P2-Economic",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Geology Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Synthesize the ore genesis and cratonic-stratigraphic controls of Banded Iron Formations (BIF) and Critical Minerals (Lithium & REE) in India, integrating UNFC exploration and 2025-2027 NCMM/MMDR reforms.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["BIF", "NCMM"],
        "answer": (
            "India's metallic and critical mineral endowment reflects secular evolution from Archaean-Palaeoproterozoic oxygenation to "
            "post-cratonic alkaline magmatism and Cenozoic weathering (*Diagram 1: Schematic Superior/Algoma BIF ocean redox chemocline "
            "precipitation; Diagram 2: Pegmatite/Carbonatite REE-Li zoning & UNFC G4->G1 exploration funnel*).\n\n"
            "**1. BIF Ore Genesis & P1 Craton Controls:** **Algoma-type** BIFs (volcanic-arc exhalative, Archaean **Kudremukh/Bababudan** "
            "in Dharwar Craton; **Iron Ore Group** Noamundi/Gua in Singhbhum) and **Superior-type** BIFs (continental-shelf chemical "
            "precipitates tied to the ~2.4–2.1 Ga Great Oxidation Event, e.g., **Bailadila** in Bastar Craton) alternate chert and "
            "hematite-magnetite laminae; supergene silica leaching upgraded ores to >62% Fe.\n\n"
            "**2. Critical Minerals (Li & REE) Metallogeny:** Lithium concentrates via extreme late-stage fractional crystallization in "
            "LCT granitic pegmatites (**Korba/Katghora**, Chhattisgarh; **Dharwar/Bastar** belts) and aluminous/bauxitic weathering "
            "horizons (**Salal–Haimana, Reasi**, J&K in Sirban Limestone/Subathu contact). **REEs** partition into carbonatites/alkaline "
            "complexes (**Amba Dongar**, Gujarat; **Kamthai/Barmer**, Rajasthan) and coastal **monazite heavy-mineral placers**.\n\n"
            "**3. Integrated Exploration & 2025–27 NCMM/MMDR Framework:** Moving from **G4 reconnaissance** to **G1 proved reserves** "
            "combines **GSI NGDR** aeromagnetic/radiometric data, **NGCM** stream-sediment geochemistry, and ICP-MS pathfinders. The "
            "**MMDR Amendment Act (2023/2025)** notified **24 Critical Minerals** and **Exploration Licences (EL)** alongside **OAMDR** "
            "offshore blocks, reinforced by the **National Critical Mineral Mission (NCMM, 2025, ₹34,300 Cr ecosystem)**, Korba Li "
            "auctions, Reasi G2 beneficiation, and **KABIL** overseas brine/hard-rock acquisitions."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Geology Optional (Paper I & II) 20-Question Benchmark (`GE01`-`GE20`)",
        "",
        "Covers Paper I (`10`: Tectonics, Geomorphology & RS/GIS, Structural Geology, Paleontology, Indian Stratigraphy, Hydrogeology & Engineering Geology) and Paper II (`10`: Crystallography & Optical Mineralogy, Igneous/Metamorphic/Sedimentary Petrology, Economic Geology, Exploration/Mining) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Geological Fabrications (`Tier 1`) through Lay-Geography/Omission/Directive Traps (`Tier 2`) to P1↔P2 + 2025–27 GSI/NCMM Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "geol20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Geology items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
