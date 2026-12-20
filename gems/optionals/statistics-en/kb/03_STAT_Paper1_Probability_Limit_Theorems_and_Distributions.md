# 03 — Paper I Rubric: Probability, Limit Theorems & Distributions

## Section A Core Topics & Step-Marking Allocations

### 1. Probability Axioms, Conditional Probability & Bayes' Theorem (`10M–15M`)
- **Required Steps:** Explicit sample space $\Omega$ and events ($A, B_i$ partition with $P(B_i) > 0$, mutually exclusive & exhaustive), Kolmogorov axioms, Law of Total Probability, Bayes' inversion, and exact numerical/symbolic simplification.
- **Common Traps:** Treating pairwise independence as mutual independence; omitting partition verification before Bayes; dividing by zero-probability events.

### 2. Random Variables, Transformations & Jacobian Method (`10M–15M`)
- **Required Steps:**
  1. State joint PDF/PMF and **exact support** (e.g., $x_1 > 0, x_2 > 0$).
  2. Define inverse transformation $x_1(u,v), x_2(u,v)$ and verify **one-to-one mapping**.
  3. Compute Jacobian $J = \det\left(\frac{\partial(x_1, x_2)}{\partial(u, v)}\right)$ and take $|J|$.
  4. Map **transformed support boundaries** accurately (e.g., $U = X_1 + X_2 \in (0,\infty)$, $V = X_1/(X_1+X_2) \in (0,1)$).
  5. Factorize $f_{U,V}(u,v) = f_U(u) f_V(v)$ over product support to prove independence.
- **Guardrail Trigger:** Skipping Jacobian or support mapping -> Guardrail `#2` (`<=4.5/10`) or `#5` (`<=8.0/10`). Note: factorizing $f_{U,V}$ without checking rectangular (product) support fails independence verification!

### 3. Inequalities, Convergence Modes, WLLN, SLLN & CLT (`10M–20M`)
- **Markov & Chebychev Inequalities:** Require $X \ge 0$ (Markov) and $E[X^2] < \infty$ (Chebychev: $P(|X-\mu|\ge \epsilon) \le \sigma^2/\epsilon^2$).
- **Convergence Hierarchy:**
  - $X_n \xrightarrow{a.s.} X \implies X_n \xrightarrow{p} X \implies X_n \xrightarrow{d} X$ (converse holds for $\xrightarrow{d}$ to a **constant** $c \implies \xrightarrow{p} c$, NOT general $X$).
  - $X_n \xrightarrow{L^r} X \implies X_n \xrightarrow{p} X$.
  - Claiming $\xrightarrow{d} \implies \xrightarrow{a.s.}$ or $\xrightarrow{p} \implies \xrightarrow{L^2}$ without uniform integrability triggers Guardrail `#1` (Tier 1).
- **WLLN (Chebychev/Khinchin):** State i.i.d. (or uncorrelated with $\text{Var}(X_i) = \sigma^2 < \infty$), write $\text{Var}(\bar{X}_n) = \sigma^2/n$, apply Chebychev, take $n \to \infty$.
- **Cauchy Counterexample:** For $X_i \sim \text{Cauchy}(0,1)$, $\phi_X(t) = e^{-|t|}$, so $\phi_{\bar{X}_n}(t) = [\phi_X(t/n)]^n = (e^{-|t|/n})^n = e^{-|t|}$. Thus $\bar{X}_n \sim \text{Cauchy}(0,1)$ for every $n$—WLLN fails because $E[|X|] = \infty$.
- **Lindeberg–Levy CLT:** State i.i.d. with finite mean $\mu$ and $0 < \sigma^2 < \infty$; expand MGF/CF via Taylor theorem: $\ln \phi_{\sqrt{n}(\bar{X}_n-\mu)/\sigma}(t) = n \ln\left(1 - \frac{t^2}{2n} + o(n^{-1})\right) \to -\frac{t^2}{2}$, invoke Levy's Continuity Theorem -> $N(0,1)$.

### 4. Standard Distributions & Exact Sampling Distributions (`10M–20M`)
- **Key Formula Bank & Traps:**
  - **Binomial$(n,p)$:** $M(t) = (q + pe^t)^n$, mean $np$, var $npq$.
  - **Poisson$(\lambda)$:** $M(t) = e^{\lambda(e^t-1)}$, mean $\lambda$, var $\lambda$. Sum of independent Poisson is Poisson; conditional $X_1 | X_1+X_2=m \sim \text{Binomial}(m, \frac{\lambda_1}{\lambda_1+\lambda_2})$.
  - **Negative Binomial$(r,p)$:** Failure count $X \in \{0,1,2,\dots\}$: mean $rq/p$, var $rq/p^2$ (note convention difference vs total trials $Y=X+r$ with mean $r/p$).
  - **Gamma$(\alpha, \lambda)$ (rate $\lambda$):** $f(x) = \frac{\lambda^\alpha}{\Gamma(\alpha)} x^{\alpha-1} e^{-\lambda x}$, mean $\alpha/\lambda$, var $\alpha/\lambda^2$, $M(t) = (1 - t/\lambda)^{-\alpha}$ for $t < \lambda$.
  - **Bivariate Normal $(\mu_1,\mu_2,\sigma_1^2,\sigma_2^2,\rho)$:** Conditional $Y|X=x \sim N\left(\mu_2 + \rho\frac{\sigma_2}{\sigma_1}(x-\mu_1),\; \sigma_2^2(1-\rho^2)\right)$. Zero correlation $\rho=0 \iff$ independence ONLY for joint normality (NOT general bivariate distributions!).
  - **Exact Sampling Distributions:**
    - $\chi^2_n$: mean $n$, var $2n$, additive property.
    - $t_n = Z/\sqrt{\chi^2_n/n}$ (independent numerator & denominator!): mean $0$ ($n>1$), var $n/(n-2)$ ($n>2$).
    - $F_{n_1,n_2} = \frac{\chi^2_{n_1}/n_1}{\chi^2_{n_2}/n_2}$ (independent): $t_n^2 \sim F_{1,n}$.
  - **Order Statistics:** $f_{(k)}(x) = \frac{n!}{(k-1)!(n-k)!}[F(x)]^{k-1}[1-F(x)]^{n-k}f(x)$. For $U(0,1)$, $X_{(k)} \sim \text{Beta}(k, n-k+1)$.
