# 01 — UPSC CSE Electrical Engineering Optional: Syllabus, Structure & PYQ Map

## Exam Architecture (`500` Marks Total: `250M` Paper I + `250M` Paper II)
- **Attempt Rules (Both Papers):** `8` questions total (`Q1–Q4` in Section A; `Q5–Q8` in Section B); attempt **`5` questions**.
  - **Compulsory:** `Q1` (`5 × 10M = 50M`) and `Q5` (`5 × 10M = 50M`).
  - **Optional Choice:** Attempt `3` more from `{Q2–Q4, Q6–Q8}`, with **at least `1` from Section A and `1` from Section B** (`15M` and `20M` sub-parts; occasionally `10M`/`20M` splits).
- **Scoring Potential:** Electrical Engineering is a high-precision STEM optional where full-step derivations and error-free numericals with units & phasor/circuit diagrams earn **full marks (`10/10`, `15/15`, `20/20`)**—there is NO humanities 70% ceiling.

---

## Paper I — Core Engineering Fundamentals (`250M`)
### Section A
1. **Circuit Theory:** Circuit elements, network graphs (trees, cut-sets, tie-sets), KCL/KVL, nodal/mesh analysis; Superposition, Thevenin, Norton, Maximum Power Transfer, Reciprocity; RL/RC/RLC transients (natural/forced, initial conditions); sinusoidal steady-state, resonance ($Q$, BW), magnetically coupled circuits (dot convention); balanced 3-phase circuits ($Y/\Delta$); two-port parameters ($Z, Y, h, ABCD$) and interconnections.
2. **Signals & Systems:** Continuous-time (CT) and discrete-time (DT) signals & LTI systems, causality/stability/BIBO, convolution integral/sum, differential/difference equations; Fourier series & transform, Laplace transform (ROC & poles/zeros), Z-transform (ROC & stability inside $|z|<1$), transfer function; sampling theorem, aliasing, DFT, FFT, DT processing of CT signals.
3. **E.M. Theory:** Maxwell's equations (differential & integral), wave equation, propagation in lossless/lossy dielectrics & good conductors (skin depth $\delta$); boundary conditions, normal/oblique reflection & refraction (Brewster angle, Snell's law, Fresnel coefficients); transmission lines (characteristic impedance $Z_0$, reflection coefficient $\Gamma$, VSWR, quarter-wave/stub matching, Smith chart).
4. **Analog Electronics:** Diode, BJT, JFET, MOSFET large/small-signal models; clippers, clampers, rectifiers; biasing & thermal stability ($S$); FET/BJT amplifiers, current mirrors, multi-stage & differential pairs; feedback topologies (4 types) & frequency response; Op-Amp circuits (inverting/non-inverting, instrumentation, integrator, differentiator, active filters, comparators); Barkhausen criterion & oscillators (RC phase-shift, Wien bridge, Hartley, Colpitts); 555 timers, wave-shaping, linear/SMPS regulators.
5. **Digital Electronics:** Boolean minimization, K-maps, Quine-McCluskey; logic families (TTL, ECL, CMOS noise margins & fan-out); combinational circuits (adders, MUX, decoders, comparators); sequential circuits (SR/JK/D/T latches & flip-flops, synchronous/asynchronous counters, shift registers, FSMs); ADCs/DACs (R-2R, flash, SAR, dual-slope); memories & PLDs (ROM, PLA, PAL, FPGA).

