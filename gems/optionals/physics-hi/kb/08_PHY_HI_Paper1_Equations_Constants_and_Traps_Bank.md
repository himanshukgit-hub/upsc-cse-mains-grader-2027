# 08 — प्रश्नपत्र I समीकरण, नियतांक एवं त्रुटि-जाल बैंक

अभ्यर्थी की व्युत्पत्तियों, चिह्नों और आंकिक मानों को इन सटीक पेपर I समीकरणों से स्वतंत्र रूप से सत्यापित करें।

## प्रमुख मौलिक नियतांक (SI)
- $c = 2.9979 \times 10^8\text{ m/s}$, $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $Z_0 = \sqrt{\mu_0/\varepsilon_0} \approx 376.7\ \Omega$।
- $k_B = 1.3806 \times 10^{-23}\text{ J/K}$, $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$, $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $\sigma = 5.670 \times 10^{-8}\text{ W/(m}^2\text{K}^4)$।

## चिरसम्मत यांत्रिकी एवं विशेष आपेक्षिकता
- **यूलर-लैग्रांज:** $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$, $L = T - V$; **हैमिल्टोनियन:** $H = \sum p_i \dot{q}_i - L$, $\dot{q}_i = \frac{\partial H}{\partial p_i}$, $\dot{p}_i = -\frac{\partial H}{\partial q_i}$।
- **घूर्णी निर्देश तंत्र:** $\mathbf{a}_{\text{eff}} = \mathbf{a}_{\text{inertial}} - 2(\boldsymbol{\omega}\times\mathbf{v}') - \boldsymbol{\omega}\times(\boldsymbol{\omega}\times\mathbf{r}') - \dot{\boldsymbol{\omega}}\times\mathbf{r}'$। (*जाल:* कोरिओलिस चिह्न $-2(\boldsymbol{\omega}\times\mathbf{v}')$ होता है!)
- **लॉरेंट्ज़ रूपांतरण ($S'$ $+x$ दिशा में $v$ वेग से):**
  $x' = \gamma(x - vt)$, $t' = \gamma(t - vx/c^2)$, $\gamma = (1 - \beta^2)^{-1/2}$, $\beta = v/c$।
  - वेग संयोजन: $u_x = \frac{u_x' + v}{1 + u_x' v/c^2}$।
  - आपेक्षिक डॉपलर (निकट आते हुए): $\nu = \nu_0 \sqrt{\frac{1+\beta}{1-\beta}}$; अनुप्रस्थ: $\nu = \nu_0 \sqrt{1-\beta^2}$।
  - चतुर्विम-संवेग: $E = \gamma m_0 c^2$, $p = \gamma m_0 v$, $E^2 = p^2 c^2 + m_0^2 c^4$।

## तरंगें एवं प्रकाशिकी
- **पतली फिल्म (परावर्तित):** $\Delta = 2\mu t\cos r \pm \lambda/2$ (सघन माध्यम से परावर्तन पर स्टोक्स $\pi$ कलांतर!)। संपोषी: $2\mu t\cos r = (2n+1)\lambda/2$।
- **न्यूटन वलय (परावर्तित):** अदीप्त वलय $r_n^2 = n R \lambda$ ($t=0$ पर केंद्रीय धब्बा अदीप्त)।
- **फ्रॉनहोफर विवर्तन:** एकल स्लिट $I = I_0 \left(\frac{\sin\alpha}{\alpha}\right)^2$, $\alpha = \frac{\pi a\sin\theta}{\lambda}$ (निम्निष्ठ $a\sin\theta = m\lambda$, $m\neq 0$)। ग्रेटिंग: $(a+b)\sin\theta = n\lambda$, विभेदन क्षमता $R = \frac{\lambda}{\Delta\lambda} = nN$। लुप्त कोटियां जब $\frac{a+b}{a} = \frac{n}{m}$।
- **आइंस्टीन गुणांक:** $\frac{A_{21}}{B_{21}} = \frac{8\pi h \nu^3}{c^3}$ (प्रति आवृत्ति $\nu$; प्रति $\lambda$ होने पर $\frac{8\pi h c}{\lambda^5}$!)।

## विद्युत, चुंबकत्व एवं EM तरंगें
- **मैक्सवेल समीकरण (SI):** $\nabla\cdot\mathbf{D} = \rho_f$, $\nabla\cdot\mathbf{B} = 0$, $\nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$, $\nabla\times\mathbf{H} = \mathbf{J}_f + \frac{\partial \mathbf{D}}{\partial t}$।
- **परिसीमा शर्तें:** $D_{1\perp} - D_{2\perp} = \sigma_f$, $E_{1\parallel} = E_{2\parallel}$, $B_{1\perp} = B_{2\perp}$, $H_{1\parallel} - H_{2\parallel} = K_f$।
- **पॉइंटिंग सदिश:** $\mathbf{S} = \mathbf{E}\times\mathbf{H} = \frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B})$; **विकिरण दाब:** $P = \langle S\rangle/c$ (अवशोषित), $2\langle S\rangle/c$ (परावर्तित)।
- **ब्रूस्टर कोण:** $\tan\theta_B = n_2/n_1$ ($\theta_B + \theta_t = \pi/2$)।
- **त्वचा गहराई ($\sigma \gg \omega\varepsilon$):** $\delta = \sqrt{\frac{2}{\omega\mu\sigma}}$।
- **आयताकार तरंग-पथक ($a > b$):** $f_{mn} = \frac{c}{2\sqrt{\mu_r\varepsilon_r}}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}$; प्रमुख विधा $\text{TE}_{10}$ ($f_{10} = c/(2a)$); $\text{TM}_{10}$ अस्तित्व में नहीं होती!

## ऊष्मीय एवं सांख्यिकीय भौतिकी
- **मैक्सवेल संबंध:** $\left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial P}{\partial S}\right)_V$, $\left(\frac{\partial T}{\partial P}\right)_S = \left(\frac{\partial V}{\partial S}\right)_P$, $\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial P}{\partial T}\right)_V$, $\left(\frac{\partial S}{\partial P}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_P$।
- **क्लॉसियस-क्लैपेरॉन:** $\frac{dP}{dT} = \frac{L}{T(V_2 - V_1)}$; **जूल-थॉमसन:** $\mu_{JT} = \left(\frac{\partial T}{\partial P}\right)_H = \frac{1}{C_P}\left[T\left(\frac{\partial V}{\partial T}\right)_P - V\right]$ (आदर्श गैस हेतु शून्य!)।
- **वितरण:** $f_{MB} = e^{-\beta(\epsilon - \mu)}$, $f_{BE} = \frac{1}{e^{\beta(\epsilon-\mu)} - 1}$ ($\mu \le 0$), $f_{FD} = \frac{1}{e^{\beta(\epsilon-\mu)} + 1}$।
- **प्लांक नियम:** $u(\nu, T) = \frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_B T} - 1}$; स्टीफन-बोल्ट्ज़मान $u = a T^4$, $a = \frac{4\sigma}{c} = \frac{8\pi^5 k_B^4}{15 h^3 c^3}$।
- **3D अपभ्रष्ट फर्मी गैस ($T=0$):** $E_F = \frac{\hbar^2}{2m}(3\pi^2 n)^{2/3}$, औसत ऊर्जा $\langle E\rangle = \frac{3}{5}E_F$, दाब $P = \frac{2}{5}n E_F$।
