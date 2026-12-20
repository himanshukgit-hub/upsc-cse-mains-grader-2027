# 07 — Paper II Step-Marking Anchors (Algebra, Analysis, LPP, PDE & Mechanics)

## Exemplar Anchor A — 10M Question (`Real Analysis — Fatal Converse Trap`)
**Prompt:** *Examine whether continuity of $f(x)$ at $x = a$ implies differentiability at $x = a$, proving your claim rigorously.* (`10M`)

- **Fatal Conceptual Error (`1.5 / 10`, Tier 1):** Claims *"Yes, every continuous function is differentiable because $\lim_{h\to 0}[f(a+h)-f(a)]=0$ gives a finite derivative"*, producing bogus algebraic cancellation $\frac{0}{0}$.
- **Topper (`9.5 / 10`):** States **False**, cites $f(x) = |x|$ continuous at $x = 0$ ($\lim_{x\to 0}|x| = 0 = f(0)$ via $\varepsilon\text{–}\delta$ with $\delta = \varepsilon$), proves $RHD = \lim_{h\to 0^+} \frac{|h|}{h} = +1 \neq -1 = LHD$, optionally notes Weierstrass nowhere-differentiable continuous function, and contrasts true theorem (differentiable $\implies$ continuous).

---

## Exemplar Anchor B — 15M Question (`Complex Analysis — Sign Slip vs Complete Rigor`)
**Prompt:** *Evaluate $\oint_C \frac{e^z}{z(z-1)}\,dz$ where $C$ is the circle $|z| = 2$ positively oriented.* (`15M`)

- **Mid-Way Sign Slip (`8.0 / 15`):** Identifies simple poles $z = 0, 1$, checks $|0| < 2$ and $|1| < 2$ (both inside $C$), finds $\operatorname{Res}(0) = \lim_{z\to 0} \frac{e^z}{z-1} = -1$ and $\operatorname{Res}(1) = \lim_{z\to 1} \frac{e^z}{z} = e$, **slips when adding** ($1 + e$ instead of $e - 1$), giving $2\pi i(e + 1)$. -> Clear step-credit for correct setup, pole check, and individual residues; deduct ~6.5–7 marks for wrong sum/result.
- **Good Missing Verification (`12.0 / 15`):** Gets exact $2\pi i(e - 1)$ cleanly via residue formula, omits explicit justification of why $|z|=2$ is a simple closed positively oriented Jordan contour enclosing both simple poles cleanly away from $C$.
- **Topper (`14.5 / 15`):** Sketches $|z|=2$, checks analyticity on $C$ and interior except isolated simple poles $z=0, 1$, verifies $|0|=0<2$ and $|1|=1<2$, computes $\operatorname{Res}(0) = -1$ and $\operatorname{Res}(1) = e$, invokes Cauchy Residue Theorem $\oint_C f(z)\,dz = 2\pi i(-1 + e) = 2\pi i(e - 1)$, and boxes result.

---

## Exemplar Anchor C — 20M Question (`PDEs — 1D Heat Equation`)
**Prompt:** *Solve the 1D Heat Equation $\frac{\partial u}{\partial t} = c^2 \frac{\partial^2 u}{\partial x^2}$ for $0 < x < L, t > 0$, given $u(0,t) = 0, u(L,t) = 0$, and $u(x,0) = f(x)$.* (`20M`)

- **Incomplete / Magic Jump (`8.5 / 20`, Capped):** Jumps straight to $u(x,t) = \sum_{n=1}^\infty B_n \sin(\frac{n\pi x}{L}) e^{-c^2 n^2 \pi^2 t/L^2}$ without separating variables $u = X(x)T(t)$, testing $\lambda > 0, \lambda = 0, \lambda < 0$, or deriving $B_n$.
- **Good Missing Case Check (`15.0 / 20`):** Separates $X''/X = T'/c^2 T = -p^2$, skips proving why $\lambda > 0$ and $\lambda = 0$ give only trivial solutions ($X \equiv 0$), applies BCs properly to get eigenvalues $\lambda_n = -(n\pi/L)^2$, uses Fourier sine series $B_n = \frac{2}{L}\int_0^L f(x)\sin(\frac{n\pi x}{L})\,dx$, exact final series.
- **Topper (`19.0 / 20`):** Assumes $u(x,t)=X(x)T(t) \neq 0$, shows all 3 cases explicitly ($\lambda = 0 \implies X = ax+b \implies a=b=0$; $\lambda = p^2 > 0 \implies X = A\cosh px + B\sinh px \implies A=B=0$; $\lambda = -p^2 < 0$ yields non-trivial eigenfunctions $X_n = \sin(n\pi x/L)$), uses linearity/superposition + orthogonality $\int_0^L \sin(\frac{m\pi x}{L})\sin(\frac{n\pi x}{L})\,dx = \frac{L}{2}\delta_{mn}$ to derive $B_n$, states boundedness as $t\to\infty$, boxes final series.
