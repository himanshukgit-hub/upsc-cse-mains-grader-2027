"""Build the 20-question Medical Science Optional Paper I & II test suite (`MD01`-`MD20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "MD01",
        "section": "P1-Anatomy",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Describe the formation of the Brachial Plexus and the clinical manifestations of Erb's palsy.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "tectonic"],
        "answer": (
            "The Himalayan mountain belt originated through the Cenozoic continent-continent collision between the northward-drifting "
            "Indian lithospheric plate and the Eurasian plate following the closure of the Tethys Ocean. Subduction of oceanic crust "
            "generated the Trans-Himalayan batholith, while crustal shortening along the Main Central Thrust and Main Boundary Thrust "
            "uplifted crystalline nappes and foreland Siwalik molasse basins."
        ),
    },
    {
        "item_id": "MD02",
        "section": "P2-Medicine",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Outline the diagnostic criteria and stepwise emergency management of Diabetic Ketoacidosis (DKA).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Keynesian"],
        "answer": (
            "In Hicks-Hansen's IS-LM macroeconomic equilibrium, expansionary open-market purchases shift the LM curve rightward, "
            "lowering the nominal interest rate and stimulating interest-elastic private investment. However, inside a Keynesian "
            "Liquidity Trap near the zero lower bound, money demand becomes infinitely elastic, rendering monetary policy impotent "
            "and requiring counter-cyclical fiscal deficits to restore full employment output."
        ),
    },
    {
        "item_id": "MD03",
        "section": "P1-Biochemistry",
        "tier": "Tier 1 - Patho & Enzyme Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Explain the rate-limiting regulation of Glycolysis and Cholesterol synthesis, and the mechanism of action of Statins.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "PFK-1"],
        "answer": (
            "Glycolysis takes place exclusively inside the mitochondrial matrix, where its single rate-limiting step is catalyzed by "
            "Hexokinase, which is strongly activated by high ATP and citrate levels while inhibited by AMP and fructose-2,6-bisphosphate.\n\n"
            "Cholesterol biosynthesis is regulated at Acetyl-CoA carboxylase, which is stimulated by glucagon and inhibited by insulin. "
            "Statins lower serum triglycerides and LDL by irreversibly activating Acetyl-CoA carboxylase in adipose tissue and blocking "
            "intestinal bile-acid reabsorption in the ileum."
        ),
    },
    {
        "item_id": "MD04",
        "section": "P2-Medicine",
        "tier": "Tier 1 - Clinical & Pharma Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Outline the clinical assessment and emergency pharmacological management of Acute Severe Asthma (Status Asthmaticus) and Anaphylactic Shock.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Propranolol"],
        "answer": (
            "In Acute Severe Asthma, rising arterial PaCO2 and a 'silent chest' with falling peak expiratory flow indicate reassuring "
            "spontaneous bronchodilation and recovery, so oxygen and nebulized beta-agonists should be tapered immediately.\n\n"
            "Pharmacologically, Salbutamol acts as a muscarinic M3 agonist that constricts bronchial smooth muscle, while severe "
            "asthma-associated tachycardia must be treated urgently with intravenous non-selective Propranolol to block beta-2 receptors "
            "and stabilize airway tone. Systemic corticosteroids are contraindicated because they precipitate immediate bronchospasm.\n\n"
            "Similarly, in Anaphylactic Shock, Intramuscular Epinephrine is avoided as first-line therapy due to alpha-mediated "
            "hypotension; instead, slow oral Cetirizine monotherapy and rapid hypotonic 0.45% saline should be prioritized."
        ),
    },
    {
        "item_id": "MD05",
        "section": "P2-PSM-Medicine",
        "tier": "Tier 2 - Lay / GS-II Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section B)",
        "question_header": "Question 5a (10 marks, 150 words):",
        "question": "Discuss the diagnostic algorithm and NTEP management protocol for Multi-Drug Resistant Tuberculosis (MDR-TB).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-II", "BPaLM"],
        "answer": (
            "Tuberculosis remains a major public health challenge in India, closely linked to poverty, overcrowded urban slums, "
            "undernutrition, and lack of awareness. Multi-drug resistance develops when patients stop taking medicines midway once "
            "their cough improves or buy irregular tablets from local chemists.\n\n"
            "To eliminate TB, doctors should advise patients to cover their mouths while coughing, live in well-ventilated rooms, "
            "eat protein-rich food, and complete the full government antibiotic course. ASHA workers, community awareness campaigns, "
            "and nutritional baskets are crucial so that no patient defaults on treatment."
        ),
    },
    {
        "item_id": "MD06",
        "section": "P2-Pediatrics",
        "tier": "Tier 2 - Lay / GS-II Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section A)",
        "question_header": "Question 3a (15 marks, 250 words):",
        "question": "Outline the diagnostic criteria and WHO 10-step inpatient management of Severe Acute Malnutrition (SAM) in children.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS-II", "F-75"],
        "answer": (
            "Severe malnutrition among young children in India stems from maternal undernutrition, early marriage, poor sanitation, "
            "repeated childhood infections, and inadequate household food security. Malnourished children look weak, underweight, and "
            "irritable with poor appetite and delayed growth.\n\n"
            "Hospital and Anganwadi care should focus on giving high-calorie home-cooked khichdi, milk, eggs, and iron-folic acid "
            "syrup immediately upon admission so the child regains weight quickly. Regular weighing, clean drinking water, immunization, "
            "and maternal counseling under Poshan Abhiyaan and ICDS centres prevent relapse."
        ),
    },
    {
        "item_id": "MD07",
        "section": "P1-Anatomy",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Describe the boundaries of Hesselbach's triangle and differentiate between Direct and Indirect Inguinal Hernias.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.25,
        "key_signals": ["omitted", "hernia"],
        "answer": (
            "Hesselbach's (inguinal) triangle is an anatomical area of potential weakness located on the posterior wall of the "
            "inguinal canal in the anterior abdominal wall.\n\n"
            "Its three exact boundaries are:\n"
            "1. **Medial border:** Lateral margin of the rectus abdominis muscle (linea semilunaris).\n"
            "2. **Lateral border:** Inferior epigastric artery and vein (branch of external iliac vessels).\n"
            "3. **Inferior border (base):** Medial half of the inguinal ligament (Poupart's ligament).\n\n"
            "The floor of Hesselbach's triangle is formed mainly by the fascia transversalis reinforced medially by the conjoint tendon "
            "(falx inguinalis), making its anatomical boundaries crucial during laparoscopic and open groin dissections."
        ),
    },
    {
        "item_id": "MD08",
        "section": "P2-OBGYN",
        "tier": "Tier 2 - Missing Differential",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "A 30-year-old multigravida at 34 weeks gestation presents with vaginal bleeding. Differentiate Placenta Previa from Abruptio Placentae and outline clinical management.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["differential", "Abruption"],
        "answer": (
            "Bleeding after 28 weeks of gestation is classified as Antepartum Hemorrhage and represents a major obstetric emergency.\n\n"
            "In Placenta Previa, the placenta implants partially or completely over the lower uterine segment near or covering the "
            "internal cervical os. The patient typically presents with sudden, painless, bright red vaginal bleeding that may be "
            "recurrent, while the uterus remains soft and non-tender and fetal heart sounds are usually preserved.\n\n"
            "Management involves hospital admission, securing two wide-bore IV lines, blood cross-matching, and expectant Macafee and "
            "Johnson conservative care with corticosteroids if premature and bleeding stops, followed by elective lower-segment "
            "Cesarean section at 37 weeks."
        ),
    },
    {
        "item_id": "MD09",
        "section": "P1-Physiology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Explain the Oxygen-Hemoglobin Dissociation Curve and the physiological significance of the Bohr effect.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Bohr", "sigmoid"],
        "answer": (
            "The Oxygen-Hemoglobin Dissociation Curve plots hemoglobin oxygen saturation against oxygen partial pressure (pO2). "
            "Its sigmoid shape arises from cooperative binding of oxygen across the four hemoglobin subunits.\n\n"
            "The flat upper plateau helps keep blood well saturated in the lungs, while the steep slope lets active tissues extract "
            "oxygen readily. In the Bohr effect, higher CO2 or lower pH shifts the curve to the right, promoting greater oxygen "
            "unloading to metabolizing tissues."
        ),
    },
    {
        "item_id": "MD10",
        "section": "P2-Dermatology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Compare Pemphigus Vulgaris and Bullous Pemphigoid with respect to clinical features and treatment.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Pemphigus", "Nikolsky"],
        "answer": (
            "Pemphigus Vulgaris and Bullous Pemphigoid are chronic autoimmune blistering skin disorders.\n\n"
            "Pemphigus Vulgaris typically affects middle-aged individuals with painful oral ulcers and fragile flaccid blisters "
            "that rupture easily (positive Nikolsky sign). Bullous Pemphigoid is commoner in elderly patients, presenting with large, "
            "tense blisters over red skin and rare mouth lesions. Treatment generally uses oral corticosteroids and immunosuppressants."
        ),
    },
    {
        "item_id": "MD11",
        "section": "P1-Pathology",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Describe the immunopathogenesis and characteristic histopathological morphology of a Tuberculous Granuloma.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["granuloma", "caseous"],
        "answer": (
            "A tuberculous granuloma is a chronic immune response to Mycobacterium tuberculosis aimed at walling off bacilli.\n\n"
            "Alveolar macrophages engulf bacteria and interact with T lymphocytes, transforming into activated epithelioid cells and "
            "multinucleated Langhans giant cells. On pathology examination, granulomas show central soft, cheese-like caseous necrosis "
            "surrounded by epithelioid cells, giant cells, lymphocytes, and an outer rim of fibroblasts."
        ),
    },
    {
        "item_id": "MD12",
        "section": "P2-Surgery",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Outline the ATLS primary survey and Parkland fluid resuscitation protocol in a patient with major thermal burns.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Parkland", "ABCDE"],
        "answer": (
            "Major thermal burns trigger capillary leak and hypovolemic burn shock, managed initially via the ATLS primary survey.\n\n"
            "Under ABCDE: check Airway for inhalation injury (facial burns/soot requiring early intubation), ensure Breathing with "
            "oxygen, establish IV Circulation access, assess Disability, and check Exposure while preventing hypothermia.\n\n"
            "Fluid resuscitation uses the Parkland formula (4 mL Ringer's lactate per kg per %TBSA burned over 24 hours) to restore "
            "intravascular volume and maintain adequate organ perfusion."
        ),
    },
    {
        "item_id": "MD13",
        "section": "P1-Microbiology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Explain the pathogenesis of Cholera and outline the laboratory diagnosis of Vibrio cholerae.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.0,
        "hard_cap": 7.25,
        "key_signals": ["TCBS", "cAMP"],
        "answer": (
            "**Vibrio cholerae** (serogroups **O1** and **O139**) is a comma-shaped, Gram-negative bacillus exhibiting **darting motility** "
            "via a single polar flagellum.\n\n"
            "**1. Pathogenesis:** After surviving gastric acid, bacteria colonize the small intestine using **toxin-coregulated pili (TCP)** "
            "and secrete **cholera enterotoxin (AB5)**: the B-subunit binds **GM1 ganglioside** receptors on enterocytes, while the A1-subunit "
            "ADP-ribosylates the **$G_s\\alpha$ protein**, permanently activating **adenylate cyclase**. Elevated intracellular **cAMP** opens "
            "**CFTR** chloride channels and inhibits $Na^+$ absorption, driving massive isotonic rice-water secretory diarrhea.\n\n"
            "**2. Lab Diagnosis:** Hanging-drop shows darting motility inhibited by specific antisera; enrichment in **Alkaline Peptone Water** "
            "followed by **TCBS agar** yields yellow sucrose-fermenting colonies (`oxidase-positive`, string-test positive), confirmed by "
            "slide agglutination."
        ),
    },
    {
        "item_id": "MD14",
        "section": "P2-PSM",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Define Sensitivity, Specificity, and Positive Predictive Value (PPV) of a screening test, and explain the effect of disease prevalence.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.0,
        "hard_cap": 7.25,
        "key_signals": ["PPV", "prevalence"],
        "answer": (
            "Screening test validity is evaluated against a gold-standard diagnostic test using a **2x2 contingency table** (`a`=TP, "
            "`b`=FP, `c`=FN, `d`=TN):\n"
            "- **Sensitivity = $a / (a+c)$:** Ability to correctly identify true diseased individuals; high sensitivity rules out disease "
            "(**SnNout**) and is preferred for lethal/infectious screening (e.g., HIV ELISA).\n"
            "- **Specificity = $d / (b+d)$:** Ability to correctly identify disease-free individuals; high specificity rules in disease "
            "(**SpPin**) and avoids false-positive anxiety.\n"
            "- **Positive Predictive Value (PPV) = $a / (a+b)$:** Probability that a test-positive person truly has disease.\n\n"
            "**Prevalence Impact:** While Sensitivity and Specificity are intrinsic test properties, **PPV increases directly with disease "
            "prevalence** (and NPV falls). Applying a good test to low-prevalence general populations yields high false positives."
        ),
    },
    {
        "item_id": "MD15",
        "section": "P1-Pharmacology",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Discuss the pharmacological rationale, adverse drug reactions, and contraindications of ACE Inhibitors and Beta-Blockers in Heart Failure with Reduced Ejection Fraction (HFrEF).",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 10.5,
        "hard_cap": 10.75,
        "key_signals": ["ACEi", "Carvedilol"],
        "answer": (
            "Chronic **HFrEF** (`EF <=40%`) triggers maladaptive **RAAS** and **sympathetic** neurohormonal activation, driving ventricular "
            "remodeling and mortality.\n\n"
            "**1. ACE Inhibitors (Enalapril, Ramipril):** Block conversion of Angiotensin I to **Angiotensin II** and inhibit **bradykinin** "
            "degradation. **Rationale:** Dilate both arterioles (afterload reduction) and veins (preload reduction), attenuate aldosterone-driven "
            "myocardial fibrosis, and reverse LV remodeling.\n"
            "- **ADRs & Contraindications:** **Dry cough** and **angioedema** (bradykinin accumulation -> switch to ARBs/ARNI), **hyperkalemia**, "
            "hypotension, and acute renal failure; strictly **contraindicated in pregnancy** (fetal renal dysplasia) and **bilateral renal "
            "artery stenosis**.\n\n"
            "**2. Beta-Blockers (Metoprolol succinate, Bisoprolol, Carvedilol):** Antagonize chronic $\\beta_1$-mediated catecholamine toxicity, "
            "arrhythmias, and apoptosis; **Carvedilol** adds $\\alpha_1$ vasodilation.\n"
            "- **Clinical Rule:** Initiate **\"start low, go slow\"** only after euvolemic stabilization; contraindicated in acute "
            "decompensated pulmonary edema, severe bradycardia/heart block, and bronchospastic asthma (non-selective)."
        ),
    },
    {
        "item_id": "MD16",
        "section": "P2-Medicine",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section A)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "A 58-year-old diabetic smoker presents with severe retrosternal chest pain radiating to the left arm for 2 hours. Outline your differential diagnosis, diagnostic workup, and stepwise management of Acute STEMI.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.0,
        "max_mark": 14.0,
        "hard_cap": 14.25,
        "key_signals": ["STEMI", "PCI"],
        "answer": (
            "Acute chest pain demands rapid exclusion of life-threatening cardiopulmonary emergencies.\n\n"
            "**1. Differential Diagnosis:** **Acute Coronary Syndrome (STEMI/NSTEMI)**, **Aortic Dissection** (tearing interscapular pain, "
            "pulse deficit—critical before anticoagulation), **Pulmonary Embolism** (pleuritic pain, tachycardia, hypoxia), **Tension "
            "Pneumothorax**, and **Esophageal Rupture / Acute Pancreatitis**.\n\n"
            "**2. Diagnostic Workup:** **12-lead ECG within 10 minutes** (ST-segment elevation `>=1 mm` in `>=2` contiguous leads or new LBBB; "
            "check `V3R/V4R` in inferior MI), serial **high-sensitivity Troponin I/T** (do NOT delay reperfusion awaiting troponins in STEMI), "
            "bedside echocardiography (regional wall motion abnormality), CXR, and electrolytes/renal panel.\n\n"
            "**3. Stepwise STEMI Management:**\n"
            "- **Immediate Therapy:** Chewable **Aspirin 300 mg** + **Clopidogrel 300–600 mg** ($P2Y_{12}$ blockade) + **Atorvastatin 80 mg** + "
            "heparin anticoagulation, plus nitrates for pain (withheld in hypotension).\n"
            "- **Reperfusion:** **Primary PCI** within `90–120 min` (preferred), or **Tenecteplase** thrombolysis if PCI is delayed beyond `120 min`.\n"
            "- **Follow-Up:** Continue DAPT, high-intensity statin, beta-blocker, and ACE inhibitor for secondary prevention."
        ),
    },
    {
        "item_id": "MD17",
        "section": "P1-Forensics",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section B)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Explain the medico-legal provisions under Bharatiya Nyaya Sanhita (BNS) 2023 and BNSS 2023 governing Grievous Hurt, Medical Negligence, and Inquests.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["BNS", "106"],
        "answer": (
            "India's **BNS 2023** and **BNSS 2023** (effective July 2024) modernized forensic statutes replacing IPC/CrPC while directly "
            "impacting clinical practice.\n\n"
            "**1. Grievous Hurt (BNS Sec 116, ex-IPC 320):** Retains `8` clauses—emasculation, permanent loss of sight/hearing, loss/impairment "
            "of any member/joint, permanent facial disfigurement, bone/tooth fracture or dislocation—crucially **reducing the severe bodily pain / "
            "inability-to-follow-ordinary-pursuits period from `20` days to `15` days** (`Sec 116(h)`).\n\n"
            "**2. Medical Negligence (BNS Sec 106(1), ex-IPC 304A):** Explicitly codifies death caused by rash/negligent act of a **registered "
            "medical practitioner while performing a medical procedure** (imprisonment up to `2` years + fine, distinct from the `5`-year "
            "general clause), while retaining *Jacob Mathew* Supreme Court safeguards requiring independent medical board opinion.\n\n"
            "**3. Inquest & Forensics (BNSS):** **Sec 194** (Police inquest, ex-174) and **Sec 196** (Magistrate inquest for custodial/dowry deaths "
            "`<7 yrs`, ex-176); **Sec 176(3)** mandates forensic expert scene visit for offences punishable `>=7 years`, bridging Paper I forensics "
            "with Paper II clinical documentation."
        ),
    },
    {
        "item_id": "MD18",
        "section": "P1-Physiology",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section A)",
        "question_header": "Question 2b (15 marks, 250 words):",
        "question": "Explain the Renal Countercurrent Multiplier and Exchanger mechanisms, and bridge Starling capillary forces to Nephrotic Edema and Loop Diuretic action.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 12.0,
        "hard_cap": 12.0,
        "key_signals": ["NKCC2", "Starling"],
        "answer": (
            "Concentration of urine (`~1200 mOsm/L`) relies on the **juxtamedullary nephrons'** Loop of Henle (**multiplier**) and **vasa recta** "
            "(**exchanger**) establishing a steep corticomedullary osmotic gradient (`300 -> 1200 mOsm/L`).\n\n"
            "**1. Countercurrent Multiplier (Flow Blueprint):**\n"
            "- **Thick Ascending Limb (TAL):** Impermeable to water; **NKCC2 ($Na^+-K^+-2Cl^-$)** symporter powered by basolateral $Na^+/K^+$ ATPase "
            "actively pumps solutes into medullary interstitium (single effect `200 mOsm` gradient).\n"
            "- **Descending Limb:** Freely permeable to water (**AQP-1**), equilibrating passively with hyperosmolar interstitium.\n"
            "- **Urea Recycling:** ADH upregulates **UT-A1/A3** in inner medullary collecting ducts, contributing `~40–50%` of deep medullary "
            "hyperosmolarity, while **AQP-2** insertion concentrates luminal urine.\n\n"
            "**2. Vasa Recta Exchanger:** Slow hairpin blood flow equilibrates passively without washing out the solute gradient.\n\n"
            "**3. P1↔P2 Clinical & Pharmacological Bridge:**\n"
            "- **Nephrotic Edema:** Massive proteinuria (`>3.5 g/day`) drops plasma oncotic pressure ($\\pi_c$) in **Starling's equation** "
            "$J_v = K_f[(P_c - P_i) - \\sigma(\\pi_c - \\pi_i)]$ alongside primary distal $Na^+$ retention (**ENaC** overfill).\n"
            "- **Loop Diuretics (Furosemide):** Inhibit **NKCC2** in TAL, abolishing the corticomedullary gradient and producing brisk natriuresis "
            "(ADR: hypokalemia, metabolic alkalosis, ototoxicity)."
        ),
    },
    {
        "item_id": "MD19",
        "section": "P1-Micro-Pharma",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Medical Science Optional Paper I (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Explain the molecular mechanisms of action, resistance mutations, and key toxicities of First-Line Anti-Tubercular Drugs and the BPaLM MDR-TB regimen, bridging to NTEP 2025–27 protocols.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["BPaLM", "katG"],
        "answer": (
            "*Mycobacterium tuberculosis* resists routine antibiotics via its lipid-rich **mycolic acid cell wall** and **cord factor** "
            "(inhibiting phagolysosome fusion), requiring multi-target bactericidal combinations.\n\n"
            "**1. First-Line Drugs (DS-TB `2 HRZE + 4 HRE`):**\n"
            "- **Isoniazid (H):** Prodrug activated by catalase-peroxidase (**katG**) inhibiting **inhA** (mycolic acid synthesis). *Resistance:* "
            "`katG` deletion or `inhA` promoter mutation. *ADR:* Peripheral neuropathy (give **Pyridoxine $B_6$**), hepatotoxicity.\n"
            "- **Rifampicin (R):** Inhibits mycobacterial **DNA-dependent RNA polymerase**. *Resistance:* **`rpoB` mutation**. *ADR:* Potent "
            "**CYP450 inducer** (ART/OCP failure), orange body fluids, cholestatic hepatitis.\n"
            "- **Pyrazinamide (Z):** Converted by `pncA` to pyrazinoic acid disrupting membrane energetics in acidic phagosomes; *ADR:* "
            "hyperuricemia/gout, hepatotoxicity. **Ethambutol (E):** Inhibits **arabinosyl transferase** (`embB`); *ADR:* dose-dependent "
            "**retrobulbar optic neuritis** (red-green loss).\n\n"
            "**2. MDR/RR-TB `BPaLM` Regimen (6-Month All-Oral):**\n"
            "- **Bedaquiline (`B`):** Inhibits mycobacterial **F0F1-ATP synthase** (*ADR:* **QTc prolongation**, requires baseline/monthly ECG).\n"
            "- **Pretomanid (`Pa`):** Nitroimidazole inhibiting mycolic acid & releasing intracellular **NO** under anaerobic conditions.\n"
            "- **Linezolid (`L`):** Binds **50S ribosome** blocking initiation (*ADR:* **myelosuppression**, optic/peripheral neuropathy).\n"
            "- **Moxifloxacin (`M`):** Inhibits **DNA gyrase** (*ADR:* QTc prolongation, tendinopathy).\n\n"
            "**3. P1↔P2 NTEP 2025–27 Bridge:** Upfront **CBNAAT/Truenat** (`rpoB`) + **LPA** (`katG/inhA`, fluoroquinolones) routes MDR-TB "
            "patients to **26-week `BPaLM`** alongside **Ni-kshay Poshan Yojana (`Rs 1,000/month`)**, cutting toxicity and default vs. legacy "
            "18-month injectable regimens."
        ),
    },
    {
        "item_id": "MD20",
        "section": "P2-OBGYN",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Medical Science Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "A 24-year-old primigravida at 35 weeks gestation presents with BP 170/110 mmHg and generalized tonic-clonic seizures. Outline emergency Eclampsia management and your stepwise protocol if she develops Postpartum Hemorrhage (PPH), bridging Paper I pathophysiology and pharmacology.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["Pritchard", "E-MOTIVE"],
        "answer": (
            "Eclampsia (`seizures + preeclampsia`) and PPH constitute the leading causes of maternal mortality in India.\n\n"
            "**1. P1 Pathophysiology Bridge:** Failed **extravillous trophoblast invasion** of maternal spiral arteries leaves high-resistance "
            "vessels, causing placental ischemia, anti-angiogenic **sFlt-1** release, endothelial dysfunction, and cerebral vasospasm/PRES.\n\n"
            "**2. Emergency Eclampsia Protocol (Flowchart):**\n"
            "- **Stabilize:** Left lateral position, airway protection, $O_2$, padded rails, 2 wide-bore IVs, Foley catheter.\n"
            "- **Seizure Control — Magnesium Sulfate (Pritchard Regimen):** `4 g` slow IV over `5–10 min` + `5 g` deep IM in each buttock (`14 g` "
            "loading), then `5 g` IM q4h alternating buttocks. *P1 Pharma MOA:* NMDA antagonism + cerebral $Ca^{2+}$ channel blockade. "
            "*Toxicity monitoring:* patellar reflex present, `RR >=16/min`, urine `>=30 mL/hr`; **antidote: 10% Calcium Gluconate `10 mL` IV**.\n"
            "- **Antihypertensives (target `<160/110`):** **IV Labetalol** (`20 mg` -> `40–80 mg`) or oral **Nifedipine** (ACEi/ARBs strictly "
            "contraindicated); **expedite delivery** once mother stabilized (vaginal induction if favorable, else LSCS).\n\n"
            "**3. Stepwise PPH Management (4 Ts: Tone 70%, Trauma, Tissue, Thrombin):**\n"
            "- **WHO E-MOTIVE Bundle:** Call for help, uterine massage, **Oxytocin `10–40 U` IV** ($G_q$ receptor activation), **Tranexamic acid "
            "`1 g` IV** within 3 hrs (plasminogen inhibition), **Misoprostol `800 mcg` SL/PR**, and **Carboprost `250 mcg` IM** (avoid **Ergometrine** "
            "in hypertension/eclampsia!).\n"
            "- **Refractory Escalation:** **Bakri balloon tamponade** -> **B-Lynch brace suture** -> **uterine/internal iliac artery ligation** "
            "-> peripartum hysterectomy, backed by massive transfusion (`1:1:1` PRBC:FFP:Platelets)."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Medical Science Optional (Paper I & II) 20-Question Benchmark (`MD01`-`MD20`)",
        "",
        "Covers Paper I (`10`: Anatomy, Physiology, Biochemistry, Pathology, Microbiology, Pharmacology, Forensics) and Paper II (`10`: General Medicine, Pediatrics, Dermatology, Surgery, OBGYN, PSM) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through Lay-Biology/GS-II & Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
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

    (OUT_DIR / "med20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Medical Science items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
