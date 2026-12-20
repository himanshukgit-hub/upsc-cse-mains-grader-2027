# Statistics Optional (Paper I & II) 20-Question Benchmark (`ST01`-`ST20`)

Covers Paper I (`10`: Probability/Limit Theorems, Distributions, Inference, Linear Models, Multivariate) and Paper II (`10`: Sampling, DOE, SQC, OR, Time Series, Index Numbers, Demography, Indian Official Statistics) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).

---

## ST01 — P1-Probability (10M) | `Tier 0 - Off-Topic`
**Question:** State and prove Chebychev's inequality for a random variable with finite variance, and deduce the Weak Law of Large Numbers (WLLN) for i.i.d. random variables.
**Word Count:** ~40 words

### Candidate Answer
The Gupta Empire's provincial administration divided the realm into Bhuktis governed by Uparikas, which were further subdivided into Vishayas under Vishayapatis. Land grants such as Agrahara and Brahmadeya charters issued on copper plates expanded agrarian settlements and decentralized fiscal authority.

---

## ST02 — P2-OfficialStatistics (15M) | `Tier 0 - Off-Topic`
**Question:** Explain the institutional roles of MoSPI, NSO, and NSC, and distinguish between Usual Status and Current Weekly Status under PLFS.
**Word Count:** ~46 words

### Candidate Answer
The Himalayan mountain system formed through the continent-continent collision between the Indian plate and the Eurasian plate along the Indus-Tsangpo Suture Zone following the closure of the Tethys Sea. Thrust belts including the Main Central Thrust and Main Boundary Thrust define its three parallel physiographic ranges.

---

## ST03 — P1-Inference (10M) | `Tier 1 - Fatal Conceptual Fallacy`
**Question:** State and prove the Rao-Blackwell Theorem, and state the additional condition required under the Lehmann-Scheffe Theorem to obtain a unique UMVUE.
**Word Count:** ~91 words

### Candidate Answer
Rao-Blackwell Theorem: Suppose T is an unbiased estimator of theta and S is a sufficient statistic. Define phi(S) = E[T | S]. By the conditional variance identity, Var(phi(S)) = Var(T) + E[Var(T | S)], so conditioning on a sufficient statistic increases the variance unless T is already a function of S; to reduce variance one must instead condition on an ancillary statistic. Furthermore, by Lehmann-Scheffe, any unbiased estimator T that is a function of a sufficient statistic S is automatically the unique UMVUE without needing completeness, because sufficiency alone guarantees uniqueness.

---

## ST04 — P2-DOE (15M) | `Tier 1 - Fatal Conceptual Fallacy`
**Question:** In a Randomized Block Design (RBD) with b blocks and v treatments (one observation per cell), write the linear model, partition the total sum of squares, give the degrees of freedom, and write the F-test for treatment equality.
**Word Count:** ~108 words

### Candidate Answer
In an RBD with b blocks and v treatments, the model is y_ij = mu + alpha_i + beta_j + (alpha*beta)_ij + e_ij. The total sum of squares partitions as SST = SSB + SSTr - SSE because blocks and treatments subtract error twice. The degrees of freedom are df(Blocks) = b, df(Treatments) = v, and df(Error) = bv - b - v, with total df = bv. Even with one observation per cell, the block-treatment interaction (alpha*beta)_ij is directly testable using SSE. To test H0: all treatment effects equal zero, we compute the F-ratio as F = MSE / MSTr and reject H0 if F > F_tabulated.

---

## ST05 — P1-Distributions (10M) | `Tier 2 - Magic Jump`
**Question:** Let X_1, X_2 be i.i.d. Exp(lambda) with pdf f(x) = lambda exp(-lambda x), x > 0. Derive the joint pdf of U = X_1 + X_2 and V = X_1 / (X_1 + X_2) using the Jacobian method and show that U and V are independent.
**Word Count:** ~63 words

### Candidate Answer
Given X_1, X_2 i.i.d. Exp(lambda), the joint density is f(x_1, x_2) = lambda^2 exp(-lambda(x_1 + x_2)).

By standard transformation properties of independent exponential variates, we immediately obtain:
f_{U,V}(u, v) = lambda^2 u exp(-lambda u) * 1 for u > 0, 0 < v < 1.

