# 08 — प्रश्नपत्र I सूत्र, नियतांक एवं सामान्य त्रुटि-जाल बैंक

## यांत्रिकी, SOM एवं अभियांत्रिकी पदार्थ
1. **मुख्य प्रतिबल एवं मोर वृत्त:**
   - $\sigma_{1,2}=\frac{\sigma_x+\sigma_y}{2}\pm\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}$; $\tau_{\max}=\frac{\sigma_1-\sigma_2}{2}=R$; $\tan 2\theta_p=\frac{2\tau_{xy}}{\sigma_x-\sigma_y}$।
   - *जाल:* औसत पद में $\sigma_x-\sigma_y$ रखना, $2\tau_{xy}$ में `2` छोड़ना, या द्विअक्षीय समतल प्रतिबल ($\sigma_3=0$) में $\tau_{\max,\text{abs}}$ भूलना।
2. **धरन, शाफ्ट एवं पतले दाब पात्र:**
   - बंकन $\frac{M}{I}=\frac{\sigma}{y}=\frac{E}{R}$; मरोड़ $\frac{T}{J}=\frac{\tau}{r}=\frac{G\theta}{L}$ ($J=\frac{\pi d^4}{32}, I=\frac{\pi d^4}{64}, Z_p=2Z$)।
   - समतुल्य आघूर्ण (Tresca): $T_e=\sqrt{M^2+T^2}$; $M_e=\frac{1}{2}(M+\sqrt{M^2+T^2})$। Von Mises: $\sigma_{vm}=\sqrt{\sigma^2+3\tau^2}$।
   - पतला बेलन ($t/d<1/20$): $\sigma_h=\frac{pd}{2t}$, $\sigma_l=\frac{pd}{4t}$; पतला गोला: $\sigma=\frac{pd}{4t}$।
3. **$\text{Fe}\text{–}\text{Fe}_3\text{C}$ प्रावस्था आरेख मुख्य बिंदु:**
   - यूटैक्टॉइड ($727^\circ\text{C}, 0.77\text{–}0.8\%\text{ C}$): $\gamma\rightarrow\alpha+\text{Fe}_3\text{C}$ (पर्लाइट)।
   - यूटैक्टिक ($1147^\circ\text{C}, 4.3\%\text{ C}$): $L\rightarrow\gamma+\text{Fe}_3\text{C}$ (लेडेब्यूराइट)।
   - पेरिटेक्टिक ($1495^\circ\text{C}, 0.17\%\text{ C}$): $\delta+L\rightarrow\gamma$।

## मशीन सिद्धांत एवं कंपन (TOM & Vibrations)
1. **कोरिओलिस त्वरण:** $a_c=2\omega v$ ($\omega$ की दिशा में $v$ को $90^\circ$ घुमाने पर)। *जाल:* गुणांक `2` छोड़ना या विपरीत घुमाना।
2. **फ्लाईव्हील:** $\Delta E=I\omega^2 C_s=\frac{\pi^2}{900}IN^2 C_s$, जहां $C_s=\frac{\omega_{\max}-\omega_{\min}}{\omega_{\text{mean}}}$।
3. **कंपन (1-DOF):**
   - स्वाभाविक आवृत्ति: $\omega_n=\sqrt{k/m}\text{ rad/s}$, $f_n=\frac{1}{2\pi}\sqrt{k/m}\text{ Hz}$।
   - अवमंदन अनुपात: $\zeta=\frac{c}{c_c}=\frac{c}{2\sqrt{km}}$; अवमंदित आवृत्ति $\omega_d=\omega_n\sqrt{1-\zeta^2}$; लघुगणकीय ह्रास $\delta=\frac{2\pi\zeta}{\sqrt{1-\zeta^2}}$।
   - पारगम्यता: $TR=\frac{\sqrt{1+(2\zeta r)^2}}{\sqrt{(1-r^2)^2+(2\zeta r)^2}}$ ($r=\omega/\omega_n$)। पृथक्करण शर्त: $r>\sqrt{2}$ ($TR<1$)।

## विनिर्माण विज्ञान एवं IE/OR
1. **मर्चेंट लंबकोणीय कर्तन:**
   - चिप मोटाई अनुपात $r=\frac{t}{t_c}=\frac{\sin\phi}{\cos(\phi-\alpha)}$; $\tan\phi=\frac{r\cos\alpha}{1-r\sin\alpha}$ (नोट: $t_c>t$ अतः $r<1$!)।
   - घर्षण: $\tan\beta=\mu=\frac{F_t+F_c\tan\alpha}{F_c-F_t\tan\alpha}$; कर्तन बल $F_s=F_c\cos\phi-F_t\sin\phi$; अभिलंब बल $F_n=F_c\sin\phi+F_t\cos\phi$।
   - मर्चेंट कोण संबंध: $2\phi+\beta-\alpha=90^\circ$ (Lee-Shaffer: $\phi+\beta-\alpha=45^\circ$)।
2. **टेलर औजार आयु एवं गिल्बर्ट अर्थशास्त्र:**
   - $VT^n=C$; न्यूनतम लागत आयु $T_{\text{opt}}=(\frac{1}{n}-1)(t_c+\frac{C_t}{C_o})$; अधिकतम उत्पादन $T_{\text{prod}}=(\frac{1}{n}-1)t_c$।
3. **ढलाई:** श्वोरिनोव घनीभवन समय $t_s=C_m(V/A)^2$; राइजर मापांक $M_{\text{riser}}\ge 1.2M_{\text{casting}}$।
4. **इन्वेंटरी (EOQ/EPQ) एवं पंक्ति सिद्धांत ($M/M/1$):**
   - $EOQ=\sqrt{\frac{2DC_o}{C_h}}$; $EPQ=\sqrt{\frac{2DC_o}{C_h(1-D/P)}}$ ($P>D$)। *जाल:* `2` को हर में रखना ($\sqrt{DS/2H}$) या मासिक $D$ के साथ वार्षिक $C_h$ मिलाना।
   - $M/M/1$: $\rho=\lambda/\mu<1$; $L_s=\frac{\rho}{1-\rho}$, $L_q=\frac{\rho^2}{1-\rho}$, $W_s=\frac{1}{\mu-\lambda}$, $W_q=\frac{\rho}{\mu-\lambda}$, $P_0=1-\rho$।
