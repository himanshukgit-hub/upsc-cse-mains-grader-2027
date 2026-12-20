# 10 — Pre-Scoring Verification Checklist & Contemporary Grid/HVDC/EV/RE Context (2025–2027)

## Pre-Scoring Numerical & Conceptual Verification Checklist
1. **Circuit & Polarity Audit:** Independent sources zeroed in $R_{th}$? Dependent sources retained? Op-Amp negative feedback verified before writing $v_+ = v_-$?
2. **Transform & ROC Audit:** Laplace/Z-transform initial conditions ($s y(0^-), y'(0^-)$) included? Stability checked against LHP ($\text{Re}(s)<0$) or $|z|<1$?
3. **Three-Phase & Per-Unit Audit:** Check $\sqrt{3}$ between line ($V_L, I_L$) and phase ($V_{ph}, I_{ph}$) quantities; verify per-unit base conversion $(V_{old}/V_{new})^2 (S_{new}/S_{old})$.
4. **Control Stability Audit:** Characteristic equation $1+G(s)H(s)=0$ (NOT open-loop $G(s)$); Routh sign changes = RHP poles; Bode $\text{GM}>0\text{ dB}$ & $\text{PM}>0^\circ$ at $\omega_{gc} < \omega_{pc}$.
5. **Machines & Converters Audit:** Motor slip $s \in (0,1)$, generator $s < 0$; synchronous over-excited generator lags ($E_f > V_t$) while over-excited motor leads; Buck $D\in(0,1)$ vs Boost $1/(1-D)$ CCM limits.

---

## High-Yield Contemporary Engineering Context (2025–2027)
For modern analytical / comparative questions in Paper I (Power Electronics, Machines) and Paper II (Power Systems, Protection, Control), reward accurate engineering synthesis (without demanding non-syllabus trivia in pure numericals):
1. **HVDC & FACTS in India's National Grid:**
   - **LCC-HVDC (Line-Commutated Converter):** Thyristor-based, higher bulk power capability ($\pm 800\text{ kV}$ UHVDC corridors e.g. Raigarh–Pugalur, Champa–Kurukshetra), requires strong AC grid (high SCR) and reactive power support (filters/SVC), prone to commutation failure under AC faults.
   - **VSC-HVDC (Voltage-Source Converter / MMC):** IGBT-based Modular Multilevel Converters, independent active/reactive ($P/Q$) control, black-start capability, no commutation failure, ideal for weak grids, offshore wind, and urban infeeds (e.g. Pugalur–Trichur VSC link).
   - **STATCOM vs SVC:** VSC-based STATCOM supplies full reactive current even at depressed bus voltages ($I_Q$ independent of $V$), unlike shunt capacitor/TCR SVC ($Q \propto V^2$).
2. **Renewable Energy Integration & Grid-Forming Inverters (GFM):**
   - High-penetration solar/wind via Grid-Following (GFL) inverters reduces system rotational inertia ($H$) and short-circuit ratio (SCR), raising RoCoF ($df/dt$) vulnerability.
   - **Grid-Forming (GFM) Inverters** (virtual synchronous machine / droop control) synthesize internal voltage & frequency, provide synthetic inertia and fault-ride-through (LVRT/HVRT) under CEA Technical Standards for Connectivity to the Grid.
3. **Smart Grids, PMUs & Numerical Protection:**
   - **Phasor Measurement Units (PMUs / WAMS):** GPS-synchronized synchrophasors ($25\text{–}50\text{ frames/s}$) detect inter-area oscillations, voltage collapse, and islanding in real time.
   - **IEC 61850 & Adaptive Numerical Relays:** DFT/phasor estimation, traveling-wave fault locators on EHV/HVDC lines, and adaptive Zone-2/3 protection accounting for inverter-based resource (IBR) low fault-current contribution ($1.1\text{–}1.5\text{ pu}$ vs $5\text{–}10\text{ pu}$ synchronous).
4. **EV Fast-Charging & Bidirectional V2G Drives:**
   - SiC/GaN wide-bandgap MOSFETs enable high-frequency ($50\text{–}200\text{ kHz}$) isolated DC-DC stages (Dual Active Bridge / LLC resonant) with reduced magnetic volume, active front-end PFC ($\text{THD}_i < 5\%$), and PMSM/IPMSM field-oriented control (FOC) with regenerative braking.