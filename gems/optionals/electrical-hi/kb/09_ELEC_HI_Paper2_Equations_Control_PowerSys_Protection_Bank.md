# 09 — प्रश्नपत्र II सत्यापित समीकरण, नियंत्रण, पावर सिस्टम एवं संरक्षण बैंक

## 1. नियंत्रण प्रणालियाँ
- **द्वितीय-क्रम मानक रूप:** $T(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$; $t_p=\frac{\pi}{\omega_n\sqrt{1-\zeta^2}}$; $\%M_p=100e^{-\pi\zeta/\sqrt{1-\zeta^2}}$; $t_s(2\%)\approx\frac{4}{\zeta\omega_n}$।
- **स्थैतिक त्रुटि नियतांक:** $K_p=\lim_{s\to 0}GH$, $K_v=\lim_{s\to 0}sGH$, $K_a=\lim_{s\to 0}s^2GH$।
- **रूट लोकस:** ब्रेकअवे $dK/ds=0$; केंद्रक $\sigma_a=\frac{\sum p_i-\sum z_j}{n-m}$, कोण $\theta_k=\frac{(2k+1)180^\circ}{n-m}$।
- **बोड व नाइक्विस्ट:** $\text{GM}=-20\log_{10}|GH(j\omega_{pc})|$; $\text{PM}=180^\circ+\angle GH(j\omega_{gc})$। स्थिर न्यूनतम-कला: $\text{GM}>0\text{ dB}, \text{PM}>0^\circ, \omega_{gc}<\omega_{pc}$। नाइक्विस्ट: $N_{CW}=Z-P$।
- **अवस्था-अंतरिक्ष:** नियंत्रणीयता $\mathcal{C}=[B\;AB\;\dots\;A^{n-1}B]$, प्रेक्षणीयता $\mathcal{O}=[C^T\;A^TC^T\;\dots\;(A^T)^{n-1}C^T]^T$ (पूर्ण रैंक $n$)।

## 2. मापन एवं ब्रिज
- **दो-वाटमीटर विधि:** $P=W_1+W_2$, $Q=\sqrt{3}(W_1-W_2)$, $\tan\phi=\sqrt{3}\frac{W_1-W_2}{W_1+W_2}$। $\text{pf}=0.5$ पर $W_2=0$।
- **AC ब्रिज:** मैक्सवेल-वीन $R_1=\frac{R_2R_3}{R_4}, L_1=R_2R_3C_4, Q=\frac{\omega L_1}{R_1}=\frac{2\pi fL_1}{R_1}$; हे $L_1=\frac{R_2R_3C_4}{1+\omega^2C_4^2R_4^2}$ ($Q>10$); शेरिंग $C_1=C_2\frac{R_4}{R_3}, \tan\delta=\omega C_4R_4$।

## 3. पावर सिस्टम एवं संरक्षण
- **प्रति-इकाई आधार परिवर्तन:** $Z_{pu,new}=Z_{pu,old}\left(\frac{S_{B,new}}{S_{B,old}}\right)\left(\frac{V_{B,old}}{V_{B,new}}\right)^2$।
- **दोष धाराएं ($V_f=1.0\angle 0^\circ\text{ pu}, Z_f=0$):**
  - 3-फेज: $I_f=1.0/Z_1$।
  - SLG: $I_{a1}=I_{a2}=I_{a0}=\frac{1.0}{Z_1+Z_2+Z_0}, I_f=3I_{a1}$।
  - LL: $I_{a1}=-I_{a2}=\frac{1.0}{Z_1+Z_2}, I_{a0}=0, |I_f|=\sqrt{3}|I_{a1}|$।
  - LLG: $I_{a1}=\frac{1.0}{Z_1+(Z_2\parallel Z_0)}, I_f=-3I_{a0}$।
- **स्विंग एवं समान-क्षेत्रफल कसौटी:** $\frac{H}{\pi f}\frac{d^2\delta}{dt^2}=P_m-P_{max}\sin\delta$। शून्य स्थानांतरण ($P_{max1}=0$) हेतु: $\cos\delta_{cr}=\frac{P_m(\delta_{max}-\delta_0)+P_{max2}\cos\delta_{max}}{P_{max2}}$।
- **संरक्षण एवं CB:** $\text{PSM}=\frac{I_{fault,sec}}{I_{relay,rated}\times\text{PS}}$; IDMT $t=\frac{0.14\times\text{TMS}}{\text{PSM}^{0.02}-1}$; क्रांतिक प्रतिरोध $R_c=\frac{1}{2}\sqrt{L/C}$।

## 4. डिजिटल संचार एवं कोडिंग
- **PCM:** $\text{SQNR}_{sin}=1.76+6.02n\text{ dB}$, $R_b=nf_s$। DM ढलान-अधिभार से बचाव: $\Delta f_s\ge 2\pi f_m A_m$।
- **BER:** BPSK/QPSK $P_b=Q(\sqrt{2E_b/N_0})$; BFSK $Q(\sqrt{E_b/N_0})$।
- **शैनन क्षमता:** $C=B\log_2(1+S/N)\text{ bps}$; शैनन सीमा $-1.59\text{ dB}$।
- **रैखिक ब्लॉक कोड $(n,k)$:** $HG^T=0$, सिंड्रोम $S=rH^T=eH^T$। पहचान $d_{min}-1$, सुधार $t=\lfloor(d_{min}-1)/2\rfloor$।
