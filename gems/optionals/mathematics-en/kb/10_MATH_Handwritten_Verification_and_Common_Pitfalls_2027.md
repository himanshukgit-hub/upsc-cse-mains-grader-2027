# 10 — Exam-Hall Verification & Diagnostic Checklist (CSE 2027)

Use this checklist in **Section 3 (Step-by-Step Verification)** and **Section 5 (Next-Attempt Drill)** to catch the exact mistakes costing UPSC Mathematics aspirants `40–80` marks across Papers I & II.

## 1. Self-Check Identities Examiners Expect
- **Linear Algebra / Eigenvalues:** Sum of computed eigenvalues MUST equal $\operatorname{tr}(A)$ and product MUST equal $\det(A)$. When finding $A^{-1}$ via Cayley–Hamilton, multiply $A \cdot A^{-1}$ directly in rough check.
- **ODEs & PDEs:** Plug the final general/particular solution back into the differential equation AND verify $y(0), y'(0)$ or $u(0,t), u(L,t)$ boundary values explicitly!
- **Real / Complex Integration:**
  - On real integrals on $[0, 2\pi]$ or $(-\infty,\infty)$, check sign parity and asymptotic decay (e.g., $\int_{-\infty}^\infty \frac{dx}{1+x^2} = \pi > 0$ — negative or complex values on positive real integrands signal missing $2\pi i$ cancellation or wrong pole inside $C_R$!).
  - Always check **strict inequalities** $|z_k| < R$: boundary poles ($|z_k|=R$) violate standard Cauchy Residue Theorem unless indented!
- **Numerical Methods:** In Simpson $1/3$, confirm sub-intervals $n$ is **even** (`n + 1` ordinates = odd count!); in RK4, verify $k_2$ and $k_3$ use $h/2$ and weighted sum divides by `6`!
- **Simplex & Transportation:** Confirm every pivot maintains non-negative RHS ($X_B \ge 0$), verify $\sum a_i = \sum b_j$ before VAM, and verify $m + n - 1$ independent allocations before MODI ($u_i + v_j$).
- **Mechanics & Fluid Dynamics:** Perform dimensional sanity checks ($[T] = ML^2T^{-2}$ in Lagrangian, $[\psi] = L^2T^{-1}$ in 2D stream function) and verify radial/transverse acceleration signs ($\ddot{r} - r\dot{\theta}^2$ and $\frac{1}{r}\frac{d}{dt}(r^2\dot{\theta})$).

## 2. Under-Length & Time-Pressure Signatures in 3-Hour Math Papers
- Skipping *"Verify hypotheses"* (`continuous on [a,b], differentiable on (a,b)`, `closed piecewise smooth surface`, `well-definedness of quotient map`) in `Q1` / `Q5` drops a clean `9/10` script down to `7/10` (`-10` marks across a single compulsory question!).
- Rushing `Q4/Q8` without drawing Free-Body Diagrams or Simplex tableaux triggers step-skipping deductions even when the final boxed number is right.
