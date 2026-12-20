# 08 — Paper I Equations, Constants & Catch-Traps Bank

Independently verify candidate derivations, signs, and numericals against these exact Paper I equations and traps.

## Key Fundamental Constants (SI)
- $c = 2.9979 \times 10^8\text{ m/s}$, $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $Z_0 = \sqrt{\mu_0/\varepsilon_0} \approx 376.7\ \Omega$.
- $k_B = 1.3806 \times 10^{-23}\text{ J/K}$, $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$, $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $\sigma = 5.670 \times 10^{-8}\text{ W/(m}^2\text{K}^4)$.

## Classical Mechanics & Special Relativity
- **Euler–Lagrange:** $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$, $L = T - V$; **Hamiltonian:** $H = \sum p_i \dot{q}_i - L$, $\dot{q}_i = \frac{\partial H}{\partial p_i}$, $\dot{p}_i = -\frac{\partial H}{\partial q_i}$.
- **Rotating Frame:** $\mathbf{a}_{\text{eff}} = \mathbf{a}_{\text{inertial}} - 2(\boldsymbol{\omega}\times\mathbf{v}') - \boldsymbol{\omega}\times(\boldsymbol{\omega}\times\mathbf{r}') - \dot{\boldsymbol{\omega}}\times\mathbf{r}'$. (*Trap:* Coriolis sign is $-2(\boldsymbol{\omega}\times\mathbf{v}')$!)
- **Lorentz Transformations ($S'$ moving at $+v$ along $x$):**
  $x' = \gamma(x - vt)$, $t' = \gamma(t - vx/c^2)$, $\gamma = (1 - \beta^2)^{-1/2}$, $\beta = v/c$.
  - Velocity addition: $u_x = \frac{u_x' + v}{1 + u_x' v/c^2}$.
  - Relativistic Doppler (approaching): $\nu = \nu_0 \sqrt{\frac{1+\beta}{1-\beta}}$; Transverse: $\nu = \nu_0 \sqrt{1-\beta^2}$.
  - Four-momentum: $E = \gamma m_0 c^2$, $p = \gamma m_0 v$, $E^2 = p^2 c^2 + m_0^2 c^4$.

## Waves & Optics
- **Thin Film (reflected):** $\Delta = 2\mu t\cos r \pm \lambda/2$ (Stokes $\pi$ phase shift at optically denser boundary!). Constructive: $2\mu t\cos r = (2n+1)\lambda/2$.
- **Newton's Rings (reflected):** Dark rings $r_n^2 = n R \lambda$ (central spot dark at $t=0$).
- **Fraunhofer Diffraction:** Single slit $I = I_0 \left(\frac{\sin\alpha}{\alpha}\right)^2$, $\alpha = \frac{\pi a\sin\theta}{\lambda}$ (minima $a\sin\theta = m\lambda$, $m\neq 0$). Grating: $(a+b)\sin\theta = n\lambda$, Resolving power $R = \frac{\lambda}{\Delta\lambda} = nN$. Missing orders when $\frac{a+b}{a} = \frac{n}{m}$.
- **Einstein Coefficients:** $\frac{A_{21}}{B_{21}} = \frac{8\pi h \nu^3}{c^3}$ (per unit frequency $\nu$; note $\frac{8\pi h c}{\lambda^5}$ if per unit $\lambda$!).

## Electricity, Magnetism & EM Waves
- **Maxwell Equations (SI):** $\nabla\cdot\mathbf{D} = \rho_f$, $\nabla\cdot\mathbf{B} = 0$, $\nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$, $\nabla\times\mathbf{H} = \mathbf{J}_f + \frac{\partial \mathbf{D}}{\partial t}$.
- **Boundary Conditions:** $D_{1\perp} - D_{2\perp} = \sigma_f$, $E_{1\parallel} = E_{2\parallel}$, $B_{1\perp} = B_{2\perp}$, $H_{1\parallel} - H_{2\parallel} = K_f$ ($\hat{n}_{2\to 1} \times (\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{K}_f$).
- **Poynting Vector:** $\mathbf{S} = \mathbf{E}\times\mathbf{H} = \frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B})$; **Radiation Pressure:** $P = \langle S\rangle/c$ (absorbed), $2\langle S\rangle/c$ (reflected).
- **Brewster Angle:** $\tan\theta_B = n_2/n_1$ ($\theta_B + \theta_t = \pi/2$, zero $p$-polarized reflection).
- **Skin Depth (good conductor $\sigma \gg \omega\varepsilon$):** $\delta = \sqrt{\frac{2}{\omega\mu\sigma}}$.
- **Rectangular Waveguide ($a > b$):** $f_{mn} = \frac{c}{2\sqrt{\mu_r\varepsilon_r}}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}$; Dominant mode $\text{TE}_{10}$ ($f_{10} = c/(2a)$); $\text{TM}_{10}$ does NOT exist!

## Thermal & Statistical Physics
- **Maxwell Relations:** $\left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial P}{\partial S}\right)_V$, $\left(\frac{\partial T}{\partial P}\right)_S = \left(\frac{\partial V}{\partial S}\right)_P$, $\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial P}{\partial T}\right)_V$, $\left(\frac{\partial S}{\partial P}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_P$.
- **Clausius–Clapeyron:** $\frac{dP}{dT} = \frac{L}{T(V_2 - V_1)}$.
- **Joule–Thomson:** $\mu_{JT} = \left(\frac{\partial T}{\partial P}\right)_H = \frac{1}{C_P}\left[T\left(\frac{\partial V}{\partial T}\right)_P - V\right]$ (zero for ideal gas!).
- **Distributions:** $f_{MB} = e^{-\beta(\epsilon - \mu)}$, $f_{BE} = \frac{1}{e^{\beta(\epsilon-\mu)} - 1}$ ($\mu \le 0$), $f_{FD} = \frac{1}{e^{\beta(\epsilon-\mu)} + 1}$.
- **Planck Law:** $u(\nu, T) = \frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_B T} - 1}$; Stefan–Boltzmann $u = a T^4$, $a = \frac{4\sigma}{c} = \frac{8\pi^5 k_B^4}{15 h^3 c^3}$.
- **3D Degenerate Fermi Gas ($T=0$):** $E_F = \frac{\hbar^2}{2m}(3\pi^2 n)^{2/3}$, average energy $\langle E\rangle = \frac{3}{5}E_F$, pressure $P = \frac{2}{5}n E_F$.
