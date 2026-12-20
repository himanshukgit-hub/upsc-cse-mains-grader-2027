# 08 — Paper II Rubric: Time Series, Index Numbers & Demography

## 1. Time Series Analysis (`10M–20M`)
- **Decomposition:** Additive $Y_t = T_t + S_t + C_t + I_t$ (constant seasonal amplitude) vs Multiplicative $Y_t = T_t \times S_t \times C_t \times I_t$ ($\sum S_i = 1200$ or $400$ for percentage seasonal indices).
- **Weak Stationarity:** (i) $E[X_t] = \mu$ constant, (ii) $\text{Var}(X_t) = \gamma_0 < \infty$ constant, (iii) $\text{Cov}(X_t, X_{t-k}) = \gamma_k$ depends only on lag $k$.
- **AR(1) Process $X_t = \phi X_{t-1} + \epsilon_t$, $\epsilon_t \sim WN(0, \sigma^2)$:**
  - **Stationarity Condition:** $|\phi| < 1$ (root of $1 - \phi B = 0$ lies outside unit circle).
  - **Mean:** $E[X_t] = 0$ (or $\mu = c/(1-\phi)$ if intercept $c$ present).
  - **Variance:** $\gamma_0 = \frac{\sigma^2}{1 - \phi^2}$.
  - **Autocovariance & ACF:** $\gamma_k = \phi^k \gamma_0$, **$\rho_k = \phi^{|k|}$** (exponential decay / alternating decay if $\phi < 0$); **PACF** cuts off after lag $1$ ($\phi_{11} = \phi$, $\phi_{kk} = 0$ for $k \ge 2$).
- **MA(1) Process $X_t = \epsilon_t + \theta \epsilon_{t-1}$:** Always stationary; invertible iff $|\theta| < 1$; $\gamma_0 = \sigma^2(1+\theta^2)$, $\rho_1 = \frac{\theta}{1+\theta^2}$ ($|\rho_1| \le 0.5$), $\rho_k = 0$ for $k \ge 2$.

---

## 2. Index Numbers (`10M–20M`)
- **Core Formulas (`0` = base, `1` = current):**
  - Laspeyres Price: $P_{01}^L = \frac{\sum p_1 q_0}{\sum p_0 q_0} \times 100$ (upward bias).
  - Paasche Price: $P_{01}^P = \frac{\sum p_1 q_1}{\sum p_0 q_1} \times 100$ (downward bias).
  - **Fisher's Ideal Price:** $P_{01}^F = \sqrt{P_{01}^L \cdot P_{01}^P}$ (geometric mean; similarly $Q_{01}^F = \sqrt{Q_{01}^L \cdot Q_{01}^P}$).
- **Ideal Tests (in ratio form, i.e., before $\times 100$):**
  1. **Time Reversal Test (TRT):** $P_{01} \cdot P_{10} = 1$ (Fisher satisfies; Laspeyres & Paasche FAIL).
  2. **Factor Reversal Test (FRT):** $P_{01} \cdot Q_{01} = V_{01} = \frac{\sum p_1 q_1}{\sum p_0 q_0}$ (ONLY Fisher satisfies among standard indices!).
  3. **Circular Test:** $P_{01} \cdot P_{12} \cdot P_{20} = 1$ (Fisher FAILS circular test; simple geometric mean of price relatives & Kelly's fixed-weight index satisfy it).

---

## 3. Vital Statistics & Demography (`10M–20M`)
- **Fertility Measures (Watch the 5-year age-group multiplier!):**
  - $ASFR_i = \frac{B_i}{W_i} \times 1000$ (or per woman $f_i = B_i/W_i$).
  - **Total Fertility Rate (TFR):** $TFR = 5 \sum_{i=1}^7 f_i$ (for 5-year age groups 15–19 to 45–49; per woman!).
  - **Gross Reproduction Rate (GRR):** $GRR = TFR \times \frac{\text{Female Births}}{\text{Total Births}}$ (using female-birth proportion, e.g., $0.488$ or $100/205$).
  - **Net Reproduction Rate (NRR):**
    $$NRR = 5 \sum_{i=1}^7 f_i^{\text{female}} \cdot \frac{{}_5L_x}{5 l_0} = 5 \cdot (\text{Female Birth Share}) \sum_{i=1}^7 f_i \cdot S_i$$
    where $S_i = \frac{{}_5L_x}{5 l_0}$ is the survival ratio. **Interpretation:** $NRR = 1 \implies$ exact replacement level; $NRR > 1 \implies$ growing population; $NRR < 1 \implies$ declining population in the long run ($NRR \le GRR \le TFR$).
  - **Trap:** Forgetting the $5$-year width multiplier or dividing by $1000$ wrongly drops the score under Guardrail `#4`.
- **Mortality & Life Tables:**
  - Standardized Death Rate (Direct): $STDR = \frac{\sum m_x^P P_x^S}{\sum P_x^S}$ vs Indirect: $SMR = \frac{\text{Observed Deaths}}{\text{Expected Deaths}}$.
  - Life Table relations ($n$-year width, $n=1$ for complete, $n=5$ for abridged): $d_x = l_x - l_{x+n}$, $q_x = d_x / l_x$, $p_x = 1 - q_x$, $L_x \approx \frac{n}{2}(l_x + l_{x+n})$ (for $x \ge 5$; special separation factor $a_0$ for infant $L_0$), $T_x = \sum_{t \ge x} L_t$, **$e_x^0 = T_x / l_x$**.
- **Logistic Growth:** $P(t) = \frac{K}{1 + b e^{-rt}}$; inflection point at $P = K/2$, $t = (\ln b)/r$.
