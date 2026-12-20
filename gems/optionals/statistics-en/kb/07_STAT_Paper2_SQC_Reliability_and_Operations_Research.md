# 07 — Paper II Rubric: SQC, Reliability & Operations Research

## 1. Statistical Quality Control (SQC) & Reliability (`10M–20M`)
### Control Charts (3-Sigma Limits)
- **Variables ($\bar{X}$ and $R$ Charts, subgroup size $n$):**
  - $\bar{X}$ Chart: $UCL = \bar{\bar{X}} + A_2 \bar{R}$, $CL = \bar{\bar{X}}$, $LCL = \bar{\bar{X}} - A_2 \bar{R}$ (where $A_2 = \frac{3}{d_2\sqrt{n}}$).
  - $R$ Chart: $UCL = D_4 \bar{R}$, $CL = \bar{R}$, $LCL = D_3 \bar{R}$ (note $D_3 = 0$ for $n \le 6$).
  - **Process Capability:** $\hat{\sigma} = \bar{R}/d_2$ (ONLY valid when $R$-chart is in statistical control!); $C_p = \frac{USL - LSL}{6\hat{\sigma}}$, $C_{pk} = \min\left(\frac{USL - \bar{\bar{X}}}{3\hat{\sigma}}, \frac{\bar{\bar{X}} - LSL}{3\hat{\sigma}}\right)$. Interpretation: $C_p \ge 1.33$ capable, $C_p < 1$ incapable.
- **Attributes Charts:**
  - $p$-chart (fraction defective): $\bar{p} \pm 3\sqrt{\frac{\bar{p}(1-\bar{p})}{n}}$ (truncate $LCL$ at $0$ if negative!).
  - $np$-chart: $n\bar{p} \pm 3\sqrt{n\bar{p}(1-\bar{p})}$.
  - $c$-chart (defects per unit): $\bar{c} \pm 3\sqrt{\bar{c}}$; $u$-chart: $\bar{u} \pm 3\sqrt{\bar{u}/n}$.

### Acceptance Sampling & Reliability
- **Single Sampling Plan $(N, n, c)$:** $P_a(p) = \sum_{d=0}^c \binom{n}{d} p^d (1-p)^{n-d}$ (Poisson/Binomial); $AOQ \approx \frac{P_a(p) p (N-n)}{N}$; $ATI = n + (1 - P_a(p))(N - n)$.
- **Reliability:** $R(t) = 1 - F(t) = \exp\left(-\int_0^t h(u)\,du\right)$; hazard rate $h(t) = f(t)/R(t)$.
  - **Series ($n$ independent):** $R_s(t) = \prod R_i(t)$, $h_s(t) = \sum h_i(t)$.
  - **Parallel ($n$ independent):** $R_p(t) = 1 - \prod [1 - R_i(t)]$.

---

## 2. Operations Research (`10M–20M`)
### Linear Programming & Simplex Method
- **Mandatory Tableau Steps:**
  1. Introduce slack ($+s_i$), surplus ($-s_i$), and artificial ($+A_i$) variables; state non-negativity $x_j, s_i, A_i \ge 0$.
  2. Set up initial Simplex tableau with $c_j$, basis $B$, $c_B$, $x_B$, $z_j = \sum c_{Bi} y_{ij}$, and net evaluation $z_j - c_j$ (or $c_j - z_j$—state sign convention clearly!).
  3. **Optimality:** For maximization using $z_j - c_j$, optimal iff $z_j - c_j \ge 0\;\forall j$; most negative $z_j - c_j$ enters.
  4. **Minimum Ratio Test:** $\min \{x_{Bi}/y_{ik} : y_{ik} > 0\}$ (ignore $y_{ik} \le 0$! If all $y_{ik} \le 0 \implies$ **unbounded**).
  5. **Pivot & Row Operations:** Recompute every row carefully; verify final $x_B$ satisfies all original constraints and recompute $Z$.
- **Duality:** Weak duality ($c'x \le b'y$), Strong duality ($Z^* = W^*$), Complementary slackness ($u_i s_i = 0$).

### Transportation, Assignment & Queuing
- **Transportation:** Balance $\sum a_i = \sum b_j$ (add dummy row/col with cost $0$ if unbalanced); initial BFS via **VAM**; verify non-degeneracy ($m+n-1$ occupied cells, else add $\epsilon$); **MODI ($u_i + v_j = c_{ij}$)** on occupied cells, check $\Delta_{ij} = c_{ij} - u_i - v_j \ge 0$ on empty cells.
- **Queuing (`M/M/1` with $\rho = \lambda/\mu < 1$):**
  - Steady-state: $P_n = (1-\rho)\rho^n$, $P(N \ge k) = \rho^k$ (**Trap:** NOT $\rho^{k-1}$!).
  - $L_s = \frac{\rho}{1-\rho} = \frac{\lambda}{\mu-\lambda}$, $L_q = \frac{\rho^2}{1-\rho} = \frac{\lambda^2}{\mu(\mu-\lambda)}$.
  - Little's Law: $W_s = \frac{L_s}{\lambda} = \frac{1}{\mu-\lambda}$, **$W_q = \frac{L_q}{\lambda} = \frac{\rho}{\mu-\lambda}$** (**Trap:** Do NOT confuse $W_q$ with $W_s$!).
- **Inventory (Basic EOQ):** $Q^* = \sqrt{\frac{2 D C_o}{C_h}}$, $T^* = Q^*/D$, $TC^* = \sqrt{2 D C_o C_h}$.
