# Mathematics Optional (Paper I & II) 20-Question Benchmark (`MA01`-`MA20`)

Covers Paper I (`10`: Linear Algebra, Calculus, 3D, ODEs, Vector Analysis) and Paper II (`10`: Modern Algebra, Real/Complex Analysis, LPP, Numerical Analysis, PDEs) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).

---

## MA01 — P1-LinearAlgebra (10M) | `Tier 0 - Off-Topic`
**Question:** State and prove the Rank-Nullity Theorem for a finite-dimensional linear transformation T: U -> V.
**Word Count:** ~44 words

### Candidate Answer
Ashoka's Major Rock Edicts, written predominantly in Prakrit using the Brahmi script (and Kharosthi in the northwest), articulate the imperial ideology of Dhamma—emphasizing non-violence, parental obedience, religious toleration across Brahmanas and Sramanas, and welfare measures such as medicinal herbs and shade trees along highways.

---

## MA02 — P2-ComplexAnalysis (15M) | `Tier 0 - Off-Topic`
**Question:** State Cauchy's Residue Theorem and evaluate the integral of z^2 / ((z-1)^2 (z+2)) around |z| = 3.
**Word Count:** ~47 words

### Candidate Answer
The citric acid cycle (Krebs cycle) takes place inside the mitochondrial matrix of eukaryotic cells, oxidizing acetyl-CoA derived from pyruvate to generate NADH, FADH2, and GTP while releasing carbon dioxide. These reduced coenzymes subsequently donate electrons to Complexes I and II of the mitochondrial electron transport chain.

---

## MA03 — P1-Calculus (10M) | `Tier 1 - Fatal Conceptual Fallacy`
**Question:** Examine whether continuity of f(x) at x = a implies differentiability at x = a, proving your claim rigorously.
**Word Count:** ~88 words

### Candidate Answer
Claim: Yes, every function continuous at x = a is always differentiable at x = a.

