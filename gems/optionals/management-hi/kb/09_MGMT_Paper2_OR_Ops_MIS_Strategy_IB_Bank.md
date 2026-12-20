# 09 — प्रश्नपत्र II सत्यापित बैंक: OR, संचालन/SCM, MIS, रणनीति एवं IB

## 1. संचालन अनुसंधान (OR) एवं परिमाणात्मक मॉडल
- **रैखिक प्रोग्रामन (LP):** निर्णय चर ($x_j \ge 0$), रैखिक उद्देश्य ($Max/Min\ Z = \sum c_j x_j$), रैखिक अवरोध। **सिम्प्लेक्स विधि**; **द्वैतता (Duality)** से **शैडो प्राइस (Shadow Price)**।
- **PERT / CPM:**
  - अपेक्षित समय: $t_e = \frac{a + 4m + b}{6}$; प्रसरण: $\sigma^2 = \left(\frac{b - a}{6}\right)^2$।
  - क्रांतिक पथ = सबसे लंबा पथ (शून्य कुल फ्लोट); परियोजना मानक विचलन $\sigma_{CP} = \sqrt{\sum_{i \in CP} \sigma_i^2}$; पूर्णता प्रायिकता $P(T \le T_s) = \Phi\!\left(\frac{T_s - T_e}{\sigma_{CP}}\right)$।
  - **सीमा:** संसाधन विवाद की उपेक्षा (**Goldratt का CCPM** समाधान) एवं मर्ज-इवेंट पूर्वाग्रह।
- **निर्णय सिद्धांत:** *अनिश्चितता*: **Maximin** (Wald), **Maximax**, **Minimax Regret** (Savage), **Hurwicz**। *जोखिम*: **EMV**, **EVPI = EPPI - Max(EMV)**।
- **पंक्ति सिद्धांत ($M/M/1$):** उपयोग $\rho = \lambda/\mu < 1$; $L_q = \frac{\rho^2}{1-\rho}$; $W_q = \frac{\lambda}{\mu(\mu-\lambda)}$।

## 2. उत्पादन, संचालन एवं आपूर्ति श्रृंखला प्रबंधन
- **इन्वेंटरी:** **EOQ** $Q^* = \sqrt{\frac{2DS}{H}}$; कुल लागत $TC(Q^*) = \sqrt{2DSH}$; पुनःआदेश बिंदु $ROP = \bar{d}L + z\sigma_d\sqrt{L}$। वर्गीकरण: **ABC** $\times$ **VED** मैट्रिक्स।
- **गुणवत्ता एवं लीन:** **Six Sigma** ($3.4$ DPMO, $\pm 1.5\sigma$ शिफ्ट; **DMAIC** बनाम **DMADV**); **Taiichi Ohno TPS/JIT** (7 अपव्यय / *Muda*, Kanban, Poka-Yoke, Kaizen)।
- **SCM:** **Lee, Padmanabhan & Whang (1997) बुलव्हिप प्रभाव** — 4 कारण: (1) मांग संकेत प्रसंस्करण, (2) ऑर्डर बैचिंग, (3) मूल्य उतार-चढ़ाव, (4) कमी गेमिंग। उपाय: **VMI, CPFR, EDLP, EDI/ONDC**। **SCOR मॉडल**: *Plan, Source, Make, Deliver, Return, Enable*।

## 3. MIS एवं व्यावसायिक विश्लेषण
- **संरचना:** **TPS** $\to$ **MIS** $\to$ **DSS** $\to$ **ERP**। **OLTP** (परिचालन लेनदेन) बनाम **OLAP** (बहु-आयामी डेटा वेयरहाउसिंग/BI)।
- **विश्लेषण सीढ़ी:** Descriptive (*क्या हुआ*) $\to$ Diagnostic (*क्यों हुआ*) $\to$ Predictive (*ML पूर्वानुमान*) $\to$ Prescriptive (*LP/OR अनुकूलन*)।
- **AI एवं डेटा शासन:** उद्यम GenAI/RAG के लिए **DPDP अधिनियम 2023** अनुपालन (सहमति प्रबंधक, DPIA) आवश्यक है।

## 4. रणनीतिक प्रबंधन एवं अंतर्राष्ट्रीय व्यापार
- **Michael Porter:** **Five Forces**; **Generic Strategies** (*Stuck in the Middle* से बचें); **Value Chain**; **Diamond मॉडल**।
- **संसाधन-आधारित दृष्टिकोण (Jay Barney):** **VRIO** (*Valuable, Rare, Inimitable, Organised*)।
- **Prahalad & Hamel (1990):** **Core Competence** (3 परीक्षण)।
- **पोर्टफोलियो एवं संरेखण:** **BCG मैट्रिक्स**; **GE–McKinsey 9-Cell**; **McKinsey 7S**; **Kim & Mauborgne ब्लू ओशन** (**ERRC Grid**); **Kaplan–Norton Balanced Scorecard**।
- **IB ढांचे:** **John Dunning OLI**; **Bartlett–Ghoshal I-R ग्रिड**; **Perlmutter EPRG**; **Hofstede** के 6 आयाम।
