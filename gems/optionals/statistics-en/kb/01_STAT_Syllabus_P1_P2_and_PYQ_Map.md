# 01 — UPSC CSE Statistics Optional Syllabus, Paper Architecture & PYQ Map (2027)

## Exam Architecture (500 Marks Total: Paper I + Paper II)
- **Paper Structure:** `250 Marks` each, `3 Hours`. `8` questions across **Section A (`Q1–Q4`)** and **Section B (`Q5–Q8`)**.
- **Mandatory Rules:**
  - Attempt **`5` questions** total: **`Q1`** (`5 × 10M = 50M`) & **`Q5`** (`5 × 10M = 50M`) are **compulsory**.
  - Attempt **`3` remaining questions**, choosing **at least `1` from Section A (`Q2–Q4`) and `1` from Section B (`Q6–Q8`)** (`50M` split as `20M + 15M + 15M`, `20M + 20M + 10M`, or `15M + 15M + 20M`).
- **Statistics Examiner Mindset:** Objective **STEM step-marking** with NO `70%` humanities ceiling. Proofs with explicit regularity conditions, clean ANOVA/Simplex/Control/Life tables, exact degrees of freedom, and boxed estimators/statistics earn **`8.5–10.0 / 10`**, **`13.0–15.0 / 15`**, and **`17.0–20.0 / 20`**, propelling top rankers to **`300–345 / 500`**.

---

## Paper I: Probability, Inference, Linear Inference & Multivariate (`250M`)
### Section A (`Q1–Q4`)
1. **Probability & Limit Theorems:** Sample space, axioms, conditional probability, Bayes' theorem, independence; Random variables (discrete/continuous), CDF, PDF/PMF, conditional expectation & variance, moments, MGF, characteristic function (CF), PGF, cumulants, Markov/Chebychev/Jensen/Cauchy–Schwarz inequalities; Bivariate & multivariate distributions, Jacobian transformations, order statistics; Modes of convergence ($a.s., p, d, r$), Borel–Cantelli lemmas, Weak & Strong Laws of Large Numbers (Khinchin/Chebychev/Kolmogorov), Central Limit Theorem (Lindeberg–Levy, De Moivre–Laplace).
2. **Statistical Distributions:** Bernoulli, Binomial, Poisson, Geometric, Negative Binomial, Hypergeometric, Multinomial; Uniform, Exponential, Gamma, Beta (Type I & II), Normal, Bivariate Normal, Lognormal, Cauchy, Weibull, Laplace, Pareto; Exact sampling distributions: $\chi^2, t, F$ (derivations, moments, interrelations, non-central forms).

### Section B (`Q5–Q8`)
3. **Statistical Inference:** Point estimation—unbiasedness, consistency, efficiency, sufficiency (Neyman–Fisher factorization), completeness, Minimal Sufficient Statistic, **Rao–Blackwell Theorem**, **Lehmann–Scheffe Theorem**, UMVUE; **Fisher Information & Cramer–Rao Lower Bound (CRLB)** (regularity conditions & attainment); Methods of estimation (MLE, Method of Moments, Minimum $\chi^2$, Bayes estimators); Hypothesis testing—**Neyman–Pearson Lemma**, UMP tests (MLR property), Generalized Likelihood Ratio Test (GLRT), Sequential Probability Ratio Test (SPRT, OC & ASN); Confidence intervals & pivotal quantities; Non-parametric tests (Sign, Wilcoxon signed-rank, Mann–Whitney $U$, Run, Kolmogorov–Smirnov, Kruskal–Wallis).
4. **Linear Inference & Multivariate Analysis:** Linear estimation, Gauss–Markov linear model $\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$, **Gauss–Markov Theorem (BLUE)**, testable/estimable parametric functions, general linear hypothesis, ANOVA (one-way, two-way), ANCOVA; Multivariate Normal $N_p(\boldsymbol{\mu}, \boldsymbol{\Sigma})$, Wishart distribution, **Hotelling's $T^2$**, **Mahalanobis $D^2$**, Discriminant analysis, **Principal Component Analysis (PCA)**, Factor Analysis, **MANOVA**, Canonical Correlation.

---

