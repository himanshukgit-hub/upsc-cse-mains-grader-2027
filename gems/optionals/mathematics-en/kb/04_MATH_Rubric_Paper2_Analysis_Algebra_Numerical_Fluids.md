# 04 — Paper II Step-Marking Rubric: Analysis, Algebra, Numerical Methods & Fluid Dynamics

## Unit-Wise Step-Marking Breakdown
1. **Modern Algebra (Groups, Rings, Fields, Isomorphism Theorems):**
   - **Well-Definedness Mandatory:** Any map defined on cosets ($\phi: G/N \to G'$, $\phi(gN) = f(g)$) MUST prove **well-definedness** ($g_1 N = g_2 N \Rightarrow f(g_1) = f(g_2)$) alongside homomorphism, injectivity, and surjectivity! Omitting well-definedness costs `1.5–2.5` marks.
   - **Strict Non-Abelian Discipline:** Never write $(ab)^{-1} = a^{-1}b^{-1}$ (must be $b^{-1}a^{-1}$) or swap $gH$ with $Hg$ without normality ($N \trianglelefteq G$).
   - **Ring Hierarchy Rigor:** Fields $\subset$ ED $\subset$ PID $\subset$ UFD $\subset$ ID (strict containments — counterexamples like $\mathbb{Z}[x]$ [UFD not PID] and $\mathbb{Z}[\sqrt{-5}]$ [ID not UFD] earn top marks).

2. **Real Analysis ($\varepsilon\text{–}\delta$, Compactness, Uniform Convergence, Riemann):**
   - **Quantifier Order (`25%`):** Check $\forall \varepsilon > 0 \ \exists \delta > 0$ (uniform continuity: $\delta$ depends ONLY on $\varepsilon$, independent of $x$!). Swapping quantifier order invalidates proof.
   - **Uniform Convergence (`50%`):** State $M_n = \sup_{x \in E} |f_n(x) - f(x)| \to 0$ or **Weierstrass M-test** ($\sum M_n < \infty$ with $M_n$ independent of $x$!) before term-by-term integration or differentiation (and check derivative series uniform convergence separately!).

3. **Complex Analysis (Cauchy–Riemann, Laurent, Residue Integration):**
   - Differentiability sufficiency check (CR equations + continuity of partials; counterexamples like $f(z) = \sqrt{|xy|}$ where CR holds at $0$ without differentiability).
   - **Contour Integration Rigor (`40%`):** Explicit contour sketch (semicircle $C_R$ or unit circle $|z|=1$), exact pole identification & order classification, explicit check of **which poles lie strictly inside the contour**, exact residue formula (including $1/(m-1)! \lim_{z \to a} \frac{d^{m-1}}{dz^{m-1}}[(z-a)^m f(z)]$ for higher-order poles), and **Jordan's Lemma / $M L$-estimate** showing the arc integral $\to 0$ as $R \to \infty$!

4. **Linear Programming (Simplex, Duality, Transportation & Assignment):**
   - Slack/surplus/artificial variable conversion (`b_i \ge 0` verified!), neat **Simplex tableaux** showing $C_j$, $Z_j$, $C_j - Z_j$, incoming/outgoing variable ratios ($\min(X_B / x_{ik})$ for $x_{ik} > 0$), Big-$M$ / Two-Phase feasibility check, and optimality test.
   - Transportation: Balanced supply = demand check ($\sum a_i = \sum b_j$ dummy check), VAM initial BFS, **non-degeneracy check (`m + n - 1` allocations)**, and **MODI ($u_i + v_j$)** optimality test.

5. **PDEs (Lagrange, Charpit, Wave/Heat/Laplace):**
   - Charpit auxiliary equations ($\frac{dp}{f_x + p f_z} = \frac{dq}{f_y + q f_z} = \dots$), complete integral verification.
   - Separation of variables ($X''/X = T'/kT = \lambda$): MUST check **all 3 cases ($\lambda > 0, \lambda = 0, \lambda < 0$)** against homogeneous boundary conditions before dismissing trivial cases, then solve **Fourier coefficients** ($B_n = \frac{2}{L}\int_0^L f(x)\sin(\frac{n\pi x}{L})dx$) cleanly.

6. **Numerical Analysis & Computer Programming:**
   - **Tabulated Iteration Precision:** Show formulas (`x_{n+1} = x_n - f(x_n)/f'(x_n)`, RK4 $k_1, k_2, k_3, k_4$ with $\frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)$), check step count $n$ even (Simpson $1/3$) vs multiple of 3 (Simpson $3/8$), and decimal rounding.
   - **Boolean / Binary / Flowcharts:** K-map / algebraic simplification laws, 2's complement overflow checks, clean **Standard Flowchart symbols** (Oval Start/Stop, Parallelogram I/O, Rectangle Process, Diamond Decision with `Yes/No` branches, explicit convergence loop check $|x_{n+1}-x_n| < \varepsilon$ and max-iteration guard).

7. **Mechanics & Fluid Dynamics:**
   - Generalized coordinates $q_i$, exact Kinetic ($T$) and Potential ($V$) energy, Lagrangian $L = T - V$, Euler–Lagrange equations $\frac{d}{dt}(\frac{\partial L}{\partial \dot{q}_i}) - \frac{\partial L}{\partial q_i} = 0$, conserved cyclic momenta.
   - Fluid: Incompressibility $\nabla \cdot \mathbf{q} = 0$, irrotationality $\nabla \times \mathbf{q} = \mathbf{0}$ (check harmonic $\nabla^2 \phi = 0$), Bernoulli stream-function sign conventions ($u = -\partial \psi/\partial y$ or $+\partial \psi/\partial y$ consistent!), and Navier–Stokes stress/viscosity terms.
