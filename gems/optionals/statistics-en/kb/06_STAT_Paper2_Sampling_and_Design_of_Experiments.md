# 06 — Paper II Rubric: Sampling Theory & Design of Experiments (DOE)

## 1. Sampling Theory (`10M–20M`)
### Simple Random Sampling (`SRSWR` & `SRSWOR`)
- **Definitions:** Population variance $S^2 = \frac{1}{N-1}\sum_{i=1}^N (Y_i - \bar{Y})^2$ vs $\sigma^2 = \frac{N-1}{N} S^2$; sample variance $s^2 = \frac{1}{n-1}\sum_{i=1}^n (y_i - \bar{y})^2$.
- **Indicator Proof (`SRSWOR`):** Let $a_i = 1$ if unit $i$ is selected, $0$ otherwise.
  - $E[a_i] = \frac{n}{N}$, $\text{Var}(a_i) = \frac{n(N-n)}{N^2}$.
  - For $i \neq j$: $E[a_i a_j] = \frac{n(n-1)}{N(N-1)}$, so $\text{Cov}(a_i, a_j) = -\frac{n(N-n)}{N^2(N-1)}$.
  - $\text{Var}(\bar{y}) = \frac{N-n}{Nn} S^2 = \frac{1-f}{n} S^2$ (where $f = n/N$ is sampling fraction; factor $1-f$ is finite population correction, fpc).
  - Unbiased estimator: $E[s^2] = S^2 \implies \widehat{\text{Var}}(\bar{y}) = \frac{N-n}{Nn} s^2$.
  - **Trap:** Confusing $S^2$ ($N-1$ divisor) with $\sigma^2$ ($N$ divisor), or omitting the $N \to \infty$ limit check.

### Stratified Random Sampling
- Estimator $\bar{y}_{st} = \sum_{h=1}^L W_h \bar{y}_h$ ($W_h = N_h/N$), $\text{Var}(\bar{y}_{st}) = \sum_{h=1}^L W_h^2 \frac{N_h - n_h}{N_h n_h} S_h^2$.
- **Proportional Allocation:** $n_h = n W_h \implies \text{Var}_{prop} = \frac{1-f}{n} \sum W_h S_h^2$ (ignoring fpc: $\frac{1}{n} \sum W_h S_h^2$).
- **Neyman Allocation:** Minimize $\sum \frac{W_h^2 S_h^2}{n_h}$ subject to $\sum n_h = n$ via Lagrange multiplier (AND verify $\partial^2 L / \partial n_h^2 = 2 W_h^2 S_h^2 / n_h^3 > 0$ or Cauchy–Schwarz):
  $$n_h = n \frac{N_h S_h}{\sum_{k=1}^L N_k S_k}, \qquad \text{Var}_{Ney} = \frac{1}{n}\left(\sum_{h=1}^L W_h S_h\right)^2 - \frac{1}{N}\sum_{h=1}^L W_h S_h^2$$
  (ignoring fpc: $\text{Var}_{Ney} = \frac{1}{n}(\sum W_h S_h)^2$).
- **Cost-Optimal Allocation:** $n_h \propto \frac{N_h S_h}{\sqrt{c_h}}$ for linear cost $C = c_0 + \sum c_h n_h$.
- **Variance Ordering:** $\text{Var}_{Ney} \le \text{Var}_{prop} \le \text{Var}_{SRS}$.

### Systematic, Ratio, Regression & PPS Sampling
- **Systematic ($N=nk$):** $\text{Var}(\bar{y}_{sy}) = \frac{N-1}{N}S^2 - \frac{k(n-1)}{N} S_{wsy}^2$; outperforms SRS iff intra-class correlation $\rho_w < -\frac{1}{N-1}$.
- **Ratio & Regression:** $\bar{y}_R = (\bar{y}/\bar{x})\bar{X}$ (more efficient than SRS when $\rho > \frac{1}{2} \frac{C_x}{C_y}$); $\bar{y}_{lr} = \bar{y} + b(\bar{X}-\bar{x})$, $\text{Var}(\bar{y}_{lr}) \approx \frac{1-f}{n} S_y^2 (1-\rho^2)$.
- **PPS:** Hansen–Hurwitz (with replacement): $\hat{Y}_{HH} = \frac{1}{n}\sum_{i=1}^n \frac{y_i}{p_i}$; Horvitz–Thompson (without replacement): $\hat{Y}_{HT} = \sum_{i \in s} \frac{y_i}{\pi_i}$ with Yates–Grundy variance form.

---

## 2. Design of Experiments (`10M–20M`)
- **Mandatory Assumptions:** Additive linear model, i.i.d. $N(0,\sigma^2)$ errors (**normality, independence, homoscedasticity**).
- **CRD (`v` treatments, `N = sum n_i`):** $df_{\text{Treat}} = v-1$, $df_{\text{Error}} = N-v$, $df_{\text{Total}} = N-1$. Pairwise LSD: $t_{\alpha/2,\, N-v} \sqrt{MSE\left(\frac{1}{n_i}+\frac{1}{n_j}\right)}$.
- **RBD (`b` blocks, `v` treatments):** $y_{ij} = \mu + \alpha_i + \beta_j + \varepsilon_{ij}$.
  - $df_{\text{Blocks}} = b-1$, $df_{\text{Treat}} = v-1$, **$df_{\text{Error}} = (b-1)(v-1)$**, $df_{\text{Total}} = bv-1$.
  - **Missing Plot (`1` observation in RBD):** $\hat{y}_{ij} = \frac{b B_i + v T_j - G}{(b-1)(v-1)}$ (subtract bias $B_{\text{adj}} = \frac{[B_i + (v-1)T_j - G]^2}{v(v-1)[(b-1)(v-1)]}$ or exact reduction in $SSTr$; $df_{\text{Error}}$ drops by `1`).
- **LSD (`m × m`):** $df_{\text{Rows}} = m-1$, $df_{\text{Cols}} = m-1$, $df_{\text{Treat}} = m-1$, **$df_{\text{Error}} = (m-1)(m-2)$**.
- **$2^k$ Factorial & Confounding:** Main effects & interactions via contrast signs / Yates' algorithm; $SS = (\text{Contrast})^2 / (r \cdot 2^k)$. Partial vs total confounding; generalized interaction ($I = ABC = BDE \implies ACDE$).
- **BIBD (`v, b, r, k, \lambda`):** Fundamental identities: (1) $vr = bk$, (2) $\lambda(v-1) = r(k-1)$, (3) Fisher's inequality $b \ge v$. Efficiency factor $E = \frac{\lambda v}{rk}$. Intrablock adjusted treatment sum of squares $SS_{\text{Treat(adj)}} = \frac{k}{\lambda v} \sum Q_i^2$ with $df_{\text{Error}} = bk - b - v + 1$.
