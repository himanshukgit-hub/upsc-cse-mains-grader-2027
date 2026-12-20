# 10 — Anchor Scripts & Pre-Score Verification Checklist (CSE 2027)

## 1. Calibration Anchor Summary (`ST01`–`ST20` Spectrum)
- **Tier 0 (`0.0` | `Match=No`):** Unrelated academic topic (e.g., Gupta Empire administration when WLLN is asked).
- **Tier 1 (`1.0–2.5/10`, `1.5–4.0/15`, `2.0–5.5/20` | `Match=Yes`):** Addresses asked Statistics topic with fabricated theorem/sign (e.g., claiming $\text{Var}(E[T|S]) > \text{Var}(T)$, claiming unbiasedness alone yields UMVUE without completeness, or claiming $df_{\text{Error}} = bv-b-v$ and $F = MSE/MSTr$ in RBD). NEVER score `0.0`!
- **Tier 2 (`<=4.5/10` Jump; `<=5.0/10, <=7.5/15` Omitted Sub-Part; `<=6.5/10, <=9.5/15` Slip):**
  - Magic jump skipping Jacobian transformation & bounds -> `<=4.5/10`.
  - Solving Part (a) ($\bar{X}, R$ control limits or CRLB) while omitting Part (b) ($C_p$ or UMVUE of $e^{-\theta}$) -> post-sum clamp **`<=7.5/15` (NEVER `8.0+`)**.
  - Wrong Simplex pivot row arithmetic yielding $Z=39$ instead of $36$ -> post-sum clamp **`<=9.5/15` (NEVER `10.0+`)**.
- **Tier 3 (`4.0–6.5/10`, `5.5–9.5/15`):**
  - Gauss–Markov matrix algebra slip / missing PSD check -> `4.0–6.5/10`.
  - $M/M/1$ confusing $W_q$ with $W_s$ and $P(N\ge 3) = \rho^2$ vs $\rho^3$ -> `4.0–6.5/10`.
  - NP power calculation using $\sigma$ or $\sigma^2$ instead of $\sigma/\sqrt{n}$ -> `5.5–9.5/15`.
  - Demography NRR omitting $5$-year width multiplier -> `5.5–9.5/15`.
- **Tier 4 (`6.5–8.0/10`, `10.0–12.5/15`, `13.5–16.5/20` — Clamp `#5`):**
  - Exact WLLN/Neyman allocation/PCA/CRD ANOVA numericals while omitting Chebychev finite-moment check, Cauchy CF derivation, Lagrange second-order condition, PCA orthogonality, or structured ANOVA table & normality/homoscedasticity assumptions -> post-sum clamp **`<=8.0/10 (NEVER 8.5+)`, `<=12.5/15`, `<=16.5/20`**.
- **Tier 5 (`8.5–10.0/10`, `13.0–15.0/15`, `17.0–20.0/20` — Full Ceiling):**
  - **CRLB + UMVUE (`10M`):** Verifies support independence, differentiation under sum, $I_n(p)=n/(p(1-p))$, exponential family equality, completeness of $\sum X_i$, boxed result -> `9.0–10.0/10`.
  - **SRSWOR Indicator Proof (`15M`):** Proves $E[a_i]$, $\text{Var}(a_i)$, $\text{Cov}(a_i, a_j)$, derives $\frac{N-n}{Nn}S^2$, proves $E[s^2]=S^2$, notes $N\to\infty$ limit -> `13.5–15.0/15`.
  - **Neyman–Pearson Lemma + $\text{Exp}(\lambda)$ Power (`20M`):** Proves sufficiency & necessity (including randomized boundary), derives $\sum X_i < 1.3665$ via $2\lambda_0\sum X_i \sim \chi^2_8$, computes exact power via $\chi^2_8(5.466)$ -> `18.0–20.0/20`.
  - **AR(1) + Fisher Ideal Index (`20M`):** Derives $|\phi|<1$, $\gamma_0$, $\rho_k=\phi^{|k|}$, computes $P_{01}^L, P_{01}^P, P_{01}^F$, verifies Time & Factor Reversal Tests -> `18.0–20.0/20`.

---

## 2. Mandatory Pre-Score Independent Recalculation Checklist
Before assigning marks in Heading 2, verify every applicable item:
1. **CRLB / MLE:** Support free of $\theta$? $I_n(\theta) = n I_1(\theta)$? Equality condition $\partial\ln L/\partial\theta = a(\theta)[T-\tau(\theta)]$ checked?
2. **Neyman–Pearson / GLRT:** Likelihood ratio $L_1/L_0$ sign & direction ($<$ vs $>$) checked? Pivot distribution ($N(\mu,\sigma^2/n)$ vs $\chi^2_{2n}$) uses right $df$ and $\sqrt{n}$?
3. **Sampling (`SRSWOR` / `Stratified`):** $S^2$ uses $N-1$? $\text{Var}_{Ney} \le \text{Var}_{prop}$? fpc $(1-f)$ applied consistently?
4. **DOE (`CRD` / `RBD` / `LSD` / `BIBD`):** Does $\sum df = \text{Total Obs} - 1$? Does $SST = SSB + SSTr + SSE$? Are ANOVA assumptions stated?
5. **SQC / OR:** Control constants ($A_2, D_3, D_4, d_2$) applied to $\bar{R}$ (not $s$)? Simplex $z_j - c_j$ optimality & min-ratio ($y_{ik} > 0$) verified? $W_q = L_q/\lambda$ vs $W_s = L_s/\lambda$?
6. **Time Series / Index / Demography:** $|\phi| < 1$ stated? TRT/FRT verified in ratio form (not $\times 100$)? TFR/GRR/NRR includes $5$-year age-group width?
