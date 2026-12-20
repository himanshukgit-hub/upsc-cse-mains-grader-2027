# 06 — प्रश्नपत्र-II रूब्रिक: प्रतिचयन सिद्धांत (Sampling Theory) एवं प्रयोगों का अभिकल्प (DOE)

## 1. प्रतिचयन सिद्धांत (`10M–20M`)
### सरल यादृच्छिक प्रतिचयन (`SRSWR` एवं `SRSWOR`)
- **परिभाषाएं:** समष्टि प्रसरण $S^2 = \frac{1}{N-1}\sum_{i=1}^N (Y_i - \bar{Y})^2$ बनाम $\sigma^2 = \frac{N-1}{N} S^2$; प्रतिदर्श प्रसरण $s^2 = \frac{1}{n-1}\sum_{i=1}^n (y_i - \bar{y})^2$।
- **सूचक चर प्रमाण (`SRSWOR`):** मान लीजिए $a_i = 1$ यदि इकाई $i$ चुनी जाती है, अन्यथा $0$।
  - $E[a_i] = \frac{n}{N}$, $\mathrm{Var}(a_i) = \frac{n(N-n)}{N^2}$।
  - $i \neq j$ के लिए: $E[a_i a_j] = \frac{n(n-1)}{N(N-1)}$, अतः $\mathrm{Cov}(a_i, a_j) = -\frac{n(N-n)}{N^2(N-1)}$।
  - $\mathrm{Var}(\bar{y}) = \frac{N-n}{Nn} S^2 = \frac{1-f}{n} S^2$ (जहां $f = n/N$ प्रतिचयन भिन्न है और $(1-f)$ परिमित समष्टि संशोधन कारक `fpc` है)।
  - अनभिनत अनुमापक: $E[s^2] = S^2 \implies \widehat{\mathrm{Var}}(\bar{y}) = \frac{N-n}{Nn} s^2$।
  - **सामान्य त्रुटि (Trap):** $S^2$ ($N-1$ भाजक) और $\sigma^2$ ($N$ भाजक) को मिलाना, या $N \to \infty$ सीमांत जांच छोड़ना।

### स्तरित यादृच्छिक प्रतिचयन (Stratified Random Sampling)
- अनुमापक $\bar{y}_{st} = \sum_{h=1}^L W_h \bar{y}_h$ ($W_h = N_h/N$), $\mathrm{Var}(\bar{y}_{st}) = \sum_{h=1}^L W_h^2 \frac{N_h - n_h}{N_h n_h} S_h^2$।
- **आनुपातिक आवंटन (Proportional Allocation):** $n_h = n W_h \implies \mathrm{Var}_{prop} = \frac{1-f}{n} \sum W_h S_h^2$ (`fpc` अनदेखा करने पर: $\frac{1}{n} \sum W_h S_h^2$)।
- **नेमन आवंटन (Neyman Allocation):** $\sum n_h = n$ के अधीन $\sum \frac{W_h^2 S_h^2}{n_h}$ का न्यूनतमकरण लैग्रेंज गुणक (Lagrange multiplier) से करें (तथा द्वितीय-क्रम शर्त $\partial^2 L / \partial n_h^2 = 2 W_h^2 S_h^2 / n_h^3 > 0$ या कॉशी–श्वार्ज़ असमानता सत्यापित करें):
  $$n_h = n \frac{N_h S_h}{\sum_{k=1}^L N_k S_k}, \qquad \mathrm{Var}_{Ney} = \frac{1}{n}\left(\sum_{h=1}^L W_h S_h\right)^2 - \frac{1}{N}\sum_{h=1}^L W_h S_h^2$$
  (`fpc` अनदेखा करने पर: $\mathrm{Var}_{Ney} = \frac{1}{n}(\sum W_h S_h)^2$)।
- **लागत-इष्टतम आवंटन (Cost-Optimal Allocation):** रैखिक लागत $C = c_0 + \sum c_h n_h$ के लिए $n_h \propto \frac{N_h S_h}{\sqrt{c_h}}$।
- **प्रसरण क्रम:** $\mathrm{Var}_{Ney} \le \mathrm{Var}_{prop} \le \mathrm{Var}_{SRS}$।

