"""Build the 20-question Zoology Optional Paper I & II test suite (`ZOO01`-`ZOO20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "ZOO01",
        "section": "P1-NonChordata",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Trace the evolution and functional significance of canal systems in Porifera.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Harappan"],
        "answer": (
            "Urban town planning in the Indus Valley Civilization reached extraordinary sophistication at Mohenjo-daro and Harappa "
            "around 2500 BCE. Cities were divided into a raised Citadel and a Lower Town laid out on a rectilinear grid pattern with "
            "standardized baked bricks in a 1:2:4 ratio. Covered street drains lined with gypsum mortar carried domestic wastewater "
            "into soak pits, while the Great Bath featured bitumen waterproofing for ritual purification."
        ),
    },
    {
        "item_id": "ZOO02",
        "section": "P2-Genetics",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Explain the positive and negative regulation of the Lac operon in Escherichia coli.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Solow"],
        "answer": (
            "In the neoclassical Solow-Swan growth model, long-run output per effective worker converges to a steady state where "
            "actual saving sf(k) equals break-even investment (n + g + delta)k. Under diminishing marginal returns to capital, a "
            "higher saving rate temporarily raises capital deepening and output levels but cannot sustain permanent per-capita growth "
            "without exogenous labour-augmenting technological progress. Furthermore, maximizing steady-state consumption requires "
            "the Golden Rule condition where the marginal product of capital equals the effective depreciation slope."
        ),
    },
    {
        "item_id": "ZOO03",
        "section": "P1-Chordata",
        "tier": "Tier 1 - Taxonomic & Anatomical Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Examine the evolutionary affinities of Balanoglossus and Branchiostoma (Amphioxus).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "Balanoglossus"],
        "answer": (
            "Balanoglossus belongs to Phylum Mollusca because its proboscis secretes a hinged calcareous bivalve shell and houses "
            "a chitinous rasping radula for scraping marine algae. Its stomochord is a fully ossified vertebral column extending into "
            "the tail, confirming direct ancestry to bony teleost fishes rather than echinoderms.\n\n"
            "Similarly, Branchiostoma (Amphioxus) is a true craniate vertebrate possessing a well-formed cartilaginous skull, paired "
            "image-forming camera eyes, and a three-chambered muscular ventral heart. Instead of protonephridia, Amphioxus excretes "
            "nitrogenous wastes through metanephric glomeruli containing Loops of Henle, proving it evolved directly from terrestrial reptiles."
        ),
    },
    {
        "item_id": "ZOO04",
        "section": "P2-Biochemistry",
        "tier": "Tier 1 - Pathway Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Explain mitochondrial oxidative phosphorylation and Peter Mitchell's chemiosmotic hypothesis.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "chemiosmotic"],
        "answer": (
            "Oxidative phosphorylation occurs in the smooth outer mitochondrial membrane where NADH and FADH2 donate protons directly "
            "to molecular oxygen at Complex I. According to Peter Mitchell's chemiosmotic hypothesis, Complexes I, II, III, and IV "
            "actively pump H+ ions from the intermembrane space inward into the mitochondrial matrix, making the matrix strongly acidic "
            "and positively charged relative to the cytosol.\n\n"
            "Complex II (succinate dehydrogenase) is the largest proton pump, translocating six H+ ions per FADH2, while Complex IV "
            "uses carbon monoxide as its terminal electron acceptor. Driven by this inward matrix proton gradient, F0-F1 ATP synthase "
            "pumps protons back outward into the intermembrane space to hydrolyze ATP into ADP. Pharmacologically, cyanide stimulates "
            "Complex IV velocity tenfold, and 2,4-dinitrophenol (DNP) tightly couples electron flow to triple mitochondrial ATP yield."
        ),
    },
    {
        "item_id": "ZOO05",
        "section": "P1-Ecology",
        "tier": "Tier 2 - Lay-Biology / GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Analyze Lotka-Volterra interspecific competition and metapopulation conservation strategies for Indian big cats.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-III", "Lotka-Volterra"],
        "answer": (
            "Conserving India's majestic big cats like tigers, lions, and cheetahs is vital for keeping our forests green and balanced. "
            "When different predators live in the same jungle, they compete for deer and space, so wildlife sanctuaries must be "
            "protected from deforestation, mining, and highway projects.\n\n"
            "Government programs like Project Tiger and the cheetah reintroduction in Madhya Pradesh help increase animal numbers by "
            "creating safe national parks and stopping illegal poaching. Connecting forest corridors allows animals to walk safely "
            "between reserves, reduces human-animal conflict in nearby villages, and supports eco-tourism jobs for local tribes so "
            "communities protect wildlife naturally."
        ),
    },
    {
        "item_id": "ZOO06",
        "section": "P2-Physiology",
        "tier": "Tier 2 - Lay-Biology / GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Explain the counter-current mechanism of urine concentration in the mammalian kidney.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["Lay-Biology", "Henle"],
        "answer": (
            "The human kidneys are two bean-shaped organs located in the abdomen that purify blood and remove liquid waste as urine. "
            "Each kidney contains tiny filtering units that separate toxic urea, excess salts, and extra water from the bloodstream "
            "while keeping useful nutrients like glucose and proteins inside the body.\n\n"
            "During hot weather or dehydration, the body tries to save water so that blood volume remains stable and the person does "
            "not feel weak. Brain signals tell the kidneys to reabsorb more water back into the blood, producing smaller amounts of "
            "dark yellow concentrated urine. Conversely, drinking plenty of water causes the kidneys to release larger volumes of pale "
            "dilute urine through the ureters into the urinary bladder for excretion. Proper kidney function maintains body hydration "
            "and prevents stone formation."
        ),
    },
    {
        "item_id": "ZOO07",
        "section": "P1-NonChordata",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Describe torsion in Gastropoda and analyze detorsion with its evolutionary significance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["detorsion", "omitted"],
        "answer": (
            "Torsion is the characteristic 180-degree counter-clockwise rotation of the visceral mass and mantle cavity relative to "
            "the head-foot during the veliger larval stage of gastropods such as Pila globosa and Patella.\n\n"
            "Asymmetrical contraction of the right larval retractor muscle shifts the posteriorly placed mantle cavity, ctenidia, "
            "osphradium, and anus anteriorly above the head. Anatomically, this twists the straight pleurovisceral nerve loop into a "
            "figure-of-eight condition termed chiastoneury and reverses gill orientation. According to Garstang, anterior placement of "
            "the mantle cavity allows the veliger larva to retract its vulnerable velum and head first into the shell while closing the "
            "operculum against predators."
        ),
    },
    {
        "item_id": "ZOO08",
        "section": "P2-Evolution",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Critically examine Neo-Darwinism in light of Kimura's Neutral Theory and Punctuated Equilibrium.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["Kimura", "Punctuated"],
        "answer": (
            "Neo-Darwinism, or the Modern Evolutionary Synthesis formulated by Dobzhansky, Mayr, Huxley, and Simpson, seamlessly "
            "unified Darwinian natural selection with Mendelian genetics and population mathematics.\n\n"
            "Within this framework, heritable variation arises continuously via random gene mutations and meiotic recombination, "
            "creating raw allelic diversity across natural populations. Natural selection acts consistently as the primary creative "
            "directional force, progressively shifting allele frequencies toward higher adaptive fitness over vast geological epochs. "
            "Classic examples such as industrial melanism in Biston betularia and beak-depth shifts in Galapagos finches confirm that "
            "gradual phyletic adaptation explains both microevolutionary shifts and macroevolutionary diversification across all animal "
            "phyla without needing supplementary evolutionary mechanisms."
        ),
    },
    {
        "item_id": "ZOO09",
        "section": "P1-Biostatistics",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Explain the Chi-square goodness-of-fit test and its assumptions in Mendelian genetics.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["chi-square", "Mendelian"],
        "answer": (
            "Proposed by Karl Pearson, the Chi-square goodness-of-fit test evaluates whether observed progeny counts in a genetic cross "
            "match expected Mendelian ratios such as 3:1 or 9:3:3:1.\n\n"
            "Researchers formulate a null hypothesis stating there is no significant difference between observed and expected numbers. "
            "A test statistic is computed from squared deviations divided by expected frequencies and compared against a critical table "
            "value at the 5 percent significance level. If the calculated value stays below the critical threshold, the Mendelian ratio "
            "is accepted as valid."
        ),
    },
    {
        "item_id": "ZOO10",
        "section": "P2-CellBiology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Describe the Fluid Mosaic Model of the plasma membrane and mechanisms of membrane transport.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Singer", "fluid mosaic"],
        "answer": (
            "Proposed by Singer and Nicolson in 1972, the Fluid Mosaic Model describes the plasma membrane as a quasi-fluid "
            "phospholipid bilayer in which proteins float laterally like icebergs.\n\n"
            "Peripheral proteins attach loosely to the surface while integral proteins span across the lipid core. Transport across "
            "this selectively permeable barrier occurs via passive diffusion along concentration gradients, facilitated diffusion "
            "through carrier channels, and active transport requiring ATP energy to move solutes against gradients. Bulk macromolecules "
            "enter or exit cells through endocytosis and exocytosis."
        ),
    },
    {
        "item_id": "ZOO11",
        "section": "P1-Ethology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Discuss biological rhythms in animals and social communication in honeybees.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["circadian", "waggle"],
        "answer": (
            "Biological rhythms are endogenous physiological and behavioural cycles synchronized with environmental cues such as light "
            "and temperature. Circadian rhythms follow roughly 24-hour sleep-wake and foraging cycles, whereas circannual rhythms "
            "regulate seasonal breeding, hibernation, and long-distance bird migration.\n\n"
            "In social insects like honeybees, colony members communicate foraging locations inside the dark hive through stereotyped "
            "dances. When nectar is close to the hive, scout bees perform a circular round dance; when food lies farther away, they "
            "perform a figure-eight waggle dance indicating both distance and direction relative to the sun. Chemical pheromones "
            "released by the queen also help maintain colony cohesion and suppress worker reproduction."
        ),
    },
    {
        "item_id": "ZOO12",
        "section": "P2-Genetics",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Explain the structure and dual regulation of the Tryptophan (Trp) operon in Escherichia coli.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Trp", "corepressor"],
        "answer": (
            "The Tryptophan (Trp) operon in Escherichia coli is a classic repressible anabolic operon encoding five structural genes "
            "required to synthesize the amino acid tryptophan from chorismate.\n\n"
            "Under negative repressible control, a regulatory gene produces an inactive repressor protein. When cellular tryptophan "
            "levels are low, the repressor cannot bind the operator, allowing RNA polymerase to transcribe the structural genes. "
            "Conversely, when tryptophan is abundant, it acts as a corepressor that binds and activates the repressor, blocking "
            "transcription at the operator. Additionally, a secondary attenuation mechanism modulates transcription termination prematurely "
            "upstream of the structural genes depending on intracellular tryptophan availability."
        ),
    },
    {
        "item_id": "ZOO13",
        "section": "P1-NonChordata",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Explain polymorphism in Cnidaria and discuss its evolutionary significance.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Obelia", "Physalia"],
        "answer": (
            "Polymorphism in Cnidaria refers to the occurrence of morphologically and functionally distinct individuals (zooids) within "
            "a single colonial organism, reflecting division of labour between nutritive, defensive, and reproductive roles.\n\n"
            "**Representative Grades:**\n"
            "1. **Dimorphic / Trimorphic (*Obelia geniculata*):** Exhibits metagenesis between nutritive **gastrozooids** (hydranth), "
            "asexual **blastostyles** (gonozooids), and free-swimming sexual **medusae**.\n"
            "2. **Highly Polymorphic Siphonophores (*Physalia physalis*, *Halistemma*):** Combine polypoid **pneumatophores** (float), "
            "**dactylozooids** (cnidocyte defense), **gastrozooids** (feeding), and medusoid **nectophores** (propulsion) and **gonophores**.\n\n"
            "**Evolutionary Significance:** Colonial polymorphism maximizes feeding efficiency, dispersal via medusae, and survival "
            "through functional specialization, acting as an evolutionary stepping stone toward organ-system integration."
        ),
    },
    {
        "item_id": "ZOO14",
        "section": "P2-Physiology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Explain the oxygen-haemoglobin dissociation curve and the physiological factors shifting it.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Bohr", "2,3-BPG"],
        "answer": (
            "The oxygen-haemoglobin dissociation curve plots percent O2 saturation of haemoglobin against partial pressure of O2 (pO2), "
            "exhibiting a **sigmoidal shape** due to positive cooperativity across the four tetrameric subunits (T-state to R-state).\n\n"
            "**Factors Shifting the Curve Right (Decreased Affinity / Enhanced Tissue Unloading):**\n"
            "1. **Bohr Effect:** Rising tissue pCO2 and lower pH (H+ ions) stabilize the T-state, shifting P50 rightward to release O2.\n"
            "2. **2,3-BPG & Temperature:** Elevated erythrocyte **2,3-bisphosphoglycerate** during high-altitude hypoxia and raised "
            "metabolic temperature reduce O2 affinity.\n\n"
            "**Left Shift:** Conversely, **fetal haemoglobin (HbF, alpha2-gamma2)** binds 2,3-BPG weakly, shifting the curve left to "
            "extract O2 across the placenta from maternal HbA."
        ),
    },
    {
        "item_id": "ZOO15",
        "section": "P1-Chordata",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Trace the comparative evolution of the vertebrate kidney across chordate classes.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["pronephros", "metanephros"],
        "answer": (
            "Vertebrate kidneys evolved along an anteroposterior **tripartite succession** from an ancestral holonephros (*archinephros* "
            "seen in larval myxinoids) toward higher water conservation and osmoregulatory efficiency on land.\n\n"
            "**1. Pronephros (Head Kidney):** Arises from anterior nephrotomes with ciliated peritoneal funnels (**nephrostomes**) and "
            "external glomera draining via the pronephric duct. It remains functional only in adult cyclostomes (*Myxine glutinosa*) "
            "and early anamniote embryos.\n\n"
            "**2. Mesonephros (Opisthonephros):** Replaces the pronephros in adult fishes (*Scoliodon sorrakowah*) and amphibians (*Rana "
            "tigrina*). Mid-trunk tubules develop internal **Bowman's capsules**, lose peritoneal funnels, and drain into the **Wolffian "
            "(mesonephric) duct**, which also functions as the vas deferens in males.\n\n"
            "**3. Metanephros (Amniote Kidney):** Characteristic of adult reptiles, birds, and mammals; develops posteriorly from the "
            "**metanephric blastema** induced by the **ureteric bud** (forming a dedicated ureter). Loss of nephrostomes, dense "
            "nephron packing, and acquisition of the **Loop of Henle** in Aves and Mammalia enable hyperosmotic urine production "
            "essential for terrestrial life."
        ),
    },
    {
        "item_id": "ZOO16",
        "section": "P2-DevBio",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Explain the cellular mechanisms of mammalian fertilization and evaluate assisted reproductive technologies (IVF, ICSI, and SCNT).",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["capacitation", "SCNT"],
        "answer": (
            "Mammalian fertilization integrates sperm maturation, species-specific gamete recognition, and polyspermy prevention to "
            "restore diploidy and activate embryonic cleavage.\n\n"
            "**1. Capacitation & Acrosome Reaction:** Inside the female reproductive tract, spermatozoa undergo **capacitation** via "
            "albumin-mediated cholesterol efflux, membrane hyperpolarization, and **CatSper** Ca2+-channel-driven hyperactivated "
            "motility. Binding of sperm surface receptors to zona pellucida glycoprotein **ZP3** triggers Ca2+ influx and exocytosis "
            "of acrosomal **hyaluronidase and acrosin**, digesting a path through the cumulus oophorus and zona matrix.\n\n"
            "**2. Blocks to Polyspermy:** Gamete fusion initiates a rapid transient depolarization (**fast electrical block** via Na+ "
            "influx) followed by a PLC-zeta-triggered intracellular Ca2+ wave that induces **cortical granule exocytosis**. Proteases "
            "cleave ZP2 and cross-link the zona pellucida (**slow zona reaction**), permanently barring supernumerary sperm.\n\n"
            "**3. Assisted Reproductive Technologies (ART):**\n"
            "- **IVF & ICSI:** *In vitro* fertilization mixes capacitated sperm with retrieved oocytes for tubal/unexplained infertility, "
            "whereas **Intracytoplasmic Sperm Injection (ICSI)** directly microinjects a single spermatozoon into the ooplasm to "
            "overcome severe oligoasthenozoospermia.\n"
            "- **Somatic Cell Nuclear Transfer (SCNT):** Enucleated MII oocytes reprogram somatic donor nuclei back to totipotency "
            "(e.g., *Dolly* sheep), though clinical cloning remains limited by high embryonic lethality and developmental abnormalities."
        ),
    },
    {
        "item_id": "ZOO17",
        "section": "P1-Instrumentation",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section B)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Compare TEM and SEM microscopy principles, and evaluate the applications of PCR in modern zoology.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["TEM", "eDNA"],
        "answer": (
            "Electron microscopy overcomes the ~200 nm Abbe diffraction limit of light microscopy using de Broglie electron wavelengths.\n\n"
            "**1. TEM vs. SEM (*Diagram: Electron gun -> Condenser -> Specimen -> Objective/Detector*):**\n"
            "- **TEM (~0.2 nm resolution):** Electron beam transmits through ultrathin (50–80 nm) heavy-metal-stained sections in high "
            "vacuum, revealing internal 2D ultrastructure (e.g., mitochondrial cristae, ciliary 9+2 axonemes).\n"
            "- **SEM (~1–5 nm resolution):** Focused beam rasters gold/palladium-coated surfaces, collecting **secondary electrons** "
            "for high-depth-of-field 3D topography (insect ommatidia, radular teeth).\n"
            "- *Limitation:* Vacuum/fixation prevents live-cell imaging, causing dehydration artifacts unless cryo-EM is used.\n\n"
            "**2. PCR (`94°C Denaturation -> 55°C Annealing -> 72°C Taq Extension`):** Exponentially amplifies target DNA (2^n) for "
            "P1↔P2 synthesis: mitochondrial **`COI`/`12S` eDNA metabarcoding** non-invasively monitors *Platanista gangetica* and "
            "*Panthera uncia* populations, while complementing **AlphaFold 3** structural genomics in phylogenetic systematics."
        ),
    },
    {
        "item_id": "ZOO18",
        "section": "P2-Genetics",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section A)",
        "question_header": "Question 4a (15 marks, 250 words):",
        "question": "Explain the molecular mechanism of CRISPR-Cas9 genome editing and critically evaluate its applications in zoology and medicine.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 12.0,
        "hard_cap": 12.0,
        "key_signals": ["PAM", "Casgevy"],
        "answer": (
            "Adapted from prokaryotic adaptive immunity in *Streptococcus pyogenes*, **CRISPR-Cas9** is a programmable RNA-guided "
            "endonuclease system enabling precise locus-specific genome modification.\n\n"
            "**1. Molecular Mechanism (*Diagram: Cas9–sgRNA R-loop bound to target DNA upstream of 5'-NGG-3' PAM*):**\n"
            "A chimeric **single-guide RNA (`sgRNA`)** directs Cas9 to a complementary 20-nt DNA protospacer adjacent to a mandatory "
            "**`5'-NGG-3'` PAM** sequence. Upon R-loop formation, the **HNH nuclease domain** cleaves the target strand and **RuvC** "
            "cleaves the non-target strand 3 bp upstream of PAM, generating a blunt double-strand break (DSB). Cellular repair proceeds "
            "either via error-prone **NHEJ** (indels for gene knockout) or donor-templated **HDR** (precise knock-in).\n\n"
            "**2. Critical Evaluation & Next-Gen Upgrades:** Classical Cas9 risks **off-target cleavage**, chromosomal translocations, "
            "and PAM constraints. **Base Editors** (`dCas9`–deaminase) and **Prime Editors** (`Cas9` nickase + RT + `pegRNA`) edit "
            "single bases without DSBs.\n\n"
            "**3. P1↔P2 Applications (2025–27):**\n"
            "- *Medicine:* **Casgevy (exa-cel)** edits the erythroid **`BCL11A` enhancer** to reactivate fetal haemoglobin (`HbF`) in "
            "sickle-cell anaemia.\n"
            "- *P1 Economic Zoology:* **CRISPR gene drives** targeting the *doublesex* gene in *Anopheles gambiae* suppress female "
            "malaria vectors, demanding strict biosafety against resistance alleles."
        ),
    },
    {
        "item_id": "ZOO19",
        "section": "P1-Chordata",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Zoology Optional Paper I (Section A)",
        "question_header": "Question 4b (20 marks, 300 words):",
        "question": "Trace the evolutionary transformation of aortic arches (I–VI) across vertebrate classes, highlighting physiological and developmental significance.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["aortic arches", "Tbx1"],
        "answer": (
            "Vertebrates inherit a generalized embryonic bauplan of **six paired aortic arches (`I–VI`)** connecting the ventral aorta "
            "to dorsal aortae, progressively modified during the evolutionary transition from aquatic gill respiration to terrestrial "
            "pulmonary double circulation (*Diagram: Numbered `I–VI` schematic comparing Pisces, Amphibia, Reptilia, Aves, Mammalia*).\n\n"
            "**1. Class-Wise Transformation:**\n"
            "- **Elasmobranchii (*Scoliodon*):** Arch `I` (mandibular) regresses/forms spiracular pseudobranch; `II–VI` persist as five "
            "branchial gill arches carrying single-circuit venous blood.\n"
            "- **Dipnoi (*Protopterus*) & Amphibia (*Rana tigrina*):** Arches `I, II, V` disappear (Urodela retain reduced `V` and "
            "*ductus caroticus*); **Arch `III`** forms common **carotids**, paired **Arch `IV`** forms **systemic arches**, and **Arch "
            "`VI`** forms **pulmocutaneous arches**.\n"
            "- **Reptilia:** Paired `IV` systemic arches persist (`Crocodilia` connect left and right systemic roots via the **Foramen "
            "of Panizza** for diving shunts); `VI` becomes exclusively pulmonary.\n"
            "- **Aves vs. Mammalia (Asymmetric Divergence):** Both achieve complete 4-chambered separation. **Aves retain ONLY the "
            "Right `IV` systemic arch**, whereas **Mammalia retain ONLY the Left `IV` systemic arch** (right `IV` forms right "
            "subclavian). Fetal mammalian `VI` shunt (*ductus arteriosus*) closes postnatally into the *ligamentum arteriosum*.\n\n"
            "**2. Physiological & P2 Evo-Devo Synthesis:** Elimination of gill capillary resistance enabled high-pressure systemic flow "
            "sustaining endothermy. At the P2 molecular level, cardiac neural crest migration and **`Tbx1` / `Pitx2`** left-right "
            "asymmetry signalling govern selective `IV` arch regression across amniote evolution."
        ),
    },
    {
        "item_id": "ZOO20",
        "section": "P2-DevBio",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Zoology Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Elucidate the molecular basis of Spemann-Mangold's organizer and Hox gene patterning, bridging developmental biology with chordate evolution.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["Chordin", "Hox"],
        "answer": (
            "Primary embryonic induction and axial patterning unify classical experimental embryology with Paper I chordate phylogeny "
            "through conserved morphogen gradients and homeotic gene networks.\n\n"
            "**1. Spemann-Mangold Organizer (*Diagram: Dorsal lip graft -> twinned embryo + BMP4 vs. Chordin gradient*):**\n"
            "Transplanting the dorsal blastopore lip of an early *Triturus* gastrula to a host ventral region induces a complete "
            "secondary neural axis. Molecularly, cortical rotation stabilizes dorsal nuclear **$\beta$-catenin** and **VegT** in the "
            "**Nieuwkoop centre**, activating *Nodal/Goosecoid* in the overlying organizer. Organizer cells secrete **Chordin, Noggin, "
            "and Follistatin**, which bind and antagonize ventralizing **`BMP4`**, allowing dorsal ectoderm to adopt its **default "
            "neural plate fate** while *Wnt/FGF* inhibitors specify anterior head structures.\n\n"
            "**2. *Hox* Colinearity & Critiques:** Along the anteroposterior axis, conserved homeodomain **`Hox` transcription factors** "
            "(four vertebrate paralogue clusters **`HoxA–D`**) display **`3' -> 5'` spatial and temporal colinearity**—3' genes express "
            "earlier and more anteriorly than 5' genes. *Caveat:* Organizer homologues differ timing-wise (e.g., avian Hensen's node, "
            "mammalian node), and non-canonical pathways modulate local morphology.\n\n"
            "**3. P1↔P2 Evo-Devo & 2025–27 Synthesis:** Cephalochordates (*Branchiostoma*) possess a **single `Hox` cluster** and "
            "inverted dorsoventral `BMP4–Chordin` polarity relative to protostomes (*Drosophila dpp–sog*), while **2R whole-genome "
            "duplication** enabled vertebrate cranial/limb novelty (*Hoxd13* fin-to-limb shift), now resolved at single-cell lineage "
            "precision via **scRNA-seq** gastrulation atlases."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Zoology Optional (Paper I & II) 20-Question Benchmark (`ZOO01`-`ZOO20`)",
        "",
        "Covers Paper I (`10`: Non-Chordata, Chordata, Ecology, Ethology, Biostatistics, Instrumentation) and Paper II (`10`: Cell Biology, Genetics, Evolution, Biochemistry, Physiology, Developmental Biology) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through Lay-Biology / Omission Traps (`Tier 2`) and Surface Textbook Outlines (`Tier 3`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
        "",
        "---",
        "",
    ]
    jsonl_lines = []
    answer_key = []

    for item in ITEMS:
        wc = len(item["answer"].split())
        if item["tier_num"] == 3:
            if item["max_marks"] == 10:
                assert 60 <= wc <= 85, f"{item['item_id']} 10M Tier 3 word count {wc} outside 60-85!"
            elif item["max_marks"] == 15:
                assert 80 <= wc <= 115, f"{item['item_id']} 15M Tier 3 word count {wc} outside 80-115!"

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

    (OUT_DIR / "zoo20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Zoology items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
