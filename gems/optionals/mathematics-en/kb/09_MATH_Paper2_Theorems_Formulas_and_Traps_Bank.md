# 09 — Paper II Theorems, Core Formulas & Catch-Traps Bank

Independently verify Paper II proofs, contours, simplex pivots, and numerical values against this bank.

## Modern Algebra
- **Lagrange & Corollaries:** Order of subgroup divides $|G|$; converse fails in general ($A_4$ has order 12, no subgroup of order 6!).
- **First Isomorphism Theorem:** If $\phi: G \to G'$ is homomorphism, $G/\ker\phi \cong \operatorname{Im}\phi$. (Proof MUST verify: $\ker\phi \trianglelefteq G$, $\bar{\phi}(gK) = \phi(g)$ well-defined, homomorphism, injective, surjective onto $\operatorname{Im}\phi$.)
- **Integral Domain Hierarchy:** Field $\subsetneq$ ED $\subsetneq$ PID $\subsetneq$ UFD $\subsetneq$ ID. (NEVER allow false converse proof!)

## Real & Complex Analysis
- **Uniform Convergence:** $M_n = \sup_{x\in E} |f_n(x)-f(x)| \to 0$; Weierstrass M-test ($\sum M_n < \infty$ guarantees uniform + absolute convergence). Term-by-term differentiation requires uniform convergence of $\sum f_n'(x)$ + convergence at 1 point!
- **Cauchy–Riemann ($f = u+iv$):** $u_x = v_y, u_y = -v_x$ necessary; continuous partials make it sufficient.
- **Residues:**
  - Simple pole at $z=a$: $\lim_{z\to a} (z-a)f(z)$ or $p(a)/q'(a)$ ($q(a)=0, q'(a)\neq 0$).
  - Pole of order $m$ at $z=a$: $\frac{1}{(m-1)!}\lim_{z\to a}\frac{d^{m-1}}{dz^{m-1}}[(z-a)^m f(z)]$.
  - **Cauchy Residue Theorem:** $\oint_C f(z)\,dz = 2\pi i \sum_{\text{poles inside } C} \operatorname{Res}(f, z_k)$ (positively oriented simple closed contour!).

## LPP, PDEs, Numerical Methods & Fluids
- **Simplex:** Check initial $b_i \ge 0$; for Maximization, optimal when all $C_j - Z_j \le 0$ (`Z_j - C_j >= 0`). *Duality:* Primal Max $\mathbf{c}^T \mathbf{x}$, $A\mathbf{x} \le \mathbf{b}, \mathbf{x} \ge 0$ $\iff$ Dual Min $\mathbf{b}^T \mathbf{y}$, $A^T\mathbf{y} \ge \mathbf{c}, \mathbf{y} \ge 0$ (Weak & Strong Duality; Complementary Slackness).
- **PDEs:**
  - *Lagrange Quasi-Linear ($Pp+Qq=R$):* Solve $\frac{dx}{P}=\frac{dy}{Q}=\frac{dz}{R}$ -> independent $u(x,y,z)=c_1, v(x,y,z)=c_2 \implies \Phi(u,v)=0$.
  - *Charpit ($F(x,y,z,p,q)=0$):* $\frac{dp}{F_x+pF_z} = \frac{dq}{F_y+qF_z} = \frac{dz}{-pF_p-qF_q} = \frac{dx}{-F_p} = \frac{dy}{-F_q}$.
  - *2nd Order ($Rr + Ss + Tt + \dots = 0$):* $S^2 - 4RT > 0$ Hyperbolic, $= 0$ Parabolic, $< 0$ Elliptic.
- **Numerical Integration & ODEs:**
  - *Trapezoidal:* $\frac{h}{2}[y_0 + y_n + 2\sum_{i=1}^{n-1} y_i]$ (any $n \ge 1$).
  - *Simpson 1/3:* $\frac{h}{3}[y_0 + y_n + 4(\text{odd } i) + 2(\text{even } i)]$ (**requires $n$ even!**).
  - *Simpson 3/8:* $\frac{3h}{8}[y_0 + y_n + 3(y_1+y_2+y_4+y_5+\dots) + 2(\text{mult of }3)]$ (**requires $n$ multiple of 3!**).
  - *Newton–Raphson:* $x_{n+1} = x_n - f(x_n)/f'(x_n)$ ($f'(x_n)\neq 0$, quadratic convergence near simple root).
  - *RK4 ($y' = f(x,y)$):* $k_1 = hf(x_n, y_n)$, $k_2 = hf(x_n + \frac{h}{2}, y_n + \frac{k_1}{2})$, $k_3 = hf(x_n + \frac{h}{2}, y_n + \frac{k_2}{2})$, $k_4 = hf(x_n + h, y_n + k_3)$, $y_{n+1} = y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)$.
- **Fluid & Mechanics:** Euler–Lagrange $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$ ($L = T - V$); Continuity $\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho \mathbf{q}) = 0$; Bernoulli steady irrotational $\frac{p}{\rho} + \frac{1}{2}q^2 + \Omega = \text{const}$.
