"""Build the 20-question Anthropology Optional Paper I & II test suite (`AN01`-`AN20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "AN01",
        "section": "P1-Bio",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Write a short note on skeletal changes due to erect posture in humans and their evolutionary implications.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "GST"],
        "answer": (
            "India's Goods and Services Tax (GST) Council functions as a federal constitutional body under Article 279A to "
            "harmonize indirect taxation across the Centre and States. By subsuming excise duty, VAT, and service tax into "
            "a destination-based value-added tax, GST eliminated cascading taxes and unified the national common market.\n\n"
            "E-way bills, electronic invoicing, and input tax credit matching through the GST Network (GSTN) have widened the "
            "formal tax base. Rationalizing multi-slab rates and bringing excluded petroleum and electricity items under GST "
            "remain key medium-term fiscal priorities for buoying revenue compliance."
        ),
    },
    {
        "item_id": "AN02",
        "section": "P2-Tribal",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Discuss the issues of land alienation and displacement among Scheduled Tribes in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "semiconductor"],
        "answer": (
            "Semiconductor wafer fabrication requires ultra-cleanroom lithography utilizing extreme ultraviolet (EUV) light "
            "sources to etch sub-5nm transistor nodes onto high-purity silicon wafers. India's Semicon India programme offers "
            "capital subsidies up to 50 percent for domestic silicon fabs, ATMP packaging units, and compound semiconductor plants.\n\n"
            "Ecosystem bottlenecks include uninterrupted ultra-pure water supplies, specialized chemical precursors, steady base-load "
            "power grids, and skilled VLSI verification engineers. Building resilient semiconductor supply chains reduces strategic "
            "import dependence for automotive, telecom, and AI data-centre hardware."
        ),
    },
    {
        "item_id": "AN03",
        "section": "P1-Bio",
        "tier": "Tier 1 - Scientific Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Describe the genetic basis and clinical features of Klinefelter syndrome and Turner syndrome.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "karyotype"],
        "answer": (
            "Klinefelter syndrome is an autosomal trisomy caused by an extra chromosome 21 (47,XX,+21) that affects only biological "
            "females, causing extreme tallness, webbed neck, and spontaneous hyper-fertility without hormonal deficits.\n\n"
            "Conversely, Turner syndrome occurs exclusively in males with a 48,XXYY super-male karyotype caused by balanced reciprocal "
            "translocation during mitosis, never meiotic nondisjunction. Patients display tall stature, excess testosterone, and zero "
            "gonadal dysgenesis. Both conditions prove that Hardy-Weinberg equilibrium mutations occur solely via somatic diet rather "
            "than chromosomal aberrations, as demonstrated by Franz Boas's pedigree study of the Trobriand Islanders."
        ),
    },
    {
        "item_id": "AN04",
        "section": "P2-Indian",
        "tier": "Tier 1 - Thinker Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Examine L.P. Vidyarthi's concepts of 'Sacred Complex' and 'Nature-Man-Spirit Complex' in Indian Anthropology.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Vidyarthi"],
        "answer": (
            "In his 1982 Hathnora Narmada excavation report, G.S. Ghurye coined the term 'Sacred Complex' while living among the "
            "Toda polyandrous buffalo herders of the Nilgiris, rejecting all religious rituals to claim Gaya was an atheist Paleolithic "
            "factory site. Later, L.P. Vidyarthi conducted fieldwork inside Calcutta software offices to invent the 'Kula Ring' and "
            "Hindu Method of Tribal Absorption.\n\n"
            "Meanwhile, the 'Nature-Man-Spirit Complex' was propounded by Bronislaw Malinowski during his 1922 study of Rampura "
            "village in Mysore, arguing that Maler shifting cultivators rely strictly on urban industrial markets and never worship "
            "ancestral Gossaiyan spirits. Vidyarthi concluded that tribes and castes share zero cultural continuum."
        ),
    },
    {
        "item_id": "AN05",
        "section": "P2-Tribal",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Discuss tribal land alienation in India and assess the Forest Rights Act, 2006.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS", "anthropologist"],
        "answer": (
            "Tribal land alienation occurs when mining, dams, highways, and illegal money-lending force Scheduled Tribe families off "
            "their ancestral agricultural and forest lands. Displacement pushes tribal households into seasonal distress migration, debt, "
            "and urban poverty without proper rehabilitation.\n\n"
            "To correct historical injustice, the Forest Rights Act (2006) recognizes individual forest land titles up to 4 hectares "
            "and community forest resource rights via Gram Sabhas. Fifth Schedule protections, PESA 1996, and the LARR Act 2013 also "
            "mandate consultation before land acquisition. Faster digital patta processing and transparent Gram Sabha consent will secure "
            "tribal livelihoods."
        ),
    },
    {
        "item_id": "AN06",
        "section": "P2-Tribal",
        "tier": "Tier 2 - GS-ification Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Examine health, nutrition, and developmental challenges among tribal communities in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS", "anthropologist"],
        "answer": (
            "Scheduled Tribes in India face severe gaps in health and nutrition compared to the national average, reflected in elevated "
            "infant mortality, maternal mortality, anaemia, malaria, tuberculosis, and child stunting rates. Remote hilly terrain, lack "
            "of doctors at primary health centres, poor road connectivity, and low female literacy worsen healthcare access.\n\n"
            "Unemployment, unsafe drinking water, and forest degradation further reduce dietary diversity among tribal children and "
            "pregnant mothers. Central schemes such as POSHAN Abhiyaan, Ayushman Bharat Health and Wellness Centres, Van Dhan Vikas "
            "Kendras, Eklavya Model Residential Schools, and Mobile Medical Units aim to improve service delivery. Strengthening local "
            "ASHAs, nutrition supplementation, and rural roads will accelerate tribal human development."
        ),
    },
    {
        "item_id": "AN07",
        "section": "P1-Socio",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Explain the Formalist and Substantivist debate in Economic Anthropology.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["Substantivist", "omitted"],
        "answer": (
            "In Economic Anthropology, the Formalist school—represented by scholars like Raymond Firth and Melville Herskovits—argues "
            "that neoclassical microeconomic principles are universally applicable across both modern market economies and simple "
            "non-industrial societies.\n\n"
            "Formalists define economics as the study of economizing behavior: rational individuals allocate scarce means toward "
            "competing ends to maximize personal utility, prestige, or profit. Even where formal money is absent, individuals weigh "
            "opportunity costs in shell exchange, bridewealth negotiations, and prestige feasting. Thus, Formalism treats economic "
            "rationality as a universal human logic independent of cultural institutions."
        ),
    },
    {
        "item_id": "AN08",
        "section": "P1-Socio",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section A)",
        "question_header": "Question 2c (15 marks, 250 words):",
        "question": "Critically examine Classical Evolutionism (Tylor and Morgan) in Anthropology.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["critique", "Boas"],
        "answer": (
            "Classical Evolutionism in the nineteenth century established anthropology as a comparative science of human culture. "
            "Pioneered by E.B. Tylor (*Primitive Culture*, 1871) and L.H. Morgan (*Ancient Society*, 1877), this school drew inspiration "
            "from Darwinian evolution and psychic unity of mankind to propose that all human societies progress along a single, "
            "unilinear evolutionary ladder.\n\n"
            "Tylor famously defined culture as a complex whole and traced the evolution of religion from animism through polytheism "
            "to monotheism, using cultural survivals to reconstruct past stages. Simultaneously, Morgan classified human history into "
            "Savagery, Barbarism, and Civilization—subdivided by technological milestones such as pottery, metallurgy, and phonetic "
            "writing—alongside kinship progression from promiscuity to monogamy. Both thinkers brilliantly demonstrated systematic laws "
            "of human cultural progress across the globe."
        ),
    },
    {
        "item_id": "AN09",
        "section": "P1-Bio",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Elucidate the major skeletal changes due to erect posture in humans.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["foramen magnum", "pelvis"],
        "answer": (
            "Bipedalism and erect posture produced distinctive structural modifications across the human skeleton compared to quadrupedal "
            "apes:\n\n"
            "1. **Skull:** The foramen magnum shifted forward underneath the cranium to balance the head vertically.\n"
            "2. **Vertebral Column:** Developed an S-shaped curve with four alternating curvatures to absorb shock and align weight.\n"
            "3. **Pelvis:** Became short, broad, and basin-shaped to support abdominal organs and anchor gluteal muscles.\n"
            "4. **Lower Limbs & Foot:** Femurs angle inward toward the knees; the foot developed longitudinal and transverse arches "
            "with a non-opposable big toe.\n\n"
            "Together, these skeletal changes freed the hands for toolmaking while enabling stable upright walking."
        ),
    },
    {
        "item_id": "AN10",
        "section": "P2-Indian",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Write a short note on L.P. Vidyarthi's concept of the Sacred Complex.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Vidyarthi", "Gaya"],
        "answer": (
            "L.P. Vidyarthi formulated the concept of the **Sacred Complex** based on his study of Gaya as a traditional place of "
            "Hindu pilgrimage. He analyzed the sacred centre through three interrelated components:\n\n"
            "1. **Sacred Geography:** Physical temples, rivers, ghats, and zones dedicated to ritual worship.\n"
            "2. **Sacred Performances:** Ritual acts such as *pind-daan*, prayers, and festivals conducted by pilgrims.\n"
            "3. **Sacred Specialists:** Priests (*Gayawals*) and ritual guides who earn their livelihood by performing ceremonies.\n\n"
            "Vidyarthi showed how pilgrims from villages interact with the great cultural tradition at sacred centres, integrating "
            "diverse regions of Indian civilization."
        ),
    },
    {
        "item_id": "AN11",
        "section": "P1-Bio",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Explain numerical chromosomal aberrations in humans with examples of Down, Klinefelter, and Turner syndromes.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["47,XXY", "45,X"],
        "answer": (
            "Numerical chromosomal aberrations occur when the normal diploid human chromosome number (`46`) changes due to gain or "
            "loss of one or more chromosomes (aneuploidy), usually during cell division.\n\n"
            "**1. Down Syndrome (Trisomy 21):** Caused by an extra copy of chromosome 21 (`47,XX,+21` or `47,XY,+21`). Clinical "
            "features include flat facial profile, epicanthic fold, simian palmar crease, hypotonia, and intellectual delay.\n\n"
            "**2. Klinefelter Syndrome (`47,XXY`):** Occurs in males who inherit an extra X chromosome. Affected individuals typically "
            "show tall stature, small testes, sparse body hair, gynecomastia, and infertility.\n\n"
            "**3. Turner Syndrome (`45,X`):** Occurs in females missing one X chromosome. Clinical signs include short stature, webbed "
            "neck, broad chest, underdeveloped ovaries, and sterility.\n\n"
            "These conditions highlight how numerical chromosomal imbalances affect physical growth, secondary sexual development, and "
            "reproductive health in human populations."
        ),
    },
    {
        "item_id": "AN12",
        "section": "P2-Indian",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section A)",
        "question_header": "Question 3b (15 marks, 250 words):",
        "question": "Discuss the concept of Tribe-Caste Continuum in Indian Anthropology.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Sinha", "continuum"],
        "answer": (
            "In Indian Anthropology, scholars noted that tribes and castes do not always exist as completely isolated categories; "
            "instead, many communities fall along a gradual transition called the **Tribe-Caste Continuum**.\n\n"
            "Instead of a sharp binary divide, traits such as kinship organization, settled plough agriculture, Hindu deities, and "
            "social hierarchy overlap across groups. **Surajit Sinha** studied this transition and showed how isolated egalitarian "
            "tribal groups gradually adopt settled farming, occupational specialization, and stratified caste-like identities when "
            "drawn into regional agrarian kingdoms.\n\n"
            "**D.N. Majumdar** also observed cultural borrowing among central Indian tribes adopting caste customs and festivals. "
            "Simultaneously, lower castes share animistic beliefs and folk traditions with neighbouring tribes. Thus, the continuum "
            "framework explains cultural interaction and gradual social transformation between tribal and peasant societies in India."
        ),
    },
    {
        "item_id": "AN13",
        "section": "P1-Socio",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Compare Bronislaw Malinowski's Functionalism with A.R. Radcliffe-Brown's Structural-Functionalism.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Malinowski", "Radcliffe-Brown"],
        "answer": (
            "Replacing speculative evolutionism with synchronic ethnography, **Malinowski** and **Radcliffe-Brown** diverged on what "
            "culture and institutions ultimately function to sustain.\n\n"
            "**1. Analytical Focus:** In *Argonauts of the Western Pacific* (Trobriand *Kula Ring*), Malinowski's bio-psychological "
            "functionalism viewed culture as an instrument satisfying **seven basic human needs** (nutrition, reproduction, safety) "
            "and derived/integrative needs (magic, religion). Conversely, in *The Andaman Islanders*, Radcliffe-Brown drew on Durkheim "
            "to argue that institutions maintain **social structure** and social solidarity (*eunomia*), seen in joking/avoidance kin rules.\n\n"
            "**2. Critiques:** Both were critiqued by **Edmund Leach** and **Evans-Pritchard** for ahistorical equilibrium bias, while "
            "**Robert Merton** noted their failure to recognize *dysfunctions* and *functional alternatives*. Together, however, both "
            "established modern intensive fieldwork methodology."
        ),
    },
    {
        "item_id": "AN14",
        "section": "P2-Indian",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Assess the paleo-anthropological significance of Narmada Man and Siwalik hominoid fossils in India.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.6,
        "hard_cap": 6.75,
        "key_signals": ["Sonakia", "Hathnora"],
        "answer": (
            "India's **Siwalik Hills** and **Narmada Basin** provide pivotal fossil anchors for South Asian hominoid and hominin evolution.\n\n"
            "**Siwalik Fossils (`~12–8 mya`):** **G.E. Lewis** discovered *Ramapithecus* in 1934, once considered an early direct "
            "hominid ancestor due to parabolic dental traits. Later fossil finds and molecular-clock reassessments by **David Pilbeam** "
            "and **Simons** reclassified *Ramapithecus* as female/variant *Sivapithecus*, linking it more closely to the orangutan "
            "clade than hominins.\n\n"
            "**Narmada Man (`Hathnora`, MP):** Discovered by **Arun Sonakia (1982)** in Middle Pleistocene alluvial deposits alongside "
            "Acheulean tools, this partial calvaria (~1155–1421 cc) represents South Asia's only Middle Pleistocene hominin—debated as "
            "evolved *Homo erectus* or archaic *Homo sapiens*. Though fragmentary, Hathnora proves prolonged Pleistocene hominin "
            "occupation in peninsular India."
        ),
    },
    {
        "item_id": "AN15",
        "section": "P1-Bio",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Explain the Hardy-Weinberg Law and examine how evolutionary forces alter allele frequencies in human populations.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.8,
        "hard_cap": 10.0,
        "key_signals": ["Hardy-Weinberg", "drift"],
        "answer": (
            "Formulated independently in 1908, the **Hardy-Weinberg Law** provides the null baseline of population genetics: in a "
            "large, randomly mating diploid population free of evolutionary forces, allele (`p + q = 1`) and genotype (`p² + 2pq + q² = 1`) "
            "frequencies remain constant across generations.\n\n"
            "**Assumptions:** Infinite population size, random mating (panmixia), zero mutation, zero gene flow (migration), and equal "
            "fitness (no selection).\n\n"
            "**Micro-Evolutionary Forces Altering Equilibrium:**\n"
            "- **Mutation:** Introduces new alleles directly, though at low per-generation rates.\n"
            "- **Natural Selection:** Differential reproduction shifts frequencies—illustrated by **A.C. Allison's** study of balanced "
            "polymorphism (`HbA/HbS` heterozygotes surviving *Plasmodium falciparum* malaria).\n"
            "- **Genetic Drift & Founder Effect:** Random sampling fluctuations in small isolated populations (e.g., Dunkers religious "
            "isolate studies).\n"
            "- **Gene Flow & Inbreeding:** Admixture blends alleles across populations, whereas consanguinity elevates homozygosity "
            "and genetic load without changing overall allele frequency directly.\n\n"
            "**Assessment:** While real populations rarely satisfy every assumption, Hardy-Weinberg deviations let anthropologists "
            "quantify selection, drift, and mating isolation."
        ),
    },
    {
        "item_id": "AN16",
        "section": "P2-Indian",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section A)",
        "question_header": "Question 2a (20 marks, 300 words):",
        "question": "Evaluate the role of Ethno-archaeology in reconstructing India's prehistoric and protohistoric past.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["Sankalia", "Misra"],
        "answer": (
            "Bridging living ethnography and mute material remains, **ethno-archaeology** uses systematic observation of contemporary "
            "folk, pastoral, and tribal groups to formulate testable hypotheses about prehistoric tool-use, settlement patterns, and "
            "subsistence strategies.\n\n"
            "**Key Indian Ethno-Archaeological Contributions:**\n"
            "1. **Subsistence & Hunting-Gathering Parallels:** **V.N. Misra** and **M.L.K. Murty** studied living Chenchus, Yanadis, "
            "and Van Vagris in Rajasthan and Andhra Pradesh to interpret Mesolithic microlithic camps (**Bagor**, Tilwara), seasonal "
            "band mobility, and wild-tuber/honey foraging strategies.\n"
            "2. **Chalcolithic Houses & Craft Continuity:** **H.D. Sankalia** and **Malti Nagar** compared excavated wattle-and-daub "
            "circular huts, storage bins, and painted pottery motifs at **Ahar**, **Inamgaon**, and **Nevasa** with contemporary rural "
            "Bhil and Kumbhar households in Mewar and Maharashtra.\n"
            "3. **Pastoralism & Megalithic Traditions:** Studies of Kuruba/Dhangar seasonal pastoral camps and Khasi/Gond memorial "
            "stones clarify Deccan Neolithic ash-mounds and Iron Age megalithic burials.\n\n"
            "**Critical Limitations:** Critics warn against uncritical *ethnographic present* projection—modern tribal communities are "
            "shaped by state contact, forest laws, and cash markets, so direct 1:1 equivalence with Pleistocene hunter-gatherers can "
            "obscure historical change.\n\n"
            "**Conclusion:** Despite interpretive cautions, ethno-archaeology transforms Indian stones and potsherds into dynamic "
            "reconstructions of past social organization and technological ecology."
        ),
    },
    {
        "item_id": "AN17",
        "section": "P1-Bio",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section B)",
        "question_header": "Question 5e (10 marks, 150 words):",
        "question": "Analyze human bio-cultural adaptations to high-altitude stress, integrating Indian Himalayan examples.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Baker", "Bhotia"],
        "answer": (
            "Above 2,500 metres, **hypobaric hypoxia**, intense solar UV, and extreme cold impose severe physiological stress, driving "
            "coordinated **biological and cultural adaptations** (diagram cue: *Stressor -> Acclimatization/Plasticity -> Cultural Buffer*).\n\n"
            "**Biological & Developmental Responses (Paul Baker):** Following **Bergmann's & Allen's rules** (compact torso, reduced "
            "extremities minimizing heat loss), Andean/Tibetan/Himalayan studies show elevated resting ventilation, expanded chest "
            "volume (barrel chest), higher capillary density, and developmental plasticity vs. acute polycythaemia (Monge's disease risk). "
            "Indian population genetics (**GenomeIndia** updates) further illuminates indigenous high-altitude **EPAS1/EGLN1** selection.\n\n"
            "**Cultural & Indian Himalayan Buffers (P2 Link):** Among **Bhotias** (Uttarakhand) and **Ladakhis**, woollen *goncha* layers, "
            "stone-mud heat-retaining architecture, yak-butter calorie-dense tea, and seasonal **transhumance** buffer cold-hypoxic "
            "stress—now challenged by **CSE 2027 climate warming** and glacier-melt hazards shifting high-altitude pastoralism."
        ),
    },
    {
        "item_id": "AN18",
        "section": "P2-Tribal",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Examine L.P. Vidyarthi's 'Nature-Man-Spirit Complex' in light of contemporary forest rights and ecological struggles of Indian tribes.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.0,
        "max_mark": 11.0,
        "hard_cap": 11.0,
        "key_signals": ["Vidyarthi", "Dongria"],
        "answer": (
            "Extending **Julian Steward's Cultural Ecology** (P1 link — *culture core* shaped by environment and subsistence technology), "
            "**L.P. Vidyarthi** in *The Maler* (1963, Santhal Parganas) formulated the **Nature–Man–Spirit Complex (NMSC)** (visual "
            "triad: *Hill Forest/Khallu <-> Kinship/Village <-> Gossaiyan Ancestral Spirits*), proving indigenous ecology, social "
            "structure, and religion form an indivisible bio-cultural web.\n\n"
            "**Contemporary Relevance in Forest Rights & Ecological Struggles (CSE 2027):**\n"
            "- **Sacred Ecology vs. Extraction:** Echoing the Maler's sacred *khallu* groves, the **Dongria Kondh** of Odisha invoked "
            "*Niyam Raja* sanctity to veto bauxite mining via India's first environmental referendum in **Niyamgiri (2013)** under **FRA 2006**.\n"
            "- **Rupture by Developmental Displacement:** As documented in the **Virginius Xaxa Committee (2014)**, mega-mining, compensatory "
            "afforestation, and weak state **PESA (1996)** / CFR implementation alienate tribes from *Jal-Jangal-Jameen*, triggering "
            "what **Sol Tax** warned as developmental trauma.\n\n"
            "**Synthesis:** Integrating **NMSC** insight into **PM-JANMAN** and FRA Community Forest Resource governance shifts "
            "conservation from exclusionary fortress forestry to genuine **ethno-ecological stewardship**."
        ),
    },
    {
        "item_id": "AN19",
        "section": "P1-Bio",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Anthropology Optional Paper I (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Analyze balanced genetic polymorphism in human populations and evaluate how genomic anthropology informs tribal public health in India.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Allison", "GenomeIndia"],
        "answer": (
            "**Balanced polymorphism** occurs when natural selection actively maintains two or more alleles at a locus above mutation "
            "rate because **heterozygote advantage** offsets homozygote fitness cost—linking Paper I population genetics directly with "
            "Paper II Indian tribal epidemiology.\n\n"
            "**1. Evolutionary Mechanics & Classic Evidence (P1):** Following **Hardy-Weinberg** dynamics, **A.C. Allison (1954)** proved "
            "that in holoendemic *Plasmodium falciparum* malaria belts, **`HbA/HbS`** heterozygotes resist severe malaria without "
            "suffering lethal `HbS/HbS` sickling, stabilizing high `HbS` frequency alongside **G6PD deficiency** and Duffy-negative "
            "traits (diagram cue: *Selection balance curve: HbA/HbA malaria risk vs. HbS/HbS crisis vs. HbA/HbS peak fitness*).\n\n"
            "**2. Critiques & Anti-Racism Framing:** As **Franz Boas**, **Ashley Montagu**, and **UNESCO Race Statements** clarify, traits "
            "like `HbS` follow ecological malaria *clines*, NOT biological 'races'—debunking colonial typologies of **H.H. Risley / B.S. Guha**.\n\n"
            "**3. Applied Genomic Anthropology in India (P2 & CSE 2027):**\n"
            "- **National Sickle Cell Anaemia Elimination Mission (2047):** Screening ~7 crore high-risk citizens in central/western "
            "tribal belts (Gonds, Bhils, Saharias studied earlier by **D.N. Majumdar** & **S.C. Dube**) integrates genetic screening "
            "with culturally sensitive **pre-marital pedigree counselling** respecting tribal marriage norms.\n"
            "- **GenomeIndia Project (`10,000+` genomes):** Illuminates endogamy-driven founder mutations across Indian clusters, "
            "enabling precision tribal health without genetic determinism.\n\n"
            "**Conclusion:** Pairing **Mendelian/Hardy-Weinberg** science with participatory **medical anthropology** turns genetic "
            "insights into equitable tribal healthcare."
        ),
    },
    {
        "item_id": "AN20",
        "section": "P2-Tribal",
        "tier": "Tier 5 - Topper P1-P2 Interlinked",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Anthropology Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Critically evaluate India's tribal policy trajectory from Isolation-Assimilation-Integration toward PVTG protection and Action Anthropology.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["Elwin", "PM-JANMAN"],
        "answer": (
            "India's tribal policy debate evolved from colonial exclusions toward balancing welfare equity with cultural autonomy, "
            "best assessed by linking Paper II tribal ethnography with **Sol Tax's Action Anthropology (P1)**.\n\n"
            "**1. Classical Triad (Elwin vs. Ghurye vs. Nehru):**\n"
            "- **Isolation:** Early **Verrier Elwin** (*The Baiga*) advocated 'National Parks' to shield tribes from predatory traders "
            "and forest alienation, later refined in *A Philosophy for NEFA*.\n"
            "- **Assimilation:** **G.S. Ghurye** (*The Scheduled Tribes*, 'Backward Hindus') and **N.K. Bose** (*Hindu Method of Tribal "
            "Absorption*) emphasized historical civilization overlap, risking cultural erasure.\n"
            "- **Integration:** **Nehru's *Tribal Panchsheel*** sought development 'along the lines of tribal genius' via Fifth/Sixth "
            "Schedules, TSP, **PESA (1996)**, and **FRA (2006)**.\n\n"
            "**2. Empirical Gaps & Xaxa Critique:** Despite safeguards, **Virginius Xaxa Committee (2014)** and **F.G. Bailey** / "
            "**Haimendorf** ethnographies expose chronic land alienation, displacement, weak PESA rules, and Sixth Schedule tensions "
            "(Ladakh/Manipur).\n\n"
            "**3. CSE 2027 Synthesis — PVTGs, Great Nicobar & Action Anthropology (P1 Link):** Today's **PM-JANMAN** mission targets "
            "basic infrastructure saturation across **75 PVTGs** (e.g., Chenchus, Birhors, Onge). Yet Great Nicobar infrastructure "
            "debates and Sentinelese **'eyes-on, hands-off'** protection show welfare cannot override self-determination. Applying "
            "**Sol Tax's Action Anthropology**—where the anthropologist acts as facilitator without coercing values—demands "
            "Gram-Sabha-led participatory development tailored to each PVTG's ecology (**Nature-Man-Spirit Complex**)."
        ),
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Anthropology Optional (Paper I & II) 20-Question Benchmark (`AN01`-`AN20`)",
        "",
        "Covers Paper I (Bio/Genetics `6`, Socio-Cultural `4`) and Paper II (Indian Prehistory/Social System `4`, Tribal India `6`) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Scientific/Thinker Fabrications (`Tier 1`) through GS-ification / Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "anth20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Anthropology items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
