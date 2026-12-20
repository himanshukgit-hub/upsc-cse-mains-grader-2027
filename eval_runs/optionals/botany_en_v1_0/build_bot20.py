"""Build the 20-question Botany Optional Paper I & II test suite (`BOT01`-`BOT20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "BOT01",
        "section": "P1-Cryptogams",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Trace the progressive sterilization of sporogenous tissue in the sporophytes of Bryophytes.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Bretton Woods"],
        "answer": (
            "The Bretton Woods Conference of 1944 established the International Monetary Fund and the World Bank to stabilize "
            "post-war exchange rates through a gold-exchange standard pegged at 35 dollars per ounce of gold. Member currencies "
            "maintained adjustable par values against the US dollar, while short-term balance of payments deficits were financed "
            "via IMF quotas until the Nixon Shock of 1971 ended dollar-gold convertibility."
        ),
    },
    {
        "item_id": "BOT02",
        "section": "P2-Physiology",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Explain the Hatch-Slack (C4) pathway and Kranz anatomy in suppressing photorespiration.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "plate tectonics"],
        "answer": (
            "Plate tectonics explains continental drift and seafloor spreading through the movement of rigid lithospheric plates "
            "over the ductile asthenosphere driven by mantle convection currents and slab pull. At divergent mid-oceanic ridges, "
            "upwelling basaltic magma creates new oceanic crust, whereas convergent subduction zones generate deep oceanic trenches, "
            "andesitic volcanic arcs, and Himalayan-type orogenic mountain belts."
        ),
    },
    {
        "item_id": "BOT03",
        "section": "P1-Cryptogams",
        "tier": "Tier 1 - Taxonomic & Cycle Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Describe the life cycle of Funaria (Bryophyta) with reference to alternation of generations.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 3.5,
        "key_signals": ["fabrication", "ploidy"],
        "answer": (
            "In *Funaria hygrometrica*, the dominant leafy green moss plant is a diploid (2n) sporophyte bearing true lignified xylem "
            "and phloem vessels in its stem. Its leafy shoots produce diploid antheridia and archegonia directly by mitosis, releasing "
            "non-motile diploid pollen grains carried by wind.\n\n"
            "Following double fertilization inside an integumented ovule, the haploid (n) gametophyte capsule grows independently as a "
            "perennial woody fern-like frond, undergoing mitosis in the peristome to liberate diploid zoospores that germinate into a "
            "triploid endosperm protonema."
        ),
    },
    {
        "item_id": "BOT04",
        "section": "P2-Physiology",
        "tier": "Tier 1 - Biochemical & Genetic Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 5a (15 marks, 250 words):",
        "question": "Compare the C4 Hatch-Slack cycle with the C3 Calvin cycle, detailing compartmentation and energetic efficiency.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["fabrication", "RuBisCO"],
        "answer": (
            "In C4 plants such as *Zea mays*, initial atmospheric CO2 fixation takes place inside the bundle-sheath chloroplasts via "
            "RuBisCO, which completely lacks oxygenase activity and operates without Kranz anatomy. The resulting 3-phosphoglycerate is "
            "transported outward to mesophyll cells where PEP carboxylase fixes oxygen into pyruvate.\n\n"
            "Energetically, the C4 Hatch-Slack cycle is far cheaper than C3, requiring only 1 ATP and 1 NADPH per CO2 fixed, whereas "
            "the C3 Calvin cycle operates exclusively in the mitochondrial matrix using 12 ATP per CO2 and releasing oxygen during "
            "photorespiration in the vacuole."
        ),
    },
    {
        "item_id": "BOT05",
        "section": "P2-Ecology",
        "tier": "Tier 2 - Lay-Biology / GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Explain the mechanisms and applications of phytoremediation in mitigating heavy metal soil pollution.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-III", "Lay-Biology"],
        "answer": (
            "Phytoremediation is an eco-friendly green technology that uses living plants to clean up polluted soils and contaminated "
            "water around factories, mines, and agricultural fields. Unlike expensive chemical soil washing or digging up toxic land, "
            "growing plants on degraded sites is cheap, sustainable, and improves greenery.\n\n"
            "Plant roots absorb harmful metals like lead, arsenic, and mercury from the soil along with water and nutrients, storing "
            "them in stems and leaves or breaking down pollutants near the root zone. Once the plants grow fully, they can be harvested "
            "and safely disposed of, making phytoremediation a useful nature-based solution for India's polluted industrial belts."
        ),
    },
    {
        "item_id": "BOT06",
        "section": "P2-Biotech",
        "tier": "Tier 2 - Lay-Biology / GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section A)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Evaluate the role of transgenic and genome-edited crops in ensuring food security and climate resilience in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["GS-III", "Lay-Biology"],
        "answer": (
            "Modern biotechnology offers promising solutions to feed India's growing population amid rising temperatures, erratic "
            "monsoons, and declining soil health. Genetically modified crops insert useful traits from other organisms so farmers get "
            "higher yields with fewer pesticides and lower irrigation needs.\n\n"
            "For example, Bt cotton helped Indian farmers control bollworm pests and boosted cotton exports, while newer varieties of "
            "mustard, rice, and wheat are being researched to tolerate drought, salinity, and floods. At the same time, farmer groups and "
            "environmentalists raise concerns about seed monopolies, impacts on honeybees, biodiversity loss, and long-term human health. "
            "Therefore, transparent scientific testing, strong regulation, and farmer awareness are essential before releasing new biotech crops."
        ),
    },
    {
        "item_id": "BOT07",
        "section": "P1-Cryptogams",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Explain heterospory in Selaginella and evaluate its significance in the evolution of the seed habit.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["omitted", "seed habit"],
        "answer": (
            "*Selaginella* (Lycopsida; Selaginellaceae) is a classic heterosporous pteridophyte bearing compact terminal strobili "
            "that differentiate two distinct types of sporangia and spores.\n\n"
            "Microsporophylls bear smaller, reddish microsporangia containing numerous haploid microspores (usually tetrahedral tetrads) "
            "that initiate endosporic development into 13-celled male gametophytes producing biflagellate antherozoids. Conversely, "
            "megasporophylls bear larger four-lobed megasporangia in which almost all spore mother cells degenerate except one, yielding "
            "four large haploid megaspores rich in reserve food.\n\n"
            "In species such as *S. kraussiana* and *S. martensii*, both microsporangia and megasporangia coexist in the same bisporangiate "
            "strobilus, with ligules situated adaxially near each sporangial base."
        ),
    },
    {
        "item_id": "BOT08",
        "section": "P1-Taxonomy",
        "tier": "Tier 2 - Directive Misread",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Critically evaluate Bentham and Hooker's system of classification in the light of modern phylogenetic systems.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["Directive Misread", "APG"],
        "answer": (
            "Published in *Genera Plantarum* (1862-1883) by George Bentham and Joseph Dalton Hooker, this natural system classifies "
            "202 seed plant families into Dicotyledons, Gymnospermae, and Monocotyledons based on careful morphological observation of "
            "fresh and herbarium specimens at Kew.\n\n"
            "Dicotyledons are subdivided into three subclasses: *Polypetalae* (free petals; Thalamiflorae, Disciflorae, Calyciflorae), "
            "*Gamopetalae* (fused petals; Inferae, Heteromerae, Bicarpellatae), and *Monochlamydeae* (incomplete perianth, 8 series). "
            "Monocotyledons follow across 7 series from Microspermae to Glumaceae.\n\n"
            "Because it relies on clear macroscopic floral traits like petal fusion, ovary position, and placentation, Bentham and "
            "Hooker's framework remains extraordinarily practical for field identification and organizing major Indian and Commonwealth "
            "herbaria, including the Botanical Survey of India."
        ),
    },
    {
        "item_id": "BOT09",
        "section": "P1-Pathology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Describe the disease cycle and control measures of Black Stem Rust of Wheat.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Puccinia", "Berberis"],
        "answer": (
            "Black stem rust of wheat is caused by the fungus *Puccinia graminis tritici*. It is a heteroecious rust completing its "
            "life cycle on two hosts: wheat (*Triticum*) as the primary host and barberry (*Berberis*) as the alternate host.\n\n"
            "On wheat stems and leaves, reddish-brown uredinial pustules appear in spring, followed later by black telial streaks. "
            "Teliospores germinate to infect barberry leaves, forming aeciospores that reinfect wheat. Control measures include growing "
            "rust-resistant wheat varieties, eradicating alternate barberry hosts, and spraying fungicides like mancozeb."
        ),
    },
    {
        "item_id": "BOT10",
        "section": "P2-Physiology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Discuss the physiological roles and agricultural applications of Auxins in plants.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["IAA", "apical dominance"],
        "answer": (
            "Auxins, chiefly Indole-3-acetic acid (IAA), are plant growth hormones synthesized primarily in shoot apices and young "
            "leaves that move downward by polar transport.\n\n"
            "Physiologically, auxins promote cell elongation, maintain apical dominance by suppressing lateral buds, stimulate adventitious "
            "root formation, induce parthenocarpy in tomatoes, and delay leaf abscission. In agriculture, synthetic auxins like IBA "
            "and NAA are used for rooting stem cuttings, while 2,4-D acts as a selective broad-leaf herbicide in cereal fields."
        ),
    },
    {
        "item_id": "BOT11",
        "section": "P1-Cryptogams",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Explain the stelar theory and trace the evolution of stele in Pteridophytes.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Van Tieghem", "protostele"],
        "answer": (
            "Proposed by Van Tieghem and Douliot (1886), the stelar theory considers the stele—comprising xylem, phloem, pericycle, "
            "and pith if present—as the fundamental structural unit of vascular plant axes.\n\n"
            "The most primitive type is the protostele, featuring a solid central xylem core without pith, seen as haplostele in "
            "*Rhynia*, actinostele in *Psilotum*, and plectostele in *Lycopodium*. With the appearance of central parenchymatous pith, "
            "protosteles evolved into siphonosteles—either ectophloic (*Equisetum*) or amphiphloic (*Marsilea*).\n\n"
            "Further overlapping leaf gaps dissected siphonosteles into solenosteles (*Adiantum*) and dictyosteles (*Pteris*), "
            "eventually leading to the eustele of gymnosperms and dicotyledons."
        ),
    },
    {
        "item_id": "BOT12",
        "section": "P2-Physiology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Describe the Calvin cycle and explain how photorespiration reduces photosynthetic efficiency in C3 plants.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Calvin", "RuBisCO"],
        "answer": (
            "Discovered by Melvin Calvin and colleagues, the C3 Calvin-Benson cycle occurs in the chloroplast stroma through three "
            "phases: carboxylation of ribulose-1,5-bisphosphate (RuBP) by RuBisCO to form 3-phosphoglycerate, reduction to "
            "glyceraldehyde-3-phosphate using ATP and NADPH, and regeneration of RuBP.\n\n"
            "However, RuBisCO can also bind oxygen under high temperature and low CO2, initiating photorespiration. In this process, "
            "RuBP oxygenation produces phosphoglycolate instead of two PGA molecules. Salvaging phosphoglycolate wastes previously "
            "fixed carbon as CO2 and consumes ATP without generating sugars, lowering net C3 crop productivity."
        ),
    },
    {
        "item_id": "BOT13",
        "section": "P1-Cryptogams",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Trace the progressive sterilization of sporogenous tissue in Bryophytes with suitable examples.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Riccia", "Marchantia"],
        "answer": (
            "According to **Bower's Theory of Progressive Sterilization**, evolutionary advancement in bryophyte sporophytes (`2n`) "
            "proceeded through progressive conversion of potentially fertile sporogenous cells into sterile supportive, protective, and "
            "dispersal tissues:\n"
            "1. ***Riccia* (Simplest):** Lacks foot and seta; the globose capsule has only a single-layered jacket surrounding an almost "
            "entirely fertile mass of spore mother cells.\n"
            "2. ***Marchantia*:** Differentiation into a basal absorbent foot, elongating seta, and capsule containing sterile **elaters** "
            "for spore dispersal.\n"
            "3. ***Anthoceros*:** Develops a cylindrical sporophyte with an intercalary meristem, stomata, and a sterile central "
            "**columella** conferring mechanical support and partial nutritional autonomy."
        ),
    },
    {
        "item_id": "BOT14",
        "section": "P2-Physiology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Explain the role of phytochrome in plant photomorphogenesis and photoperiodism.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Pfr", "PhyB"],
        "answer": (
            "**Phytochrome** is a homodimeric biliprotein photoreceptor carrying a linear tetrapyrrole chromophore (**phytochromobilin**) "
            "that mediates red/far-red light sensing across angiosperms.\n\n"
            "**1. Photoreversibility:** It exists in two photo-interconvertible conformations: red-absorbing **Pr** (`~660 nm`, inactive) "
            "and far-red-absorbing **Pfr** (`~730 nm`, biologically active). Red illumination shifts `Pr -> Pfr`, triggering seed "
            "germination in *Lactuca sativa*, de-etiolation, chlorophyll synthesis, and anthocyanin accumulation; far-red light reverses `Pfr -> Pr`.\n\n"
            "**2. PhyA vs PhyB & Photoperiodism:** **PhyA** mediates low-fluence responses, whereas **PhyB** monitors the `R:FR` ratio "
            "to govern **shade-avoidance syndrome** (stem elongation) and tracks dark/light cycles to regulate flowering in short-day "
            "(*Xanthium*) and long-day (*Arabidopsis*) plants (lacking nuclear signalling steps, florigen gene details, and photoreceptor diagrams)."
        ),
    },
    {
        "item_id": "BOT15",
        "section": "P1-Taxonomy",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Compare the diagnostic floral morphology and economic importance of Brassicaceae, Fabaceae (Papilionoideae), and Asteraceae.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.5,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["tetradynamous", "syngenesious"],
        "answer": (
            "**Brassicaceae**, **Fabaceae (Papilionoideae)**, and **Asteraceae** represent major eudicot families exhibiting distinct "
            "floral adaptations for entomophily and specialized fruit dispersal:\n\n"
            "- **Brassicaceae (Cruciferae):** Herbaceous plants with pungent **glucosinolates**; ebracteate, actinomorphic, bisexual "
            "flowers featuring four **cruciform petals**, **tetradynamous stamens (`2+4`)**, and a bicarpellary syncarpous superior "
            "ovary partitioned by a false septum (**replum**) with parietal placentation forming a **siliqua/silicula** (*Brassica juncea* "
            "mustard oil, *Brassica oleracea*).\n"
            "- **Fabaceae (Papilionoideae):** Root nodules with *Rhizobium*; zygomorphic **papilionaceous corolla** (standard, two wings, "
            "fused keel with descending imbricate/vexillary aestivation), **diadelphous stamens (`(9)+1`)**, monocarpellary superior "
            "ovary with marginal placentation yielding a **legume** (*Cajanus cajan*, *Cicer arietinum*, *Glycine max*).\n"
            "- **Asteraceae (Compositae):** **Capitulum (head)** inflorescence enclosed by involucral bracts bearing peripheral ray and "
            "central disc florets; calyx modified into hairy **pappus**, **syngenesious stamens** (anthers fused, filaments free), and "
            "bicarpellary **inferior** unilocular ovary with basal placentation forming a **cypsela** (*Helianthus annuus*, *Artemisia annua*)."
        ),
    },
    {
        "item_id": "BOT16",
        "section": "P2-Biotech",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section A)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Discuss Marker-Assisted Selection (MAS), QTL mapping, and Agrobacterium-mediated genetic transformation in crop improvement.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.5,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["MAS", "Ti-plasmid"],
        "answer": (
            "Integrating molecular genetics into classical plant breeding accelerates cultivar development by replacing slow phenotypic "
            "selection with DNA-level targeting.\n\n"
            "**1. QTL Mapping & Marker-Assisted Selection (MAS):** Complex agronomic traits such as drought tolerance and yield are "
            "governed by polygenic **Quantitative Trait Loci (QTLs)**. Using bi-parental mapping populations (`F2`, RILs) and molecular "
            "markers (**SSR, SNP**), trait-linked chromosomal intervals are tagged. **Marker-Assisted Backcrossing (MABC)** combines "
            "foreground selection for the target gene and background selection to recover the recurrent-parent genome rapidly, illustrated "
            "in India by submergence-tolerant **Swarna-Sub1** rice.\n\n"
            "**2. Agrobacterium-Mediated Transformation:** *Agrobacterium tumefaciens* transfers a **T-DNA** segment flanked by left and "
            "right borders from a disarmed **Ti-plasmid** into wounded plant cells via wound-induced **vir** gene activation, enabling "
            "nuclear integration in crops such as **Bt cotton** and **Golden Rice**.\n\n"
            "**3. Limitations:** Position effects, transgene silencing, tissue-culture recalcitrance in monocots, and lengthy biosafety "
            "clearances constrain field deployment."
        ),
    },
    {
        "item_id": "BOT17",
        "section": "P1-Fungi",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain heterothallism and the parasexual cycle in fungi, and assess their significance in fungal genetics and crop protection.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 7.0,
        "max_mark": 7.5,
        "hard_cap": 8.0,
        "key_signals": ["Pontecorvo", "parasexual"],
        "answer": (
            "Fungi achieve genetic recombination both via sexual mating-type regulation and non-sexual somatic nuclear fusion.\n\n"
            "**1. Heterothallism (Blakeslee 1904 in *Mucor*):** Physiological self-incompatibility requiring fusion between genetically "
            "distinct `+`/`-` strains (**bipolar**, governed by `MAT1-1/MAT1-2` idiomorphs in *Neurospora crassa*) or two unlinked loci "
            "(**tetrapolar** in *Ustilago maydis*), enforcing outbreeding.\n\n"
            "**2. Parasexual Cycle (Pontecorvo & Roper 1952 in *Aspergillus nidulans*):** Enables recombination in **Deuteromycetes** "
            "lacking meiosis (*Diagram: Hyphal anastomosis -> Heterokaryon (`n+n`) -> Rare Karyogamy (`2n` heterozygous diploid) -> Mitotic "
            "crossing-over -> Aneuploid chromosome loss (`2n -> 2n-1 -> n` haploidization)*).\n\n"
            "**3. P1↔P2 Molecular & Biocontrol Link:** Parasexuality drives rapid virulence race evolution in *Fusarium* and *Magnaporthe "
            "oryzae* bypassing host `R`-genes; conversely, protoplast fusion & CRISPR genome editing in **mycoparasitic *Trichoderma* "
            "strains (2025–27)** harness heterokaryon compatibility to stack chitinase/secondary-metabolite loci against soil-borne wilts."
        ),
    },
    {
        "item_id": "BOT18",
        "section": "P2-Physiology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Elucidate the biochemistry and genetics of symbiotic nitrogen fixation in legumes, highlighting nitrogenase protection and ammonia assimilation.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 10.0,
        "max_mark": 11.5,
        "hard_cap": 12.0,
        "key_signals": ["16 ATP", "leghaemoglobin"],
        "answer": (
            "Symbiotic Biological Nitrogen Fixation (BNF) in **Fabaceae–*Rhizobium*** nodules converts inert atmospheric N2 into bioavailable "
            "NH3 via tightly coordinated host–microbe genetics.\n\n"
            "**1. *nod*/*nif* Signalling & Nodule Organogenesis:** Root-exuded **flavonoids** activate bacterial **NodD** transcription "
            "factors, inducing `nodABC` synthesis of lipochito-oligosaccharide **Nod factors** -> root hair curling, infection thread "
            "entry, and cortical division into bacteroids enclosed by a peribacteroid symbiosome membrane (*Diagram: Bacteroid -> "
            "Nitrogenase Fe/MoFe electron flow + Leghaemoglobin O2-buffer -> Cytosolic GS–GOGAT*).\n\n"
            "**2. Nitrogenase Stoichiometry & O2 Paradox:** Encoded by `nifHDK`, the **Fe-protein** (dinitrogenase reductase) transfers "
            "electrons from ferredoxin to the **Mo-Fe protein** (dinitrogenase):\n"
            "`N2 + 8H+ + 8e- + 16ATP -> 2NH3 + H2 + 16ADP + 16Pi`.\n"
            "Because O2 irreversibly inactivates nitrogenase while ATP synthesis demands aerobic respiration, **leghaemoglobin** (host "
            "globin + bacterial haem) maintains ultra-low free `[O2]` (`~10-20 nM`) with high O2 flux to bacteroid cytochromes.\n\n"
            "**3. Assimilation & 2025–27 P1↔P2 Outlook:** Toxic NH3 is assimilated via **GS–GOGAT** into amides (*Cicer*) or ureides "
            "(*Glycine*); current **2025–27 synthetic biology** targets engineering `nif` gene clusters into cereal plastids/root "
            "associative diazotrophs to slash India's urea subsidy & N2O emissions."
        ),
    },
    {
        "item_id": "BOT19",
        "section": "P1-Embryology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Botany Optional Paper I (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Compare female gametophyte and endosperm development in Gymnosperms versus Angiosperms, and assess how apomixis and polyembryony transform hybrid crop breeding.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.5,
        "max_mark": 15.5,
        "hard_cap": 16.0,
        "key_signals": ["Polygonum", "MiMe"],
        "answer": (
            "Evolutionary reduction of the female gametophyte marks a decisive transition from Gymnosperms to Angiosperms.\n\n"
            "**1. Female Gametophyte & Endosperm Comparison:**\n"
            "- **Gymnosperms (*Cycas*, *Pinus*):** A single functional megaspore undergoes free-nuclear divisions followed by centripetal "
            "wall formation into a massive **haploid (`n`)** multicellular prothallus bearing **archegonia** (2–8). Crucially, this **`n` "
            "endosperm develops pre-fertilization**, investing maternal resources even if fertilization fails.\n"
            "- **Angiosperms (*Polygonum* monosporic 8-nucleate, 7-celled type):** Archegonia are eliminated (*Diagram: 3 antipodals, "
            "central binucleate polar cell `n+n`, 2 synergids with filiform apparatus + egg `n`*). **Double fertilization** (Nawaschin) "
            "fuses one male gamete (`n`) with the egg (`2n` zygote) and the second (`n`) with fused secondary nucleus (`2n`) to yield "
            "a **triploid (`3n`) post-fertilization endosperm**, conserving maternal energy.\n\n"
            "**2. Apomixis & Polyembryony:** **Polyembryony** occurs as cleavage (*Pinus*) or **nucellar adventive embryony** (*Citrus, "
            "Mangifera*), yielding true-to-type clonal seedlings. **Gametophytic apomixis** (diplospory/apospory + parthenogenesis) "
            "bypasses meiosis and syngamy.\n\n"
            "**3. P1↔P2 Molecular Bridge & 2025–27 Synthetic Apomixis:** Linked to P2 **ABCDE MADS-box** ovule (`STK/SHP`) and "
            "imprinting genes (*FIS-PRC2*), **2025–27 CRISPR engineering** combining **`MiMe`** (turning meiosis into mitosis) with "
            "ectopic **`BBM1`** / *PAR* activation achieves **`>95%` clonal synthetic apomixis in hybrid rice**, fixing F1 heterosis "
            "permanently so smallholders can save hybrid seeds across generations."
        ),
    },
    {
        "item_id": "BOT20",
        "section": "P2-Ecology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Botany Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Outline India's phytogeographical regions and critically examine how invasive alien flora and climate change threaten Plant Genetic Resources (PGR), along with modern conservation strategies.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.5,
        "max_mark": 15.5,
        "hard_cap": 16.0,
        "key_signals": ["NBPGR", "Lantana"],
        "answer": (
            "India's diverse latitudinal, altitudinal, and monsoon gradients sustain ~18,500+ angiosperms across **D. Chatterjee's 8/9 "
            "phytogeographical regions** (*Western & Eastern Himalayas, Indus & Gangetic Plains, Assam, Central India, Malabar/Western "
            "Ghats, Deccan, Andamans*—later refined into **Rodgers–Panwar's 10 biogeographic zones** and **Champion–Seth** forest types; "
            "*Map blueprint: 4 global biodiversity hotspots—Western Ghats, Himalaya, Indo-Burma, Sundaland*).\n\n"
            "**1. Invasive Alien Flora & Climate Threats to PGR:**\n"
            "- **Allelopathic Displacement:** ***Lantana camara*** (Verbenaceae; pentacyclic triterpenoids) suppresses native grass "
            "regeneration across `>40%` of Indian tiger landscapes; ***Prosopis juliflora*** (Fabaceae) depletes water tables and "
            "displaces halophytic grasses in Kachchh's **Banni grasslands**; ***Parthenium hysterophorus*** and ***Eichhornia crassipes*** "
            "degrade agro-aquatic niches.\n"
            "- **Climate & IUCN Endemics:** Warming drives Himalayan *Betula utilis/Rhododendron* treelines upslope (`~10–25 m/decade`), "
            "fragmenting narrow-niche **IUCN** medicinals (*Nardostachys jatamansi* [CR], *Taxus wallichiana* [EN], *Coptis teeta* [EN]).\n\n"
            "**2. P1↔P2 Conservation & 2025–27 Policy Architecture:**\n"
            "- **In-Situ & Ex-Situ:** Biosphere reserves, sacred groves (*P1 Ethnobotany*), and **ICAR-NBPGR** (`~4.7+ lakh` PGR "
            "accessions in `-20°C` seed vaults and `-196°C` LN2 cryobanks for recalcitrant *Mangifera*/*Musa*).\n"
            "- **2025–27 Updates:** **ISFR 2023/25** records `~25.17%` forest/tree cover advancing India's `2.5–3.0 Bt CO2e` NDC sink "
            "(bolstered by **MISHTI** mangrove blue carbon), while **India's updated NBSAP (2024–30)** aligns with Kunming–Montreal "
            "GBF **`30×30`** and **Target 6** (`50%` invasive reduction) plus DNA-barcoding PGR benefit-sharing."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Botany Optional (Paper I & II) 20-Question Benchmark (`BOT01`-`BOT20`)",
        "",
        "Covers Paper I (`10`: Cryptogams, Pathology, Taxonomy, Anatomy, Embryology) and Paper II (`10`: Physiology, Genetics, Biotech, Ecology, Phytogeography) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through Lay-Biology / GS-III / Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "bot20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Botany items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
