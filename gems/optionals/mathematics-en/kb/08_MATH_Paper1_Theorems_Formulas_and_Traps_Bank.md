# 08 — Paper I Theorems, Core Formulas & Catch-Traps Bank

Independently verify candidate proofs and calculations against these exact Paper I equations and traps.

## Linear Algebra & Matrices
- **Rank–Nullity:** For linear map $T: U \to V$ ($\dim U < \infty$): $\operatorname{rank}(T) + \operatorname{nullity}(T) = \dim U$.
- **Cayley–Hamilton:** Every square matrix satisfies its characteristic equation $p(A) = 0$. Cross-check: $\sum \lambda_i = \operatorname{tr}(A)$ and $\prod \lambda_i = \det(A)$.
- **Spectral Rules:** Real symmetric / Hermitian eigenvalues are **real** (eigenvectors for distinct $\lambda$ orthogonal); Skew-Hermitian / real skew-symmetric eigenvalues are **purely imaginary or zero**; Orthogonal / Unitary eigenvalues satisfy $|\lambda| = 1$.
- *Trap:* Thinking geometric multiplicity always equals algebraic multiplicity (fails for non-diagonalizable defective matrices!).

## Calculus & Multiple Integrals
- **Lagrange MVT Hypotheses (Mandatory):** (1) Continuous on $[a,b]$, (2) Differentiable on $(a,b) \implies \exists c \in (a,b)$ with $f'(c) = \frac{f(b)-f(a)}{b-a}$. Cauchy MVT also requires $g'(x) \neq 0$ on $(a,b)$.
- **Beta & Gamma ($m,n > 0$):** $\Gamma(n) = \int_0^\infty e^{-x}x^{n-1}dx$, $\Gamma(n+1) = n\Gamma(n)$, $\Gamma(1/2) = \sqrt{\pi}$, $B(m,n) = \int_0^1 x^{m-1}(1-x)^{n-1}dx = 2\int_0^{\pi/2}\sin^{2m-1}\theta \cos^{2n-1}\theta\,d\theta = \frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$.
- **Jacobian:** $dx\,dy = \left|\frac{\partial(x,y)}{\partial(u,v)}\right| du\,dv$. *Trap:* Writing $J = r$ in polar ($r\,dr\,d\theta$) and $r^2 \sin\phi\,dr\,d\phi\,d\theta$ in spherical; NEVER omit absolute value $|J|$!

## 3D Analytic Geometry
- **Shortest Distance (Skew Lines):** Lines $\mathbf{r} = \mathbf{a}_1 + t\mathbf{b}_1$ and $\mathbf{r} = \mathbf{a}_2 + s\mathbf{b}_2$:
  $d = \frac{|(\mathbf{a}_2 - \mathbf{a}_1) \cdot (\mathbf{b}_1 \times \mathbf{b}_2)|}{|\mathbf{b}_1 \times \mathbf{b}_2|}$. (*Check:* If $\mathbf{b}_1 \times \mathbf{b}_2 = \mathbf{0}$, lines are parallel—use $d = \frac{|(\mathbf{a}_2 - \mathbf{a}_1) \times \mathbf{b}_1|}{|\mathbf{b}_1|}$.)
- **Plane Touching Sphere:** Tangent iff perpendicular distance from center to plane equals radius ($p = R$).

## ODEs & Laplace Transforms
- **Linear First-Order:** $y' + P(x)y = Q(x) \implies \text{IF} = e^{\int P\,dx}$, $y\cdot \text{IF} = \int Q\cdot \text{IF}\,dx + C$.
- **Variation of Parameters ($y'' + Py' + Qy = R(x)$):** With CF $y_c = c_1 y_1 + c_2 y_2$ and $W = y_1 y_2' - y_2 y_1' \neq 0$:
  $y_p = -y_1 \int \frac{y_2 R}{W}\,dx + y_2 \int \frac{y_1 R}{W}\,dx$. (*Trap:* Check leading coefficient of $y''$ is normalized to `1` before extracting $R(x)$!)
- **Clairaut:** $y = px + f(p)$ ($p = y'$): General solution $y = cx + f(c)$; Singular solution via $p$-eliminant ($x + f'(p) = 0$).
- **Laplace:** $\mathcal{L}\{y'\} = sY - y(0)$, $\mathcal{L}\{y''\} = s^2 Y - sy(0) - y'(0)$; $\mathcal{L}\{t^n f(t)\} = (-1)^n F^{(n)}(s)$.

## Dynamics, Statics & Vector Calculus
- **Central Orbit ($u = 1/r$):** $\frac{d^2 u}{d\theta^2} + u = \frac{F(1/u)}{h^2 u^2}$, where areal velocity $r^2 \dot{\theta} = h$ is constant.
- **Common Catenary:** $y = c \cosh(x/c)$, $s = c\sinh(x/c)$, $y^2 = c^2 + s^2$, Tension $T = w y$.
- **Serret–Frenet:** $\mathbf{T}' = \kappa \mathbf{N}$, $\mathbf{N}' = \tau \mathbf{B} - \kappa \mathbf{T}$, $\mathbf{B}' = -\tau \mathbf{N}$.
- **Integral Theorems:**
  - *Green (2D positively oriented):* $\oint_C (M\,dx + N\,dy) = \iint_R \left(\frac{\partial N}{\partial x} - \frac{\partial M}{\partial y}\right) dx\,dy$.
  - *Gauss Divergence (closed surface $S$, outward $\hat{\mathbf{n}}$):* $\iint_S \mathbf{F}\cdot \hat{\mathbf{n}}\,dS = \iiint_V (\nabla \cdot \mathbf{F})\,dV$.
  - *Stokes:* $\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F})\cdot \hat{\mathbf{n}}\,dS$.