### Section B
6. **Energy Conversion (Electrical Machines):** Electromechanical energy conversion (co-energy, torque & emf equations); DC machines (armature reaction, commutation, separately/shunt/series/compound characteristics, starters, Ward-Leonard & armature/field speed control); Single-phase & 3-phase transformers (exact/approximate equivalent circuits, OC/SC tests, voltage regulation, efficiency, all-day efficiency, parallel operation, vector groups & Scott/open-delta); 3-phase induction motors (torque-slip characteristics, $T_{max}$, circle diagram, starters, V/f & slip-power speed control); Synchronous machines (cylindrical & salient-pole two-reaction theory, Potier/ZPF/EMF/MMF regulation, V-curves, synchronizing power & parallel operation).
7. **Power Electronics & Electric Drives:** Power semiconductor switches (Diode, BJT, SCR/Thyristor, Triac, GTO, MOSFET, IGBT) static/switching characteristics, $di/dt$ & $dv/dt$ snubbers, UJT/gate triggering; 1-phase & 3-phase half/fully-controlled rectifiers ($R, RL, RLE$ loads, freewheeling diode, overlap, power factor); DC-DC choppers (Buck, Boost, Buck-Boost, 4-quadrant); 1-phase & 3-phase VSI inverters ($180^\circ/120^\circ$ conduction, PWM harmonic elimination); DC & AC motor drives (closed-loop speed control, regenerative braking).
8. **Analog Communication:** Random variables, PDF/CDF, Gaussian/Rayleigh models; white noise, noise figure, equivalent noise bandwidth; AM (DSB-FC, DSB-SC, SSB-SC, VSB) modulators/demodulators; FM & PM (narrowband/wideband, Carson's rule, Armstrong/reactance modulation, PLL/discriminator, pre-emphasis/de-emphasis); superheterodyne receivers; SNR in AM/FM systems.

---

## Paper II — Systems, Power, Instrumentation & Digital Comm (`250M`)
### Section A
1. **Control Systems:** Open/closed-loop, block diagrams & signal flow graphs (Mason's gain); time-domain response (1st/2nd order, $\zeta, \omega_n, M_p, t_s$, steady-state error $K_p, K_v, K_a$); Routh-Hurwitz stability; Root Locus; frequency-domain (Bode plots, GM/PM, polar/Nyquist stability criterion); Lead/Lag/Lead-Lag compensators; P, PI, PID tuning; State-space representation ($A, B, C, D$), state transition matrix $e^{At}$, controllability & observability.
2. **Microprocessors & Microcomputers:** 8085/8086 CPU architecture, register set, addressing modes, instruction set, timing diagrams (T-states, machine cycles), interrupts & priority, memory/I/O interfacing (address decoding), programmable peripherals (8255 PPI, 8254 timer, 8259 PIC, 8251 USART).
3. **Measurement & Instrumentation:** Static/dynamic errors, Gaussian error propagation; ammeters/voltmeters/wattmeters (2-wattmeter method), energy meters; AC/DC bridges (Wheatstone, Kelvin double, Maxwell, Hay, Schering, Wien); signal conditioning; CRO/DSO, DVM, Q-meter, spectrum & distortion analyzers; transducers (thermocouple, RTD, thermistor, LVDT, strain gauge, piezoelectric).

### Section B
4. **Power Systems: Analysis & Control:** Overhead line parameters ($R, L, C$, GMD/GMR, transposition), short/medium/long ($ABCD$, Ferranti effect, surge impedance loading); per-unit normalization; $Y_{bus}$ & $Z_{bus}$ building; Load Flow (Gauss-Seidel, Newton-Raphson, Fast Decoupled); voltage control, tap-changing, shunt/series compensation, SVC/STATCOM; economic dispatch (lossless & with B-coefficients); symmetrical components ($a=1\angle 120^\circ$) & sequence networks for 3-phase, LG, LL, LLG faults; transient stability (swing equation, equal area criterion); HVDC (LCC vs VSC, monopole/bipolar links).
5. **Power System Protection:** Overcurrent (IDMT, PSM, TSM), differential (generator/transformer percentage bias, harmonic restraint), and distance/impedance relays (Mho, reactance, R-X diagram, Zone 1/2/3); static/numerical relays (DSP/DFT phasor estimation); arc extinction, RRRV, recovery voltage, SF6 & vacuum circuit breakers; line, busbar, transformer & generator protection schemes.
6. **Digital Communication:** Sampling, quantization noise, PCM, DPCM, DM (slope overload); ASK, BPSK, QPSK, BFSK, matched filter & probability of error ($Q(\sqrt{2E_b/N_0})$); source coding (entropy, Huffman, Shannon-Fano, Shannon channel capacity $C = B\log_2(1+\text{SNR})$); error control (linear block codes, Hamming distance/syndrome decoding, cyclic/convolutional codes); data networks (OSI 7-layer model, TCP/IP).

---

## High-Yield PYQ Bridges (P1 $\leftrightarrow$ P2)
- **Control $\leftrightarrow$ Signals:** Laplace transfer functions & ROC (`P1-Signals`) directly drive Bode/Nyquist/Root-Locus (`P2-Control`).
- **Machines $\leftrightarrow$ Power Systems:** Synchronous reactance $X_d, X'_d$ & power-angle equation $P = (EV/X)\sin\delta$ (`P1-Machines`) govern transient stability & Equal Area Criterion (`P2-Power Systems`).
- **Power Electronics $\leftrightarrow$ HVDC / EV / RE:** Controlled converters & VSI PWM (`P1-PE`) underpin VSC-HVDC, STATCOM, solar grid-forming inverters & EV fast chargers (`P2-Power Systems` & `KB 10`).
- **Circuits / Analog $\leftrightarrow$ Measurement:** Bridge balance & Op-Amp instrumentation amplifiers (`P1`) link directly to LVDT/strain-gauge signal conditioning (`P2`).