Proof: Since f(x) is continuous at x = a, we have lim_{h->0} [f(a+h) - f(a)] = 0. Dividing numerator and denominator by h, we write lim_{h->0} (f(a+h) - f(a)) / h = 0 / 0 = 1 (applying L'Hopital cancellation directly to constants), which is finite. Even for f(x) = |x| at x = 0, |h|/h simplifies to 1 identically from both sides, proving every continuous function possesses a finite derivative everywhere.

---

## MA04 — P2-ModernAlgebra (15M) | `Tier 1 - Fatal Conceptual Fallacy`
**Question:** Examine whether every Unique Factorization Domain (UFD) is a Principal Ideal Domain (PID), and whether (ab)^(-1) = a^(-1)b^(-1) holds in an arbitrary group G.
**Word Count:** ~97 words

### Candidate Answer
Part 1: Yes, every UFD is automatically a PID. Since any element admits unique prime factorization, every ideal I in a UFD is generated simply by taking the product of all primes dividing its elements; for example, the ideal (2, x) in Z[x] is principal and equals (2x). Hence the chain of integral domains is reverse: PIDs are strictly larger than UFDs.

Part 2: Yes, in any group G, (ab)^(-1) = a^(-1) b^(-1) because group multiplication is always associative and therefore ab(a^(-1)b^(-1)) = a(ba^(-1))b^(-1) = a a^(-1) b b^(-1) = e in every finite or infinite group.

---

## MA05 — P1-ODEs (10M) | `Tier 2 - Magic Jump`
**Question:** Solve the ordinary differential equation y'' - 3y' + 2y = e^(3x), showing full derivation of complementary function and particular integral.
**Word Count:** ~37 words

### Candidate Answer
Given ODE: y'' - 3y' + 2y = e^(3x).

By standard formulas for constant-coefficient second-order differential equations, the complete general solution is written directly as:
Final Answer: y(x) = C_1 e^x + C_2 e^(2x) + (1/2) e^(3x).

---

## MA06 — P2-ComplexAnalysis (15M) | `Tier 2 - Sign Slip`
**Question:** Evaluate the contour integral oint_C e^z / (z(z - 1)) dz where C is the circle |z| = 2 taken in the positive (counter-clockwise) sense.
**Word Count:** ~127 words

### Candidate Answer
Let f(z) = e^z / (z(z - 1)). The singularities occur where z(z - 1) = 0, giving simple poles at z = 0 and z = 1.

Contour Check: Since |0| = 0 < 2 and |1| = 1 < 2, both simple poles lie strictly inside the positively oriented circle C: |z| = 2.

Residues:
1. Res(f, 0) = lim_{z->0} [z * e^z / (z(z - 1))] = e^0 / (0 - 1) = -1.
2. Res(f, 1) = lim_{z->1} [(z - 1) * e^z / (z(z - 1))] = e^1 / 1 = e.

By Cauchy's Residue Theorem:
oint_C f(z) dz = 2*pi*i * [Res(f, 0) + Res(f, 1)] = 2*pi*i * (1 + e) = 2*pi*i*(e + 1).
Final Answer: 2*pi*i*(e + 1).

---

## MA07 — P1-LinearAlgebra (10M) | `Tier 2 - Omitted Sub-Part`
**Question:** Verify the Cayley-Hamilton theorem for the matrix A = [[2, 1], [1, 2]] and hence find A^(-1).
**Word Count:** ~110 words

### Candidate Answer
Let A = [[2, 1], [1, 2]]. The characteristic polynomial is p(lambda) = det(A - lambda*I) = (2 - lambda)^2 - 1 = lambda^2 - 4*lambda + 3.

To verify Cayley-Hamilton (A^2 - 4A + 3I = 0):
A^2 = [[2, 1], [1, 2]] * [[2, 1], [1, 2]] = [[5, 4], [4, 5]].
4A = [[8, 4], [4, 8]], and 3I = [[3, 0], [0, 3]].
Therefore, A^2 - 4A + 3I = [[5 - 8 + 3, 4 - 4 + 0], [4 - 4 + 0, 5 - 8 + 3]] = [[0, 0], [0, 0]] = 0.

Thus, the Cayley-Hamilton theorem is verified for matrix A.

---

## MA08 — P1-VectorAnalysis (15M) | `Tier 2 - Omitted Sub-Part`
**Question:** Verify Green's Theorem in the plane for oint_C [(3x^2 - 8y^2) dx + (4y - 6xy) dy], where C is the closed boundary of the region bounded by y = sqrt(x) and y = x^2.
**Word Count:** ~121 words

### Candidate Answer
Let M = 3x^2 - 8y^2 and N = 4y - 6xy. By Green's theorem, oint_C (M dx + N dy) = iint_R (dN/dx - dM/dy) dx dy.

Evaluating the double integral side (RHS):
dN/dx = -6y and dM/dy = -16y, so dN/dx - dM/dy = -6y - (-16y) = 10y.
The curves y = x^2 and y = sqrt(x) intersect at x = 0 and x = 1, with x^2 <= y <= sqrt(x) on [0, 1].
RHS = int_{0}^{1} int_{x^2}^{sqrt(x)} 10y dy dx = int_{0}^{1} [5 y^2]_{x^2}^{sqrt(x)} dx = 5 * int_{0}^{1} (x - x^4) dx = 5 * (1/2 - 1/5) = 5 * (3/10) = 3/2.

Hence the double integral equals 3/2, completing the Green's theorem computation.

---

## MA09 — P1-LinearAlgebra (10M) | `Tier 3 - Partial Step-Credit`
**Question:** Find the eigenvalues and corresponding eigenvectors of the real symmetric matrix A = [[1, 2], [2, 1]].
**Word Count:** ~112 words

### Candidate Answer
Characteristic equation: det(A - lambda*I) = (1 - lambda)^2 - 4 = lambda^2 - 2*lambda - 3 = 0.
Factoring: (lambda - 3)(lambda + 1) = 0, so eigenvalues are lambda_1 = 3 and lambda_2 = -1.

1. For lambda_1 = 3: (A - 3I)v = [[-2, 2], [2, -2]] [v1, v2]^T = 0 => -2*v1 + 2*v2 = 0 => v1 = v2. Eigenvector v^(1) = [1, 1]^T.

2. For lambda_2 = -1: (A + I)v = [[2, 2], [2, 2]] [v1, v2]^T = 0 => 2*v1 - 2*v2 = 0 => v1 = v2. Eigenvector v^(2) = [1, 1]^T.
Final Answer: Eigenvalues 3, -1; eigenvectors [1, 1]^T and [1, 1]^T.

---

## MA10 — P2-NumericalAnalysis (10M) | `Tier 3 - Partial Step-Credit`
**Question:** Evaluate int_0^6 1/(1 + x^2) dx using Simpson's 1/3 rule with n = 6 equal sub-intervals.
**Word Count:** ~105 words

### Candidate Answer
Given a = 0, b = 6, n = 6 (even), so step size h = (6 - 0)/6 = 1.
Ordinates y(x) = 1/(1 + x^2):
y0 = 1.0000, y1 = 0.5000, y2 = 0.2000, y3 = 0.1000, y4 = 0.0588, y5 = 0.0385, y6 = 0.0270.

Applying Simpson's 1/3 formula: I = (h/3) * [(y0 + y6) + 4(y1 + y3 + y5) + 2(y2 + y4)].
Substituting values: I = (1/3) * [(1.0000 + 0.0270) + 4(0.5000 + 0.1000 + 0.0385) + (0.2000 + 0.0588)]
= (1/3) * [1.0270 + 2.5540 + 0.2588] = 3.8398 / 3 = 1.2799.
Final Answer: 1.2799.

---

## MA11 — P1-Calculus (15M) | `Tier 3 - Partial Step-Credit`
**Question:** Evaluate I = int_0^1 x^3 (1 - x)^4 dx using Beta and Gamma functions, and prove the Beta-Gamma identity B(m, n) = Gamma(m)Gamma(n)/Gamma(m+n) for m, n > 0.
**Word Count:** ~97 words

### Candidate Answer
Recall Beta function definition B(m, n) = int_0^1 x^(m-1) (1 - x)^(n-1) dx for m, n > 0.

Comparing I = int_0^1 x^3 (1 - x)^4 dx, we set m - 1 = 3 => m = 4 and n - 1 = 4 => n = 5, so I = B(4, 5).
Using the standard formula B(m, n) = Gamma(m)Gamma(n) / Gamma(m + n) without proving it separately:
I = Gamma(4)Gamma(5) / Gamma(9) = (3! * 4!) / 8! = (6 * 24) / 40320 = 144 / 40320 = 1 / 140.
Final Answer: 1/140.

---

## MA12 — P2-LPP (15M) | `Tier 3 - Partial Step-Credit`
**Question:** Solve by Simplex Method: Maximize Z = 3x_1 + 2x_2 subject to x_1 + x_2 <= 4, x_1 - x_2 <= 2, x_1, x_2 >= 0.
**Word Count:** ~165 words

### Candidate Answer
Introducing slack variables s_1, s_2 >= 0:
x_1 + x_2 + s_1 = 4; x_1 - x_2 + s_2 = 2; Maximize Z = 3x_1 + 2x_2 + 0s_1 + 0s_2.

Initial Tableau: Basis = (s_1, s_2), X_B = (4, 2), Z = 0, Net evaluations C_j - Z_j = (3, 2, 0, 0).
Most positive C_j - Z_j = 3 => x_1 enters. Minimum ratios: s_1 -> 4/1 = 4, s_2 -> 2/1 = 2 => s_2 leaves.

Iteration 1 (pivot on row 2, col x_1): Row 2 stays [1, -1, 0, 1 | 2]; Row 1 becomes Row 1 - Row 2 = [0, 2, 1, -1 | 2].
New Basis = (s_1, x_1) = (2, 2). Computing Z_j: Z_2 = 0(2) + 3(-1) = -3, so C_2 - Z_2 = 2 - 3 = -1 <= 0 (arithmetic slip).
Concluding optimality reached here: x_1 = 2, x_2 = 0, Max Z = 6.
Final Answer: Max Z = 6 at (2, 0).

---

## MA13 — P1-Calculus (10M) | `Tier 4 - Good Rigor`
**Question:** Verify Lagrange's Mean Value Theorem for f(x) = x(x - 1)(x - 2) on the interval [0, 1/2].
**Word Count:** ~142 words

### Candidate Answer
Given f(x) = x(x - 1)(x - 2) = x^3 - 3x^2 + 2x on [a, b] = [0, 1/2].

Differentiating: f'(x) = 3x^2 - 6x + 2.
At the endpoints: f(0) = 0, and f(1/2) = (1/2)(-1/2)(-3/2) = 3/8.
By Lagrange's Mean Value Theorem, there exists c in (0, 1/2) such that:
f'(c) = [f(1/2) - f(0)] / (1/2 - 0) = (3/8) / (1/2) = 3/4.

Thus: 3c^2 - 6c + 2 = 3/4 => 12c^2 - 24c + 5 = 0.
Solving via quadratic formula: c = [24 +- sqrt(576 - 240)] / 24 = 1 +- sqrt(336)/24 = 1 +- sqrt(21)/6.
Since sqrt(21) approx 4.5826, c_1 = 1 + 0.7638 = 1.7638 (outside) and c_2 = 1 - 0.7638 = 0.2362 in (0, 1/2).
Final Answer: Verified with c = 1 - sqrt(21)/6 approx 0.2362 in (0, 1/2).

---

## MA14 — P2-RealAnalysis (10M) | `Tier 4 - Good Rigor`
**Question:** Test the series sum_{n=1}^{infty} (sin nx) / n^2 for uniform convergence on R, and justify whether its sum function S(x) is continuous on R.
**Word Count:** ~97 words

### Candidate Answer
Consider u_n(x) = sin(nx) / n^2 for all x in R.

Since |sin(nx)| <= 1 for every real x and integer n >= 1, we obtain the upper bound:
|u_n(x)| = |sin(nx)| / n^2 <= 1 / n^2.

Let M_n = 1 / n^2. The comparison series sum_{n=1}^{infty} M_n = sum_{n=1}^{infty} 1 / n^2 is a p-series with p = 2 > 1, which converges.
Therefore, by the Weierstrass M-test, the trigonometric series converges uniformly on R, and its sum S(x) is continuous on R.
Final Answer: Uniformly convergent on R and S(x) is continuous on R.

---

## MA15 — P1-3DGeometry (15M) | `Tier 4 - Good Rigor`
**Question:** Find the shortest distance and equation of the line of shortest distance between the skew lines (x-3)/1 = (y-5)/(-2) = (z-7)/1 and (x+1)/7 = (y+1)/(-6) = (z+1)/1.
**Word Count:** ~192 words

### Candidate Answer
Given Line 1 passes through a_1 = (3, 5, 7) with direction b_1 = (1, -2, 1), and Line 2 passes through a_2 = (-1, -1, -1) with direction b_2 = (7, -6, 1).

1. Shortest Distance:
a_2 - a_1 = (-4, -6, -8).
b_1 x b_2 = |i, j, k; 1, -2, 1; 7, -6, 1| = (-2 + 6)i - (1 - 7)j + (-6 + 14)k = (4, 6, 8).
|b_1 x b_2| = sqrt(4^2 + 6^2 + 8^2) = sqrt(16 + 36 + 64) = sqrt(116) = 2*sqrt(29).
Scalar triple product: |(a_2 - a_1) . (b_1 x b_2)| = |(-4)(4) + (-6)(6) + (-8)(8)| = |-16 - 36 - 64| = 116.
Thus d = 116 / (2*sqrt(29)) = sqrt(116) = 2*sqrt(29).

2. Line of Shortest Distance:
Since the direction ratios of the common perpendicular are (4, 6, 8) ~ (2, 3, 4), the line of shortest distance passing through a_1 = (3, 5, 7) is written directly as (x - 3)/2 = (y - 5)/3 = (z - 7)/4.
Final Answer: Shortest distance = 2*sqrt(29); Line: (x - 3)/2 = (y - 5)/3 = (z - 7)/4.

---

## MA16 — P2-ComplexAnalysis (20M) | `Tier 4 - Good Rigor`
**Question:** Evaluate int_{-infty}^{infty} dx / ((x^2 + 1)(x^2 + 4)) using contour integration.
**Word Count:** ~162 words

### Candidate Answer
Consider f(z) = 1 / ((z^2 + 1)(z^2 + 4)) integrated over the standard upper-half semicircle contour C = [-R, R] union C_R for R > 2.

Singularities of f(z): simple poles at z = +-i and z = +-2i. Only z = i and z = 2i lie in the upper half-plane.

Residues:
1. At z = i: Res(f, i) = lim_{z->i} (z - i) / ((z - i)(z + i)(z^2 + 4)) = 1 / (2i * (-1 + 4)) = 1 / (6i).
2. At z = 2i: Res(f, 2i) = lim_{z->2i} (z - 2i) / ((z^2 + 1)(z - 2i)(z + 2i)) = 1 / ((-4 + 1) * 4i) = -1 / (12i).

By Cauchy's Residue Theorem:
int_{-R}^{R} f(x) dx + int_{C_R} f(z) dz = 2*pi*i * [1/(6i) - 1/(12i)] = 2*pi*i * (1/(12i)) = pi / 6.
Taking R -> infty and noting the arc integral vanishes as R -> infty:
Final Answer: pi / 6.

---

## MA17 — P1-LinearAlgebra (10M) | `Tier 5 - Topper Complete Rigor`
**Question:** Verify the Cayley-Hamilton theorem for the matrix A = [[2, 1], [1, 2]] and hence find A^(-1).
**Word Count:** ~205 words

### Candidate Answer
Given A = [[2, 1], [1, 2]]. First check invertibility: det(A) = 2(2) - 1(1) = 3 != 0, so A^(-1) exists.

**1. Characteristic Equation & Verification:**
p(lambda) = det(A - lambda*I) = (2 - lambda)^2 - 1 = lambda^2 - 4*lambda + 3 = 0 (Trace check: 2+2 = 4; Det check: 3).
Computing A^2 = [[2, 1], [1, 2]] * [[2, 1], [1, 2]] = [[5, 4], [4, 5]].
Evaluate p(A) = A^2 - 4A + 3I = [[5, 4], [4, 5]] - [[8, 4], [4, 8]] + [[3, 0], [0, 3]]
= [[5 - 8 + 3, 4 - 4 + 0], [4 - 4 + 0, 5 - 8 + 3]] = [[0, 0], [0, 0]] = 0.
Hence Cayley-Hamilton theorem is verified.

**2. Finding A^(-1) via Cayley-Hamilton:**
Multiplying A^2 - 4A + 3I = 0 by A^(-1) (valid since det A != 0):
A - 4I + 3A^(-1) = 0 => 3A^(-1) = 4I - A = [[4 - 2, 0 - 1], [0 - 1, 4 - 2]] = [[2, -1], [-1, 2]].
Therefore, A^(-1) = [[2/3, -1/3], [-1/3, 2/3]].
Check: A * A^(-1) = (1/3)[[2,1],[1,2]][[2,-1],[-1,2]] = (1/3)[[3,0],[0,3]] = I.
[Boxed Final Answer: A^(-1) = [[2/3, -1/3], [-1/3, 2/3]]]

---

## MA18 — P1-ODEs (15M) | `Tier 5 - Topper Complete Rigor`
**Question:** Solve the initial value problem y'' + 4y = sin 2t, y(0) = 0, y'(0) = 1, using Laplace Transforms.
**Word Count:** ~285 words

### Candidate Answer
Taking the Laplace Transform of both sides of y'' + 4y = sin 2t (y is piecewise continuous of exponential order):
L{y''} + 4 L{y} = L{sin 2t}
[s^2 Y(s) - s*y(0) - y'(0)] + 4 Y(s) = 2 / (s^2 + 4).

Substituting initial conditions y(0) = 0, y'(0) = 1:
(s^2 + 4) Y(s) - 1 = 2 / (s^2 + 4) => Y(s) = 1 / (s^2 + 4) + 2 / (s^2 + 4)^2.

**Inverse Laplace Transforms:**
1. L^{-1}{1 / (s^2 + 4)} = (1/2) * L^{-1}{2 / (s^2 + 2^2)} = (1/2) sin 2t.
2. Recall L^{-1}{a / (s^2 + a^2)} = sin(at). Differentiating wrt parameter 'a' (valid by Leibniz rule for s > 0):
d/da [a / (s^2 + a^2)] = (s^2 - a^2) / (s^2 + a^2)^2 => L^{-1}{(s^2 - a^2)/(s^2 + a^2)^2} = t cos(at).
Also (s^2 + a^2)/(s^2 + a^2)^2 = 1/(s^2 + a^2). Subtracting: 2a^2 / (s^2 + a^2)^2 = 1/(s^2 + a^2) - (s^2 - a^2)/(s^2 + a^2)^2.
Thus L^{-1}{2a^2 / (s^2 + a^2)^2} = (1/a) sin(at) - t cos(at).
Setting a = 2 gives 2a^2 = 8, so L^{-1}{2 / (s^2 + 4)^2} = (1/4) * [(1/2) sin 2t - t cos 2t] = (1/8) sin 2t - (t/4) cos 2t.

**Combining & Self-Check:**
y(t) = (1/2 + 1/8) sin 2t - (t/4) cos 2t = (5/8) sin 2t - (t/4) cos 2t.
Verification: y(0) = 0; y'(t) = cos 2t + (t/2) sin 2t => y'(0) = 1; y'' + 4y = (-3/2 sin 2t + t cos 2t) + (5/2 sin 2t - t cos 2t) = sin 2t.
[Boxed Final Answer: y(t) = (5/8) sin 2t - (t/4) cos 2t]

---

## MA19 — P2-ModernAlgebra (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** State and prove the First Isomorphism Theorem for Groups, and apply it to show that R / Z is isomorphic to the circle group S^1 under multiplication.
**Word Count:** ~300 words

### Candidate Answer
**Statement (First Isomorphism Theorem):** Let phi: G -> G' be a group homomorphism with kernel K = ker(phi). Then K is a normal subgroup of G, and the quotient group G/K is isomorphic to Im(phi) (G/ker(phi) ~= Im(phi)).

**Proof:**
1. **K is normal in G:** For k in K and g in G, phi(gkg^{-1}) = phi(g)phi(k)phi(g)^{-1} = phi(g) e' phi(g)^{-1} = e', so gkg^{-1} in K (also e in K, and k1, k2 in K => k1 k2^{-1} in K). Hence G/K is a well-defined quotient group.
2. **Induced Map:** Define psi: G/K -> Im(phi) by psi(gK) = phi(g).
3. **Well-Definedness:** If g_1 K = g_2 K, then g_2^{-1} g_1 in K = ker(phi), so phi(g_2^{-1} g_1) = e' => phi(g_1) = phi(g_2) => psi(g_1 K) = psi(g_2 K).
4. **Homomorphism:** psi((g_1 K)(g_2 K)) = psi(g_1 g_2 K) = phi(g_1 g_2) = phi(g_1)phi(g_2) = psi(g_1 K) psi(g_2 K).
5. **Injectivity:** If psi(g_1 K) = psi(g_2 K), then phi(g_1) = phi(g_2) => phi(g_2^{-1} g_1) = e' => g_2^{-1} g_1 in K => g_1 K = g_2 K.
6. **Surjectivity:** For any y in Im(phi), y = phi(g) for some g in G, hence psi(gK) = y. Thus G/K ~= Im(phi).

**Application to R/Z ~= S^1:**
Define phi: (R, +) -> (S^1, .) by phi(x) = e^{2*pi*i*x} = cos(2*pi*x) + i sin(2*pi*x).
- *Homomorphism:* phi(x + y) = e^{2*pi*i*(x+y)} = e^{2*pi*i*x} * e^{2*pi*i*y} = phi(x)phi(y).
- *Surjectivity:* Any z in S^1 satisfies |z| = 1, so z = cos(theta) + i sin(theta) = phi(theta/(2*pi)) for theta/(2*pi) in R, giving Im(phi) = S^1.
- *Kernel:* x in ker(phi) <=> e^{2*pi*i*x} = 1 <=> cos(2*pi*x) = 1 and sin(2*pi*x) = 0 <=> x in Z.
By the First Isomorphism Theorem, R/Z ~= S^1.
[Boxed Final Answer: Proved G/ker(phi) ~= Im(phi) and R/Z ~= S^1]

---

## MA20 — P2-PDE (20M) | `Tier 5 - Topper Complete Rigor`
**Question:** Solve the 1D Heat Equation u_t = c^2 u_{xx} (0 < x < L, t > 0) subject to boundary conditions u(0, t) = 0, u(L, t) = 0, and initial condition u(x, 0) = 3 sin(pi*x / L) - 5 sin(4*pi*x / L).
**Word Count:** ~329 words

### Candidate Answer
**1. Separation of Variables:** Seek non-trivial product solutions u(x, t) = X(x)T(t) != 0. Substituting into u_t = c^2 u_{xx}:
X(x)T'(t) = c^2 X''(x)T(t) => X''(x)/X(x) = T'(t)/(c^2 T(t)) = lambda (separation constant).
Boundary conditions u(0, t) = X(0)T(t) = 0 and u(L, t) = X(L)T(t) = 0 (with T != 0) give X(0) = 0, X(L) = 0.

**2. Eigenvalue Analysis (All Three Cases):**
- *Case 1 (lambda = 0):* X'' = 0 => X(x) = ax + b. X(0)=0 => b=0; X(L)=0 => aL=0 => a=0 => X == 0 (trivial).
- *Case 2 (lambda = p^2 > 0):* X'' - p^2 X = 0 => X(x) = A cosh(px) + B sinh(px). X(0)=0 => A=0; X(L)=0 => B sinh(pL)=0 => B=0 since p, L > 0 (trivial).
- *Case 3 (lambda = -p^2 < 0, p > 0):* X'' + p^2 X = 0 => X(x) = A cos(px) + B sin(px). X(0)=0 => A=0; X(L)=0 => B sin(pL)=0. For non-trivial X (B != 0), sin(pL) = 0 => p_n = n*pi/L (n = 1, 2, 3, ...), giving eigenfunctions X_n(x) = sin(n*pi*x / L).

**3. Temporal Factor & Superposition:**
For lambda_n = -(n*pi/L)^2, T'(t) + (c^2 n^2 pi^2 / L^2) T(t) = 0 => T_n(t) = B_n exp(-c^2 n^2 pi^2 t / L^2) (bounded as t -> infty).
By linear superposition: u(x, t) = sum_{n=1}^{infty} B_n sin(n*pi*x / L) exp(-c^2 n^2 pi^2 t / L^2).

**4. Applying Initial Condition & Verification:**
At t = 0: u(x, 0) = sum_{n=1}^{infty} B_n sin(n*pi*x / L) = 3 sin(pi*x / L) - 5 sin(4*pi*x / L).
By orthogonality of {sin(n*pi*x / L)} on [0, L], matching coefficients yields B_1 = 3, B_4 = -5, and B_n = 0 for all n != 1, 4.
Check: u(0,t)=0, u(L,t)=0, u(x,0) matches exactly, and u_t = c^2 u_{xx} termwise.
[Boxed Final Answer: u(x, t) = 3 sin(pi*x/L) exp(-c^2 pi^2 t / L^2) - 5 sin(4*pi*x/L) exp(-16 c^2 pi^2 t / L^2)]

---