## Paper II: Sampling, DOE, SQC, OR, Time Series, Demography & Indian Official Stats (`250M`)
### Section A (`Q1–Q4`)
1. **Sampling Theory:** Complete enumeration vs sample survey, sampling & non-sampling errors; **SRSWR & SRSWOR** (indicator proofs, sample mean & variance estimators, sample size determination); **Stratified Random Sampling** (Proportional & **Neyman/Cost-optimal allocation**, gain in precision); Systematic sampling (linear/circular, comparison with SRS/stratified); Cluster & Two-stage sampling; **Ratio & Regression estimators** (bias, MSE, comparison); **PPS sampling** (Hansen–Hurwitz & Horvitz–Thompson estimators).
2. **Design of Experiments (DOE):** Fixed, random & mixed effects models; Three principles (randomization, replication, local control); **CRD, RBD, LSD** (models, ANOVA tables, efficiency comparisons, **Yates' missing plot technique**); **$2^k$ & $3^k$ Factorial experiments** (Yates' algorithm, total/partial **confounding**, fractional replication); **Balanced Incomplete Block Designs (BIBD)** ($bk = vr$, $\lambda(v-1) = r(k-1)$, $b \ge v$, intrablock analysis), Split-plot designs.
3. **Statistical Quality Control (SQC) & Reliability:** Process vs product control; Control charts for variables ($\bar{X}, R, s$) and attributes ($p, np, c, u$), $3\sigma$ & warning limits, $C_p, C_{pk}$; Acceptance sampling (Single, Double, Sequential; **OC, AOQ, ATI, ASN curves**, AQL, LTPD, producer/consumer risk); Reliability—survival & hazard functions, bathtub curve, Exponential/Weibull, Series, Parallel, $k$-out-of-$n$ systems.

### Section B (`Q5–Q8`)
4. **Operations Research & Queuing:** LPP formulation, **Simplex method**, Big-M & Two-Phase methods, **Duality & Dual Simplex**, Sensitivity analysis; **Transportation** (NWCM, LCM, VAM, **MODI/u-v optimality**) & **Assignment** (Hungarian); Game theory (saddle point, dominance, $2 \times n$ / $m \times 2$); **Queuing theory** ($M/M/1$, $M/M/c$, finite capacity, Little's Law); Inventory (EOQ deterministic/with shortages); PERT/CPM (critical path, float, crashing); Monte Carlo simulation.
5. **Time Series & Index Numbers:** Components of time series, trend (moving averages, polynomial/exponential), seasonal indices (ratio-to-trend, ratio-to-moving-average, link relatives), exponential smoothing; **Stationary processes**, AR(1), AR(2), MA(1), ARMA, ACF & PACF; **Index Numbers**—Laspeyres, Paasche, Bowley, Marshall–Edgeworth, **Fisher's Ideal**, Chain-base, Base shifting, Deflating, **Time & Factor Reversal Tests**, Cost of Living Index.
6. **Vital Statistics & Official Indian Statistics (2025–27):** Fertility & Mortality rates (CBR, GFR, ASFR, **TFR, GRR, NRR**; CDR, ASDR, Standardized Death Rates); **Complete & Abridged Life Tables** ($l_x, d_x, q_x, L_x, T_x, e_x^0$); Population growth (Malthusian, Logistic); **Indian Official Statistics**—**MoSPI, NSO (CSO+NSSO), NSC**, Census of India, **SRS**, NFHS, **PLFS**, **CPI (R/U/C)**, WPI, IIP, National Accounts (NAS/GVA/GDP), Agricultural/Price Statistics, SDG India Index.

## High-Yield PYQ Patterns (CSE 2020–2025)
1. **Theorem + Application Pair:** *"State & prove Neyman–Pearson Lemma AND derive MP test + exact power for $\text{Exp}(\lambda)$ or $N(\mu,\sigma^2)$."*
2. **Regularity-Heavy Proofs:** CRLB support independence, Rao–Blackwell/Lehmann–Scheffe completeness, Gauss–Markov $\mathbf{D}\mathbf{X}=\mathbf{0}$.
3. **Structured Tables & Numericals:** ANOVA tables with exact $df$, Simplex iterations, $\bar{X}/R$ limits & $C_p$, Life table / NRR calculations, and current PLFS/CPI/MoSPI governance.
