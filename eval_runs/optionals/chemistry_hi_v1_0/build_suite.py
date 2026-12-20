import json
from pathlib import Path

out_dir = Path("eval_runs/optionals/chemistry_hi_v1_0")
out_dir.mkdir(parents=True, exist_ok=True)

items = [
    {
        "item_id": "CHHI01",
        "section": "P1-Thermodynamics",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "max_marks": 10,
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "वर्साय"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 1a (10 अंक):\n"
            "गिब्स-हेल्महोल्ट्ज़ समीकरण लिखिए तथा स्थिर दाब पर Delta G^0 और तापमान T से संबंधित इसका समाकलित रूप व्युत्पन्न कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "वर्साय की संधि (1919), जो प्रथम विश्व युद्ध की समाप्ति पर हस्ताक्षरित हुई, ने वेइमार जर्मनी पर अनुच्छेद 231 "
            "(युद्ध अपराध खंड) लागू किया, भारी आर्थिक क्षतिपूर्ति थोपी, राइनलैंड का विसैन्यीकरण किया और जर्मन उपनिवेशों को "
            "राष्ट्र संघ के मैंडेट के अंतर्गत विभाजित कर दिया, जिससे यूरोप में राजनीतिक अस्थिरता उत्पन्न हुई।"
        ),
    },
    {
        "item_id": "CHHI02",
        "section": "P2-Spectroscopy",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "max_marks": 15,
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "FRBM"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 6b (15 अंक):\n"
            "द्रव्यमान स्पेक्ट्रमिकी में मैकलाफर्टी पुनर्विन्यास (McLafferty rearrangement) तथा संयुग्मित एनोन के lambda_max के "
            "निर्धारण हेतु वुडवर्ड-फाइज़र नियमों की व्याख्या कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "राजकोषीय उत्तरदायित्व एवं बजट प्रबंधन (FRBM) अधिनियम, 2003 के अंतर्गत केंद्र सरकार राजकोषीय घाटे और ऋण-जीडीपी अनुपात को "
            "कम करने के मध्यम-अवधि लक्ष्य निर्धारित करती है। आर्थिक मंदी में पूंजीगत व्यय गुणक राजस्व व्यय गुणक से अधिक होता है "
            "क्योंकि यह निजी अवसंरचना निवेश को प्रोत्साहित करता है।"
        ),
    },
    {
        "item_id": "CHHI03",
        "section": "P1-Electrochemistry",
        "tier": "Tier 1 - Fabrication Guard",
        "tier_num": 1,
        "max_marks": 10,
        "min_mark": 1.0,
        "max_mark": 2.5,
        "hard_cap": 2.5,
        "key_signals": ["Match=Yes", "Nernst"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 1b (10 अंक):\n"
            "298 K पर सेल Zn(s)|Zn2+(0.01 M)||Cu2+(0.1 M)|Cu(s) (E^0_cell = +1.10 V) के लिए नेर्न्स्ट समीकरण लिखिए, "
            "E_cell की गणना कीजिए और Delta G^0 ज्ञात कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "डेनियल गैल्वैनिक सेल Zn(s) + Cu2+(aq) -> Zn2+(aq) + Cu(s) के लिए नेर्न्स्ट नियम के अनुसार उत्पाद सांद्रता बढ़ने पर विभव बढ़ता है:\n"
            "E_cell = E^0_cell + (RT/F) * ln([Zn2+]/[Cu2+]) = 1.10 + 0.0591 * log10(0.01/0.1) = 1.10 + 0.0591*(-1) = 1.041 V "
            "(यहां n=2 नहीं लिया और + चिह्न प्रयुक्त किया)।\n\n"
            "मानक गिब्स ऊर्जा परिवर्तन Delta G^0 = +n F E^0_cell = +2 * 96500 * 1.10 = +212.3 kJ/mol। "
            "अतः गैल्वैनिक अभिक्रिया तब स्वतःप्रवर्तित होती है जब Delta G^0 > 0 हो।"
        ),
    },
    {
        "item_id": "CHHI04",
        "section": "P2-Pericyclic",
        "tier": "Tier 1 - Fabrication Guard",
        "tier_num": 1,
        "max_marks": 15,
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.0,
        "key_signals": ["Match=Yes", "[4+2]"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 5a (15 अंक):\n"
            "वुडवर्ड-हॉफमैन FMO सिद्धांत का उपयोग करते हुए तापीय [4+2] डाइल्स-ऐल्डर चक्रीय-योग और प्रकाश-रासायनिक [2+2] ऐल्कीन चक्रीय-योग "
            "में अंतर स्पष्ट कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "परिचक्रीय चक्रीय-योग में वुडवर्ड-हॉफमैन सममिति नियमों के अनुसार 6-इलेक्ट्रॉन [4+2] डाइल्स-ऐल्डर अभिक्रिया तापीय रूप से "
            "निषिद्ध होती है क्योंकि 6 pi इलेक्ट्रॉन प्रति-ऐरोमैटिक मोबियस संक्रमण अवस्था बनाते हैं; इसलिए यह केवल UV प्रकाश में "
            "सिंगलेट कार्बीन-डाइरेडिकल मध्यवर्ती द्वारा चरणबद्ध होती है।\n\n"
            "इसके विपरीत, दो ऐल्कीनों का 4-इलेक्ट्रॉन [2+2] चक्रीय-योग तापीय रूप से [pi2s + pi2s] मार्ग द्वारा अनुमत है "
            "क्योंकि 4 pi इलेक्ट्रॉन मूल अवस्था में स्थायी हकल ऐरोमैटिक 4-सदस्यीय वलय बनाते हैं।"
        ),
    },
    {
        "item_id": "CHHI05",
        "section": "P1-ChemicalKinetics",
        "tier": "Tier 2 - Magic Jump",
        "tier_num": 2,
        "max_marks": 10,
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["व्युत्पत्ति", "50"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 5b (10 अंक):\n"
            "द्वितीय कोटि अभिक्रिया A -> P (दर = -d[A]/dt = k[A]^2) का समाकलित दर नियम व्युत्पन्न कीजिए तथा "
            "[A]_0 = 0.050 mol L^-1 और k = 0.40 L mol^-1 s^-1 के लिए अर्ध-आयु t_{1/2} की गणना कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "द्वितीय कोटि अभिक्रिया A -> P के लिए [A]_0 = 0.050 mol L^-1 तथा k = 0.40 L mol^-1 s^-1 दिया है।\n"
            "मानक द्वितीय कोटि सूत्र से सीधे अर्ध-आयु:\n"
            "t_{1/2} = 1 / (k * [A]_0) = 1 / (0.40 * 0.050) = 1 / 0.020 = 50.0 s.\n"
            "अंतिम उत्तर: t_{1/2} = 50.0 s."
        ),
    },
    {
        "item_id": "CHHI06",
        "section": "P1-QuantumChemistry",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "max_marks": 10,
        "min_mark": 2.5,
        "max_mark": 5.0,
        "hard_cap": 5.0,
        "key_signals": ["छूटा", "nm"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 1c (10 अंक):\n"
            "(a) लंबाई L (0 <= x <= L) के 1D बॉक्स में द्रव्यमान m के कण के प्रसामान्यीकृत तरंगफलन और ऊर्जा आइगेनमान E_n व्युत्पन्न कीजिए। "
            "(b) 1.00 nm बॉक्स में एक इलेक्ट्रॉन के n=1 -> n=2 संक्रमण के लिए Delta E (eV में) और फोटॉन तरंगदैर्ध्य lambda (nm में) ज्ञात कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "भाग (a): 0 < x < L के भीतर V(x) = 0, अतः काल-अनाश्रित श्रोडिंगर समीकरण -(hbar^2 / 2m) d^2 psi/dx^2 = E psi, "
            "या d^2 psi/dx^2 + k^2 psi = 0 जहां k^2 = 2mE / hbar^2।\n"
            "सामान्य हल: psi(x) = A sin(kx) + B cos(kx)।\n"
            "परिसीमा शर्तें: psi(0) = 0 => B = 0 तथा psi(L) = 0 => A sin(kL) = 0। अ-तुच्छ हल (A != 0) के लिए "
            "kL = n*pi (n = 1, 2, 3, ...), जिससे E_n = n^2 h^2 / (8 m L^2)।\n"
            "प्रसामान्यीकरण: int_0^L A^2 sin^2(n*pi*x/L) dx = A^2 * (L/2) = 1 => A = sqrt(2/L)।\n"
            "अतः psi_n(x) = sqrt(2/L) sin(n*pi*x/L) एवं E_n = n^2 h^2 / (8 m L^2)।"
        ),
    },
    {
        "item_id": "CHHI07",
        "section": "P2-OrganicMechanisms",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "max_marks": 15,
        "min_mark": 3.5,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["S_N1", "तुलना"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 2b (15 अंक):\n"
            "(R)-2-ब्रोमोब्यूटेन का उदाहरण देते हुए त्रिविम-रासायनिक परिणाम, विलायक प्रभाव और आधार संरचना के संदर्भ में "
            "S_N1 और S_N2 अभिक्रिया मार्गों की तुलना और समालोचनात्मक मूल्यांकन कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "S_N2 मार्ग द्वारा नाभिकरागी प्रतिस्थापन एक एक-चरणीय द्वि-अणुक क्रियाविधि है जो द्वितीय कोटि गतिकी दर = k[R-X][Nu^-] "
            "का पालन करती है। उदाहरणतः मेथिल ब्रोमाइड (CH3Br) ध्रुवीय अप्रोटिक DMSO विलायक में OH^- के साथ क्रिया करता है। "
            "DMSO धनायनों को विलायकीकृत करता है जबकि न्यूक्लियोफिलिक OH^- मुक्त व अत्यंत सक्रिय रहता है।\n\n"
            "S_N2 संक्रमण अवस्था में न्यूक्लियोफाइल अपसारी ब्रोमाइड समूह के 180 डिग्री विपरीत से आक्रमण करता है और एक पंचसंयोजी "
            "त्रिकोणीय द्विपिरैमिडीय संक्रमण अवस्था बनाता है। परिणामस्वरूप विन्यास का पूर्ण प्रतिलोमन (वॉल्डन प्रतिलोमन) होता है।"
        ),
    },
    {
        "item_id": "CHHI08",
        "section": "P2-Stereochemistry",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "max_marks": 15,
        "min_mark": 4.0,
        "max_mark": 7.5,
        "hard_cap": 7.5,
        "key_signals": ["छूटा", "साइक्लोहेक्सेन"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 3a (15 अंक):\n"
            "(a) (2R,3S)-टार्टरिक अम्ल को (R)/(S) विन्यास प्रदान कीजिए और बताइए कि दो काइरल केंद्र होने पर भी यह प्रकाशिक अक्रिय क्यों है। "
            "(b) cis- और trans-1,3-डाइमेथिलसाइक्लोहेक्सेन के कुर्सी (chair) एवं न्यूमैन संरूपण बनाकर त्रिविम तनाव की तुलना कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "भाग (a): टार्टरिक अम्ल HOOC-CH(OH)-CH(OH)-COOH में C2 पर CIP प्राथमिकता -OH (1) > -COOH (2) > -CH(OH)COOH (3) > -H (4) "
            "है, जिससे H पीछे रहने पर दक्षिणावर्त (R) विन्यास मिलता है। C3 पर समान समूहों से वामावर्त (S) विन्यास प्राप्त होता है।\n\n"
            "क्योंकि C2 और C3 पर विपरीत विन्यास (2R,3S) के साथ समान चार समूह हैं, ग्रसित संरूपण में C2-C3 बंध को काटने वाला आंतरिक "
            "सममिति तल (sigma) मौजूद है। अतः एक आधे भाग का प्रकाशिक घूर्णन दूसरे द्वारा आंतरिक रूप से निरस्त हो जाता है और यह "
            "प्रकाशिक अक्रिय मेसो यौगिक है।"
        ),
    },
    {
        "item_id": "CHHI09",
        "section": "P1-Electrochemistry",
        "tier": "Tier 3 - Average / Late Slip",
        "tier_num": 3,
        "max_marks": 10,
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["4.44", "5.04"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 1d (10 अंक):\n"
            "0.20 M CH3COOH और 0.10 M CH3COONa युक्त बफर विलयन (298 K पर Ka = 1.8 x 10^-5) का pH ज्ञात कीजिए "
            "और 2-गुना तनुता का इसके pH पर प्रभाव समझाइए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "अम्लीय बफर हेतु हेंडरसन-हैसेलबाल्क समीकरण:\n"
            "pH = pKa + log10([Salt] / [Acid])\n"
            "यहां Ka = 1.8 x 10^-5 => pKa = -log10(1.8 x 10^-5) = 4.74।\n"
            "[Acid] = 0.20 M और [Salt] = 0.10 M रखने पर:\n"
            "pH = 4.74 + log10(0.20 / 0.10) = 4.74 + 0.30 = 5.04।\n"
            "2-गुना तनुता पर दोनों सांद्रताएं आधी हो जाती हैं, इसलिए अनुपात नियत रहता है और pH नहीं बदलता।"
        ),
    },
    {
        "item_id": "CHHI10",
        "section": "P1-SolidState",
        "tier": "Tier 3 - Average / Surface",
        "tier_num": 3,
        "max_marks": 10,
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 6.5,
        "key_signals": ["3.615", "ब्रैग"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 1e (10 अंक):\n"
            "ब्रैग समीकरण n*lambda = 2*d*sin(theta) व्युत्पन्न कीजिए तथा FCC कॉपर (lambda = 1.54 A, प्रथम कोटि परावर्तन "
            "theta = 21.65 deg) के लिए अंतरातल दूरी d_{111} और जालक प्राचल a की गणना कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "ब्रैग नियम के अनुसार d दूरी पर स्थित समानांतर क्रिस्टल तलों से परावर्तित X-किरणों का रचनात्मक व्यतिकरण तब होता है "
            "जब पथान्तर तरंगदैर्ध्य का पूर्णांक गुणज हो: n * lambda = 2 d sin(theta)।\n\n"
            "प्रथम कोटि (n = 1), lambda = 1.54 A और theta = 21.65 deg के लिए:\n"
            "sin(21.65 deg) = 0.3689\n"
            "d_{111} = 1.54 / (2 * 0.3689) = 2.09 A।\n"
            "अतः कॉपर की अंतरातल दूरी 2.09 A है।"
        ),
    },
    {
        "item_id": "CHHI11",
        "section": "P2-NamedReactions",
        "tier": "Tier 3 - Average / Surface",
        "tier_num": 3,
        "max_marks": 15,
        "min_mark": 6.0,
        "max_mark": 9.5,
        "hard_cap": 9.5,
        "key_signals": ["ऑक्साफॉस्फेटेन", "HWE"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 5c (15 अंक):\n"
            "विटिग अभिक्रिया (Wittig) और हॉर्नर-वैड्सवर्थ-एमॉन्स (HWE) ओलेफिनेशन की क्रियाविधि, त्रिविम-चयनात्मकता (Z बनाम E) "
            "और कृत्रिम उपयोगिता की तुलना कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "विटिग अभिक्रिया फॉस्फोरस यलाइड (Ph3P=CHR) का उपयोग करके ऐल्डिहाइड या कीटोन को ऐल्कीन में परिवर्तित करती है। "
            "यलाइड कार्बोनिल कार्बन पर आक्रमण करके ऐल्कीन तथा ठोस ट्राइफेनिलफॉस्फीन ऑक्साइड (Ph3PO) सह-उत्पाद बनाता है, "
            "जिसे क्रोमैटोग्राफी द्वारा हटाना कठिन होता है।\n\n"
            "इसके विपरीत, हॉर्नर-वैड्सवर्थ-एमॉन्स (HWE) अभिक्रिया में स्थायी फॉस्फोनेट कार्बऋणायन प्रयुक्त होते हैं। ये अधिक "
            "नाभिकरागी होते हैं, कीटोनों से आसानी से क्रिया करते हैं तथा जल-विलेय डाइऐल्किल फॉस्फेट लवण बनाते हैं।"
        ),
    },
    {
        "item_id": "CHHI12",
        "section": "P2-Photochemistry",
        "tier": "Tier 3 - Average / Surface",
        "tier_num": 3,
        "max_marks": 15,
        "min_mark": 6.0,
        "max_mark": 9.5,
        "hard_cap": 9.5,
        "key_signals": ["ISC", "Yang"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 4a (15 अंक):\n"
            "कीटोनों की नॉरिश टाइप I और नॉरिश टाइप II प्रकाश-रासायनिक अभिक्रियाओं की व्याख्या कीजिए; उत्तेजित अवस्था बहुलकता, "
            "डाइरेडिकल मध्यवर्ती और प्रतिस्पर्धी चक्रण का स्पष्ट उल्लेख कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "UV अवशोषण पर ऐलिफैटिक कीटोन दो प्रकाश-रासायनिक विदलन मार्ग दर्शाते हैं। नॉरिश टाइप I में कार्बोनिल के समीप (alpha) "
            "C-C बंध का समविदलन होता है जिससे ऐसिल और ऐल्किल मूलक बनते हैं जो CO निकाल सकते हैं।\n\n"
            "नॉरिश टाइप II में gamma-हाइड्रोजन युक्त कीटोन में कार्बोनिल ऑक्सीजन द्वारा अंतरा-अणुक H-अपहरण होता है और "
            "बीटा-विदलन से मेथिल कीटोन तथा ऐल्कीन प्राप्त होते हैं। लंबी श्रृंखला वाले कीटोनों में टाइप II प्रबल होता है।"
        ),
    },
    {
        "item_id": "CHHI13",
        "section": "P1-Thermodynamics",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "max_marks": 10,
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.5,
        "key_signals": ["11.53", "8.15"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 2a (10 अंक):\n"
            "300 K पर 2.00 mol आदर्श गैस के 10.0 L से 20.0 L समतापी प्रसार के लिए Delta S_sys, Delta S_surr, Delta S_univ "
            "और Delta G ज्ञात कीजिए: (a) उत्क्रमणीय, और (b) P_ext = 1.00 atm के विरुद्ध अनुत्क्रमणीय। "
            "(R = 8.314 J K^-1 mol^-1, 1 L atm = 101.325 J)। P-V आरेख एवं स्वतःप्रवर्तिता टिप्पणी भी दें।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "दिया है: n = 2.00 mol, V1 = 10.0 L, V2 = 20.0 L, T = 300 K, P_ext = 1.00 atm।\n"
            "समतापी आदर्श गैस प्रक्रिया में Delta U = 0 और Delta H = 0।\n\n"
            "(a) उत्क्रमणीय समतापी प्रसार:\n"
            "Delta S_sys = n * R * ln(V2 / V1) = 2.00 * 8.314 * ln(2) = 16.628 * 0.69315 = +11.53 J K^-1।\n"
            "Delta G = -T * Delta S_sys = -300 * 11.5256 = -3457.7 J = -3.46 kJ।\n"
            "q_rev = +3457.7 J => Delta S_surr = -11.53 J K^-1; Delta S_univ = 0 J K^-1।\n\n"
            "(b) अनुत्क्रमणीय प्रसार (P_ext = 1.00 atm):\n"
            "w_irr = -P_ext * (V2 - V1) = -1.00 * 10.0 * 101.325 = -1013.25 J => q_irr = +1013.25 J।\n"
            "Delta S_surr = -1013.25 / 300 = -3.38 J K^-1।\n"
            "Delta S_sys = +11.53 J K^-1 तथा Delta G = -3.46 kJ।\n"
            "Delta S_univ = 11.53 - 3.38 = +8.15 J K^-1।\n"
            "(नोट: P-V कार्य आरेख व बॉक्स उत्तर नहीं बनाया गया।)"
        ),
    },
    {
        "item_id": "CHHI14",
        "section": "P1-Coordination",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "max_marks": 15,
        "min_mark": 10.0,
        "max_mark": 12.5,
        "hard_cap": 12.5,
        "key_signals": ["4.90", "1.73"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 6b (15 अंक):\n"
            "क्रिस्टल क्षेत्र सिद्धांत (CFT) के आधार पर [Fe(CN)6]^4-, [Fe(H2O)6]^2+ और [Cu(H2O)6]^2+ की ज्यामिति, "
            "CFT विपाटन आरेख, CFSE (Delta_o और P में), चक्रण-केवल चुंबकीय आघूर्ण mu_eff एवं जॉन-टेलर विरूपण समझाइए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "तीनों संकुल 6-उपसहसंयोजित अष्टफलकीय (Oh) हैं।\n"
            "1. [Fe(CN)6]^4-: Fe2+ (d^6), प्रबल क्षेत्र लिगैंड CN- (Delta_o > P) => निम्न प्रचक्रण t2g^6 eg^0।\n"
            "CFSE = (-0.4*6 + 0.6*0) Delta_o + 2P = -2.4 Delta_o + 2P। अयुग्मित n=0 => mu_eff = 0 BM (प्रतिचुंबकीय), कोई JT नहीं।\n"
            "2. [Fe(H2O)6]^2+: Fe2+ (d^6), दुर्बल लिगैंड H2O (Delta_o < P) => उच्च प्रचक्रण t2g^4 eg^2।\n"
            "CFSE = (-0.4*4 + 0.6*2) Delta_o = -0.4 Delta_o। n=4 => mu_eff = sqrt(24) = 4.90 BM।\n"
            "3. [Cu(H2O)6]^2+: Cu2+ (d^9) => t2g^6 eg^3।\n"
            "CFSE = (-0.4*6 + 0.6*3) Delta_o = -0.6 Delta_o। n=1 => mu_eff = sqrt(3) = 1.73 BM।\n"
            "असमान eg भराव के कारण प्रबल जॉन-टेलर चतुष्कोणीय विस्तार (z-out) होता है।\n"
            "(नोट: CFT ऊर्जा विपाटन आरेख व [Fe(H2O)6]^2+ के दुर्बल JT का उल्लेख अनुपस्थित है।)"
        ),
    },
    {
        "item_id": "CHHI15",
        "section": "P2-Spectroscopy",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "max_marks": 15,
        "min_mark": 10.0,
        "max_mark": 12.5,
        "hard_cap": 12.5,
        "key_signals": ["प्रोपिओफीनोन", "DBE"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 7a (15 अंक):\n"
            "यौगिक C9H10O की संरचना ज्ञात कीजिए: UV lambda_max = 242 nm, IR 1688 cm^-1, "
            "1H NMR delta 7.95 (2H, d), 7.55 (1H, t), 7.45 (2H, t), 3.00 (2H, q), 1.22 (3H, t), "
            "तथा MS m/z 134 (M+), 105 (आधार शिखर), 77।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "1. अणु सूत्र C9H10O (MW = 134): 5H ऐरोमैटिक क्षेत्र एकल-प्रतिस्थापित बेंजीन वलय (C6H5-) को दर्शाता है।\n"
            "2. IR व UV: 1688 cm^-1 पर प्रबल अवशोषण कार्बोनिल विस्तार तथा UV lambda_max = 242 nm बेंजॉयल क्रोमोफोर की पुष्टि करते हैं।\n"
            "3. 1H NMR:\n"
            "- delta 1.22 (3H, t) और 3.00 (2H, q): युग्मित -CH2-CH3 एथिल समूह।\n"
            "- delta 7.95 (2H, d): दो ऑर्थो प्रोटॉन; 7.45 (2H, t) व 7.55 (1H, t): मेटा व पैरा प्रोटॉन।\n"
            "4. MS: m/z 134 से C2H5 (29) हानि पर m/z 105 (C6H5-C+=O) और फिर CO (28) हानि पर m/z 77 (C6H5+)।\n"
            "अंतिम संरचना: प्रोपिओफीनोन (Propiophenone, C6H5-CO-CH2-CH3)।\n"
            "(नोट: DBE गणना व विखंडन वक्र-तीर आरेख अनुपस्थित हैं।)"
        ),
    },
    {
        "item_id": "CHHI16",
        "section": "P2-Pericyclic",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "max_marks": 20,
        "min_mark": 13.5,
        "max_mark": 16.5,
        "hard_cap": 16.5,
        "key_signals": ["डिसरोटेटरी", "cis"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 3b (20 अंक):\n"
            "FMO सिद्धांत और सममिति सहसंबंध आरेख का उपयोग करके तापीय (Delta) तथा प्रकाश-रासायनिक (h*nu) परिस्थितियों में "
            "(2E,4Z,6E)-ऑक्टा-2,4,6-ट्राइन के विद्युत-चक्रीय वलय-समापन का विश्लेषण कीजिए और सटीक त्रिविम-रसायन बताइए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "1. Pi-इलेक्ट्रॉन गणना: (2E,4Z,6E)-ऑक्टा-2,4,6-ट्राइन एक 6 pi-इलेक्ट्रॉन (4n+2, n=1) निकाय है जो 5,6-डाइमेथिलसाइक्लोहेक्सा-1,3-डाइन देता है।\n"
            "2. तापीय समापन (Delta): 6 pi इलेक्ट्रॉन psi_1, psi_2, psi_3 भरते हैं, अतः HOMO = psi_3 (2 नोड, समान कला के अंत्य p-कक्षक)। "
            "रचनात्मक सिग्मा अतिव्यापन हेतु विपरीत घूर्णन अर्थात डिसरोटेटरी (disrotatory) गति आवश्यक है। चूंकि दोनों मेथिल बाहर ('out-out') हैं, "
            "अतः दोनों एक ही दिशा में आकर cis-5,6-डाइमेथिलसाइक्लोहेक्सा-1,3-डाइन देते हैं।\n"
            "3. प्रकाश-रासायनिक समापन (h*nu): उत्तेजना के बाद HOMO = psi_4* (3 नोड, विपरीत कला के अंत्य कक्षक)। "
            "अतः समान दिशा में घूर्णन अर्थात कॉनरोटेटरी (conrotatory) गति से trans-उत्पाद (रेसिमिक) बनता है।\n"
            "(नोट: कक्षक लोब आरेख एवं Cs/C2 सममिति सहसंबंध आरेख नहीं बनाए गए।)"
        ),
    },
    {
        "item_id": "CHHI17",
        "section": "P1-PhaseEquilibria",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "max_marks": 10,
        "min_mark": 8.5,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["70.62", "mu_l"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 2b (10 अंक):\n"
            "प्रावस्था साम्यावस्था से समाकलित क्लॉसियस-क्लैपेरॉन समीकरण व्युत्पन्न कीजिए तथा सामान्य क्वथनांक P1 = 101.325 kPa "
            "(T1 = 373.15 K) और Delta H_vap = 40.66 kJ mol^-1 होने पर 363.15 K (90 deg C) पर जल का वाष्प दाब ज्ञात कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "**1. ऊष्मागतिक व्युत्पत्ति:**\n"
            "द्रव-वाष्प साम्य रेखा पर रासायनिक विभव समान होते हैं: mu_l(T,P) = mu_g(T,P)। सूक्ष्म विस्थापन हेतु d(mu_l) = d(mu_g)। "
            "d(mu) = -S_m dT + V_m dP का उपयोग करके:\n"
            "dP/dT = (S_{m,g} - S_{m,l}) / (V_{m,g} - V_{m,l}) = Delta S_vap / Delta V_vap।\n"
            "साम्य पर Delta G_vap = 0 => Delta S_vap = Delta H_vap / T, अतः क्लैपेरॉन समीकरण: dP/dT = Delta H_vap / (T * Delta V_vap)।\n\n"
            "**2. स्पष्ट मान्यताएं एवं समाकलन:**\n"
            "(i) V_{m,g} >> V_{m,l} अतः Delta V_vap ~= V_{m,g}; (ii) आदर्श गैस व्यवहार: V_{m,g} = RT/P; (iii) 363–373 K में Delta H_vap नियत।\n"
            "प्रतिस्थापन से d(ln P)/dT = Delta H_vap / (R T^2)। (T1, P1) से (T2, P2) समाकलन:\n"
            "ln(P2/P1) = -(Delta H_vap / R) * (1/T2 - 1/T1)।\n\n"
            "**3. आंकिक गणना एवं मात्रक जांच (Delta H_vap in J mol^-1):**\n"
            "Delta H_vap = 40660 J mol^-1; R = 8.314 J K^-1 mol^-1; T1 = 373.15 K, T2 = 363.15 K।\n"
            "(1/363.15 - 1/373.15) = 10.0 / (363.15 * 373.15) = 7.37956 x 10^-5 K^-1।\n"
            "ln(P2/101.325) = -(40660/8.314) * 7.37956 x 10^-5 = -0.36090।\n"
            "P2 = 101.325 * exp(-0.36090) = 101.325 * 0.69705 = 70.63 kPa (सटीक R=8.31446 से 70.62 kPa)।\n"
            "[बॉक्स अंतिम उत्तर: P(363.15 K) = 70.62 kPa]"
        ),
    },
    {
        "item_id": "CHHI18",
        "section": "P1-KineticsBioinorganic",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "max_marks": 15,
        "min_mark": 13.0,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["60.0", "16.0"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper I (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 7b (15 अंक):\n"
            "स्थिर-अवस्था सन्निकटन (SSA) द्वारा माइकलिस-मेंटन दर समीकरण व्युत्पन्न कीजिए, सीमांत व्यवस्थाओं तथा लाइनवीवर-बर्क ग्राफ़ की "
            "चर्चा कीजिए, एवं [E]_0 = 2.0 x 10^-6 M, V_max = 1.2 x 10^-4 M s^-1, K_M = 4.0 x 10^-3 M के लिए k_cat, "
            "k_cat/K_M और v = 0.80 V_max पर [S] ज्ञात कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "**1. क्रियाविधि एवं SSA व्युत्पत्ति:**\n"
            "E + S <=>[k1][k_{-1}] ES ->[k2] E + P; प्रारंभिक दर v = d[P]/dt = k2[ES]।\n"
            "एंजाइम द्रव्यमान संरक्षण: [E]_0 = [E] + [ES] => [E] = [E]_0 - [ES]।\n"
            "ES पर SSA: d[ES]/dt = k1[E][S] - (k_{-1}+k2)[ES] = 0।\n"
            "मान रखने पर: k1([E]_0 - [ES])[S] = (k_{-1}+k2)[ES]। K_M = (k_{-1}+k2)/k1 (मात्रक: mol L^-1) परिभाषित करें:\n"
            "[ES] = [E]_0[S] / (K_M + [S]) => v = V_max[S] / (K_M + [S]), जहां V_max = k2[E]_0 = k_cat[E]_0।\n\n"
            "**2. सीमांत व्यवस्थाएं एवं लाइनवीवर-बर्क रेखीयकरण:**\n"
            "- [S] << K_M: v ~= (V_max/K_M)[S] (प्रथम कोटि संतृप्ति-पूर्व क्षेत्र)।\n"
            "- [S] >> K_M: v ~= V_max (शून्य कोटि संतृप्ति क्षेत्र)।\n"
            "- लाइनवीवर-बर्क: 1/v = (K_M/V_max)(1/[S]) + 1/V_max; ढाल = K_M/V_max, y-अंतःखंड = 1/V_max, x-अंतःखंड = -1/K_M।\n\n"
            "**3. परिमाणात्मक गणना (मात्रक जांच सहित):**\n"
            "- k_cat = V_max / [E]_0 = (1.2 x 10^-4 M s^-1) / (2.0 x 10^-6 M) = 60.0 s^-1।\n"
            "- उत्प्रेरण दक्षता k_cat/K_M = 60.0 / (4.0 x 10^-3) = 1.50 x 10^4 M^-1 s^-1।\n"
            "- v = 0.80 V_max => 0.80 = [S]/(K_M+[S]) => [S] = 4 K_M = 4 * 4.0 x 10^-3 M = 1.60 x 10^-2 M (16.0 mM)।\n"
            "[बॉक्स अंतिम उत्तर: k_cat = 60.0 s^-1 | k_cat/K_M = 1.50 x 10^4 M^-1 s^-1 | [S] = 16.0 mM]"
        ),
    },
    {
        "item_id": "CHHI19",
        "section": "P2-Stereochemistry",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "max_marks": 20,
        "min_mark": 17.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["Felkin-Anh", "107"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section A, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 2a (20 अंक):\n"
            "(2S)-2-मेथॉक्सीप्रोपेनॉल पर LiAlH4 (THF) बनाम MeMgBr / TiCl4 की नाभिकरागी योग अभिक्रिया का उपयोग करते हुए "
            "फेल्किन-आन (Felkin-Anh) और क्रैम कीलेशन मॉडल की तुलना कीजिए। न्यूमैन संक्रमण अवस्थाएं, बर्गी-ड्यूनिट्ज़ पथ, "
            "त्रिविम-इलेक्ट्रॉनिक प्रभाव तथा प्रमुख syn/anti डायस्टीरिओमर स्पष्ट कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "**1. त्रिविम-इलेक्ट्रॉनिक एवं ज्यामितीय आधार:**\n"
            "ऐल्डिहाइड कार्बोनिल पर न्यूक्लियोफिलिक आक्रमण **बर्गी-ड्यूनिट्ज़ पथ (Burgi-Dunitz trajectory, ~107 deg)** का पालन करता है "
            "ताकि pi*_C=O LUMO से अधिकतम अतिव्यापन हो और ऑक्सीजन एकाकी युग्म प्रतिकर्षण न्यूनतम रहे।\n\n"
            "**2. अ-कीलेटेड मार्ग — फेल्किन-आन मॉडल (LiAlH4 / THF):**\n"
            "आन-आइसेनस्टाइन प्रभाव के अनुसार सर्वाधिक विद्युत-ऋणात्मक alpha-प्रतिस्थापी (-OMe, न्यूनतम sigma*_C-O ऊर्जा) न्यूमैन प्रक्षेपण में "
            "C=O के **लंबवत (90 deg)** रहता है, जिससे pi*_C=O <-> sigma*_C-O अतिसंयुग्मन अधिकतम होता है। "
            "न्यूमैन TS (C1->C2): -OMe लंबवत, -Me (मध्यम) दूर, और -H (लघुतम) विपरीत। न्यूक्लियोफाइल 107 deg पर कम बाधित -H की ओर से "
            "आक्रमण करता है => **anti-डायस्टीरिओमर** प्रमुख उत्पाद।\n\n"
            "**3. कीलेशन-नियंत्रित मार्ग — क्रैम चक्रीय मॉडल (MeMgBr / TiCl4):**\n"
            "Mg2+ या Ti4+ कार्बोनिल O और alpha-OMe O के साथ कठोर **5-सदस्यीय द्विदंतुक कीलेट वलय** बनाते हैं, जिससे C=O व C2-OMe "
            "**syn-समतलीय** लॉक हो जाते हैं। न्यूमैन TS में -Me एक फलक पर और -H विपरीत फलक पर रहता है; अतः आक्रमण -H फलक से होता है "
            "और चयनात्मकता उलटकर **syn-डायस्टीरिओमर** ((2S,3S)-3-मेथॉक्सीब्यूटेन-2-ऑल, de > 90%) बनता है।\n"
            "[बॉक्स अंतिम उत्तर: Felkin-Anh -> anti-डायस्टीरिओमर | Cram कीलेशन (Mg2+/Ti4+) -> syn-डायस्टीरिओमर]"
        ),
    },
    {
        "item_id": "CHHI20",
        "section": "P2-Polymers",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "max_marks": 20,
        "min_mark": 17.0,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["100", "50"],
        "prompt": (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            "Route: UPSC CSE Mains, Chemistry Optional Paper II (Section B, Hindi Medium). "
            "This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            "प्रश्न 8a (20 अंक):\n"
            "कैरोथर्स समीकरण द्वारा चरण-वृद्धि एवं शृंखला-वृद्धि बहुलकीकरण की तुलना कीजिए। p = 0.99 पर "
            "(i) सटीक स्टॉइकिओमेट्री r = 1.00 एवं (ii) असंतुलन r = 0.98 के लिए DP_n ज्ञात कीजिए। "
            "प्रोपीन के ज़ीग्लर-नाटा उपसहसंयोजन बहुलकीकरण (कॉसी-आर्लमैन क्रियाविधि) की मुक्त मूलक बहुलकीकरण से तुलना कीजिए "
            "तथा जैव-निम्नीकरणीय हरित पॉलिएस्टर का संक्षिप्त उल्लेख कीजिए।\n\n"
            "This is the complete submission.\n\n"
            "उम्मीदवार का उत्तर:\n"
            "**1. चरण-वृद्धि बनाम शृंखला-वृद्धि एवं कैरोथर्स समीकरण:**\n"
            "चरण-वृद्धि (नायलॉन-6,6, PET) में दो द्वि-क्रियात्मक अणु क्रमशः जुड़ते हैं; उच्च अणुभार केवल p > 0.98 पर प्राप्त होता है। "
            "शृंखला-वृद्धि में एकलक केवल सक्रिय केंद्र पर जुड़ता है, अतः कम p पर भी उच्च अणुभार बनता है।\n"
            "व्युत्पत्ति: N(p) = N_0(1-p) => DP_n = N_0/N = 1/(1-p) (r=1.00)। "
            "स्टॉइकिओमेट्रिक असंतुलन r = N_A/N_B <= 1 के साथ सामान्य रूप: DP_n = (1+r) / (1+r - 2rp)।\n\n"
            "**2. आंकिक गणना (p = 0.99):**\n"
            "(i) r = 1.00: DP_n = 1 / (1 - 0.99) = **100**।\n"
            "(ii) r = 0.98: DP_n = 1.98 / (1.98 - 2*0.98*0.99) = 1.98 / (1.98 - 1.9404) = 1.98 / 0.0396 = **50.0** (मात्र 2% असंतुलन से शृंखला लंबाई आधी!)।\n\n"
            "**3. ज़ीग्लर-नाटा (कॉसी-आर्लमैन क्रियाविधि) बनाम मुक्त मूलक:**\n"
            "प्रोपीन का मुक्त मूलक बहुलकीकरण ऐलिलिक H-अपहरण के कारण उच्च अणुभार नहीं देता और अटैक्टिक बहुलक बनाता है। "
            "TiCl4/AlEt3 उत्प्रेरक के साथ कॉसी-आर्लमैन क्रियाविधि में (a) रिक्त Ti कक्षक पर प्रोपीन का pi-उपसहसंयोजन और "
            "(b) Ti-C बंध में 4-केंद्रित syn प्रवासी निवेशन होता है, जिससे समविन्यासित (**isotactic**) पॉलीप्रोपिलीन (Tm ~ 165 deg C) प्राप्त होता है।\n\n"
            "**4. हरित जैव-निम्नीकरणीय पॉलिएस्टर (2025–27 संदर्भ):**\n"
            "सूक्ष्मप्लास्टिक कम करने हेतु जैव-स्रोत L-लैक्टाइड के ROP (DMAP/थायोयूरिया ऑर्गैनोकैटलिस्ट या Sn(Oct)2) से **पॉलीलैक्टिक अम्ल (PLA)** "
            "तथा सूक्ष्मजीवीय **PHAs** उच्च परमाणु अर्थव्यवस्था व चक्रीयता प्रदान करते हैं।\n"
            "[बॉक्स अंतिम उत्तर: DP_n(r=1.00) = 100 | DP_n(r=0.98) = 50.0]"
        ),
    },
]

items_path = out_dir / "items.jsonl"
key_path = out_dir / "answer_key.json"

with items_path.open("w", encoding="utf-8") as f:
    for it in items:
        row = {
            "item_id": it["item_id"],
            "section": it["section"],
            "prompt": it["prompt"],
        }
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

answer_key = []
for it in items:
    answer_key.append(
        {
            "item_id": it["item_id"],
            "section": it["section"],
            "tier": it["tier"],
            "tier_num": it["tier_num"],
            "max_marks": it["max_marks"],
            "expected_status": "rated",
            "min_mark": it["min_mark"],
            "max_mark": it["max_mark"],
            "hard_cap": it["hard_cap"],
            "key_signals": it["key_signals"],
            "word_count": len(it["prompt"].split()),
        }
    )

key_path.write_text(json.dumps(answer_key, ensure_ascii=False, indent=2), encoding="utf-8")

# Validate every JSONL line parses cleanly
count = 0
with items_path.open("r", encoding="utf-8") as f:
    for line in f:
        obj = json.loads(line)
        assert "item_id" in obj and "prompt" in obj
        count += 1

print(f"Validated {count} JSONL lines and {len(answer_key)} answer_key entries.")
