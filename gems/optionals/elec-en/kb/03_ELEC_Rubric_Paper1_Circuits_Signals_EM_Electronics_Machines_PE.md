# 03 — Paper I Unit-by-Unit Grading Rubric (Circuits, Signals, EM, Electronics, Machines, PE & Analog Comm)

## 1. Circuit Theory (`P1-A`)
- **Step Allocation (typical 10M/15M):** Diagram/Nodal-Mesh setup (`25%`) -> Reduction/Thevenin/Laplace algebra (`45%`) -> IC/Resonance/Two-Port check + boxed units (`30%`).
- **Topper Signals:** Independent sources properly deactivated (`V` shorted, `I` opened) while retaining dependent sources via test source $V_t/I_t$ for $R_{th}$; correct dot-polarity sign $\pm M di/dt$; $t=0^-$ vs $t=0^+$ continuity ($v_C(0^+)=v_C(0^-)$, $i_L(0^+)=i_L(0^-)$); 3-phase $V_L = \sqrt{3}V_{ph}$ & $P = \sqrt{3}V_L I_L \cos\phi$ verified.

## 2. Signals & Systems (`P1-A`)
- **Step Allocation:** Transform/Convolution definition & limits (`25%`) -> Partial fractions / integral / difference equation (`45%`) -> **ROC / Causality / Stability / Aliasing check** (`30%`).
- **Topper Signals:** Explicit ROC specified for Laplace ($\text{Re}(s) > \sigma_0$) and Z-transform ($|z| > r_0$ or annular); BIBO stability checked via $j\omega$-axis / unit circle $|z|=1$ containment; Nyquist sampling rate $f_s \ge 2 f_m$ checked explicitly.

## 3. E.M. Theory & Transmission Lines (`P1-A`)
- **Step Allocation:** Maxwell / wave / TL model & loss regime ($\sigma/\omega\varepsilon$) (`25%`) -> Derivation of $\alpha, \beta, \eta, \Gamma, Z_{in}$ (`50%`) -> Smith chart / matching length / skin-depth units (`25%`).
- **Topper Signals:** Medium classification ($\sigma \ll \omega\varepsilon$ vs $\sigma \gg \omega\varepsilon$); $|\Gamma| \le 1$ and $\text{VSWR} = (1+|\Gamma|)/(1-|\Gamma|) \ge 1$; quarter-wave transformer $Z_0' = \sqrt{Z_0 Z_L}$ valid for real $Z_L$ (or stub placement first).

## 4. Analog Electronics (`P1-A`)
- **Step Allocation:** DC Q-point & bias check (`25%`) -> Small-signal hybrid-$\pi$ / Op-Amp virtual-short (`45%`) -> Feedback topology / Barkhausen / stability factor (`30%`).
- **Topper Signals:** Verify active/saturation region ($V_{CE} > V_{CE,sat}$ or $V_{DS} > V_{GS}-V_{th}$); state Op-Amp negative feedback assumption ($v_+ \approx v_-$) and open-loop saturation check; for oscillators verify both loop-gain magnitude $|A\beta| \ge 1$ and phase $\angle A\beta = 0^\circ/360^\circ$.

## 5. Digital Electronics (`P1-A`)
- **Step Allocation:** Truth table / state diagram (`25%`) -> K-map / Quine-McCluskey / excitation table (`50%`) -> Minimal SOP/POS + logic schematic / race-free check (`25%`).
- **Topper Signals:** Don't-care (`X`) grouping used cleanly; unused states checked for lock-out/self-correction in counters; propagation delay & setup/hold or ADC resolution ($\text{LSB} = V_{FS}/2^N$) stated with units.

## 6. Energy Conversion / Electrical Machines (`P1-B`)
- **Step Allocation:** Equivalent circuit / phasor diagram (`25%`) -> Core EMF, torque, slip, or OC/SC calculation (`50%`) -> Regulation / efficiency / $T_{max}$ & physical check (`25%`).
- **Topper Signals:** Transformer parameters properly referred to HV or LV side using $a^2$; induction motor power flow ($P_{ag} : P_{cu,r} : P_{mech} = 1 : s : 1-s$); synchronous generator excitation ($E_f > V_t$ lagging pf vs $E_f < V_t$ leading pf) & salient-pole $I_d, I_q$ projection.

## 7. Power Electronics & Electric Drives (`P1-B`)
- **Step Allocation:** Circuit topology & mode/conduction waveforms (`30%`) -> Average/RMS output $V_0, I_0$ & $\alpha$ limits (`45%`) -> Ripple / harmonic / commutation / drive torque-speed check (`25%`).
- **Topper Signals:** Continuous (CCM) vs discontinuous (DCM) conduction boundary verified; freewheeling diode effect on negative excursion noted; source-inductance overlap angle $\mu$ or Buck/Boost duty-ratio $D$ inductor volt-second balance derived cleanly.

## 8. Analog Communication (`P1-B`)
- **Step Allocation:** Signal spectrum / modulation index ($\mu, \beta$) (`25%`) -> Bandwidth, power ($P_t = P_c(1 + \mu^2/2)$) or SNR derivation (`50%`) -> Threshold / pre-emphasis / bandwidth-power trade-off (`25%`).
- **Topper Signals:** Distinguish DSB-FC ($\eta = \mu^2/(2+\mu^2)$) vs DSB-SC vs SSB; Carson's rule $\text{BW}_{FM} = 2(\beta+1)f_m$; pre-emphasis/de-emphasis high-frequency noise suppression explained physically.