# 09 — पेपर II सूत्र, `IRC` कोड, जल विज्ञान, पर्यावरण एवं त्रुटि-जाल बैंक

इस बैंक से पेपर II की प्रत्येक गणना, गुणांक और मानक सीमा की स्वतंत्र जांच करें।

## 1. निर्माण प्रबंधन (CPM / PERT)
- **PERT:** $t_e = \frac{t_o + 4 t_m + t_p}{6}$; $\sigma = \frac{t_p - t_o}{6}$; प्रसरण $\sigma^2 = \left(\frac{t_p - t_o}{6}\right)^2$; $\sigma_{\text{path}} = \sqrt{\sum \sigma_i^2}$ (*जाल:* $(T_s - T_e)$ को कभी $\sigma^2$ से न बांटें!)।
- **मानक सामान्य $Z$ एंकर:** $Z=0 \to 50.00\%$; $Z=0.5 \to 69.15\%$; $Z=1.0 \to 84.13\%$; $Z=1.5 \to 93.32\%$; $Z=1.645 \to 95.00\%$; $Z=2.0 \to 97.72\%$।

## 2. द्रव यांत्रिकी एवं खुला चैनल प्रवाह (OCF)
- **पाइप प्रवाह:** Darcy–Weisbach $h_f = \frac{f L V^2}{2 g D}$ ($f_{\text{Moody}} = 4 f'_{\text{Fanning}}$); Hardy Cross $\Delta Q = -\frac{\sum h_f}{2 \sum (h_f/Q)}$।
- **Manning सूत्र:** $V = \frac{1}{n} R^{2/3} S_0^{1/2}$ ($R = A/P$); सर्वोत्तम आयताकार: $b = 2y, R = y/2$।
- **क्रांतिक प्रवाह (आयताकार):** $Fr = \frac{V}{\sqrt{g y}}$ (*जाल:* हर में वर्गमूल!); $y_c = (q^2/g)^{1/3}$, $E_c = 1.5 y_c$।
- **हाइड्रोलिक जम्प:** $y_2 = \frac{y_1}{2}\left(\sqrt{1 + 8 Fr_1^2} - 1\right)$; $\Delta E = \frac{(y_2 - y_1)^3}{4 y_1 y_2}$; $P = \rho g Q \Delta E$ (`W`)।

## 3. जल विज्ञान एवं सिंचाई
- **अपवाह एवं $\phi$-index:** $R\text{ (cm)} = \frac{0.36 \sum Q_{\text{DRH}} \Delta t\text{ (h)}}{A\text{ (km}^2\text{)}}$; $\phi = \frac{P_{\text{eff}} - R}{t_{\text{eff}}}$।
- **Muskingum रूटिंग:** $C_0 = \frac{-Kx + 0.5\Delta t}{D}, C_1 = \frac{Kx + 0.5\Delta t}{D}, C_2 = \frac{K - Kx - 0.5\Delta t}{D}$, जहां $D = K - Kx + 0.5\Delta t$; स्थायित्व: $2Kx \le \Delta t \le 2K(1-x)$; जांच $C_0 + C_1 + C_2 = 1.0$।
- **सिंचाई:** $D\text{ (ha/cumec)} = \frac{8.64 B}{\Delta}$; Lacey: $f = 1.76\sqrt{d_{\text{mm}}}$, $P = 4.75\sqrt{Q}$, $S = \frac{f^{5/3}}{3340 Q^{1/6}}$।

## 4. पर्यावरण अभियांत्रिकी
- **BOD गतिकी:** $BOD_t = (DO_i - DO_t - \text{blank}) \times \text{DF}$; $BOD_t = L_0(1 - 10^{-k_D t})$ ($k_D = 0.1\text{ d}^{-1}$ `20°C` पर, **आधार 10**!) $\equiv L_0(1 - e^{-k_e t})$ ($k_e = 2.303 k_D = 0.23\text{ d}^{-1}$); तापमान: $k_T = k_{20}(1.047)^{T-20}$।
- **सक्रियित आपंक प्रक्रिया (ASP):** $F/M = \frac{Q S_0}{V X}$, SRT $\frac{1}{\theta_c} = Y\frac{Q(S_0-S)}{VX} - k_d$, पुनर्चक्रण $R = \frac{X}{X_r - X}$ (`SVI = 50–150 mL/g`)।

## 5. परिवहन (`IRC:73`, `IRC:37`, `IRC:58`) एवं सर्वेक्षण
- **दृष्टि दूरी (`IRC:73`):** $SSD = 0.278 V t + \frac{V^2}{254(f \pm s)}$ (`t=2.5 s`, $V$ `km/h` में); एकल-लेन दो-तरफ़ा $SSD_{\text{2-way}} = 2 \times SSD$।
- **सुपरएलीवेशन (`IRC:73`):** $e_{\text{design}} = \frac{V^2}{225 R}$ (सीमा `0.07` समतल/लहरदार, `0.10` पहाड़ी); घर्षण जांच $f = \frac{V^2}{127 R} - e_{\max} \le 0.15$।
- **सर्वेक्षण:** संयुक्त वक्रता+अपवर्तन $C = -0.0673 D^2$ (`m`, $D$ `km` में); Bowditch $\Delta L_i = -\sum L \frac{l_i}{\sum l}$, $\Delta D_i = -\sum D \frac{l_i}{\sum l}$, $e = \sqrt{(\sum L)^2 + (\sum D)^2}$, सापेक्ष परिशुद्धता $= 1 : \frac{\sum l}{e}$।
