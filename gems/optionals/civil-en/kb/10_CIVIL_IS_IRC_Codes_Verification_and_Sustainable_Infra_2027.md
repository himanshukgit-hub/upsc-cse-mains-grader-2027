# 10 — Verification Checklist & `IS`/`IRC` Sustainable Infrastructure Updates (2025–2027)

Use this checklist in **Step 3 (Verification)** and **Step 4/5 (Missing Code Checks & Blueprints)** to audit scripts against CSE 2027 engineering standards.

## 1. Independent Numerical & Dimensional Sanity Checklist
- **Equilibrium & Structural Statics:** Confirm $\sum F_y = 0, \sum M = 0$ on every SFD/BMD; verify $dM/dx = V$ (zero shear = peak BM) and check joint moment balance $\sum M_{\text{joint}} = 0$ in Hardy Cross.
- **RCC & Steel Units (`N–mm` vs `kN–m`):** Convert $M_u$ (`kN-m`) $\times 10^6$ into `N-mm` consistently; check $A_{st} > A_{st,\min}$ and $x_u \le x_{u,\max}$; check `IS 800:2007` rupture vs yielding vs block shear ($T_d = \min(T_{dg}, T_{dn}, T_{db})$).
- **Geotech Net vs Gross:** Always deduct overburden $\gamma D_f$ before dividing by $\text{FOS}$ for net safe bearing capacity $q_{ns}$; check double ($H/2$) vs single ($H$) drainage path in consolidation.
- **OCF, Hydrology & Env:** Check $Fr_1 > 1$ before hydraulic jump and verify $y_2 > y_c > y_1$; check $C_0 + C_1 + C_2 = 1.000$ in Muskingum routing; check base-10 ($10^{-k_D t}$) vs base-$e$ ($e^{-k_e t}$) consistency in BOD kinetics; check $\sigma$ (not $\sigma^2$) in PERT $Z$-score.
- **Surveying & Highways:** Verify $\sum L' = 0, \sum D' = 0$ after Bowditch adjustment and check `single-lane two-way = 2 × SSD`.

---

## 2. `IS` / `IRC` & Sustainable Infrastructure Updates (2025–2027)
Reward candidates who integrate contemporary Indian standards and sustainable engineering practices alongside core calculations:
1. **Low-Carbon Concrete & Blended Cements (`IS 455`, `IS 1489`, `IS 16715`, `IS 383:2016`):**
   - Replacement of OPC with Portland Pozzolana Cement (PPC, fly ash `15–35%`), Portland Slag Cement (PSC, GGBS `25–70%`), and Limestone Calcined Clay Cement (`LC3`, ~30–40% lower embodied $\text{CO}_2$), plus manufactured sand (`M-Sand`) and Recycled Concrete Aggregate (`RCA` up to `20–25%` in plain/low-grade RCC per `IS 383`).
2. **Seismic & Structural Resilience (`IS 1893:2016` / `IS 13920:2016`):**
   - Ductile detailing of RC frames (confining hoops, strong-column weak-beam $\sum M_c \ge 1.4 \sum M_b$) and performance-based seismic retrofit / base isolation for Zones IV & V.
3. **Green Highways & Pavement Updates (`IRC:37-2018`, `IRC:58-2015`, `IRC:SP:120`):**
   - Perpetual flexible pavements (fatigue/rutting strain criteria), Reclaimed Asphalt Pavement (`RAP`), Cold Mix Asphalt, Warm Mix Asphalt, plastic-waste modified bitumen (`IRC:SP:98`), and white-topping overlays on distressed bituminous corridors.
4. **Urban Water, Wastewater Reuse & Climate-Resilient Drainage (`CPHEEO`, `AMRUT 2.0`, `Jal Jeevan Mission`, `IS 10500:2012`):**
   - **Sponge City / Sustainable Urban Drainage Systems (SUDS):** permeable pavements, bioswales, rainwater harvesting recharge shafts, and nature-based wetlands to attenuate urban flash-flood hydrographs.
   - **Circular Wastewater Reuse:** Tertiary treatment (MBR/UF/RO) targeting `<10 mg/L` BOD & TSS for industrial cooling/non-potable reuse, anaerobic sludge digestion with biogas cogeneration, and zero-liquid-discharge (ZLD) trends.
5. **Geomatics & Smart Infrastructure Monitoring:**
   - RTK-GNSS, UAV/LiDAR corridor mapping, BIM (Building Information Modeling) 5D integration with CPM/PERT cost-schedule crashing, and structural health monitoring (SHM) sensors on long-span bridges and tunnels.
