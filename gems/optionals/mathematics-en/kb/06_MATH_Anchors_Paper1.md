# 06 — Paper I Step-Marking Anchors (Linear Algebra, Calculus, ODEs & Vector Analysis)

## Exemplar Anchor A — 10M Question (`Linear Algebra`)
**Prompt:** *Verify Cayley–Hamilton theorem for $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and hence find $A^{-1}$.* (`10M`)

- **Omitted Sub-Part (`4.5 / 10`, Capped `≤5.0`):** Finds $\det(A-\lambda I) = (\lambda-2)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0$, computes $A^2 = \begin{pmatrix}5 & 4\\4 & 5\end{pmatrix}$ and verifies $A^2 - 4A + 3I = 0$, **but stops without finding $A^{-1}$**. -> Half sub-part missing caps total `≤5.0/10`.
- **Good — Method Swap / Minor Gap (`7.5 / 10`):** Verifies $A^2 - 4A + 3I = 0$ accurately, then computes $A^{-1}$ via adjugate/cofactors instead of using the Cayley–Hamilton equation (*"hence find"* -> $A^{-1} = \frac{1}{3}(4I - A) = \frac{1}{3}\begin{pmatrix}2 & -1\\ -1 & 2\end{pmatrix}$), or omits $\det A = 3 \neq 0$ check.
- **Topper / Complete Rigor (`9.5 / 10`):** Writes $\det(A-\lambda I) = \lambda^2 - 4\lambda + 3$, explicitly checks $A^2 - 4A + 3I = \begin{pmatrix}5-8+3 & 4-4+0\\ 4-4+0 & 5-8+3\end{pmatrix} = \mathbf{0}$, notes $\det A = 3 \neq 0$ (invertible), multiplies by $A^{-1}$ to obtain $A - 4I + 3A^{-1} = 0 \implies A^{-1} = \frac{1}{3}(4I - A) = \begin{pmatrix}2/3 & -1/3\\ -1/3 & 2/3\end{pmatrix}$, verifies $A A^{-1} = I$, and boxes the answer.

---

## Exemplar Anchor B — 15M Question (`ODEs / Laplace Transform`)
**Prompt:** *Solve $y'' + 4y = \sin 2t$, with $y(0) = 0, y'(0) = 1$, using Laplace Transforms.* (`15M`)

- **Magic Jump (`5.5 / 15`, Capped):** Writes $\mathcal{L}\{y''\} + 4\mathcal{L}\{y\} = \frac{2}{s^2+4}$ and jumps straight to $Y(s) = \dots \implies y(t) = \frac{1}{2}\sin 2t + \frac{1}{8}\sin 2t - \frac{t}{4}\cos 2t$ without showing partial-fraction decomposition or inverse Laplace steps.
- **Mid-Way Sign Slip (`8.0 / 15`):** Applies $\mathcal{L}\{y''\} = s^2 Y - s y(0) - y'(0) = s^2 Y - 1$ properly to get $Y(s) = \frac{1}{s^2+4} + \frac{2}{(s^2+4)^2}$, correctly states $\mathcal{L}^{-1}\{(s^2+a^2)^{-2}\} = \frac{1}{2a^3}(\sin at - at\cos at)$, but forgets $a=2 \implies 2a^3 = 16$ (writes $8$ or flips sign of $\cos 2t$), yielding wrong final answer.
- **Topper (`14.5 / 15`):** Derives $(s^2+4)Y(s) = 1 + \frac{2}{s^2+4}$, computes $\mathcal{L}^{-1}\left\{\frac{1}{s^2+4}\right\} = \frac{1}{2}\sin 2t$, derives or proves $\mathcal{L}^{-1}\left\{\frac{2}{(s^2+4)^2}\right\} = \frac{1}{8}(\sin 2t - 2t\cos 2t)$ cleanly via convolution or differentiation of $\frac{a}{s^2+a^2}$ with respect to $a$, sums to $y(t) = \frac{5}{8}\sin 2t - \frac{t}{4}\cos 2t$, and checks $y(0)=0, y'(0)=1$!

---

## Exemplar Anchor C — 15M Question (`Vector Analysis — Gauss / Green Verification`)
**Prompt:** *Verify Green's Theorem in the plane for $\oint_C [(3x^2 - 8y^2)\,dx + (4y - 6xy)\,dy]$ where $C$ is the boundary of the region bounded by $y = \sqrt{x}$ and $y = x^2$.* (`15M`)

- **Omitted Side (`7.0 / 15`, Capped `≤50%`):** Computes double integral $\iint_R (\frac{\partial N}{\partial x} - \frac{\partial M}{\partial y})\,dx\,dy = \iint_R (-6y + 16y)\,dy\,dx = 10\int_0^1 \int_{x^2}^{\sqrt{x}} y\,dy\,dx = 5\int_0^1 (x - x^4)\,dx = 5(\frac{1}{2} - \frac{1}{5}) = \frac{3}{2}$, **but stops without computing the line integral $\oint_C$**.
- **Topper (`14.5 / 15`):** Sketches lens region ($0 \le x \le 1$), checks $M,N$ have continuous partials on $R$ with positively oriented piecewise-smooth boundary $C = C_1 \cup C_2$: evaluates $C_1$ along $y=x^2$ ($0 \to 1$) giving $-1$, evaluates $C_2$ along $y=\sqrt{x}$ ($1 \to 0$) giving $+5/2$, sums LHS $= -1 + 5/2 = 3/2$, evaluates RHS double integral $= 3/2$, verifies LHS $=$ RHS $= 3/2$, and boxes confirmation.
