"""Build the 20-question Animal Husbandry & Veterinary Science Optional Paper I & II suite (`AH01`-`AH20`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify quantitative nutrition and genetic gain calculations embedded in benchmark items."""
    # AH13 & AH19: Genetic gain Delta_G = (i * h^2 * sigma_p) / L
    i_pt = 1.40
    h2 = 0.25
    sigma_p = 600.0
    L_pt = 5.0
    S_pt = i_pt * sigma_p
    R_pt = h2 * S_pt
    dg_pt = (i_pt * h2 * sigma_p) / L_pt
    assert abs(S_pt - 840.0) < 1e-9
    assert abs(R_pt - 210.0) < 1e-9
    assert abs(dg_pt - 42.0) < 1e-9

    # AH19: Genomic selection + OPU-IVF acceleration
    i_gs = 1.75
    r_ih = 0.65
    sigma_a = math.sqrt(h2) * sigma_p
    L_gs = 2.5
    dg_gs = (i_gs * r_ih * sigma_a) / L_gs
    assert abs(sigma_a - 300.0) < 1e-9
    assert abs(dg_gs - 136.5) < 1e-9
    assert abs((dg_gs / dg_pt) - 3.25) < 1e-9

    # AH15: Quantitative Ration Formulation (400 kg cow, 10 kg milk @ 4.0% fat)
    bw_kg = 400.0
    dm_target = 0.025 * bw_kg  # 10.0 kg DM
    dcp_maint_g = 250.0
    tdn_maint_kg = 3.00
    milk_kg = 10.0
    dcp_milk_g = milk_kg * 45.0
    tdn_milk_kg = milk_kg * 0.315
    total_dcp_req_g = dcp_maint_g + dcp_milk_g
    total_tdn_req_kg = tdn_maint_kg + tdn_milk_kg
    assert abs(dm_target - 10.0) < 1e-9
    assert abs(total_dcp_req_g - 700.0) < 1e-9
    assert abs(total_tdn_req_kg - 6.15) < 1e-9

    # Roughage supply: 2.0 kg wheat straw (0% DCP, 40% TDN) + 3.5 kg DM green berseem (10% DCP, 60% TDN)
    straw_dm = 2.0
    berseem_dm = 3.5
    rough_dcp_g = (straw_dm * 0.0 + berseem_dm * 0.10) * 1000.0
    rough_tdn_kg = straw_dm * 0.40 + berseem_dm * 0.60
    conc_dm = dm_target - (straw_dm + berseem_dm)
    dcp_deficit_g = total_dcp_req_g - rough_dcp_g
    tdn_deficit_kg = total_tdn_req_kg - rough_tdn_kg
    assert abs(rough_dcp_g - 350.0) < 1e-9
    assert abs(rough_tdn_kg - 2.90) < 1e-9
    assert abs(conc_dm - 4.5) < 1e-9
    assert abs(dcp_deficit_g - 350.0) < 1e-9
    assert abs(tdn_deficit_kg - 3.25) < 1e-9

    # Concentrate (4.5 kg DM at 14% DCP, 73% TDN) total check
    total_dcp_sup_g = rough_dcp_g + conc_dm * 0.14 * 1000.0
    total_tdn_sup_kg = rough_tdn_kg + conc_dm * 0.73
    assert abs(total_dcp_sup_g - 980.0) < 1e-9
    assert abs(total_tdn_sup_kg - 6.185) < 1e-9

    # Pearson Square: Maize (9% CP) + Decorticated GNC (44% CP) -> 16% CP
    maize_cp, gnc_cp, target_cp = 9.0, 44.0, 16.0
    parts_maize = abs(gnc_cp - target_cp)
    parts_gnc = abs(maize_cp - target_cp)
    total_parts = parts_maize + parts_gnc
    pct_maize = (parts_maize / total_parts) * 100.0
    pct_gnc = (parts_gnc / total_parts) * 100.0
    check_cp = (pct_maize / 100.0) * maize_cp + (pct_gnc / 100.0) * gnc_cp
    assert abs(pct_maize - 80.0) < 1e-9
    assert abs(pct_gnc - 20.0) < 1e-9
    assert abs(check_cp - 16.0) < 1e-9