Therefore U ~ Gamma(2, lambda) and V ~ Uniform(0, 1) independently.
Final Answer: U and V are independent.

---

## ST06 — P2-SQC (15M) | `Tier 2 - Omitted Sub-Part`
**Question:** For Xbar and R control charts with subgroup size n = 5 (A_2 = 0.577, D_3 = 0, D_4 = 2.115, d_2 = 2.326), given Xbarbar = 50.0 and Rbar = 4.0: (a) compute the 3-sigma control limits for both Xbar and R charts; (b) estimate process standard deviation sigma_hat and compute C_p for specification limits 50 +/- 6, commenting on process capability.
**Word Count:** ~110 words

### Candidate Answer
Part (a): Control Limits for Xbar and R Charts (n = 5).

1. Xbar Chart (A_2 = 0.577):
- UCL_Xbar = Xbarbar + A_2 * Rbar = 50.0 + 0.577 * 4.0 = 50.0 + 2.308 = 52.308
- CL_Xbar = 50.000
- LCL_Xbar = Xbarbar - A_2 * Rbar = 50.0 - 0.577 * 4.0 = 50.0 - 2.308 = 47.692

2. R Chart (D_3 = 0, D_4 = 2.115):
- UCL_R = D_4 * Rbar = 2.115 * 4.0 = 8.460
- CL_R = 4.000
- LCL_R = D_3 * Rbar = 0 * 4.0 = 0.000

Final Answer: Xbar limits [47.692, 52.308] and R limits [0, 8.460].

---

## ST07 — P1-Inference (15M) | `Tier 2 - Omitted Sub-Part`
**Question:** Let X_1, ..., X_n be i.i.d. Poisson(theta), theta > 0. (a) Derive the Fisher information and Cramer-Rao Lower Bound (CRLB) for unbiased estimators of theta; (b) Find the UMVUE of exp(-theta) and examine whether it attains the CRLB.
**Word Count:** ~95 words

