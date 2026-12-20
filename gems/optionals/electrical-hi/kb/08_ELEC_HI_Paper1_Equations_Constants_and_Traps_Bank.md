# 08 — प्रश्नपत्र I सत्यापित समीकरण, नियतांक एवं त्रुटि-जाल बैंक

## 1. परिपथ एवं द्वि-पोर्ट नेटवर्क
- **अनुनाद (श्रेणी RLC):** $\omega_0=1/\sqrt{LC}$, $Q_0=\frac{1}{R}\sqrt{\frac{L}{C}}$, $\text{BW}=\omega_0/Q_0=R/L\text{ rad/s}$।
- **अधिकतम शक्ति स्थानांतरण:** DC: $R_L=R_{th}$, $P_{max}=V_{th}^2/(4R_{th})$। AC ($R_L, X_L$ दोनों चर): $Z_L=Z_{th}^*$।
- **द्वि-पोर्ट पैरामीटर:** पारस्परिकता: $Z_{12}=Z_{21}, Y_{12}=Y_{21}, h_{12}=-h_{21}, AD-BC=1$। सममिति: $Z_{11}=Z_{22}, Y_{11}=Y_{22}, A=D, \Delta h=1$।
- **सावधानी:** $R_{th}/Z_{th}$ गणना में **आश्रित (dependent) स्रोत** कभी न हटाएँ; परीक्षण स्रोत $V_t/I_t$ लगाएं।

## 2. संकेत एवं प्रणालियाँ
- **Laplace:** $\mathcal{L}\{f''(t)\}=s^2F(s)-sf(0^-)-f'(0^-)$। अंतिम मान प्रमेय केवल तभी वैध जब $sF(s)$ के सभी ध्रुव $\text{Re}(s)<0$ में हों।
- **Z-Transform:** कारणात्मक LTI स्थिरता हेतु सभी ध्रुव $|z|<1$ के भीतर; ROC में इकाई वृत्त $|z|=1$ शामिल।
- **प्रतिचयन (Sampling):** $f_s \ge 2f_{max}$ (नाइक्विस्ट दर)।

## 3. विद्युतचुंबकीय सिद्धांत एवं संचरण लाइनें
- **संचरण नियतांक:** $\gamma=\alpha+j\beta=\sqrt{(R+j\omega L)(G+j\omega C)}$; हानिरहित: $\beta=\omega\sqrt{LC}, Z_0=\sqrt{L/C}$।
- **त्वचा गहराई (सुचालक $\sigma\gg\omega\varepsilon$):** $\delta=1/\sqrt{\pi f\mu\sigma}$।
- **परावर्तन व VSWR:** $\Gamma_L=\frac{Z_L-Z_0}{Z_L+Z_0}$, $\text{VSWR}=\frac{1+|\Gamma_L|}{1-|\Gamma_L|}$। चौथाई-तरंग ($l=\lambda/4$): $Z_{in}=Z_0^2/Z_L$।

## 4. एनालॉग एवं डिजिटल इलेक्ट्रॉनिक्स
- **BJT / MOSFET:** $I_C=\beta I_B, g_m=I_C/V_T$ ($V_T\approx 25\text{–}26\text{ mV}$); MOSFET संतृप्ति: $I_D=\frac{1}{2}\mu_n C_{ox}\frac{W}{L}(V_{GS}-V_{th})^2$।
- **Op-Amp एवं दोलित्र:** RC फेज-शिफ्ट (3-चरणीय): $f_0=\frac{1}{2\pi RC\sqrt{6}}, |A_v|\ge 29$; वीन ब्रिज: $f_0=\frac{1}{2\pi RC}, R_f/R_1\ge 2$।
- **555 अस्थिर (Astable):** $f=\frac{1.44}{(R_A+2R_B)C}$।
- **ADC:** $N$-बिट Flash में $2^N-1$ कम्पेरेटर; विभेदन $=V_{ref}/2^N$।

## 5. विद्युत मशीनें
- **ट्रांसफॉर्मर:** अधिकतम दक्षता जब $x^2 P_{cu,fl}=P_i \implies x=\sqrt{P_i/P_{cu,fl}}$। विनियमन $\approx \frac{I_2(R_{eq2}\cos\phi\pm X_{eq2}\sin\phi)}{V_2}$ ($+$ पश्चगामी, $-$ अग्रगामी)।
- **3-फेज प्रेरण मोटर:** $N_s=\frac{120f}{P}$, $s=\frac{N_s-N_r}{N_s}$, $P_{ag}:P_{cu,r}:P_{mech}=1:s:(1-s)$, $T_{sh}=\frac{P_{mech}}{\omega_r}=\frac{P_{ag}}{\omega_s}$।
- **तुल्यकालिक मशीन:** बेलनाकार $P=\frac{E_f V_t}{X_s}\sin\delta$; सैलिएंट $P=\frac{E_f V_t}{X_d}\sin\delta+\frac{V_t^2}{2}\left(\frac{1}{X_q}-\frac{1}{X_d}\right)\sin 2\delta$।

## 6. पावर इलेक्ट्रॉनिक्स एवं एनालॉग संचार
- **1-फेज नियंत्रित दिष्टकारी ($RL$, CCM):** अर्ध-नियंत्रित $V_0=\frac{V_m}{\pi}(1+\cos\alpha)$; पूर्ण-नियंत्रित $V_0=\frac{2V_m}{\pi}\cos\alpha$।
- **DC-DC चॉपर (CCM):** Buck $V_o=DV_s$; Boost $V_o=\frac{V_s}{1-D}$; Buck-Boost $V_o=-\frac{D}{1-D}V_s$।
- **VSI इन्वर्टर:** 1-फेज पूर्ण-ब्रिज $V_1=\frac{4V_s}{\pi\sqrt{2}}\approx 0.90V_s$; 3-फेज $180^\circ$ मोड $V_{L1}=\frac{\sqrt{6}}{\pi}V_s\approx 0.78V_s$।
- **AM / FM:** $P_{AM}=P_c(1+\mu^2/2)$, $\text{BW}_{AM}=2f_m$; $\text{BW}_{FM}=2(\beta+1)f_m$।
