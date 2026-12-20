# 04 — Paper I Rubric: Inference, Linear Models & Multivariate Analysis

## Section B Core Topics, Regularity Conditions & Traps

### 1. Sufficiency, Completeness, Rao–Blackwell & Lehmann–Scheffe (`10M–20M`)
- **Neyman–Fisher Factorization:** $L(\theta; \mathbf{x}) = g(T(\mathbf{x}); \theta)\, h(\mathbf{x})$ where $h(\mathbf{x})$ is free of $\theta$. **Trap:** Support depending on $\theta$ (e.g., $U(0,\theta)$) MUST be written via indicator $I_{(0,\theta)}(x_{(n)})$ inside $g$!
- **Rao–Blackwell Theorem:** If $T$ is unbiased for $\tau(\theta)$ with $E_\theta[T^2] < \infty$ and $S$ is sufficient for $\theta$, then $\phi(S) = E[T|S]$ is: (i) free of $\theta$ (statistic), (ii) unbiased $E[\phi(S)] = \tau(\theta)$, and (iii) $\text{Var}(\phi(S)) = \text{Var}(T) - E[\text{Var}(T|S)] \le \text{Var}(T)$ (strict unless $T$ is a function of $S$ a.s.).
- **Lehmann–Scheffe Theorem:** If $S$ is **complete** AND **sufficient**, then $\phi(S)$ is the **unique UMVUE** (a.s.). **Trap:** Claiming UMVUE without proving completeness ($E_\theta[h(S)] = 0 \;\forall \theta \implies P_\theta(h(S)=0)=1$) triggers Guardrail `#1` or `#5`.
- **Classic UMVUE of $e^{-\theta}$ in Poisson$(\theta)$:** $S = \sum X_i \sim \text{Poisson}(n\theta)$ is complete sufficient. Take unbiased $T = I(X_1=0)$. Then $E[I(X_1=0) | \sum X_i = s] = P(X_1=0 | S=s) = \frac{e^{-\theta} \cdot \frac{(n-1)^s e^{-(n-1)\theta}}{s!}}{\frac{n^s e^{-n\theta}}{s!}} = \left(1 - \frac{1}{n}\right)^s$.

### 2. Fisher Information & Cramer–Rao Lower Bound (CRLB) (`10M–15M`)
- **Mandatory Regularity Conditions:**
  1. Parameter space $\Theta$ is an open interval.
  2. **Support $\{x : f(x;\theta) > 0\}$ is independent of $\theta$** (CRLB FAILS for $U(0,\theta)$!).
  3. Differentiability under integral/sum sign: $\frac{\partial}{\partial\theta} \int f(x;\theta)\,dx = \int \frac{\partial f}{\partial\theta}\,dx = 0$ and $\frac{\partial}{\partial\theta} \int T(x) f(x;\theta)\,dx = \int T(x)\frac{\partial f}{\partial\theta}\,dx = \tau'(\theta)$.
  4. $0 < I_n(\theta) = E_\theta\left[\left(\frac{\partial \ln L}{\partial\theta}\right)^2\right] = -E_\theta\left[\frac{\partial^2 \ln L}{\partial\theta^2}\right] < \infty$.
