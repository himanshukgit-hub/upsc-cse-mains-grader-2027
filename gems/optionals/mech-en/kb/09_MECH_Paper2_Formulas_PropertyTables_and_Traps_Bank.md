# 09 — Paper II Formulas, Property Constants & Common Traps Bank

## Standard Thermodynamic & Fluid Constants (SI)
- Air: $R = 0.287\text{ kJ/kg}\cdot\text{K}$, $c_p = 1.005\text{ kJ/kg}\cdot\text{K}$, $c_v = 0.718\text{ kJ/kg}\cdot\text{K}$, $\gamma = 1.40$.
- Water: $c_p = 4.187\text{ kJ/kg}\cdot\text{K}$, $\rho = 1000\text{ kg/m}^3$.
- Stefan-Boltzmann: $\sigma = 5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$; $1\text{ TR} = 3.5167\text{ kW} = 211\text{ kJ/min}$.

## Thermodynamics, IC Engines & Power Cycles
1. **Air-Standard Cycles:**
   - **Otto:** $\eta_{\text{Otto}} = 1 - \frac{1}{r^{\gamma-1}}$ ($r = V_1/V_2$). *Trap:* Putting `+` instead of `-` or omitting $\gamma-1$ exponent.
   - **Diesel:** $\eta_{\text{Diesel}} = 1 - \frac{1}{r^{\gamma-1}}\left[\frac{\rho^\gamma - 1}{\gamma(\rho - 1)}\right]$ ($\rho = V_3/V_2 > 1$). *Trap:* Applying Otto formula to Diesel or forgetting $\gamma$ in denominator.
   - **Dual:** $\eta_{\text{Dual}} = 1 - \frac{1}{r^{\gamma-1}}\left[\frac{\alpha\rho^\gamma - 1}{(\alpha-1) + \alpha\gamma(\rho-1)}\right]$ ($\alpha = P_3/P_2$).
   - **Brayton (Ideal):** $\eta_{\text{Brayton}} = 1 - \frac{1}{r_p^{(\gamma-1)/\gamma}}$; Maximum net work per kg air at $r_{p,\text{opt}} = \left(\frac{T_3}{T_1}\right)^{\frac{\gamma}{2(\gamma-1)}}$.
   - **Real Brayton:** $T_2 = T_1 + \frac{T_{2s}-T_1}{\eta_c}$ (actual > isentropic); $T_4 = T_3 - \eta_t(T_3-T_{4s})$ (actual > isentropic). *Trap:* Multiplying $\eta_c$ in numerator instead of dividing!
2. **Rankine Cycle & Steam Nozzles:**
   - Pump work $w_p = v_f(P_{\text{boiler}} - P_{\text{cond}})$ (in $\text{m}^3/\text{kg} \times \text{kPa} = \text{kJ/kg}$).
   - Dryness fraction at turbine exit: $s_3 = s_4 = s_{f4} + x_4 s_{fg4}$; $h_4 = h_{f4} + x_4 h_{fg4}$; $\text{SSC} = \frac{3600}{w_{\text{net}}}\text{ kg/kWh}$.
   - Nozzle choking: $\frac{P^*}{P_0} = \left(\frac{2}{n+1}\right)^{\frac{n}{n-1}}$ ($0.5283$ for air $\gamma=1.4$; $0.5457$ superheated steam $n=1.3$; $0.577$ dry sat steam $n=1.135$).

## Fluid Mechanics & Heat Transfer
1. **Pipe Flow:**
   - $Re = \frac{\rho V D}{\mu} = \frac{V D}{\nu}$ (Laminar pipe $Re < 2000$: $f = 64/Re$; Turbulent Darcy-Weisbach $h_f = f\frac{L}{D}\frac{V^2}{2g}$). *Trap:* Confusing Fanning friction factor $C_f = 16/Re$ with Darcy $f = 4C_f = 64/Re$!
   - Hagen-Poiseuille pressure drop: $\Delta P = \frac{32 \mu L V}{D^2} = \frac{128 \mu L Q}{\pi D^4}$.
2. **Heat Transfer:**
   - **Conduction:** Slab $R = \frac{L}{kA}$; Hollow cylinder $R = \frac{\ln(r_2/r_1)}{2\pi k L}$; Sphere $R = \frac{r_2-r_1}{4\pi k r_1 r_2}$; Critical insulation radius $r_c = \frac{k}{h}$ (cyl), $\frac{2k}{h}$ (sphere).
   - **Fins (insulated tip):** $Q = \sqrt{hPkA_c}\,\theta_0 \tanh(mL)$, $m = \sqrt{\frac{hP}{kA_c}}$.
   - **Unsteady:** $Bi = \frac{hL_c}{k} < 0.1$ ($L_c = V/A_s$) -> $\frac{T-T_\infty}{T_i-T_\infty} = \exp\left(-\frac{hA_s}{\rho V c} t\right)$.
   - **Heat Exchangers:** $\Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$; for balanced counterflow ($C_h=C_c$), $\Delta T_1 = \Delta T_2 \implies \Delta T_{\text{lm}} = \Delta T_1$, $\varepsilon = \frac{NTU}{1+NTU}$.

## RAC & Psychrometry
- **VCRS:** $COP_R = \frac{h_1 - h_4}{h_2 - h_1}$ ($h_4=h_3$); $COP_{\text{HP}} = COP_R + 1$; Carnot $COP_R = \frac{T_L}{T_H - T_L}$ (in `K`!).
- **Psychrometry:** $\omega = 0.622\frac{p_v}{P - p_v}$; $\phi = \frac{p_v}{p_{vs}}$; $h = 1.005\,t + \omega(2500 + 1.88\,t)\text{ kJ/kg d.a.}$
