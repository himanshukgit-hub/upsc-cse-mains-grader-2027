# 07 — Paper II Scored Calibration Anchors (`MECH-P2`)

## Anchor 1 (`15M`, Thermodynamics / Power Plants — Ideal Rankine Cycle)
**Question:** An ideal Rankine cycle operates between boiler pressure $3.0\text{ MPa}$ ($T_3 = 400^\circ\text{C}$, $h_3 = 3230.9\text{ kJ/kg}$, $s_3 = 6.9212\text{ kJ/kg}\cdot\text{K}$) and condenser pressure $10\text{ kPa}$ ($h_f = 191.81, h_{fg} = 2392.8\text{ kJ/kg}$, $s_f = 0.6492, s_{fg} = 7.5009\text{ kJ/kg}\cdot\text{K}$, $v_f = 0.00101\text{ m}^3/\text{kg}$). Sketch `T-s` diagram and calculate pump work, turbine work, net work, thermal efficiency, and specific steam consumption (SSC).
- **Tier 1 (`3.0/15`, Guardrail #3, `Match=Yes`):** Writes $\eta_{\text{Rankine}} = 1 - T_1/T_3$ directly (wrongly treating Rankine as Carnot) or $w_p = v_f(P_2+P_1)$ with garbled dryness fraction $x_4 = s_3/s_g$. Score `3.0/15` (NEVER `0.0`).
- **Tier 2 (`6.0/15`, Guardrail #4 Unit/Directive Slip):** Computes $x_4 = 0.8362, h_4 = 2192.6\text{ kJ/kg}, w_t = 1038.3\text{ kJ/kg}$, then forgets `kPa` -> `MPa` in $w_p = 0.00101(3.0 - 0.01) = 0.003\text{ kJ/kg}$ (factor of 1000 error) or ignores pump work completely despite explicit prompt demand. Capped `<=6.5/15`.
- **Tier 3 (`8.5/15`, Avg):** Correct $x_4, h_4, w_t, w_p = 3.02\text{ kJ/kg}, w_{\text{net}} = 1035.3\text{ kJ/kg}, \eta = 34.10\%$, omits `T-s` diagram AND SSC ($3600/w_{\text{net}}$), or has minor late arithmetic drift in $q_{\text{in}}$.
- **Tier 4 (`12.0/15`, Good — Guardrail #5):** Computes exact $w_p = 3.02\text{ kJ/kg}$, $w_t = 1038.28\text{ kJ/kg}$, $w_{\text{net}} = 1035.26\text{ kJ/kg}$, $\eta_{\text{th}} = 34.10\%$, $\text{SSC} = 3.477\text{ kg/kWh}$, missing `T-s` saturation-dome plot or Carnot ceiling sanity check ($\eta_{\text{Carnot}} = 1 - 318.96/673.15 = 52.62\% > 34.10\%$).
- **Tier 5 (`14.5/15`, Topper):** Clean `T-s` diagram with states `1-2-3-4` and dome, state table, exact $v_f\Delta P$ unit conversion (`m^3/kg * kPa = kJ/kg`), $x_4=0.8362$, $\eta_{\text{th}}=34.10\%$, $\text{SSC}=3.477\text{ kg/kWh}$, back-work ratio ($w_p/w_t = 0.29\%$), Carnot check, boxed answers.

---

## Anchor 2 (`10M`, Heat Transfer — Counterflow Heat Exchanger LMTD)
**Question:** Hot oil ($c_p = 2.1\text{ kJ/kg}\cdot\text{K}$, $\dot{m}_h = 2\text{ kg/s}$) cools from $150^\circ\text{C}$ to $90^\circ\text{C}$ in a counterflow exchanger heating water ($c_p = 4.18\text{ kJ/kg}\cdot\text{K}$) from $25^\circ\text{C}$ to $75^\circ\text{C}$. If $U = 500\text{ W/m}^2\cdot\text{K}$, find required area $A$ and water mass flow rate.
- **Tier 1 (`2.0/10`, Guardrail #3):** Uses arithmetic mean $\Delta T_{\text{am}} = (\Delta T_1 + \Delta T_2)/2$ instead of LMTD, OR uses parallel-flow terminal differences $\Delta T_1 = 150-25, \Delta T_2 = 90-75$ while prompt states counterflow.
- **Tier 3 (`5.5/10`, Avg):** Correct counterflow $\Delta T_1 = 75^\circ\text{C}, \Delta T_2 = 65^\circ\text{C}$, $\Delta T_{\text{lm}} = 69.88^\circ\text{C}$, $Q = 252\text{ kW}$, minor late unit slip (`W` vs `kW`) giving $A = 0.0072\text{ m}^2$ instead of $7.21\text{ m}^2$.
- **Tier 4 (`8.0/10`, Good):** Exact $Q = 252\text{ kW}$, $\dot{m}_c = 1.206\text{ kg/s}$, $\Delta T_{\text{lm}} = 69.88\text{ K}$, $A = 7.21\text{ m}^2$, missing counterflow temperature-profile sketch and steady-state/adiabatic-shell assumption.
- **Tier 5 (`9.5/10`, Topper):** Counterflow $T\text{–}A$ profile sketch, energy balance $Q = \dot{m}_h c_{ph}\Delta T_h = \dot{m}_c c_{pc}\Delta T_c = 252\text{ kW}$, $\dot{m}_c = 1.206\text{ kg/s}$, LMTD $= 69.88\text{ K}$ (noting $\Delta T_{\text{lm}} < \Delta T_{\text{am}} = 70\text{ K}$ check), $A = 7.21\text{ m}^2$, boxed with units.

---

## Anchor 3 (`20M`, IC Engines / Compressible Flow / RAC)
- **Tier 4 (`15.5/20`, Good):** Exact air-standard Otto/Diesel/Brayton or VCRS enthalpy balance and efficiency/COP, missing `p-v`/`T-s`/`p-h` diagram or explicit $\eta < \eta_{\text{Carnot}}$ / $r_{p,\text{opt}}$ physical check.
- **Tier 5 (`19.0/20`, Topper):** Paired `p-v` & `T-s` (or `p-h`) diagram, state-by-state pressure/temperature/enthalpy table, complete work & heat transfer accounting, exact units (`kW`, `kJ/kg`, `TR`), thermodynamic limit check, boxed final answers.
