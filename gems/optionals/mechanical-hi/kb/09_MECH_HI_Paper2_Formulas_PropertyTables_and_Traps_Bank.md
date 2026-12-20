# 09 — प्रश्नपत्र II सूत्र, गुणधर्म नियतांक एवं सामान्य त्रुटि-जाल बैंक

## मानक ऊष्मागतिक एवं द्रव नियतांक (SI)
- वायु: $R=0.287\text{ kJ/kg}\cdot\text{K}$, $c_p=1.005\text{ kJ/kg}\cdot\text{K}$, $c_v=0.718\text{ kJ/kg}\cdot\text{K}$, $\gamma=1.40$।
- जल: $c_p=4.187\text{ kJ/kg}\cdot\text{K}$, $\rho=1000\text{ kg/m}^3$।
- स्टीफन-बोल्ट्जमैन: $\sigma=5.67\times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$; $1\text{ TR}=3.5167\text{ kW}=211\text{ kJ/min}$।

## ऊष्मागतिकी, IC इंजन एवं शक्ति चक्र
1. **वायु-मानक चक्र:**
   - **ऑटो:** $\eta_{\text{Otto}}=1-\frac{1}{r^{\gamma-1}}$ ($r=V_1/V_2$)। *जाल:* `-` की जगह `+` लगाना या $\gamma-1$ घातांक छोड़ना।
   - **डीज़ल:** $\eta_{\text{Diesel}}=1-\frac{1}{r^{\gamma-1}}\left[\frac{\rho^\gamma-1}{\gamma(\rho-1)}\right]$ ($\rho=V_3/V_2>1$)। *जाल:* डीज़ल में ऑटो सूत्र लगाना या हर में $\gamma$ छोड़ना।
   - **द्वैत (Dual):** $\eta_{\text{Dual}}=1-\frac{1}{r^{\gamma-1}}\left[\frac{\alpha\rho^\gamma-1}{(\alpha-1)+\alpha\gamma(\rho-1)}\right]$ ($\alpha=P_3/P_2$)।
   - **आदर्श ब्रेटन:** $\eta_{\text{Brayton}}=1-\frac{1}{r_p^{(\gamma-1)/\gamma}}$; अधिकतम शुद्ध कार्य हेतु $r_{p,\text{opt}}=\left(\frac{T_3}{T_1}\right)^{\frac{\gamma}{2(\gamma-1)}}$।
   - **वास्तविक ब्रेटन:** $T_2=T_1+\frac{T_{2s}-T_1}{\eta_c}$ (वास्तविक > समएन्ट्रॉपिक); $T_4=T_3-\eta_t(T_3-T_{4s})$। *जाल:* $\eta_c$ से भाग देने के बजाय गुणा करना!
2. **रैंकिन चक्र एवं वाष्प नोजल:**
   - पंप कार्य $w_p=v_f(P_{\text{boiler}}-P_{\text{cond}})$ ($\text{m}^3/\text{kg}\times\text{kPa}=\text{kJ/kg}$)।
   - टरबाइन निर्गम शुष्कता अंश: $s_3=s_4=s_{f4}+x_4 s_{fg4}$; $h_4=h_{f4}+x_4 h_{fg4}$; $\text{SSC}=\frac{3600}{w_{\text{net}}}\text{ kg/kWh}$।
   - नोजल चोकिंग: $\frac{P^*}{P_0}=\left(\frac{2}{n+1}\right)^{\frac{n}{n-1}}$ (वायु $\gamma=1.4$: $0.5283$; अतितापित वाष्प $n=1.3$: $0.5457$; शुष्क संतृप्त वाष्प $n=1.135$: $0.577$)।

## द्रव यांत्रिकी एवं ऊष्मा अंतरण
1. **पाइप प्रवाह:**
   - $Re=\frac{\rho VD}{\mu}=\frac{VD}{\nu}$ (स्तरीय पाइप $Re<2000$: $f=64/Re$; प्रक्षुब्ध डार्सी-वाइस्बाख $h_f=f\frac{L}{D}\frac{V^2}{2g}$)। *जाल:* फैनिंग $C_f=16/Re$ व डार्सी $f=4C_f=64/Re$ में भ्रम!
   - हेगेन-प्वॉज्यू दाब पतन: $\Delta P=\frac{32\mu LV}{D^2}=\frac{128\mu LQ}{\pi D^4}$।
2. **ऊष्मा अंतरण:**
   - **चालन:** स्लैब $R=\frac{L}{kA}$; खोखला बेलन $R=\frac{\ln(r_2/r_1)}{2\pi kL}$; गोला $R=\frac{r_2-r_1}{4\pi kr_1r_2}$; क्रांतिक त्रिज्या $r_c=\frac{k}{h}$ (बेलन), $\frac{2k}{h}$ (गोला)।
   - **फिन (विद्युतरोधी सिरा):** $Q=\sqrt{hPkA_c}\,\theta_0\tanh(mL)$, $m=\sqrt{\frac{hP}{kA_c}}$।
   - **अस्थायी:** $Bi=\frac{hL_c}{k}<0.1$ ($L_c=V/A_s$) -> $\frac{T-T_\infty}{T_i-T_\infty}=\exp\left(-\frac{hA_s}{\rho Vc}t\right)$।
   - **ऊष्मा विनिमयित्र:** $\Delta T_{\text{lm}}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$; संतुलित प्रतिप्रवाह ($C_h=C_c$) हेतु $\Delta T_{\text{lm}}=\Delta T_1$, $\varepsilon=\frac{NTU}{1+NTU}$।

## RAC एवं साइक्रोमेट्री
- **VCRS:** $COP_R=\frac{h_1-h_4}{h_2-h_1}$ ($h_4=h_3$); $COP_{\text{HP}}=COP_R+1$; कार्नो $COP_R=\frac{T_L}{T_H-T_L}$ (`K` में!)।
- **साइक्रोमेट्री:** $\omega=0.622\frac{p_v}{P-p_v}$; $\phi=\frac{p_v}{p_{vs}}$; $h=1.005\,t+\omega(2500+1.88\,t)\text{ kJ/kg d.a.}$