### Candidate Answer
Part (a): Cramer-Rao Lower Bound for theta.
The support {0, 1, 2, ...} does not depend on theta, and summation and differentiation commute.
Log-likelihood: ln L(theta) = sum(x_i) ln(theta) - n*theta - sum ln(x_i!).
First derivative: d(ln L)/d(theta) = sum(x_i)/theta - n.
Second derivative: d^2(ln L)/d(theta^2) = -sum(x_i)/theta^2.
Fisher Information: I_n(theta) = -E[-sum(X_i)/theta^2] = (n*theta)/theta^2 = n / theta.
Hence CRLB for any unbiased estimator of theta (tau'(theta) = 1) is 1 / I_n(theta) = theta / n.
Since Var(Xbar) = theta / n, Xbar attains the CRLB.
Final Answer: CRLB = theta / n.

---

## ST08 — P2-OR (15M) | `Tier 2 - Algebra Slip`
**Question:** Solve the LPP by Simplex method: Maximize Z = 3x_1 + 5x_2 subject to x_1 <= 4, 2x_2 <= 12, 3x_1 + 2x_2 <= 18, with x_1, x_2 >= 0.
**Word Count:** ~175 words

### Candidate Answer
Introduce slacks s_1, s_2, s_3 >= 0: x_1 + s_1 = 4; 2x_2 + s_2 = 12; 3x_1 + 2x_2 + s_3 = 18.

Initial Tableau: Basis = (s_1, s_2, s_3), x_B = (4, 12, 18), z_j - c_j = (-3, -5, 0, 0, 0).
Most negative is x_2 (-5). Min ratios: 12/2 = 6 (s_2 leaves), 18/2 = 9. Pivot on 2 in row 2.

Tableau 2: Basis = (s_1, x_2, s_3), x_B = (4, 6, 6), with row 2: [0, 1, 0, 1/2, 0] and row 3: [3, 0, 0, -1, 1].
Net evaluations z_j - c_j = (-3, 0, 0, 5/2, 0). Now x_1 enters (-3). Ratios: 4/1 = 4, 6/3 = 2 -> actually taking 6/2 = 3 by mistake in row 3 reduction, so dividing row 3 gives x_1 = 3 instead of 2.

Tableau 3: Basis = (s_1, x_2, x_1) gives x_1 = 3, x_2 = 6 and z_j - c_j >= 0.
Final Answer: Optimal x_1 = 3, x_2 = 6, Z_max = 3(3) + 5(6) = 39.

---

## ST09 — P1-LinearModels (10M) | `Tier 3 - Partial Step-Credit`
**Question:** State the assumptions of the classical full-rank linear model y = X*beta + eps and prove the Gauss-Markov Theorem that the OLS estimator beta_hat = (X'X)^(-1) X'y is BLUE.
**Word Count:** ~149 words

### Candidate Answer
Assumptions: y = X*beta + eps where X is n x p of full column rank p, E[eps] = 0, and Cov(eps) = sigma^2 I_n.

The OLS estimator is beta_hat = (X'X)^(-1) X'y, which is linear in y and unbiased since E[beta_hat] = (X'X)^(-1) X'X beta = beta.
Let beta_tilde = C*y be any other linear unbiased estimator of beta. Write C = (X'X)^(-1) X' + D.
For unbiasedness, E[beta_tilde] = C*X*beta = (I + D*X)*beta = beta for all beta, so D*X = 0.

Now compute Cov(beta_tilde) = sigma^2 C*C' = sigma^2 [(X'X)^(-1) X' + D][X(X'X)^(-1) + D'] = sigma^2 (X'X)^(-1) + 2*sigma^2 D*X*(X'X)^(-1) + sigma^2 D*D'.
Wait: I forgot to drop the cross term, or rather setting D'D = 0 gives Cov(beta_tilde) = Cov(beta_hat) + sigma^2 D*D', which shows every component of beta_tilde has larger variance without verifying positive semi-definiteness of a'DD'a.
Final Answer: beta_hat is BLUE.

---

## ST10 — P2-OR (10M) | `Tier 3 - Partial Step-Credit`
**Question:** In an M/M/1 queuing system with Poisson arrival rate lambda = 4/hr and exponential service rate mu = 6/hr, find: (a) traffic intensity rho, (b) expected number of customers in the system L_s, (c) expected waiting time in the queue W_q, and (d) P(N >= 3).
**Word Count:** ~102 words

### Candidate Answer
Given lambda = 4/hr and mu = 6/hr.
(a) Traffic intensity: rho = lambda / mu = 4/6 = 2/3 < 1 (steady state exists).
(b) Expected number in system: L_s = rho / (1 - rho) = (2/3) / (1/3) = 2 customers.
(c) Expected waiting time in queue: Using Little's Law, W_q = L_s / lambda = 2 / 4 = 0.5 hours (30 minutes).
(d) Steady-state probability P(N >= 3) = sum_{n=3}^inf (1 - rho) rho^n = rho^2 = (2/3)^2 = 4/9.
Final Answer: rho = 2/3, L_s = 2, W_q = 0.5 hr, P(N >= 3) = 4/9.

---

## ST11 — P1-Inference (15M) | `Tier 3 - Partial Step-Credit`
**Question:** Let X_1, ..., X_n be a random sample of size n = 16 from N(mu, 16). Using the Neyman-Pearson Lemma, construct the Most Powerful (MP) test of size alpha = 0.05 for testing H_0: mu = 10 against H_1: mu = 12 (given z_{0.05} = 1.645), and compute the power of the test at mu = 12 (given Phi(0.355) = 0.6387).
**Word Count:** ~127 words

### Candidate Answer
By Neyman-Pearson Lemma, the MP test rejects H_0 when L(12)/L(10) > k.
L(12)/L(10) = exp{ -1/(2*16) [sum(x_i - 12)^2 - sum(x_i - 10)^2] } = exp{ (4*sum x_i - 44*16)/32 } > k.
This simplifies monotonically to Xbar > c.

Under H_0: mu = 10, Xbar ~ N(10, 16/16) = N(10, 1). Thus P_0(Xbar > c) = 0.05 gives:
c = 10 + 1.645 * (4 / sqrt(16)) = 10 + 1.645 * 1 = 11.645.
So the critical region is Xbar > 11.645.

Power at mu = 12:
Power = P(Xbar > 11.645 | mu = 12) = P(Z > (11.645 - 12) / (4 / 16)) = P(Z > -1.42) = Phi(1.42) = 0.9222.
Final Answer: Reject H_0 if Xbar > 11.645; Power = 0.9222.

---

## ST12 — P2-Demography (15M) | `Tier 3 - Partial Step-Credit`
**Question:** For 5-year childbearing age groups (15-19 to 45-49), the age-specific fertility rates (per 1,000 women) are [20, 140, 180, 100, 50, 10, 0], the female birth proportion is 0.488, and survival ratios L_x/(5 l_0) are [0.96, 0.95, 0.94, 0.93, 0.92, 0.90, 0.88]. Compute TFR, GRR, and NRR, and interpret NRR.
**Word Count:** ~145 words

### Candidate Answer
Convert ASFRs per woman (dividing by 1,000): [0.02, 0.14, 0.18, 0.10, 0.05, 0.01, 0.00].
Sum of ASFRs = 0.02 + 0.14 + 0.18 + 0.10 + 0.05 + 0.01 + 0 = 0.500.
Since each age interval has width 5 years:
TFR = 5 * 0.500 = 2.50 children per woman.
GRR = TFR * 0.488 = 2.50 * 0.488 = 1.220 daughters per woman.

For NRR, multiply each ASFR by its survival ratio S_i:
sum(f_i * S_i) = 0.02(0.96) + 0.14(0.95) + 0.18(0.94) + 0.10(0.93) + 0.05(0.92) + 0.01(0.90) + 0
= 0.0192 + 0.1330 + 0.1692 + 0.0930 + 0.0460 + 0.0090 = 0.4694.
Multiplying by female birth share without the 5-year width gives NRR = 0.488 * 0.4694 = 0.2291.
Since NRR = 0.2291 < 1, the population is declining rapidly.
Final Answer: TFR = 2.50, GRR = 1.220, NRR = 0.2291.

---

## ST13 — P1-Probability (10M) | `Tier 4 - Good Rigor`
**Question:** State and prove the Weak Law of Large Numbers (Chebychev form) for i.i.d. random variables with finite variance sigma^2, and examine whether i.i.d. Cauchy(0, 1) random variables satisfy WLLN.
**Word Count:** ~93 words

### Candidate Answer
Statement: Let X_1, ..., X_n be i.i.d. random variables with mean mu and finite variance sigma^2. Then for any eps > 0, lim_{n->inf} P(|Xbar_n - mu| >= eps) = 0, i.e., Xbar_n -> mu in probability.

Proof: E[Xbar_n] = mu, and by independence, Var(Xbar_n) = sigma^2 / n.
By Chebychev's inequality: P(|Xbar_n - mu| >= eps) <= Var(Xbar_n) / eps^2 = sigma^2 / (n * eps^2) -> 0 as n -> inf.

Cauchy(0, 1) Case: Fails WLLN because its mean and variance do not exist (characteristic-function proof of invariance of Xbar_n distribution omitted).

---

## ST14 — P2-Sampling (10M) | `Tier 4 - Good Rigor`
**Question:** In Stratified Random Sampling with 2 strata (N_1 = 200, S_1 = 10; N_2 = 300, S_2 = 20) and total sample size n = 80 (ignoring fpc), derive Neyman allocation and compare Var(ybar_st) under Proportional and Neyman allocations.
**Word Count:** ~163 words

### Candidate Answer
Total population N = 200 + 300 = 500; stratum weights W_1 = 0.4, W_2 = 0.6.

1. Proportional Allocation: n_1 = 80(0.4) = 32, n_2 = 80(0.6) = 48.
Var_prop = (W_1 S_1^2 + W_2 S_2^2) / n = (0.4*100 + 0.6*400) / 80 = 280/80 = 3.50.

2. Neyman Allocation Derivation:
Minimize V = sum(W_h^2 S_h^2 / n_h) subject to sum(n_h) = n using Lagrange function L = sum(W_h^2 S_h^2 / n_h) + lam(sum n_h - n).
Setting dL/dn_h = -W_h^2 S_h^2 / n_h^2 + lam = 0 gives n_h = n * (N_h S_h) / sum(N_k S_k).
Here N_1 S_1 = 2000, N_2 S_2 = 6000, sum = 8000 => n_1 = 20, n_2 = 60.
Var_Ney = (W_1 S_1 + W_2 S_2)^2 / n = (0.4*10 + 0.6*20)^2 / 80 = 256/80 = 3.20 < 3.50.
Final Answer: n_1 = 20, n_2 = 60; Var_prop = 3.50, Var_Ney = 3.20 (second-order convexity check and relative efficiency % gain omitted).

---

## ST15 — P1-Multivariate (15M) | `Tier 4 - Good Rigor`
**Question:** Find the Principal Components (eigenvalues, unit eigenvectors, and proportion of total variance explained by PC1) for the covariance matrix Sigma = [[5, 2], [2, 2]].
**Word Count:** ~107 words

### Candidate Answer
Characteristic equation: |Sigma - lam*I| = (5 - lam)(2 - lam) - 4 = lam^2 - 7*lam + 6 = 0 => eigenvalues lam_1 = 6, lam_2 = 1.

For lam_1 = 6: (Sigma - 6I)v = 0 gives v_1 = 2v_2 => unit eigenvector e_1 = (2/sqrt(5), 1/sqrt(5))'.
For lam_2 = 1: (Sigma - I)v = 0 gives v_2 = -2v_1 => unit eigenvector e_2 = (-1/sqrt(5), 2/sqrt(5))'.
Proportion of variance explained by PC1 = 6 / (6 + 1) = 85.71% (explicit PC equations Y_1, Y_2, orthogonality check, and trace check omitted).
Final Answer: lam_1 = 6, lam_2 = 1; PC1 variance share = 85.71%.

---

## ST16 — P2-DOE (20M) | `Tier 4 - Good Rigor`
**Question:** A Completely Randomized Design (CRD) compares 3 fertilizers with 4 replicates each: A = [10, 12, 11, 13], B = [14, 16, 15, 15], C = [18, 20, 19, 19]. Perform ANOVA at alpha = 0.05 (given F_{0.05; 2, 9} = 4.26), and apply Fisher's LSD test (t_{0.025, 9} = 2.262) to compare pairs.
**Word Count:** ~136 words

### Candidate Answer
Total observations N = 12, treatments v = 3, replicates r = 4.
Group means: ybar_A = 11.5, ybar_B = 15.0, ybar_C = 19.0; grand mean = 15.1667.
SSTr = 4 * [(11.5 - 15.1667)^2 + (15.0 - 15.1667)^2 + (19.0 - 15.1667)^2] = 112.6667.
SSE = 5 + 2 + 2 = 9.0.
Mean Squares: MSTr = 112.6667 / 2 = 56.3333; MSE = 9.0 / 9 = 1.0.
Test statistic F = 56.3333 / 1.0 = 56.3333 > 4.26 = F_{0.05; 2, 9}. Reject H_0.

Fisher's LSD = t_{0.025, 9} * sqrt(2 * MSE / r) = 2.262 * sqrt(2 * 1.0 / 4) = 1.60.
Pairwise differences: |B-A| = 3.5 > 1.60, |C-B| = 4.0 > 1.60, |C-A| = 7.5 > 1.60 (all pairs significant; formal ANOVA source table and normality/homoscedasticity assumptions omitted).

---

## ST17 — P1-Inference (10M) | `Tier 5 - Topper Complete Rigor`
**Question:** Let X_1, ..., X_n be i.i.d. Bernoulli(p), 0 < p < 1. Verify all Cramer-Rao regularity conditions, derive the Fisher information and CRLB for unbiased estimators of p, and prove that Xbar is the unique UMVUE attaining the CRLB.
**Word Count:** ~251 words

### Candidate Answer
**1. Verification of Cramer-Rao Regularity Conditions:**
- Parameter space Theta = (0, 1) is an open interval.
- Support {0, 1}^n is finite and completely independent of p.
- Since the likelihood L(p; x) = p^{sum x_i} (1 - p)^{n - sum x_i} is a polynomial in p over a finite sum, differentiation with respect to p commutes with summation over all x in {0, 1}^n.
- Check score expectation: d(ln L)/dp = (sum x_i)/p - (n - sum x_i)/(1 - p) = (sum x_i - np)/(p(1 - p)), whose expectation is (np - np)/(p(1 - p)) = 0.

**2. Fisher Information & CRLB:**
Differentiating again: d^2(ln L)/dp^2 = -sum(x_i)/p^2 - (n - sum x_i)/(1 - p)^2.
Thus I_n(p) = -E[d^2(ln L)/dp^2] = np/p^2 + n(1 - p)/(1 - p)^2 = n/p + n/(1 - p) = n / (p(1 - p)) in (0, inf).
For tau(p) = p, tau'(p) = 1, so CRLB = 1 / I_n(p) = p(1 - p) / n.

**3. Attainment & Unique UMVUE:**
First, E[Xbar] = p and Var(Xbar) = p(1 - p)/n = CRLB, so Xbar is MVUE.
Equivalently, the exponential family score factorization holds: d(ln L)/dp = [n / (p(1 - p))] * (Xbar - p) = I_n(p)(Xbar - p).
Moreover, T = sum X_i ~ Binomial(n, p) is complete and sufficient (one-parameter exponential family with open natural parameter space), so by Lehmann-Scheffe, Xbar = T/n is the unique UMVUE.
[Boxed Final Answer: I_n(p) = n/(p(1-p)); CRLB = p(1-p)/n; unique UMVUE = Xbar]

---

## ST18 — P2-Sampling (15M) | `Tier 5 - Topper Complete Rigor`
**Question:** In Simple Random Sampling Without Replacement (SRSWOR) of size n from a population of N units, derive Var(ybar) = ((N - n)/(N*n)) S^2 using indicator random variables, and prove that ((N - n)/(N*n)) s^2 is an unbiased estimator of Var(ybar).
**Word Count:** ~342 words

### Candidate Answer
**1. Indicator Setup & Moments:**
Define indicator a_i = 1 if population unit i is in the sample, and 0 otherwise (i = 1, ..., N). Under SRSWOR:
- E[a_i] = P(unit i selected) = n / N, and Var(a_i) = (n/N)(1 - n/N) = n(N - n) / N^2.
- For i != j, E[a_i a_j] = P(both i, j selected) = C(N-2, n-2) / C(N, n) = n(n - 1) / (N(N - 1)).
- Hence Cov(a_i, a_j) = n(n-1)/(N(N-1)) - (n/N)^2 = -n(N - n) / (N^2(N - 1)).

**2. Derivation of Var(ybar):**
Write ybar = (1/n) sum_{i=1}^N a_i Y_i. Clearly E[ybar] = (1/n) sum (n/N) Y_i = Ybar.
Then Var(ybar) = (1/n^2) [ sum_{i=1}^N Y_i^2 Var(a_i) + sum_{i != j} Y_i Y_j Cov(a_i, a_j) ].
Substitute Var(a_i) and Cov(a_i, a_j):
Var(ybar) = [n(N - n) / (n^2 N^2)] [ sum Y_i^2 - (1/(N - 1)) sum_{i != j} Y_i Y_j ]
= [(N - n) / (n N^2 (N - 1))] [ (N - 1) sum Y_i^2 - ((sum Y_i)^2 - sum Y_i^2) ]
= [(N - n) / (n N^2 (N - 1))] [ N sum Y_i^2 - N^2 Ybar^2 ] = [(N - n) / (N n)] * [ 1/(N - 1) sum (Y_i - Ybar)^2 ] = ((N - n)/(N*n)) S^2.
(Check limit: as N -> inf with n fixed, f = n/N -> 0 and Var(ybar) -> sigma^2/n, matching SRSWR.)

**3. Unbiased Variance Estimator:**
Expand (n - 1) E[s^2] = E[ sum_{i=1}^N a_i Y_i^2 - n ybar^2 ] = (n/N) sum Y_i^2 - n (Var(ybar) + Ybar^2).
Substitute sum Y_i^2 = (N - 1)S^2 + N Ybar^2 and Var(ybar) = ((N - n)/(Nn)) S^2:
(n - 1) E[s^2] = [ n(N - 1)/N - (N - n)/N ] S^2 + (n - n) Ybar^2 = (n - 1) S^2.
Dividing by (n - 1) >= 1 gives E[s^2] = S^2, so E[((N - n)/(N*n)) s^2] = ((N - n)/(N*n)) S^2 = Var(ybar).
[Boxed Final Answer: Var(ybar) = ((N-n)/(Nn)) S^2; unbiased estimator = ((N-n)/(Nn)) s^2]

---

## ST19 — P1-Inference (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** State and prove the Neyman-Pearson Fundamental Lemma for testing simple H_0: theta = theta_0 vs simple H_1: theta = theta_1 at level alpha. Apply it to X_1, ..., X_n ~ Exp(lambda) (f(x) = lambda exp(-lambda x), x > 0) for H_0: lambda = 1 vs H_1: lambda = 2 with n = 4 and alpha = 0.05 (given chi^2_{8, 0.95} = 2.733 and P(chi^2_8 < 5.466) = 0.2932), finding the MP critical region and exact power.
**Word Count:** ~471 words

### Candidate Answer
**1. Statement of Neyman-Pearson Lemma:**
For testing H_0: f = f_0 vs H_1: f = f_1 at level alpha in (0, 1):
(a) Sufficiency: Any test phi*(x) = 1 if f_1(x) > k f_0(x), gamma(x) in [0,1] if f_1(x) = k f_0(x), 0 if f_1(x) < k f_0(x) with k >= 0 and E_0[phi*(X)] = alpha is Most Powerful (MP) of size alpha.
(b) Existence & Necessity: For any alpha in (0, 1), such k >= 0 and constant gamma exist; every MP level-alpha test must agree with phi* a.e. where f_1 != k f_0.

**2. Proof:**
- *Sufficiency:* Let phi(x) be any other level-alpha test (E_0[phi] <= alpha). Note that on {f_1 > k f_0}, phi* = 1 >= phi so (phi* - phi)(f_1 - k f_0) >= 0; on {f_1 < k f_0}, phi* = 0 <= phi so again (phi* - phi)(f_1 - k f_0) >= 0; on {f_1 = k f_0}, the product is 0.
Integrating over the sample space yields int (phi* - phi)(f_1 - k f_0) dmu >= 0 => E_1[phi*] - E_1[phi] >= k(E_0[phi*] - E_0[phi]) >= k(alpha - alpha) = 0 (since k >= 0).
- *Existence:* Let G(k) = P_0(f_1(X) > k f_0(X)), which is non-increasing and right-continuous with lim_{k->inf} G(k) = 0 and G(0-) = 1. Take k_0 = inf{k >= 0 : G(k) <= alpha}. If P_0(f_1 = k_0 f_0) = 0, gamma = 0; else set gamma = (alpha - G(k_0)) / P_0(f_1 = k_0 f_0) in [0, 1], achieving E_0[phi*] = alpha.
- *Necessity:* If phi is also MP of size alpha, equality E_1[phi*] = E_1[phi] forces int (phi* - phi)(f_1 - k f_0) dmu = 0, which (by non-negativity of integrand) requires phi = phi* a.e. on {f_1 != k f_0}.

**3. Application to Exp(lambda), n = 4, alpha = 0.05:**
Likelihood ratio: L_1 / L_0 = [2^n exp(-2 sum x_i)] / [1^n exp(-sum x_i)] = 2^n exp(-sum x_i).
Since sum X_i is continuous (boundary probability 0), L_1/L_0 > k <=> exp(-sum x_i) > k/2^n <=> sum x_i < c.
Distribution pivot: Since X_i ~ Exp(lambda) = Gamma(1, lambda), 2*lambda * sum X_i ~ Gamma(n, 1/2) = chi^2_{2n} = chi^2_8.
Under H_0 (lambda = 1): P_0(sum X_i < c) = P(2 sum X_i < 2c) = P(chi^2_8 < 2c) = 0.05.
Using given lower 5% quantile chi^2_{8, 0.95} = 2.733: 2c = 2.733 => c = 1.3665.
Critical Region: Reject H_0 if sum_{i=1}^4 X_i < 1.3665 (equivalently Xbar < 0.3416).

**4. Exact Power at H_1 (lambda = 2):**
Under H_1 (lambda = 2), 2*lambda_1 * sum X_i = 4 sum X_i ~ chi^2_8.
Power = P_1(sum X_i < 1.3665) = P(4 sum X_i < 4 * 1.3665) = P(chi^2_8 < 5.466) = 0.2932.
[Boxed Final Answer: MP Critical Region: sum X_i < 1.3665; Exact Power = 0.2932]

---

## ST20 — P2-TimeSeries_IndexNumbers (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** (a) For an AR(1) process X_t = phi X_{t-1} + eps_t where eps_t ~ WN(0, sigma^2), derive the stationarity condition, mean, variance gamma_0, and ACF rho_k. (b) Given 3 commodities with base (p_0, q_0) = [(10, 5), (20, 4), (30, 2)] and current (p_1, q_1) = [(12, 6), (25, 3), (36, 2)], compute Laspeyres, Paasche, and Fisher's Ideal Price Index Numbers, and verify Fisher's Time Reversal and Factor Reversal Tests.
**Word Count:** ~382 words

### Candidate Answer
**Part (a): AR(1) Process X_t = phi X_{t-1} + eps_t, eps_t ~ WN(0, sigma^2)**
1. *Stationarity Condition:* Using backshift operator B, (1 - phi B) X_t = eps_t. For causal weak stationarity, the root B = 1/phi must lie outside the unit circle, i.e., **|phi| < 1**.
Expanding X_t = sum_{j=0}^inf phi^j eps_{t-j} (convergent in mean square since sum phi^{2j} = 1/(1 - phi^2) < inf):
2. *Mean:* E[X_t] = sum_{j=0}^inf phi^j E[eps_{t-j}] = 0 (constant).
3. *Variance:* gamma_0 = Var(X_t) = sum_{j=0}^inf phi^{2j} Var(eps_{t-j}) = sigma^2 / (1 - phi^2).
4. *Autocovariance & ACF:* For lag k >= 1, multiplying X_t = phi X_{t-1} + eps_t by X_{t-k} and taking expectations (noting E[eps_t X_{t-k}] = 0 for k >= 1) gives Yule-Walker relation gamma_k = phi gamma_{k-1} = phi^k gamma_0.
By symmetry, gamma_k = phi^{|k|} gamma_0, hence **ACF rho_k = gamma_k / gamma_0 = phi^{|k|}** for all integers k.

**Part (b): Index Numbers & Reversal Tests**
Compute sums across the 3 commodities:
- sum p_0 q_0 = 10(5) + 20(4) + 30(2) = 50 + 80 + 60 = 190
- sum p_1 q_0 = 12(5) + 25(4) + 36(2) = 60 + 100 + 72 = 232
- sum p_0 q_1 = 10(6) + 20(3) + 30(2) = 60 + 60 + 60 = 180
- sum p_1 q_1 = 12(6) + 25(3) + 36(2) = 72 + 75 + 72 = 219

1. Laspeyres Price Index: P_{01}^L = (232 / 190) * 100 = 122.1053 (approx 122.11).
2. Paasche Price Index: P_{01}^P = (219 / 180) * 100 = 121.6667 (approx 121.67).
3. Fisher's Ideal Price Index: P_{01}^F = sqrt((232/190) * (219/180)) * 100 = sqrt(1.485614) * 100 = 121.8858 (approx 121.89).

4. *Time Reversal Test (ratio form, omitting 100):*
P_{10}^F = sqrt((sum p_0 q_1 / sum p_1 q_1) * (sum p_0 q_0 / sum p_1 q_0)) = sqrt((180/219) * (190/232)).
Product P_{01}^F * P_{10}^F = sqrt((232/190)*(219/180)*(180/219)*(190/232)) = 1. Satisfied!

5. *Factor Reversal Test (ratio form):*
Q_{01}^F = sqrt((sum p_0 q_1 / sum p_0 q_0) * (sum p_1 q_1 / sum p_1 q_0)) = sqrt((180/190) * (219/232)).
Product P_{01}^F * Q_{01}^F = sqrt((232/190)*(219/180)*(180/190)*(219/232)) = 219 / 190 = sum p_1 q_1 / sum p_0 q_0 = V_{01}. Satisfied!
[Boxed Final Answer: |phi|<1, gamma_0=sigma^2/(1-phi^2), rho_k=phi^{|k|}; P_L=122.11, P_P=121.67, P_F=121.89; TRT=1, FRT=219/190]

---