ITEMS = [
    {
        "item_id": "AH01",
        "section": "P1-Nutrition",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain the partitioning of food energy in ruminants and compare Total Digestible Nutrients (TDN) with Starch Equivalent (SE).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Schrodinger"],
        "answer": (
            "In non-relativistic quantum mechanics, the time-independent Schrodinger equation H*psi = E*psi determines the "
            "discrete eigenvalue spectrum of bound-state wavefunctions in a harmonic oscillator potential. Because ladder operators "
            "a and a-dagger satisfy the canonical commutation relation [a, a-dagger] = 1, the zero-point energy equals (1/2)*hbar*omega "
            "even at absolute zero, demonstrating Heisenberg uncertainty bounds across conjugate phase-space observables."
        ),
    },
    {
        "item_id": "AH02",
        "section": "P2-Diseases",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Discuss the etiology, post-mortem lesions, and NADCP control strategy for Foot-and-Mouth Disease (FMD) and Brucellosis in cattle.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Monetary"],
        "answer": (
            "Under the Taylor rule of modern central banking, nominal policy interest rates respond more than one-for-one to "
            "inflation deviations above the statutory target and positively to the output gap. When the central bank faces a "
            "zero lower bound liquidity trap, conventional open-market bond purchases lose traction, forcing reliance on "
            "quantitative easing, forward guidance, and counter-cyclical fiscal expansion to anchor long-run inflation expectations."
        ),
    },
    {
        "item_id": "AH03",
        "section": "P1-Nutrition",
        "tier": "Tier 1 - Scientific Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Explain rumen volatile fatty acid (VFA) production on roughage versus concentrate diets and the safe use of urea (NPN) in dairy rations.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "VFA"],
        "answer": (
            "In the rumen, switching dairy cows from dry roughage to high-concentrate grain diets stimulates cellulolytic bacteria "
            "and pushes acetic acid proportions above 85% while propionic acid drops below 5%, raising ruminal pH to an alkaline 8.2.\n\n"
            "For non-protein nitrogen feeding, raw urea is 100% bypass protein that resists rumen microbial urease and passes "
            "intact to the abomasum. Farmers can safely mix 10% urea directly into dry wheat straw without molasses or adaptation, "
            "as 1 g of urea supplies only 0.46 g crude protein equivalent and never causes ammonia toxicity."
        ),
    },
    {
        "item_id": "AH04",
        "section": "P2-Diseases",
        "tier": "Tier 1 - Clinical & Vaccine Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Describe the etiology, lesions, and vaccination protocols for Foot-and-Mouth Disease (FMD) and Brucellosis in dairy herds.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "S19"],
        "answer": (
            "Foot-and-Mouth Disease (FMD) is caused by the Gram-negative bacterium Brucella aphthosa, producing high fever and "
            "oral blisters that are routinely cured using a five-day course of injectable oxytetracycline and penicillin. "
            "Because FMD has only a single serotype worldwide, one lifelong live vaccine dose suffices at birth.\n\n"
            "Conversely, bovine Brucellosis is caused by an RNA Picornavirus transmitted by mosquitoes. Under control programmes, "
            "pregnant adult cows in their third trimester should be vaccinated biannually with live Brucella abortus strain S19 "
            "to stop abortion storms, and raw milk from seropositive herds is safe for direct consumption after straining."
        ),
    },
    {
        "item_id": "AH05",
        "section": "P1-LPM",
        "tier": "Tier 2 - Lay-Dairy / GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Evaluate the role of indigenous dairy breeds and scientific breeding in enhancing India's milk productivity.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-III", "lay-dairy"],
        "answer": (
            "India is the world's largest milk producer thanks to Operation Flood and the hard work of crores of small and "
            "marginal dairy farmers. Dairy farming provides steady daily cash income, nutritional security for rural children, "
            "and empowerment for women self-help groups.\n\n"
            "Native cows and buffaloes are well adapted to Indian village conditions and climate change compared to foreign "
            "breeds. Through government schemes offering artificial insemination, green fodder promotion, and cheap livestock "
            "loans, farmers can raise milk yield per animal, cut rural poverty, and double farm incomes sustainably."
        ),
    },
    {
        "item_id": "AH06",
        "section": "P2-MilkTech",
        "tier": "Tier 2 - Lay-Dairy / GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Discuss clean milk production, dairy processing, and disease control as pillars of India's cooperative dairy sector.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["GS-III", "dairy"],
        "answer": (
            "Clean milk production is essential for consumer health and higher export earnings in India's growing dairy economy. "
            "When cattle sheds are kept clean and animals are bathed regularly, milk spoilage drops and farmers get better prices "
            "from dairy societies.\n\n"
            "Cooperative dairies collect raw milk from villages in insulated tankers, chill it at collection centres, and heat "
            "it to kill germs before packing milk, curd, paneer, and ghee for cities. Simultaneously, timely veterinary checkups "
            "and regular vaccination camps keep cows healthy so milk supply remains uninterrupted throughout the year, strengthening "
            "rural employment and value addition."
        ),
    },
    {
        "item_id": "AH07",
        "section": "P1-Physiology",
        "tier": "Tier 2 - Sub-Part Ignored",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Describe the hormonal regulation of the bovine estrous cycle and explain estrus synchronization protocols for silent heat in buffaloes.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["omitted", "synchronization"],
        "answer": (
            "The bovine estrous cycle averages 21 days and comprises four phases: proestrus (3 days), estrus (12–18 hours), "
            "metestrus (3–4 days), and diestrus (14 days). Hypothalamic GnRH stimulates anterior pituitary FSH and LH release, "
            "driving follicular growth and estradiol secretion.\n\n"
            "Peak estradiol triggers a pre-ovulatory LH surge that causes ovulation 10–14 hours after the end of estrus. "
            "Following ovulation, the corpus luteum (CL) secretes progesterone (P4) to maintain diestrus; in non-pregnant animals, "
            "uterine endometrial PGF2-alpha induces luteolysis around days 16–18, initiating a new cycle."
        ),
    },
    {
        "item_id": "AH08",
        "section": "P2-Pharmacology",
        "tier": "Tier 2 - Directive Misread",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Critically evaluate the use of antimicrobials in livestock and poultry production, addressing antimicrobial resistance (AMR) and withdrawal periods.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["directive", "AMR"],
        "answer": (
            "Antimicrobial agents such as beta-lactams (penicillins, cephalosporins), tetracyclines, aminoglycosides, and "
            "fluoroquinolones are indispensable pillars of modern veterinary therapeutics. Beta-lactams inhibit bacterial cell-wall "
            "peptidoglycan cross-linking, tetracyclines block 30S ribosomal protein synthesis, and fluoroquinolones inhibit DNA gyrase, "
            "rapidly curing acute mastitis, haemorrhagic septicaemia, and neonatal calf scours.\n\n"
            "Furthermore, incorporating low-dose antimicrobials as growth promoters in commercial broiler and swine rations improves "
            "gut nutrient absorption, enhances feed conversion ratio (FCR), lowers mortality, and maximizes farm profitability across "
            "intensive livestock enterprises."
        ),
    },
    {
        "item_id": "AH09",
        "section": "P1-Nutrition",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Explain the concept and benefits of bypass protein and bypass fat in high-yielding dairy cows.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 5.5,
        "key_signals": ["bypass", "descriptive"],
        "answer": (
            "Bypass protein (undegradable dietary protein) refers to feed protein that escapes microbial breakdown in the rumen "
            "and undergoes enzymatic digestion in the abomasum and small intestine. High-yielding cows cannot meet their full "
            "amino acid requirements from microbial protein alone, so bypass protein improves milk yield and protein content.\n\n"
            "Similarly, bypass fat is protected against rumen degradation so it does not interfere with fibre digestion. It "
            "increases dietary energy density during early lactation, prevents excessive weight loss, and supports better fertility."
        ),
    },
    {
        "item_id": "AH10",
        "section": "P2-Anatomy",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Describe the four compartments of the ruminant stomach and the role of the esophageal groove in young calves.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 5.5,
        "hard_cap": 5.5,
        "key_signals": ["rumen", "groove"],
        "answer": (
            "The ruminant compound stomach comprises four chambers: rumen, reticulum, omasum, and abomasum. The rumen is the "
            "largest fermentation vat housing microbes that digest cellulose. The reticulum lies cranially and works with the rumen "
            "in regurgitation. The omasum absorbs water and electrolytes, while the abomasum acts as the true gastric stomach "
            "secreting acid and digestive enzymes.\n\n"
            "In newborn calves, the esophageal groove forms a muscular tube during milk suckling that bypasses the undeveloped "
            "rumen and directs milk straight into the abomasum for proper curd formation and digestion."
        ),
    },
    {
        "item_id": "AH11",
        "section": "P1-LPM",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Explain the impact of heat stress on dairy cattle productivity and outline practical shelter and nutritional management strategies.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["heat", "shelter"],
        "answer": (
            "High ambient temperature and humidity impose severe thermal stress on high-yielding dairy cattle, particularly "
            "exotic and crossbred cows. Heat stress reduces dry matter intake, increases respiratory rate and water consumption, "
            "depresses milk yield and fat percentage, and lowers conception rates due to weak estrus expression.\n\n"
            "Housing management relies on east-west shed orientation, high ventilated roofs, adequate shade, fans, foggers, and "
            "wallows or sprinklers for buffaloes. Nutritional adjustments include feeding cool fresh water, offering green fodder "
            "during cooler evening hours, increasing dietary energy density, and supplementing mineral mixtures and electrolytes "
            "to sustain rumen function and lactation performance during peak summer months."
        ),
    },
    {
        "item_id": "AH12",
        "section": "P2-MilkTech",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Describe the steps of market milk processing and explain the principle of pasteurization and platform quality tests.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 6.0,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["pasteurization", "platform"],
        "answer": (
            "Market milk processing ensures safe, uniform liquid milk with extended shelf life. Upon arrival at the dairy dock, "
            "raw milk undergoes platform quality checks for organoleptic odour, acidity, clot-on-boiling, and sediment before "
            "filtration/clarification, chilling, fat standardization, and homogenization.\n\n"
            "Pasteurization heats every particle of milk to a specified temperature for a defined holding time to destroy "
            "pathogens and spoilage bacteria without impairing nutritional value, followed by rapid cooling below 4 degrees Celsius. "
            "Standard batch and continuous pasteurization methods ensure consumer safety, while routine laboratory checks confirm "
            "proper heat treatment and microbial quality prior to pouch packaging."
        ),
    },
    {
        "item_id": "AH13",
        "section": "P1-Breeding",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Calculate annual genetic gain for milk yield (i = 1.40, h^2 = 0.25, sigma_p = 600 kg, L = 5 years) and compare progeny testing with genomic selection.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["42.0", "BLUP"],
        "answer": (
            "Annual genetic gain is governed by the breeder's equation:\n"
            "Delta_G = (i * h^2 * sigma_p) / L = (h^2 * S) / L\n\n"
            "**1. Quantitative Calculation:**\n"
            "- Selection differential S = i * sigma_p = 1.40 * 600 = 840.0 kg\n"
            "- Response per generation R = h^2 * S = 0.25 * 840.0 = 210.0 kg\n"
            "- Annual genetic gain Delta_G = 210.0 / 5.0 = **42.0 kg/year**.\n\n"
            "**2. Progeny Testing vs Genomic Selection:**\n"
            "Progeny testing estimates sire Estimated Breeding Value (EBV) via **BLUP** (correcting for fixed herd-year-season "
            "effects) using daughter lactation records, achieving high accuracy (r_IH ~ 0.75–0.85) but lengthening generation "
            "interval L to 5–6 years. Genomic selection predicts Genomic EBV (GEBV) at calf birth using dense SNP marker "
            "panels, halving L (~2–2.5 years) and doubling annual genetic progress despite slightly lower initial accuracy."
        ),
    },
    {
        "item_id": "AH14",
        "section": "P2-PublicHealth",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Explain the zoonotic transmission and abattoir/herd-level control of Anthrax and Brucellosis.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["Bacillus anthracis", "quicklime"],
        "answer": (
            "Both Anthrax and Brucellosis are priority bacterial zoonoses posing severe occupational and food-borne hazards.\n\n"
            "**1. Anthrax (*Bacillus anthracis*):** Causes peracute septicemia with unclotted tarry blood oozing from natural "
            "orifices. **Critical Control:** **Never open or necropsy** a suspected carcass, because oxygen exposure triggers "
            "heat-resistant endospore formation contaminating soil for decades. Dispose via **>=2 m deep burial with quicklime "
            "(CaO)** or incineration, and vaccinate endemic herds annually using the **Sterne non-capsulated spore vaccine**.\n\n"
            "**2. Brucellosis (*Brucella abortus* / *B. melitensis*):** Transmitted via infected placenta, vaginal discharges, and "
            "unpasteurized milk, causing undulant fever in humans. Control rests on **RBPT/ELISA** sero-screening, hygienic "
            "placental disposal, milk pasteurization, and single-dose **S19 vaccination in 4–8 month female calves**."
        ),
    },
    {
        "item_id": "AH15",
        "section": "P1-Nutrition",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Formulate a balanced daily ration (DCP and TDN basis) for a 400 kg crossbred cow yielding 10 kg milk (4.0% fat), and design a 16% CP concentrate mix using Maize (9% CP) and Decorticated Groundnut Cake (44% CP).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 7.5,
        "max_mark": 9.5,
        "hard_cap": 9.5,
        "key_signals": ["700 g", "80%"],
        "answer": (
            "**1. ICAR Nutrient Requirements (400 kg BW, 10 kg milk @ 4.0% fat):**\n"
            "- **DM Intake (@ 2.5% BW):** 10.0 kg DM/day.\n"
            "- **Maintenance:** 250 g DCP | 3.00 kg TDN.\n"
            "- **Milk Production (10 kg × 45 g DCP & 0.315 kg TDN/kg):** 450 g DCP | 3.15 kg TDN.\n"
            "- **Total Requirement:** **700 g DCP** | **6.15 kg TDN**.\n\n"
            "**2. Roughage Supply (5.5 kg DM) & Concentrate Balance (4.5 kg DM):**\n"
            "- Wheat straw (2.0 kg DM @ 0% DCP, 40% TDN): `0 g DCP | 0.80 kg TDN`.\n"
            "- Green berseem (3.5 kg DM = ~17.5 kg fresh @ 10% DCP, 60% TDN): `350 g DCP | 2.10 kg TDN`.\n"
            "- Roughage subtotal: `350 g DCP | 2.90 kg TDN`; Deficit: `350 g DCP | 3.25 kg TDN`.\n"
            "- Supply **4.5 kg DM concentrate** (14% DCP, 73% TDN -> `630 g DCP | 3.285 kg TDN`), yielding **980 g DCP** and "
            "**6.185 kg TDN** (meeting requirements cleanly within 10.0 kg DM).\n\n"
            "**3. Pearson Square (16% CP Base):**\n"
            "- Maize (9% CP): `|44 - 16| = 28` parts -> `28/35 = 80.0%`\n"
            "- Decorticated GNC (44% CP): `|9 - 16| = 7` parts -> `7/35 = 20.0%`\n"
            "- Verification: `(0.80 × 9) + (0.20 × 44) = 7.2 + 8.8 = 16.0% CP` (supplemented with 2% mineral mixture + 1% salt)."
        ),
    },
    {
        "item_id": "AH16",
        "section": "P2-Anatomy",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "Classify mammalian placentation morphologically and histologically with domestic species examples, and explain its immunological significance in neonatal calves.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 10.5,
        "max_mark": 13.0,
        "hard_cap": 13.0,
        "key_signals": ["synepitheliochorial", "colostrum"],
        "answer": (
            "The placenta mediates maternofetal gaseous, nutrient, and endocrine exchange across four fetal membranes "
            "(amnion, chorion, allantois, yolk sac) and varies markedly across domestic mammals.\n\n"
            "**1. Morphological Classification (Chorionic Villi Distribution):**\n"
            "- **Diffuse:** Villi spread uniformly across the allantochorion (*mare, sow*).\n"
            "- **Cotyledonary (Placentome):** Discrete fetal cotyledons interlock with maternal endometrial caruncles forming "
            "70–120 placentomes (*cow, buffalo, ewe, doe*).\n"
            "- **Zonary:** Belt-like circumferential band (*bitch, queen*).\n"
            "- **Discoidal:** Single/double disc (*primates, rodents*).\n\n"
            "**2. Histological Classification (Grosser — Tissue Layers Separating Blood):**\n"
            "- **Epitheliochorial (6 layers):** Mare, sow — intact maternal uterine epithelium.\n"
            "- **Synepitheliochorial / Syndesmochorial (5–6 layers):** Ruminants — trophoblast binucleate cells fuse with uterine "
            "epithelium (secreting placental lactogen & PAGs).\n"
            "- **Endotheliochorial (4 layers):** Bitch, queen.\n"
            "- **Hemochorial (3 layers):** Primates, rodents.\n\n"
            "**3. Immunological Significance in Neonatal Calves:**\n"
            "Because the 5–6 layered ruminant placentome completely blocks large maternal immunoglobulins (**IgG1, IgG2, IgM**), "
            "calves are born **agammaglobulinemic**. Passive immunity depends strictly on ingesting **colostrum (~10% body "
            "weight within 2–6 hours post-birth)** before intestinal **pinocytosis/macromolecular gut closure (~24 hours)**, "
            "preventing fatal neonatal septicemia and calf scours."
        ),
    },
    {
        "item_id": "AH17",
        "section": "P1-Physiology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Explain the neuroendocrine regulation of the bovine estrous cycle and estrus synchronization for silent heat in *Bubalus bubalis*.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["Ovsynch", "Bubalus bubalis"],
        "answer": (
            "The bovine estrous cycle (`~21 d`) is governed by reciprocal **HPG-endometrial feedback** (*Diagram: Hypothalamus [GnRH] "
            "-> Ant. Pituitary [FSH/LH] -> Ovary [E2/P4] <-> Uterus [PGF2alpha]*):\n"
            "- **Follicular Phase (Proestrus 3d + Estrus 12–18h):** Low $P_4$ permits high-frequency GnRH/LH pulses; dominant follicle "
            "$E_2$ triggers behavioral heat and the **LH surge**, inducing ovulation **`10–14 h` post-estrus**.\n"
            "- **Luteal Phase (Metestrus 3–4d + Diestrus 14d):** Corpus luteum $P_4$ exerts negative feedback on LH until days 16–18, "
            "when oxytocin-driven endometrial **$PGF_{2\\alpha}$** causes luteolysis.\n\n"
            "**Silent Heat in *Bubalus bubalis* (Murrah) & Synchronization:** Buffaloes exhibit weak estrus signs and summer "
            "hyperprolactinemic anestrus. **Ovsynch** (`Day 0 GnRH -> Day 7 PGF2alpha -> Day 9 GnRH -> Fixed-Time AI 16–20 h`) or "
            "**CIDR ($P_4$ implant 7d + PGF2alpha)** eliminates heat-detection errors.\n\n"
            "**P1↔P2 & 2025–27 Link:** Pair synchronized TAI with **RGM Sex-Sorted Semen (*Gau-Sort*, >90% heifers)** and "
            "Paper II *Brucella* S19 screening via **Bharat Pashudhan (12-digit Pashu Aadhaar)**."
        ),
    },
    {
        "item_id": "AH18",
        "section": "P2-Toxicology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Compare the pathophysiology, clinical blood findings, and antidotal therapy of Cyanide (HCN) and Nitrate–Nitrite poisoning in ruminants.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 11.5,
        "hard_cap": 11.5,
        "key_signals": ["cytochrome", "methylene blue"],
        "answer": (
            "Both toxicities frequently follow summer/monsoon fodder mismanagement yet require **opposite redox antidotes**.\n\n"
            "| Feature | HCN / Prussic Acid (*Sorghum* / *dhurrin*) | Nitrate–Nitrite (*Oat/Maize* N-excess) |\n"
            "| :--- | :--- | :--- |\n"
            "| **Pathophysiology** | $CN^-$ binds **cytochrome $c$ oxidase ($Fe^{3+}$)**, halting ETC ATP synthesis | Rumen microbes reduce $\\text{NO}_3^- \\to \\text{NO}_2^-$, oxidizing Hb-$Fe^{2+}$ to **MetHb ($Fe^{3+}$)** |\n"
            "| **Hypoxia / Blood** | Histotoxic hypoxia; **bright cherry-red** venous blood; bitter almond odour | Anemic/transport hypoxia; **chocolate-brown** blood |\n"
            "| **Antidote Protocol** | **1. IV Sodium nitrite (`10–20 mg/kg`)** -> forms MetHb to pull $CN^-$ off cytochrome; **2. IV Sodium thiosulfate (`30–50 mg/kg`)** -> rhodanase forms excretable thiocyanate | **IV Methylene blue (`1–2%` @ `1–4 mg/kg`)** -> NADPH-methemoglobin reductase reduces $Fe^{3+} \\to Fe^{2+}$ Hb |\n\n"
            "**Mechanism Schematic:** *HCN: Cyt-$c$($Fe^{3+}$)-CN + MetHb -> Cyt-$c$ restored + CyanMetHb + $S_2O_3^{2-}$ -> $\\text{SCN}^-$ (urine).* "
            "Crucially, **never give excess sodium nitrite in suspected nitrate poisoning**, as it worsens methemoglobinemia!\n\n"
            "**P1↔P2 & Field Link:** Prevent via Paper I agronomy—avoid grazing stunted/wilted *Sorghum bicolor* `<50 cm` height, "
            "ensile high-nitrate fodder (`40–60%` $\\text{NO}_3^-$ drop), and mobilize **LHDCP Mobile Veterinary Units (`1962`)**."
        ),
    },
    {
        "item_id": "AH19",
        "section": "P1-Breeding",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper I (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Synthesize quantitative genetic gain, genomic selection, and crossbreeding limits to balance productivity with tropical resilience in Indian dairy cattle.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.5,
        "hard_cap": 15.5,
        "key_signals": ["136.5", "GauCHIP"],
        "answer": (
            "India's dairy sector (`~239.3 MT` milk, **BAHS 2023–24**; `192.49M` cattle, **20th Livestock Census**) faces a classic "
            "Paper I genetic-environmental trade-off between exotic yield potential and tropical adaptation.\n\n"
            "**1. Quantitative Genetic Gain & Genomic Acceleration (*Schematic: Classical PT [L=5 yr] vs Genomic OPU-IVF [L'=2.5 yr]*):**\n"
            "$\\Delta G_{\\text{annual}} = \\frac{i \\cdot h^2 \\cdot \\sigma_p}{L}$. Under conventional progeny testing ($i=1.40$, "
            "$h^2=0.25$, $\\sigma_p=600\\text{ kg}$, $L=5.0\\text{ yr}$), $\\Delta G = \\frac{1.40 \\times 0.25 \\times 600}{5.0} = "
            "\\mathbf{42.0\\text{ kg/yr}}$. Deploying **SNP genomic selection + OPU-IVF** ($i=1.75$, accuracy $r_{IH}=0.65$, "
            "$\\sigma_A=\\sqrt{0.25}\\times 600=300\\text{ kg}$, $L'=2.5\\text{ yr}$) lifts gain to $\\Delta G' = \\frac{1.75\\times 0.65 "
            "\\times 300}{2.5} = \\mathbf{136.5\\text{ kg/yr}}$ (`3.25x` faster).\n\n"
            "**2. Crossbreeding Critique (*Bos taurus × Bos indicus*):**\n"
            "First-generation ($F_1$, `50%` HF/Jersey) crosses (**Karan Fries, Frieswal**) capture maximum **heterosis** in milk "
            "yield and age at first calving. However, indiscriminate upgrading beyond **`62.5–75%` exotic inheritance** erodes "
            "sweat-gland density and metabolic heat tolerance (`THI > 72`), triggering summer anestrus, mastitis, and *Theileria annulata* "
            "susceptibility (Paper II link).\n\n"
            "**3. P1↔P2 & 2025–27 RGM Synthesis:** Pair selective breeding of indigenous **Sahiwal, Gir, Tharparkar** (`A2` milk, "
            "tick/LSD resilience) and **Murrah** buffaloes using **ICAR-NBAGR/NDDB GauCHIP & BuffCHIP**, **RGM Sexed Semen (*Gau-Sort*)**, "
            "and **21st Livestock Census** breed-wise mapping with Paper I **bypass-nutrient TMR** to realize full genetic merit."
        ),
    },
    {
        "item_id": "AH20",
        "section": "P2-Diseases",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Animal Husbandry & Veterinary Science Optional Paper II (Section A & B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Formulate a One Health blueprint integrating NADCP disease eradication, FSSAI milk safety standards, and cooperative extension for India's dairy sector.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.5,
        "hard_cap": 15.5,
        "key_signals": ["NADCP", "HTST"],
        "answer": (
            "India's dairy output (`~239.3 MT`, **#1 globally**) loses substantial economic and export potential to contagious "
            "pathogens, antibiotic residues, and cold-chain gaps—demanding an integrated Paper II **One Health** architecture.\n\n"
            "**1. Herd-Level Disease Control (*Schematic: NADCP Vaccination + Biosecurity -> Herd Immunity -> FSSAI Clean Milk*):**\n"
            "- **FMD (*Aphthovirus*, serotypes O, A, Asia 1):** Biannual trivalent inactivated vaccination under **NADCP** targeting "
            "eradication by 2030, preventing calf 'tiger-heart' mortality and trade bans.\n"
            "- **Brucellosis (*Brucella abortus*):** Single-shot **S19 vaccination in 4–8 month female calves** + RBPT/ELISA screening "
            "(never vaccinate pregnant adults!), breaking human undulant-fever transmission.\n"
            "- **Lumpy Skin Disease (*Capripoxvirus*):** Mass deployment of indigenous ***Lumpi-ProVacInd*** alongside vector control.\n\n"
            "**2. Dairy Processing & FSSAI Safety Guardrails:**\n"
            "Enforce **HTST pasteurization (`72°C / 15 sec`)** verified by **negative Alkaline Phosphatase test** (killing *Coxiella "
            "burnetii* and *B. abortus*), **MBRT** raw-milk grading, strict **antibiotic withdrawal periods** (post-2019 colistin ban), "
            "and **FSSAI MRLs** (`AFM1 <= 0.5 ppb`).\n\n"
            "**3. P1↔P2 & 2025–27 Extension Synthesis:** Link Paper I *Bos indicus* genetic resilience and **NDDB Ration Balancing** "
            "with **White Revolution 2.0** (Anand 3-tier women-led DCS expansion), **Bharat Pashudhan (`12-digit` Pashu Aadhaar)** "
            "vaccine traceability, and **1962 Mobile Veterinary Units**."
        ),
    },
]


def main() -> None:
    verify_key_calculations()

    md_lines = [
        "# Animal Husbandry & Veterinary Science Optional (Paper I & II) 20-Question Benchmark (`AH01`-`AH20`)",
        "",
        "Covers Paper I (`10`: Nutrition, Physiology, LPM, Genetics & Breeding) and Paper II (`10`: Anatomy, Pharmacology/Toxicology, Hygiene/Zoonoses, Diseases, Milk Tech) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through Lay-Dairy GS-III / Omission / Directive Traps (`Tier 2`) and True Average/Good (`Tiers 3-4`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "ahvs20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified key calculations and wrote {len(ITEMS)} AHVS items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
