# 07 — Paper II Calibration Anchors (OR, Operations, Strategy, IB & Governance)

## Anchor A — 15M Operations Research Numerical (`Paper II, Sec A — PERT & Critical Path`)
**Prompt:** *Given project activities with $(a, m, b)$ durations in weeks, compute Expected Time ($t_e$) and Variance ($\sigma^2$), identify the Critical Path, and evaluate PERT's limitations in Indian EPC projects.* (`15M`)

- **Formula Fabrication (`2.5 / 15`, Tier 1):** Uses $t_e = (a + m + b)/3$ instead of $(a + 4m + b)/6$, or computes variance as $(b - a)/6$ without squaring, or sums variances of *all* activities instead of only critical-path activities -> Penalized under Guardrail #3.
- **Omitted Sub-Part (`5.0 / 15`, Tier 2):** Computes exact $t_e$, $\sigma^2$, and Critical Path cleanly, but completely omits PERT limitations and Indian EPC/infrastructure context -> HARD-CAPPED `<= 6.0 / 15` (Guardrail #2).
- **Average (`7.0 / 15`, Tier 3):** Correct tabular $t_e$ and $\sigma^2$ + identifies Critical Path duration, brief 2-line textbook critique (assumes Beta distribution), no Indian EPC context.
- **Topper (`10.5 / 15`, Tier 5):** Full 8-column PERT table + network path comparison + $\sigma_{CP} = \sqrt{\sum \sigma_i^2}$ + **Critical Critique** (*resource-constraint blindness vs Goldratt's Critical Chain Project Management (CCPM), merge-event bias underestimating delay*) + **PM GatiShakti / NHAI EPC crashing & time-cost trade-off** link.

---

## Anchor B — 15M Operations Numerical + Theory (`Paper II, Sec A — EOQ & Bullwhip`)
**Prompt:** *Calculate EOQ ($D = 12,000$ units/yr, $S = \text{Rs } 400$/order, $H = \text{Rs } 24$/unit/yr), number of orders, and total relevant inventory cost. Examine how JIT and the Bullwhip Effect modify classical EOQ in Indian auto/FMCG supply chains.* (`15M`)

- **Average (`6.5 / 15`, Tier 3):** Solves $Q^* = \sqrt{2(12000)(400)/24} = 632.46$ units (`~632`), Orders $\approx 19$, $TC \approx \text{Rs } 15,179$, with a brief textbook paragraph on JIT eliminating inventory.
- **Good (`8.5 / 15`, Tier 4):** Clean EOQ table verifying $Ordering\ Cost = Holding\ Cost$ (`Rs 7,589.47` each), notes EOQ assumptions (constant demand, zero stockout), and defines **Lee's Bullwhip Effect** via order batching.
- **Topper (`10.5 / 15`, Tier 5):** Exact EOQ + sensitivity note ($TC$ flat near $Q^*$) + **P1↔P2 bridge** (linking holding cost $H$ to **Working Capital / WACC**) + **Bullwhip 4 drivers** (demand signal, batching, price promotion, shortage gaming) + **Maruti Suzuki Manesar JIT vendor-park & ITC e-Choupal/CPFR** application.

---

## Anchor C — 20M Strategic Management & Governance (`Paper II, Sec B — Porter, RBV & IBC/SEBI`)
**Prompt:** *Contrast Porter's Industrial Organisation (I/O) positioning model with Barney's Resource-Based View (VRIO), and apply both to explain corporate turnarounds and governance accountability under India's IBC 2016 & SEBI BRSR Core.* (`20M`)

- **Generic MBA Trap (`6.5 / 20`, Tier 2):** Writes broadly about *"strong leadership, reducing debt, cutting costs, and ethical business"* without Five Forces, VRIO, Core Competence, or IBC/SEBI specifics -> Capped `<= 8.5 / 20`.
- **Good (`11.5 / 20`, Tier 4):** Clear Porter vs VRIO comparative table + **Prahalad–Hamel Core Competence** (`3 tests`), applies to Tata Steel/Air India, but misses SEBI BRSR Core or P1 capital-structure/WACC link.
- **Topper (`14.5 / 20`, Tier 5):** Full **I/O (Outside-In) vs RBV (Inside-Out) Matrix** + **VRIO test** + **P1↔P2 bridge** (Jensen–Meckling agency costs & P1 WACC distress under **IBC Sec 12A/29A** creditor-in-control resolution) + **SEBI LODR & BRSR Core** (`9` assured ESG KPIs) + **Tata/Air India Vihaan.AI & ITC asset-right hotel demerger** (`2025–27`).