### व्यवस्थित, अनुपात, समाश्रयण एवं PPS प्रतिचयन
- **व्यवस्थित प्रतिचयन ($N=nk$):** $\mathrm{Var}(\bar{y}_{sy}) = \frac{N-1}{N}S^2 - \frac{k(n-1)}{N} S_{wsy}^2$; यह SRS से बेहतर केवल तब होता है जब अंतःवर्ग सहसंबंध $\rho_w < -\frac{1}{N-1}$।
- **अनुपात एवं समाश्रयण (Ratio & Regression):** $\bar{y}_R = (\bar{y}/\bar{x})\bar{X}$ (SRS से अधिक दक्ष जब $\rho > \frac{1}{2} \frac{C_x}{C_y}$); $\bar{y}_{lr} = \bar{y} + b(\bar{X}-\bar{x})$, $\mathrm{Var}(\bar{y}_{lr}) \approx \frac{1-f}{n} S_y^2 (1-\rho^2)$।
- **PPS प्रतिचयन:** हैन्सन–हर्विट्ज़ (प्रतिस्थापन सहित): $\hat{Y}_{HH} = \frac{1}{n}\sum_{i=1}^n \frac{y_i}{p_i}$; हॉर्विट्ज़–थॉम्पसन (प्रतिस्थापन रहित): $\hat{Y}_{HT} = \sum_{i \in s} \frac{y_i}{\pi_i}$ तथा येट्स–ग्रुंडी प्रसरण सूत्र।

---

## 2. प्रयोगों का अभिकल्प (Design of Experiments, `10M–20M`)
- **अनिवार्य मान्यताएं:** योज्य रैखिक मॉडल, स्वतंत्र व समरूप बंटित (i.i.d.) त्रुटियां $N(0,\sigma^2)$ (**प्रसामान्यता, स्वतंत्रता, समप्रसरणता / homoscedasticity**)।
- **CRD (`v` उपचार, `N = sum n_i`):** $df_{\text{Treat}} = v-1$, $df_{\text{Error}} = N-v$, $df_{\text{Total}} = N-1$। युग्मवार LSD: $t_{\alpha/2,\, N-v} \sqrt{MSE\left(\frac{1}{n_i}+\frac{1}{n_j}\right)}$।
- **RBD (`b` खंड, `v` उपचार):** $y_{ij} = \mu + \alpha_i + \beta_j + \varepsilon_{ij}$।
  - $df_{\text{Blocks}} = b-1$, $df_{\text{Treat}} = v-1$, **$df_{\text{Error}} = (b-1)(v-1)$**, $df_{\text{Total}} = bv-1$।
  - **लुप्त मान (Missing Plot, RBD में 1 प्रेक्षण):** $\hat{y}_{ij} = \frac{b B_i + v T_j - G}{(b-1)(v-1)}$ (अभिनति सुधार $B_{\text{adj}} = \frac{[B_i + (v-1)T_j - G]^2}{v(v-1)[(b-1)(v-1)]}$ घटाएं; $df_{\text{Error}}$ `1` घट जाता है)।
- **LSD (`m × m`):** $df_{\text{Rows}} = m-1$, $df_{\text{Cols}} = m-1$, $df_{\text{Treat}} = m-1$, **$df_{\text{Error}} = (m-1)(m-2)$**।
- **$2^k$ कारकीय प्रयोग एवं संकरण (Confounding):** मुख्य प्रभाव व अन्योन्यक्रियाएं येट्स एल्गोरिथ्म / विपरीत चिह्न से; $SS = (\text{Contrast})^2 / (r \cdot 2^k)$। आंशिक बनाम पूर्ण संकरण; सामान्यीकृत अन्योन्यक्रिया ($I = ABC = BDE \implies ACDE$)।
- **BIBD (`v, b, r, k, \lambda`):** मूलभूत सर्वसमिकाएं: (1) $vr = bk$, (2) $\lambda(v-1) = r(k-1)$, (3) फिशर असमानता $b \ge v$। दक्षता गुणांक $E = \frac{\lambda v}{rk}$। अंतःखंड समायोजित उपचार वर्ग-योग $SS_{\text{Treat(adj)}} = \frac{k}{\lambda v} \sum Q_i^2$, $df_{\text{Error}} = bk - b - v + 1$।
