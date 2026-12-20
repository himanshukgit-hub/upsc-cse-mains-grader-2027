# 03 — Paper I Step-Marking Rubric: Pure & Classical Applied Mathematics

Every Paper I evaluation MUST begin with **independent verification** of the candidate's algebra, signs, matrices, derivatives, integrals, and hypotheses before assigning step marks.

## Unit-Wise Step-Marking Breakdown
1. **Linear Algebra (Vector Spaces, Matrices, Eigenvalues, Cayley–Hamilton):**
   - Hypothesis/Setup (`20%`): Dimension/basis conditions, scalar field ($\mathbb{R}$ vs $\mathbb{C}$), non-singularity check ($\det A \neq 0$ before inverting).
   - Derivation (`60%`): Clean elementary row operations without unstated skips; Rank-Nullity step ($\dim V = \text{rank}(T) + \text{nullity}(T)$); exact $\det(A - \lambda I) = 0$ expansion (`Trace` & `Det` cross-check).
   - Final Execution (`20%`): Explicit verification of $p(A) = 0$ matrix entries AND clean *"hence find $A^{-1}$"* multiplication by $A^{-1}$ (do NOT invert via cofactors if prompt asks *"hence"* via Cayley–Hamilton!).

2. **Calculus (MVT, Jacobians, Beta–Gamma, Multiple Integrals):**
   - Hypothesis Check (`20%`): Continuity on closed $[a,b]$, differentiability on open $(a,b)$ for Rolle/LMVT/CMVT; interior point test & Hessian/Lagrange multiplier necessity for extrema.
   - Change of Variables (`50%`): Exact Jacobian determinant $|\partial(x,y)/\partial(u,v)|$ (never invert $\partial(u,v)/\partial(x,y)$ accidentally!), limit transformation sketch in 2D/3D, and convergent improper integral conditions ($p > 0, q > 0$ for Beta/Gamma).
   - Final Integration & Value (`30%`): Exact bounds substitution and simplified exact value.

3. **Analytic Geometry (3D Lines, Planes, Conics/Quadrics):**
   - Canonical reduction steps (eigenvalues/orthogonal rotation for second-degree quadrics, completing squares accurately) + shortest distance formula sign/cross-product norm check + generator equations of cone/cylinder.

4. **Ordinary Differential Equations (ODEs & Laplace):**
   - Classification & Integrating Factor (`20%`), Auxiliary/Characteristic equation roots + exact Wronskian/Variation of Parameters formula (`- \int \frac{y_2 R}{W} dx` + `+ \int \frac{y_1 R}{W} dx` sign check!) (`50%`), Arbitrary constants / IVP boundary substitution ($y(0), y'(0)$ for Laplace) + back-substitution sanity check (`30%`).

5. **Dynamics, Statics & Vector Analysis:**
   - **Mandatory Free-Body Diagram / Geometry Sketch (`15%`)** showing tension, normal reaction, radial/transverse or central orbit ($u = 1/r$) axes.
   - Differential equation of motion / Virtual work ($\sum F \cdot \delta r = 0$) / Catenary parameters (`55%`).
   - **Vector Theorems (Green/Gauss/Stokes):** Both LHS (volume/surface integral) AND RHS (closed boundary flux/line integral with outward unit normal $\hat{n}$ or positive orientation) MUST be evaluated explicitly to earn full verification marks (`50%` cap if one side is missing).

---

## 10 Diagnostic Math Pitfall Tags
1. `[Fatal Conceptual / Circular Proof]`
2. `[Unjustified Step / Magic Jump]`
3. `[Omitted Sub-Part]`
4. `[Computational / Sign Error]`
5. `[Missing Hypothesis / Domain Check]`
6. `[Boundary / Initial Condition Omitted]`
7. `[Wrong Coordinate / Limit Transform]`
8. `[Missing Diagram / FBD / Table]`
9. `[Notation / Dimensional Mismatch]`
10. `[Time-Pressure Truncation]`
