# 04 — Paper II Rubric: Thermodynamics, Fluids, Heat Transfer, IC Engines, Power & RAC

## Step-Marking Weightage for Paper II (`10M / 15M / 20M`)
- **20% Schematic, Cycle Plot & State Table:** Clean `T-s` / `p-v` / `p-h` / psychrometric sketch or velocity triangle + explicit assumptions (ideal gas, steady flow, reversible adiabatic, constant $c_p, c_v$).
- **50% First/Second Law, Transport & Cycle Derivation:** SFEE, isentropic relations, entropy/exergy balance, Navier-Stokes/boundary-layer/shock, Fourier/LMTD/NTU, air-standard or Rankine/VCRS state enthalpies.
- **20% Property & SI Unit Precision:** Absolute `K` (`+273.15`), absolute `kPa`/`bar`, `kJ/kg` vs `kJ/kg·K`, mass flow $\dot{m}$ (`kg/s`) -> power (`kW`).
- **10% Dimensionless / Efficiency Sanity Check:** $\eta_{\text{th}} < \eta_{\text{Carnot}}$, $COP_{\text{HP}} = COP_R + 1$, $0 < \varepsilon < 1$, $Re, Pr, Nu, Bi, M$ checks, boxed answer.

---

## Topic-Specific Evaluation Rules (`MECH-P2`)

### 1. Thermodynamics
- **Entropy & Exergy:** Distinguish reversible vs irreversible process; verify $\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$ and Gouy-Stodola $I = T_0 \dot{S}_{\text{gen}}$. Never substitute $\int \delta Q/T$ directly for irreversible boundary without reversible path!
- **Maxwell & Clapeyron:** Derive from $dU, dH, dF, dG$ exact differentials; check signs ($\left(\frac{\partial T}{\partial v}\right)_s = -\left(\frac{\partial P}{\partial s}\right)_v$).

### 2. Fluid Mechanics, Compressible Flow & Turbomachines
- **Pipe Flow & Boundary Layer:** Always compute Reynolds number $Re = \rho V D / \mu$ FIRST to justify laminar ($f = 64/Re$) vs turbulent flow; verify Darcy-Weisbach $h_f = f \frac{L}{D}\frac{V^2}{2g}$ (distinguish Darcy $f$ from Fanning $C_f = f/4$!).
- **Compressible Flow:** Check $M = V/\sqrt{\gamma RT}$; choking pressure ratio $(p^*/p_0) = (\frac{2}{\gamma+1})^{\frac{\gamma}{\gamma-1}} = 0.5283$ ($\gamma=1.4$); normal shock $\Delta s > 0$, $M_2 < 1 < M_1$.
- **Gas Turbines (Brayton):** Require `T-s` & `p-v` diagrams, compressor/turbine isentropic efficiencies ($\eta_c = \frac{T_{2s}-T_1}{T_2-T_1}$, $\eta_t = \frac{T_3-T_4}{T_3-T_{4s}}$—watch inversion!), work ratio, optimum pressure ratio $r_{p,\text{opt}} = (T_3/T_1)^{\frac{\gamma}{2(\gamma-1)}}$, and regenerator effectiveness $\varepsilon$.

### 3. Heat Transfer
- **Conduction & Insulation:** Cylindrical thermal resistance $\frac{\ln(r_2/r_1)}{2\pi k L}$; critical radius $r_c = k/h$ (cylinder) vs $2k/h$ (sphere); lumped-capacitance validity check $Bi = hL_c/k < 0.1$ MUST be shown before using $\theta/\theta_i = e^{-Bi\cdot Fo}$.
- **Convection & Heat Exchangers:** Verify characteristic length ($D$ for tube, $L$ for plate), film temperature $T_f = (T_s + T_\infty)/2$, and LMTD $\Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$ (counterflow vs parallel flow; when $\Delta T_1 = \Delta T_2$, take limit $\Delta T_{\text{lm}} = \Delta T_1$).
- **Radiation:** Absolute temperature $T^4$ in **Kelvin**; network resistance $\frac{1-\varepsilon_1}{\varepsilon_1 A_1} + \frac{1}{A_1 F_{12}} + \frac{1-\varepsilon_2}{\varepsilon_2 A_2}$; $N$ shields reduce net transfer by $1/(N+1)$ for equal emissivities.

### 4. IC Engines
- **Otto vs Diesel vs Dual:** Require `p-v` & `T-s` sketches; clearly distinguish compression ratio $r = V_1/V_2$, cut-off ratio $\rho = V_3/V_2$, and explosion/pressure ratio $\alpha = P_3/P_2$; state **same compression ratio ($\eta_{\text{Otto}} > \eta_{\text{Dual}} > \eta_{\text{Diesel}}$)** vs **same peak $P_{\max}$ & heat input ($\eta_{\text{Diesel}} > \eta_{\text{Dual}} > \eta_{\text{Otto}}$)**!
- **Performance & Combustion:** $IP = BP + FP$, $\eta_{\text{mech}} = BP/IP$, brake thermal $\eta_{bt} = BP / (\dot{m}_f \cdot CV)$; SI vs CI knock parameters (compression ratio, spark advance, delay period).

### 5. Steam Engineering & Power Plants
- **Rankine & Reheat/Regeneration:** Plot `T-s` & `h-s` (Mollier); include pump work $w_p = v_f \Delta P$ (don't silently drop unless justified as $<1\%$); for steam nozzles show critical pressure ratio $(2/(n+1))^{n/(n-1)}$ ($n=1.135$ saturated -> $0.577$; $n=1.3$ superheated -> $0.546$) and Wilson line supersaturation.
- **Steam Turbines:** Inlet/outlet velocity triangles ($V_1, V_{r1}, V_{w1}, \alpha_1, \beta_1; V_2, V_{r2}, V_{w2}, \alpha_2, \beta_2$), diagram power $\dot{m}(V_{w1}+V_{w2})u$, max blade efficiency $\cos^2\alpha_1$ (impulse) vs $\frac{2\cos^2\alpha_1}{1+\cos^2\alpha_1}$ (50% Parsons reaction).

### 6. RAC & Psychrometry
- **VCRS:** Plot `p-h` & `T-s`; $COP = \frac{h_1 - h_4}{h_2 - h_1}$ with isenthalpic throttling $h_3 = h_4$; TR conversion **$1\text{ TR} = 3.5167\text{ kW} = 211\text{ kJ/min}$**.
- **Psychrometry:** Specific humidity $\omega = 0.622 \frac{p_v}{P - p_v}$; $SHF = \frac{Q_s}{Q_s + Q_L}$; bypass factor $BPF = \frac{T_2 - T_{adp}}{T_1 - T_{adp}}$.
