# 09 — Paper II Verified Bank: OR, Operations/SCM, MIS, Strategy & IB

## 1. Operations Research (OR) & Quantitative Models
- **Linear Programming (LP):** Decision variables ($x_j \ge 0$), Linear Objective ($Max/Min\ Z = \sum c_j x_j$), Linear Constraints ($\sum a_{ij}x_j \le b_i$). **Simplex Method** moves between adjacent basic feasible vertices; **Duality** yields **Shadow Prices** (marginal value of relaxing constraint $i$ by 1 unit).
- **PERT / CPM:**
  - Expected Time: $t_e = \frac{a + 4m + b}{6}$; Variance: $\sigma^2 = \left(\frac{b - a}{6}\right)^2$.
  - Critical Path = longest-duration path (Zero Total Float); Project SD $\sigma_{CP} = \sqrt{\sum_{i \in CP} \sigma_i^2}$; Completion probability $P(T \le T_s) = \Phi\!\left(\frac{T_s - T_e}{\sigma_{CP}}\right)$.
  - **CPM Crashing:** Crash critical activities with lowest crash cost slope $\frac{CC - NC}{NT - CT}$ first.
  - **Limitation:** Ignores resource contention (addressed by **Goldratt's CCPM**) and merge-event underestimation bias.
- **Decision Theory:** *Uncertainty*: **Maximin** (Wald), **Maximax**, **Minimax Regret** (Savage), **Hurwicz** ($\alpha$ optimism). *Risk*: **EMV**, **EVPI = EPPI - Max(EMV)**.
- **Queuing ($M/M/1$):** Utilization $\rho = \lambda/\mu < 1$; $L_q = \frac{\rho^2}{1-\rho}$; $W_q = \frac{\lambda}{\mu(\mu-\lambda)}$.

## 2. Production, Operations & Supply Chain Management
- **Inventory:** **EOQ** $Q^* = \sqrt{\frac{2DS}{H}}$; Total Cost $TC(Q^*) = \sqrt{2DSH}$; Reorder Point $ROP = \bar{d}L + z\sigma_d\sqrt{L}$. Classification: **ABC** (annual usage value) $\times$ **VED** (criticality) matrix.
- **Quality & Lean:** **Six Sigma** ($3.4$ DPMO with $\pm 1.5\sigma$ shift; **DMAIC** vs **DMADV**); **Taiichi Ohno TPS/JIT** (7 Wastes / *Muda*, Kanban pull, Poka-Yoke, Kaizen).
- **SCM:** **Lee, Padmanabhan & Whang (1997) Bullwhip Effect** — variance amplification upstream caused by (1) demand signal processing, (2) order batching, (3) price fluctuations, (4) rationing/shortage gaming. Fixes: **VMI, CPFR, EDLP, EDI/ONDC**. **SCOR Model**: *Plan, Source, Make, Deliver, Return, Enable*.

## 3. MIS & Business Analytics
- **Architecture:** **TPS** (operational) $\to$ **MIS** (structured) $\to$ **DSS** (semi-structured) $\to$ **ERP** (single enterprise ledger). **OLTP** (row-level transactions) vs **OLAP** (multi-dimensional warehousing/BI).
- **Analytics Ladder:** Descriptive (*what happened*) $\to$ Diagnostic (*why*) $\to$ Predictive (*ML forecasting*) $\to$ Prescriptive (*LP/OR optimization*).
- **AI & Data Governance:** Enterprise GenAI/RAG requires model risk management, drift monitoring, and **DPDP Act 2023** compliance (Consent Managers, Significant Data Fiduciary DPIA).

## 4. Strategic Management & International Business
- **Michael Porter:** **Five Forces** (Rivalry, New Entrants, Substitutes, Buyer Power, Supplier Power); **Generic Strategies** (Cost Leadership, Differentiation, Focus — avoid *Stuck in the Middle*); **Value Chain** (Primary vs Support); **Diamond Model** (Factor, Demand, Related/Supporting, Strategy/Rivalry).
- **Resource-Based View (Jay Barney):** Competitive advantage requires **VRIO** (*Valuable, Rare, Inimitable, Organised*).
- **Prahalad & Hamel (1990):** **Core Competence** (access to wide markets, significant customer value, difficult to imitate).
- **Portfolio & Alignment:** **BCG Matrix**; **GE–McKinsey 9-Cell** (Industry Attractiveness $\times$ Business Strength); **McKinsey 7S** (Hard: *Strategy, Structure, Systems*; Soft: *Shared Values, Style, Staff, Skills*); **Kim & Mauborgne Blue Ocean** (**ERRC Grid**: *Eliminate, Reduce, Raise, Create*); **Kaplan–Norton Balanced Scorecard** (Financial, Customer, Internal Process, Learning & Growth).
- **IB Frameworks:** **John Dunning OLI** (*Ownership, Location, Internalisation*); **Bartlett–Ghoshal I-R Grid** (*Global, Multidomestic, International, Transnational*); **Perlmutter EPRG** (*Ethnocentric, Polycentric, Regiocentric, Geocentric*); **Hofstede** (Power Distance, Individualism, Uncertainty Avoidance, Masculinity, Long-Term Orientation, Indulgence).
