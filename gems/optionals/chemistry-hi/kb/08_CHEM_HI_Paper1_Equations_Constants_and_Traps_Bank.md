# 08 — प्रश्नपत्र I समीकरण, स्थिरांक एवं सामान्य त्रुटि बैंक

## मानक भौतिक स्थिरांक
- $R = 8.314\,\text{J K}^{-1}\text{mol}^{-1} = 0.08206\,\text{L atm K}^{-1}\text{mol}^{-1}$
- $F = 96485\,\text{C mol}^{-1}$ ($\approx 96500\,\text{C mol}^{-1}$)
- $h = 6.626 \times 10^{-34}\,\text{J s}$, $\hbar = h/(2\pi)$, $c = 2.998 \times 10^{8}\,\text{m s}^{-1}$
- $m_e = 9.109 \times 10^{-31}\,\text{kg}$, $1\,\text{eV} = 1.602 \times 10^{-19}\,\text{J}$
- $1\,\text{L atm} = 101.325\,\text{J}$, $\frac{2.303 RT}{F}\,(298\,\text{K}) = 0.05916\,\text{V}$

## प्रमुख समीकरण एवं सत्यापित मान
| विषय | सही सूत्र / मान | सामान्य त्रुटि (Trap) |
| :--- | :--- | :--- |
| **गिब्स ऊर्जा** | $\Delta G = \Delta H - T\Delta S$; $\Delta G^\circ = -nFE^\circ = -RT\ln K$ | `+TΔS` या `+nFE°` लिखना (Tier 1 घातक!) |
| **क्लॉसियस-क्लैपेरॉन** | $\ln\frac{P_2}{P_1} = -\frac{\Delta H_{\text{vap}}}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)$ | $\Delta H$ को $\text{kJ}$ में रखकर $R=8.314$ से भाग देना (`10^3` त्रुटि!) |
| **नेर्न्स्ट समीकरण** | $E_{\text{cell}} = E^\circ - \frac{0.0591}{n}\log_{10}Q$ | `+` चिह्न लगाना या $n=2$ छोड़ना |
| **हेंडरसन बफर** | $\text{pH} = \text{p}K_a + \log_{10}\frac{[\text{Salt}]}{[\text{Acid}]}$ | अनुपात उलटना (`[Acid]/[Salt]` → `5.04` बजाय `4.44`) |
| **द्वितीय कोटि गतिकी** | $\frac{1}{[A]} - \frac{1}{[A]_0} = kt$; $t_{1/2} = \frac{1}{k[A]_0}$ | प्रथम कोटि का $\frac{0.693}{k}$ लगा देना |
| **माइकलिस-मेंटन** | $v = \frac{V_{\max}[S]}{K_M + [S]}$, $K_M = \frac{k_{-1}+k_2}{k_1}$ | $k_{\text{cat}}$ और $k_{\text{cat}}/K_M$ के मात्रक बदलना |
| **1D बॉक्स क्वांटम** | $\psi_n = \sqrt{\frac{2}{L}}\sin\frac{n\pi x}{L}$; $E_n = \frac{n^2h^2}{8mL^2}$ | $n=0$ को मान्य मान लेना या $\sqrt{2/L}$ प्रमाण छोड़ना |
| **ब्रैग समीकरण** | $n\lambda = 2d\sin\theta$; घनीय $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$ | $2$ गुणांक भूलना या $d_{111}$ को सीधे $a$ लिखना |

## अकार्बनिक संदर्भ (CFT व 18e)
- **$\text{Fe}^{2+}$ ($d^6$) LS $[\text{Fe(CN)}_6]^{4-}$:** $t_{2g}^6 e_g^0$, $\text{CFSE} = -2.4\Delta_o + 2P$, $n=0$, $\mu_{\text{eff}} = 0\,\text{BM}$, कोई JT नहीं।
- **$\text{Fe}^{2+}$ ($d^6$) HS $[\text{Fe(H}_2\text{O)}_6]^{2+}$:** $t_{2g}^4 e_g^2$, $\text{CFSE} = -0.4\Delta_o$, $n=4$, $\mu_{\text{eff}} = 4.90\,\text{BM}$, दुर्बल JT ($t_{2g}$ असमान)।
- **$\text{Cu}^{2+}$ ($d^9$) $[\text{Cu(H}_2\text{O)}_6]^{2+}$:** $t_{2g}^6 e_g^3$, $\text{CFSE} = -0.6\Delta_o$, $n=1$, $\mu_{\text{eff}} = 1.73\,\text{BM}$, प्रबल JT (`z-out` अक्षीय विस्तार)।
- **सामान्य संख्यात्मक सत्यापन:**
  - $2\,\text{mol}$ आदर्श गैस $10\to 20\,\text{L}$, $300\,\text{K}$: $\Delta S_{\text{sys}} = +11.53\,\text{J K}^{-1}$, $\Delta G = -3.46\,\text{kJ}$, अनुत्क्रमणीय ($P_{\text{ext}}=1\,\text{atm}$) $\Delta S_{\text{surr}} = -3.38\,\text{J K}^{-1}$, $\Delta S_{\text{univ}} = +8.15\,\text{J K}^{-1}$।
  - जल वाष्प दाब ($363.15\,\text{K}$, $\Delta H_{\text{vap}} = 40.66\,\text{kJ mol}^{-1}$): **`70.62–70.63 kPa`**।
  - FCC Cu ($\lambda=1.54\,\text{Å}, \theta=21.65^\circ$): $d_{111} = 2.09\,\text{Å}$, $a = 2.09\sqrt{3} = \mathbf{3.615\,\text{Å}}$।