- **CRLB Inequality:** $\text{Var}_\theta(T) \ge \frac{[\tau'(\theta)]^2}{I_n(\theta)}$; equality holds iff $\frac{\partial \ln L}{\partial\theta} = a(\theta)[T(\mathbf{X}) - \tau(\theta)]$ (exponential family!).
- **Guardrail `#5`:** Computing CRLB correctly while omitting support-independence / differentiation-under-integral check caps score at `<=8.0/10`, `<=12.5/15`.

### 3. Hypothesis Testing: Neyman–Pearson Lemma, UMP, GLRT & SPRT (`15M–20M`)
- **Neyman–Pearson Fundamental Lemma ($H_0: \theta=\theta_0$ vs $H_1: \theta=\theta_1$):**
  - Proof must cover **sufficiency** (for any level-$\alpha$ test $\phi$, $\int (\phi^* - \phi)(f_1 - k f_0)\,d\mu \ge 0$ everywhere) AND **necessity** (existence of $k, \gamma$ achieving size $\alpha$ when randomized boundary is needed), and handle $P_0(f_1 = k f_0) > 0$ properly.
  - **Power Calculation Check:** Always standardize using **$\sigma/\sqrt{n}$** (NOT $\sigma$ or $\sigma^2$) and double-check tail direction ($<c$ vs $>c$).
  - For $\text{Exp}(\lambda)$ ($f(x)=\lambda e^{-\lambda x}$): $2\lambda \sum X_i \sim \chi^2_{2n}$ (note $df = 2n$, NOT $n$!).
- **Karlin–Rubin Theorem:** Monotone Likelihood Ratio (MLR) in $T(\mathbf{x})$ gives UMP test for one-sided hypotheses $H_0: \theta \le \theta_0$ vs $H_1: \theta > \theta_0$.
- **GLRT:** $\Lambda(\mathbf{x}) = \frac{\sup_{\theta \in \Theta_0} L(\theta)}{\sup_{\theta \in \Theta} L(\theta)}$; under regularity, $-2\ln\Lambda \xrightarrow{d} \chi^2_r$ where $r = \dim(\Theta) - \dim(\Theta_0)$.

### 4. Linear Inference & Gauss–Markov Theorem (`10M–20M`)
- **Classical Linear Model:** $\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$ with $E[\boldsymbol{\varepsilon}] = \mathbf{0}$, $\text{Cov}(\boldsymbol{\varepsilon}) = \sigma^2 \mathbf{I}_n$ (homoscedastic, uncorrelated errors; normality NOT needed for Gauss–Markov BLUE, only for $t/F$ tests!).
- **Gauss–Markov Proof Steps:** For estimable $\mathbf{p}'\boldsymbol{\beta}$ (or full-rank $\hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y}$):
  1. Linearity: let $\tilde{\boldsymbol{\beta}} = \mathbf{C}\mathbf{y}$, write $\mathbf{C} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}' + \mathbf{D}$.
  2. Unbiasedness: $E[\mathbf{C}\mathbf{y}] = \mathbf{C}\mathbf{X}\boldsymbol{\beta} = \boldsymbol{\beta}\;\forall\boldsymbol{\beta} \implies \mathbf{D}\mathbf{X} = \mathbf{0}$.
  3. Variance comparison: $\text{Cov}(\tilde{\boldsymbol{\beta}}) = \sigma^2 \mathbf{C}\mathbf{C}' = \sigma^2(\mathbf{X}'\mathbf{X})^{-1} + \sigma^2 \mathbf{D}\mathbf{D}'$ (cross-terms vanish via $\mathbf{D}\mathbf{X} = \mathbf{0}$ and $\mathbf{X}'\mathbf{D}' = \mathbf{0}$).
  4. Since $\mathbf{D}\mathbf{D}'$ is positive semi-definite ($\mathbf{a}'\mathbf{D}\mathbf{D}'\mathbf{a} = \|\mathbf{D}'\mathbf{a}\|^2 \ge 0$), $\text{Var}(\mathbf{a}'\tilde{\boldsymbol{\beta}}) \ge \text{Var}(\mathbf{a}'\hat{\boldsymbol{\beta}})$.

### 5. Multivariate Analysis (`10M–20M`)
- **Multivariate Normal $N_p(\boldsymbol{\mu}, \boldsymbol{\Sigma})$:** Marginals & conditionals are normal; $\mathbf{A}\mathbf{X} \sim N_q(\mathbf{A}\boldsymbol{\mu}, \mathbf{A}\boldsymbol{\Sigma}\mathbf{A}')$; $(\mathbf{X}-\boldsymbol{\mu})'\boldsymbol{\Sigma}^{-1}(\mathbf{X}-\boldsymbol{\mu}) \sim \chi^2_p$.
- **Hotelling's $T^2$:** $T^2 = n(\bar{\mathbf{X}} - \boldsymbol{\mu}_0)'\mathbf{S}^{-1}(\bar{\mathbf{X}} - \boldsymbol{\mu}_0)$, with $\frac{n-p}{p(n-1)} T^2 \sim F_{p,\, n-p}$ (where $\mathbf{S}$ uses denominator $n-1$).
- **PCA:** Spectral decomposition $\boldsymbol{\Sigma} = \sum_{i=1}^p \lambda_i \mathbf{e}_i \mathbf{e}_i'$ ($\lambda_1 \ge \dots \ge \lambda_p \ge 0$, orthonormal $\mathbf{e}_i'\mathbf{e}_j = \delta_{ij}$); $i$-th PC $Y_i = \mathbf{e}_i'\mathbf{X}$ has $\text{Var}(Y_i) = \lambda_i$, $\text{Cov}(Y_i, Y_j) = 0$; proportion of total variance $= \lambda_1 / \text{tr}(\boldsymbol{\Sigma})$.
- **MANOVA:** Wilks' Lambda $\Lambda = |\mathbf{W}| / |\mathbf{B} + \mathbf{W}|$ (small $\Lambda$ rejects $H_0$).
