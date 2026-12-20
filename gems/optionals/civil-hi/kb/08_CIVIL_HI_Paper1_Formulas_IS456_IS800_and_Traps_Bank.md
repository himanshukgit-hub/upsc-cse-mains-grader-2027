# 08 — पेपर I सूत्र, `IS 456:2000`, `IS 800:2007` एवं त्रुटि-जाल बैंक

इस बैंक से पेपर I के प्रत्येक सूत्र, मात्रक और कोड क्लॉज की स्वतंत्र जांच करें।

## 1. पदार्थों की सामर्थ्य (SOM) एवं संरचनात्मक विश्लेषण
- **प्रत्यास्थ नियतांक:** $E = 2G(1+\nu) = 3K(1-2\nu) = \frac{9KG}{3K+G}$।
- **मिश्रित प्रतिबल एवं Mohr's Circle:** $\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$, $\tau_{\max} = R = \frac{\sigma_1 - \sigma_2}{2}$; $\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}$।
- **नमन एवं अपरूपण प्रतिबल:** $\sigma_{\max} = \frac{M}{Z}$ ($Z_{\text{rect}} = \frac{bd^2}{6}$); $\tau_{\text{rect,max}} = \frac{3}{2}\tau_{\text{avg}}$, $\tau_{\text{circ,max}} = \frac{4}{3}\tau_{\text{avg}}$।
- **स्तंभ:** Euler $P_E = \frac{\pi^2 E I}{L_e^2}$; Rankine $\frac{1}{P_R} = \frac{1}{P_c} + \frac{1}{P_E}$।
- **आघूर्ण वितरण FEMs (वामावर्त `-`, दक्षिणावर्त `+`):** पूर्ण UDL: $\mp \frac{wL^2}{12}$; केंद्रीय बिंदु भार: $\mp \frac{WL}{8}$; उत्केंद्र बिंदु भार: $M_{FAB} = -\frac{Wab^2}{L^2}, M_{FBA} = +\frac{Wa^2 b}{L^2}$। *संशोधित कठोरता:* दूरस्थ सिरा हिंज/रोलर -> $K' = \frac{3}{4}\frac{EI}{L}$।
- **सुघट्य विश्लेषण आकार गुणांक:** आयताकार `1.50`, वृत्ताकार `1.70`, हीरक `2.00`, I-सेक्शन `1.12–1.18`।

## 2. प्रबलित कंक्रीट अभिकल्पन (`IS 456:2000` सीमांत अवस्था)
- **आंशिक सुरक्षा गुणांक:** $\gamma_c = 1.50$, $\gamma_s = 1.15$; कुल संपीड़न $C = 0.36 f_{ck} b x_u$ (`0.42 x_u` गहराई पर)।
- **सीमांत उदासीन अक्ष $x_{u,\max}/d$ (Cl. 38.1):**
  - Fe 250: **`0.53`** $\implies M_{u,\lim} = 0.149 f_{ck} b d^2$
  - Fe 415: **`0.48`** $\implies M_{u,\lim} = 0.138 f_{ck} b d^2$ (*जाल:* Fe 415 हेतु कभी `0.53` नहीं!)
  - Fe 500: **`0.46`** $\implies M_{u,\lim} = 0.133 f_{ck} b d^2$
- **तनन स्टील क्षेत्रफल (Annex G):** $M_u = 0.87 f_y A_{st} d \left(1 - \frac{A_{st} f_y}{b d f_{ck}}\right)$।
- **न्यूनतम/अधिकतम स्टील एवं सेवा-योग्यता:** $A_{st,\min} = \frac{0.85 b d}{f_y}$ (Cl. 26.5.1.1); $A_{st,\max} = 0.04 b D$; मूल $L/d$ (Cl. 23.2.1): कैंटिलीवर `7`, SS `20`, सतत `26`; अपरूपण $\tau_v = V_u/(bd) \le \tau_{c,\max}$ (Table 20)।

## 3. संरचनात्मक स्टील अभिकल्पन (`IS 800:2007` सीमांत अवस्था)
- **आंशिक सुरक्षा गुणांक (Table 5):** $\gamma_{m0} = 1.10$, $\gamma_{m1} = 1.25$, $\gamma_{mb} = 1.25$, $\gamma_{mw} = 1.25\text{ (शॉप)} / 1.50\text{ (फील्ड)}$।
- **बोल्ट छिद्र व्यास $d_0$:** $d+1$ (`12,14`), $d+2$ (`16–24`), $d+3$ (`>24 mm`)।
- **तनन अवयव (Cl. 6):**
  - Yielding: $T_{dg} = A_g f_y / \gamma_{m0}$।
  - Rupture (Cl. 6.3.3): $T_{dn} = \frac{0.9 A_{nc} f_u}{\gamma_{m1}} + \frac{\beta A_{go} f_y}{\gamma_{m0}}$, $\beta = 1.4 - 0.076\left(\frac{w}{t}\right)\left(\frac{f_y}{f_u}\right)\left(\frac{b_s}{L_c}\right) \in [0.7, \frac{f_u \gamma_{m0}}{f_y \gamma_{m1}}]$।
  - Block Shear (Cl. 6.4.1): $T_{db} = \min\left(\frac{A_{vg} f_y}{\sqrt{3}\gamma_{m0}} + \frac{0.9 A_{tn} f_u}{\gamma_{m1}},\ \frac{0.9 A_{vn} f_u}{\sqrt{3}\gamma_{m1}} + \frac{A_{tg} f_y}{\gamma_{m0}}\right)$।

## 4. मृदा यांत्रिकी एवं नींव अभियांत्रिकी
- **प्रावस्था एवं रिसाव:** $S e = w G_s$; $i_c = \frac{G_s - 1}{1 + e}$; फ्लो नेट $q = k H \frac{N_f}{N_d}$।
- **समेकन:** $T_v = \frac{c_v t}{d^2}$; $\Delta H = \frac{C_c H_0}{1+e_0}\log_{10}\left(\frac{\sigma_0' + \Delta\sigma'}{\sigma_0'}\right)$।
- **Rankine दाब:** $K_a = \frac{1-\sin\phi}{1+\sin\phi}$, $K_p = \frac{1+\sin\phi}{1-\sin\phi}$; तनाव दरार गहराई $z_c = \frac{2c}{\gamma\sqrt{K_a}}$।
- **Terzaghi धारण क्षमता:** $q_u = s_c c N_c + \gamma D_f N_q + s_\gamma (0.5 \gamma B N_\gamma)$ (वर्गाकार: `1.3, 0.4`; वृत्ताकार: `1.3, 0.3`)। *जाल:* $q_{ns}$ निकालने से पहले हमेशा $q_{nu} = q_u - \gamma D_f$ घटाएं!
