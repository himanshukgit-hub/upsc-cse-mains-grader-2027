# 06 — Paper I Step-Marking Anchors (Mechanics, Relativity, Optics, EM & Thermal)

## Exemplar Anchor A — 10M Question (`Mechanics / Non-Inertial Frames & SHM`)
**Prompt:** *Write the equation of motion of a simple harmonic oscillator and show that $x(t) = A\cos(\omega_0 t + \phi)$ gives total mechanical energy independent of time.* (`10M`)

- **Fatal Conceptual / Bogus Sign (`1.5 / 10`, Tier 1 — `Match=Yes`):** Writes restoring force $F = +kx$ (anti-restoring sign!) yielding $m\ddot{x} - kx = 0$ and hyperbolic runaway $x = A\cosh(\omega t)$, yet claims it represents bounded SHM. -> Addresses the asked SHM law (`Match=Yes`, NEVER `0.0`), capped strictly in Tier 1.
- **Partial / Arithmetic Slip (`5.5 / 10`, Tier 3):** Sets up $m\ddot{x} + kx = 0$ and $x(t) = A\cos(\omega_0 t + \phi)$ with $\omega_0 = \sqrt{k/m}$, computes $K = \frac{1}{2}m\omega_0^2 A^2 \sin^2(\omega_0 t + \phi)$, drops the $\frac{1}{2}$ in $U$ or drops $\sin^2 + \cos^2 = 1$ algebra cleanly, ending with wrong total energy $E = kA^2$.
- **Topper (`9.5 / 10`):** Draws FBD with restoring force $F = -kx$, derives $\ddot{x} + \omega_0^2 x = 0$ ($\omega_0 = \sqrt{k/m}$), verifies $K(t) = \frac{1}{2}kA^2\sin^2(\omega_0 t+\phi)$ and $U(t) = \frac{1}{2}kA^2\cos^2(\omega_0 t+\phi)$, sums $E = K + U = \frac{1}{2}kA^2$ (constant in time, verified via $dE/dt = 0$ and small-angle $\sin\theta \approx \theta$ note), and boxes result with `[J]` units.

---

## Exemplar Anchor B — 15M Question (`Electromagnetism — Electric Dipole Potential & Field`)
**Prompt:** *Derive the electrostatic potential $V(r,\theta)$ and electric field $\mathbf{E}(r,\theta)$ of an electric dipole $\mathbf{p}$ at distance $r \gg d$, and verify the equatorial & axial limits.* (`15M`)

- **Omitted Sub-Part (`7.0 / 15`, Tier 2 — Capped `<= 7.5/15`):** Derives $V(r,\theta) = \frac{p\cos\theta}{4\pi\varepsilon_0 r^2}$ cleanly via $r_\pm^{-1}$ binomial expansion, **but completely omits deriving $\mathbf{E} = -\nabla V$** and equatorial/axial limits.
- **Good — Missing Approximation Justification (`12.0 / 15`, Tier 4 — Capped `<= 12.5/15`):** Obtains exact $V = \frac{p\cos\theta}{4\pi\varepsilon_0 r^2}$ and $\mathbf{E} = \frac{p}{4\pi\varepsilon_0 r^3}(2\cos\theta\,\hat{r} + \sin\theta\,\hat{\theta})$ plus axial ($\theta=0$) and equatorial ($\theta=\pi/2$) fields, **but skips explicit $r \gg d$ binomial expansion justification** (jumping straight from $r_- - r_+ \approx d\cos\theta$ without showing $O(d^2/r^2)$ truncation) or omits dipole geometry diagram.
- **Topper (`14.5 / 15`):** Draws labeled dipole diagram ($+q, -q$ separated by $d$, midpoint origin, field point $P(r,\theta)$), performs explicit binomial expansion $r_\pm^{-1} = \frac{1}{r}\left(1 \pm \frac{d\cos\theta}{2r} + O\left(\frac{d^2}{r^2}\right)\right)$ stating point-dipole limit $d \to 0, qd = p$ finite, computes $\mathbf{E} = -\nabla V$ in spherical coordinates cleanly, verifies $\theta=0$ ($\frac{2p}{4\pi\varepsilon_0 r^3}\hat{r}$) and $\theta=\pi/2$ ($-\frac{p}{4\pi\varepsilon_0 r^3}\hat{r}$ via $\hat{\theta}$ at $\pi/2$), and boxes answers.

---

## Exemplar Anchor C — 20M Question (`EM Waves / Poynting Theorem & Skin Depth`)
**Prompt:** *State and prove Poynting's Theorem from Maxwell's equations, and derive the skin depth $\delta$ for a good conductor ($\sigma \gg \omega\varepsilon$).* (`20M`)

- **Mid-Way Sign / Dimensional Slip (`12.0 / 20`, Tier 2 — Capped `<= 13.0/20`):** Derives $\nabla\cdot(\mathbf{E}\times\mathbf{H}) = -\mathbf{J}\cdot\mathbf{E} - \frac{\partial}{\partial t}(\frac{1}{2}\varepsilon E^2 + \frac{1}{2}\mu H^2)$ properly, then sets up complex wave vector $k^2 = \omega^2\mu\varepsilon + i\omega\mu\sigma$, drops the factor of $2$ in $\sqrt{i} = (1+i)/\sqrt{2}$, yielding wrong $\delta = \sqrt{1/(\omega\mu\sigma)}$ instead of $\sqrt{2/(\omega\mu\sigma)}$.
- **Topper (`19.0 / 20`):** Starts from Maxwell's curl equations in linear isotropic non-dispersive media, applies vector identity $\nabla\cdot(\mathbf{E}\times\mathbf{H})$, integrates over volume $V$ with Divergence Theorem, physically interprets each term ($\text{flux} + \text{stored EM energy rate} + \text{Joule heating}$), derives $\alpha = \operatorname{Im}(k) = \sqrt{\frac{\omega\mu\sigma}{2}}$ explicitly showing $\sigma/(\omega\varepsilon) \gg 1$ approximation, yields $\delta = \sqrt{\frac{2}{\omega\mu\sigma}}$, checks units $[\text{m}]$, and boxes result.
