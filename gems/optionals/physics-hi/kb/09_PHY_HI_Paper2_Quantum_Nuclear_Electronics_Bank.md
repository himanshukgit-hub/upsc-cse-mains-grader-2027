# 09 — प्रश्नपत्र II क्वांटम, नाभिकीय, ठोस अवस्था एवं इलेक्ट्रॉनिकी बैंक

इस बैंक से पेपर II की व्युत्पत्तियों, क्वांटम संख्याओं, नाभिकीय Q-मानों और परिपथ गणनाओं का स्वतंत्र सत्यापन करें।

## मौलिक नियतांक
- $\hbar = 1.0546 \times 10^{-34}\text{ J}\cdot\text{s}$, $e = 1.6022 \times 10^{-19}\text{ C}$, $m_e = 9.1094 \times 10^{-31}\text{ kg} = 0.511\text{ MeV}/c^2$, $m_p = 938.27\text{ MeV}/c^2$, $1\text{ u} = 931.494\text{ MeV}/c^2$।
- बोर त्रिज्या $a_0 = 0.529\text{ \AA}$, हाइड्रोजन मूल अवस्था $E_1 = -13.6\text{ eV}$, बोर मैग्नेटॉन $\mu_B = \frac{e\hbar}{2m_e} = 5.788 \times 10^{-5}\text{ eV/T}$।

## क्वांटम यांत्रिकी
- **1D अनंत कूप ($0 < x < a$):** $\psi_n(x) = \sqrt{\frac{2}{a}}\sin\left(\frac{n\pi x}{a}\right)$, $E_n = \frac{n^2\pi^2\hbar^2}{2ma^2}$ ($n=1,2,\dots$)।
- **1D आवर्त दोलक:** $E_n = \left(n + \frac{1}{2}\right)\hbar\omega$ ($n=0,1,\dots$); $a|n\rangle = \sqrt{n}|n-1\rangle$, $a^\dagger|n\rangle = \sqrt{n+1}|n+1\rangle$; विरियल $\langle T\rangle = \langle V\rangle = \frac{1}{2}E_n$।
- **प्राचीर सुरंगन ($E < V_0$, चौड़ाई $a$):** $T \approx \frac{16 E(V_0 - E)}{V_0^2} e^{-2\kappa a}$ ($\kappa a \gg 1$), $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$।
- **हाइड्रोजन परमाणु:** $E_n = -\frac{13.6\text{ eV}}{n^2}$, $l = 0, \dots, n-1$, $m_l = -l, \dots, +l$; अपभ्रष्टता $n^2$ (कक्षीय), $2n^2$ (प्रचक्रण सहित)।
- **कोणीय संवेग एवं प्रचक्रण:** $[L_x, L_y] = i\hbar L_z$, $L^2|l,m\rangle = l(l+1)\hbar^2|l,m\rangle$, $L_\pm|l,m\rangle = \hbar\sqrt{l(l+1)-m(m\pm 1)}|l,m\pm 1\rangle$।
- **क्षोभ सिद्धांत:** $E_n^{(1)} = \langle n^{(0)}|H'|n^{(0)}\rangle$, $E_n^{(2)} = \sum_{m\neq n} \frac{|\langle m^{(0)}|H'|n^{(0)}\rangle|^2}{E_n^{(0)} - E_m^{(0)}}$। (*जाल:* मूल-अवस्था द्वितीय-कोटि विस्थापन सदैव ऋणात्मक होता है!)

## परमाण्विक एवं आण्विक भौतिकी
- **लांडे $g$-गुणांक:** $g_J = 1 + \frac{J(J+1) + S(S+1) - L(L+1)}{2J(J+1)}$ ($g_L = 1$, $g_S = 2$)।
- **दृढ़ घूर्णक:** $E_J = h c B J(J+1)$, $B = \frac{h}{8\pi^2 I c}$ ($\text{cm}^{-1}$), शुद्ध घूर्णन रेखाएं $\tilde{\nu} = 2B(J+1)$ (समान अंतराल $2B$!)।
- **रमन प्रकीर्णन:** शुद्ध घूर्णन $\Delta J = \pm 2 \implies \Delta\tilde{\nu} = \pm B(4J + 6)$ (रेले रेखा से प्रथम स्टोक्स/प्रति-स्टोक्स विस्थापन $6B$!)।

## नाभिकीय एवं कण भौतिकी
- **SEMF (वाइज़ेकर):** $B(A,Z) = a_v A - a_s A^{2/3} - a_c \frac{Z(Z-1)}{A^{1/3}} - a_a \frac{(A-2Z)^2}{A} + \delta(A,Z)$ ($+\delta$ सम-सम, $0$ विषम-$A$, $-\delta$ विषम-विषम)।
- **बीटा क्षय (नियत $A$):** $\beta^-$ संभव यदि $M_{\text{atom}}(A,Z) > M_{\text{atom}}(A,Z+1)$; $\beta^+$ संभव केवल यदि $M_{\text{atom}}(A,Z) > M_{\text{atom}}(A,Z-1) + 2m_e$ ($1.022\text{ MeV}$ देहली!); इलेक्ट्रॉन प्रग्रहण हेतु केवल $M_{\text{atom}}(A,Z) > M_{\text{atom}}(A,Z-1)$।
- **कोश मॉडल जादुई संख्याएं:** `2, 8, 20, 28, 50, 82, 126` (प्रबल प्रतिलोमित प्रचक्रण-कक्षा युग्मन आवश्यक!)।
- **क्वार्क:** $u (+2/3, B=1/3, S=0)$, $d (-1/3, B=1/3, S=0)$, $s (-1/3, B=1/3, S=-1)$; गेल-मान–निशिजिमा $Q = I_3 + \frac{B+S}{2}$।

## ठोस अवस्था भौतिकी एवं इलेक्ट्रॉनिकी
- **ब्रैग एवं व्युत्क्रम:** $2d_{hkl}\sin\theta = n\lambda$; घनीय $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$। BCC अनुमत: $h+k+l$ सम; FCC अनुमत: $h,k,l$ सभी सम या सभी विषम; हीरा: FCC + $h+k+l = 4m$ (यदि सभी सम)।
- **डिबाई $T^3$ नियम ($T \ll \Theta_D$):** $C_V = \frac{12\pi^4}{5} N k_B \left(\frac{T}{\Theta_D}\right)^3$।
- **नैज अर्धचालक:** $n_i^2 = n p = N_c N_v e^{-E_g/(k_B T)}$, $E_F = \frac{E_c + E_v}{2} + \frac{3}{4}k_B T \ln(m_h^*/m_e^*)$।
- **BJT एवं Op-Amp:** $I_C = \beta I_B + (\beta+1)I_{CBO}$; $\alpha = \frac{\beta}{\beta+1}$; स्थायित्व $S = \frac{\partial I_C}{\partial I_{CBO}} = \frac{1+\beta}{1 + \beta R_E/(R_E + R_{TH})}$।
  - प्रतिलोमी Op-Amp: $A_v = -R_f / R_1$; अप्रतिलोमी: $A_v = 1 + R_f / R_1$।
- **बूलीय नियम:** डी मॉर्गन $\overline{A\cdot B} = \bar{A} + \bar{B}$, $\overline{A+B} = \bar{A}\cdot\bar{B}$; सर्वसम्मति $AB + \bar{A}C + BC = AB + \bar{A}C$।
