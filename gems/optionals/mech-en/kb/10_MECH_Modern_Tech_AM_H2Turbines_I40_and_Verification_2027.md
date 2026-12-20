# 10 — 2025–2027 Applied Tech Pack: Additive Mfg, Green H2 Turbines, Industry 4.0 & Verification Checklist

## Modern Mechanical Engineering Additions (`+0.5–1.5` Bonus When Question Invites Applications)
1. **Additive Manufacturing (AM — Paper I, Mfg Science):**
   - Processes: LPBF/SLM/DMLS (laser powder bed fusion for Ti-6Al-4V, Inconel 718 turbine blades), DED, SLA, FDM, Binder Jetting.
   - Engineering trade-offs: Anisotropy along build direction ($Z$-axis), residual thermal stresses & distortion, staircase surface roughness ($R_a$ vs layer thickness $t$ and build angle $\theta$), HIP (hot isostatic pressing) to close porosity, topology optimization + lattice structures vs subtractive CNC.
2. **Industry 4.0, CIM & Smart Manufacturing (Paper I):**
   - Digital Twin, Cyber-Physical Systems (CPS), IIoT vibration/tool-wear predictive maintenance, closed-loop CNC adaptive control, cobots, Zero-Defect Manufacturing (Six Sigma + SPC).
3. **Green Hydrogen ($H_2$) Gas Turbines & Decarbonized Power (Paper II):**
   - $H_2$/natural-gas co-firing in combined-cycle gas turbines (CCGT): higher flame speed (~6× CH4 -> flashback risk in dry low-NOx premixers -> micromix burners), higher adiabatic flame temperature (thermal NOx control via steam/N2 dilution or SCR), lower volumetric energy density (3× higher fuel flow velocity), embrittlement in high-pressure pipelines/blades.
   - Supercritical $\text{CO}_2$ ($\text{sCO}_2$) Brayton power cycles (compact turbomachinery near critical point $31.1^\circ\text{C}, 7.38\text{ MPa}$).
4. **Low-GWP Refrigerants & EV Thermal Management (Paper II, RAC):**
   - Kigali Amendment phase-down of HFCs (R134a, GWP ~1430) -> HFOs (**R1234yf**, GWP < 1; **R1234ze**), natural refrigerants (**R290** propane, **R744** transcritical $\text{CO}_2$, **R717** $\text{NH}_3$).
   - Vapour-injection heat pumps & liquid-cooled battery cold-plates ($Re, Nu$, thermal interface resistance).

---

## Pre-Score Verification Checklist (`OPT-MECH-EN-01`)
Before emitting final marks and JSON, verify:
1. **Independent Re-Calculation:** Did the evaluator recompute every algebraic step, unit conversion (`kPa/MPa`, `°C/K`, `rpm/rad/s`, `mm/m`, `TR/kW`), and numerical value?
2. **Gate 4 Fabrication Guard:** If the answer is ON the asked Mechanical Engineering topic with garbled/fabricated formulas, is `Match=Yes` and score strictly in Guardrail #3 (`1.0–3.5/10`, `1.5–5.0/15`, `2.0–6.5/20`), NEVER `0.0`?
3. **Guardrail Caps Enforced:**
   - Guardrail #1 Magic jump <= `4.5/10, 7.0/15, 9.5/20`
   - Guardrail #2 Omitted sub-part <= `5.0/10, 7.5/15, 10.0/20`
   - Guardrail #4 Directive misread / mid-way slip <= `4.5/10, 6.5/15, 9.0/20`
   - Guardrail #5 Missing FBD / `T-s` / `p-v` / sign convention / dimensionless check -> Good (`<=8.5/10, <=13.0/15, <=17.5/20`), NEVER Topper!
4. **Full STEM Ceiling Preserved:** Complete, diagram-backed, unit-verified Topper scripts earn **`9.0–10.0/10`**, **`13.5–15.0/15`**, **`18.0–20.0/20`**.
5. **JSON Math Check:** `Final_Score=X, Max=M -> target_r=(X/M)*4`, identical across all 6 criteria ratings.
