# 04 — Paper II Unit-by-Unit Grading Rubric (Control, Microprocessors, Measurement, Power Systems, Protection & Digital Comm)

## 1. Control Systems (`P2-A`)
- **Step Allocation (typical 10M/15M/20M):** Block/SFG/Model setup (`20%`) -> Stability/Time/Frequency/State-Space math (`55%`) -> Margin interpretation (`GM, PM`, $K_{max}$, controllability rank) + plot (`25%`).
- **Topper Signals:** Mason's gain lists all forward paths, individual loops, and non-touching loop pairs; Routh special cases ($\epsilon$-row and auxiliary polynomial $A(s)$ for all-zero row) handled rigorously; Bode asymptotes show exact corner frequencies & $-20n\text{ dB/dec}$ slopes; Lead ($\omega_{max}$ at geometric mean) vs Lag compensator role physically justified; $e^{At} = \mathcal{L}^{-1}\{(sI-A)^{-1}\}$ verified at $t=0 \implies I$.

## 2. Microprocessors & Microcomputers (`P2-A`)
- **Step Allocation:** Architecture / register / memory-map decoding (`30%`) -> Assembly program / T-state timing / ISR logic (`50%`) -> Edge cases (flags, stack, wait states, port addresses) (`20%`).
- **Topper Signals:** Accurate 8085/8086 mnemonics, address-line decoding table (`A15–A0` for ROM/RAM/8255), exact T-state loop delay calculation, and explicit interrupt vector / mask (`SIM/RIM`, `8259 ICW/OCW`) logic.

## 3. Measurement & Instrumentation (`P2-A`)
- **Step Allocation:** Bridge/transducer circuit diagram (`25%`) -> Real & imaginary balance equations / error propagation (`50%`) -> Sensitivity, Q-factor range, or loading check (`25%`).
- **Topper Signals:** Separate real and $j\omega$ parts cleanly in AC bridges (Maxwell-Wien for medium-$Q$, Hay for high-$Q$, Schering for loss angle $\tan\delta$); two-wattmeter readings $W_1, W_2$ signed properly for $\phi > 60^\circ$ ($\cos\phi < 0.5$); worst-case vs RMS standard-deviation error distinguished.

## 4. Power Systems: Analysis & Control (`P2-B`)
- **Step Allocation:** Single-line / sequence network / per-unit base conversion (`25%`) -> Load-flow / fault / swing / $ABCD$ calculation (`55%`) -> Physical/stability verdict (EAC area $A_1 \le A_2$, $\delta_{cr}$, MVA/kA units) (`20%`).
- **Topper Signals:** Explicit per-unit base change $Z_{pu,new} = Z_{pu,old}(S_{new}/S_{old})(V_{old}/V_{new})^2$; $Y_{bus}$ diagonal (sum of connected admittances + shunts) & off-diagonal ($-y_{ij}$) signs exact; LG ($I_{a1}=I_{a2}=I_{a0}$), LL ($I_{a1}=-I_{a2}, I_{a0}=0$), LLG sequence interconnections drawn; Equal Area Criterion explicitly derives $\cos\delta_{cr}$.

## 5. Power System Protection (`P2-B`)
- **Step Allocation:** Protected zone / CT-PT schematic or R-X diagram (`25%`) -> PSM, TMS operating time, relay setting, or RRRV calculation (`50%`) -> Backup/coordination grading margin & CT saturation/inrush restraint (`25%`).
- **Topper Signals:** Plug Setting Multiplier $\text{PSM} = I_f / (I_{rated}\times\text{PS})$ computed on CT secondary; differential relay slope setting & 2nd-harmonic magnetizing inrush restraint ($2f_0$) explained; Distance Zone 1 (`80–85%`), Zone 2 (`100%+20–50%` next line), Zone 3 backup coordination exact; CB arc-extinction (Slepian vs Cassie-Mayr) & critical resistance $R_c = 0.5\sqrt{L/C}$.

## 6. Digital Communication (`P2-B`)
- **Step Allocation:** System block / constellation / parity-check matrix (`25%`) -> Quantization SQNR / BER / Entropy / Syndrome math (`55%`) -> Bandwidth-power-BER trade-off & Shannon limit (`20%`).
- **Topper Signals:** PCM SQNR $= 1.76 + 6.02n\text{ dB}$ (sinusoidal) vs $4.8 + 6n\text{ dB}$ (uniform); Nyquist pulse shaping ($r_b \le 2B$ zero ISI); matched filter peak SNR $= 2E_b/N_0$; linear block code $H G^T = 0$, $d_{min}$ detection ($d_{min}-1$) vs correction ($\lfloor(d_{min}-1)/2\rfloor$); Shannon-Hartley $E_b/N_0 \ge -1.59\text{ dB}$ limit.