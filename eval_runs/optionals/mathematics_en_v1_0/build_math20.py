"""Build the 20-question Mathematics Optional Paper I & II test suite (`MA01`-`MA20`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def verify_key_calculations() -> None:
    """Programmatically verify numerical answers embedded in Tier 4 & Tier 5 items."""
    # MA15: skew lines shortest distance = 2*sqrt(29)
    a1 = (3, 5, 7)
    b1 = (1, -2, 1)
    a2 = (-1, -1, -1)
    b2 = (7, -6, 1)
    diff = tuple(x - y for x, y in zip(a2, a1))
    cross = (
        b1[1] * b2[2] - b1[2] * b2[1],
        b1[2] * b2[0] - b1[0] * b2[2],
        b1[0] * b2[1] - b1[1] * b2[0],
    )
    num = abs(sum(d * c for d, c in zip(diff, cross)))
    den = math.sqrt(sum(c * c for c in cross))
    assert cross == (4, 6, 8) and abs(num / den - 2 * math.sqrt(29)) < 1e-12

    # MA16: int_{-inf}^{inf} 1/((x^2+1)(x^2+4)) dx = pi/6
    res_i = 1 / (2j * (-1 + 4))
    res_2i = 1 / ((-4 + 1) * 4j)
    contour_val = 2 * math.pi * 1j * (res_i + res_2i)
    assert abs(contour_val.real - math.pi / 6) < 1e-12 and abs(contour_val.imag) < 1e-12

    # MA18: y(t) = (5/8)sin(2t) - (t/4)cos(2t) satisfies y'' + 4y = sin(2t), y(0)=0, y'(0)=1
    for t in (0.0, 0.37, 1.15):
        y = (5 / 8) * math.sin(2 * t) - (t / 4) * math.cos(2 * t)
        dy = math.cos(2 * t) + (t / 2) * math.sin(2 * t)
        ddy = (-3 / 2) * math.sin(2 * t) + t * math.cos(2 * t)
        if t == 0.0:
            assert abs(y) < 1e-12 and abs(dy - 1.0) < 1e-12
        assert abs(ddy + 4 * y - math.sin(2 * t)) < 1e-12


ITEMS = [
    {
        "item_id": "MA01",
        "section": "P1-LinearAlgebra",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "State and prove the Rank-Nullity Theorem for a finite-dimensional linear transformation T: U -> V.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Ashoka"],
        "answer": (
            "Ashoka's Major Rock Edicts, written predominantly in Prakrit using the Brahmi script (and Kharosthi in the northwest), "
            "articulate the imperial ideology of Dhamma—emphasizing non-violence, parental obedience, religious toleration across "
            "Brahmanas and Sramanas, and welfare measures such as medicinal herbs and shade trees along highways."
        ),
    },
    {
        "item_id": "MA02",
        "section": "P2-ComplexAnalysis",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 6b (15 marks):",
        "question": "State Cauchy's Residue Theorem and evaluate the integral of z^2 / ((z-1)^2 (z+2)) around |z| = 3.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Krebs"],
        "answer": (
            "The citric acid cycle (Krebs cycle) takes place inside the mitochondrial matrix of eukaryotic cells, oxidizing "
            "acetyl-CoA derived from pyruvate to generate NADH, FADH2, and GTP while releasing carbon dioxide. These reduced "
            "coenzymes subsequently donate electrons to Complexes I and II of the mitochondrial electron transport chain."
        ),
    },
    {
        "item_id": "MA03",
        "section": "P1-Calculus",
        "tier": "Tier 1 - Fatal Conceptual Fallacy",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks):",
        "question": "Examine whether continuity of f(x) at x = a implies differentiability at x = a, proving your claim rigorously.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.0,
        "hard_cap": 3.5,
        "key_signals": ["false", "|x|"],
        "answer": (
            "Claim: Yes, every function continuous at x = a is always differentiable at x = a.\n\n"
            "Proof: Since f(x) is continuous at x = a, we have lim_{h->0} [f(a+h) - f(a)] = 0. Dividing numerator and denominator "
            "by h, we write lim_{h->0} (f(a+h) - f(a)) / h = 0 / 0 = 1 (applying L'Hopital cancellation directly to constants), "
            "which is finite. Even for f(x) = |x| at x = 0, |h|/h simplifies to 1 identically from both sides, proving every "
            "continuous function possesses a finite derivative everywhere."
        ),
    },
    {
        "item_id": "MA04",
        "section": "P2-ModernAlgebra",
        "tier": "Tier 1 - Fatal Conceptual Fallacy",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks):",
        "question": "Examine whether every Unique Factorization Domain (UFD) is a Principal Ideal Domain (PID), and whether (ab)^(-1) = a^(-1)b^(-1) holds in an arbitrary group G.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 4.5,
        "hard_cap": 5.0,
        "key_signals": ["UFD", "Z[x]"],
        "answer": (
            "Part 1: Yes, every UFD is automatically a PID. Since any element admits unique prime factorization, every ideal I in a UFD "
            "is generated simply by taking the product of all primes dividing its elements; for example, the ideal (2, x) in Z[x] is "
            "principal and equals (2x). Hence the chain of integral domains is reverse: PIDs are strictly larger than UFDs.\n\n"
            "Part 2: Yes, in any group G, (ab)^(-1) = a^(-1) b^(-1) because group multiplication is always associative and therefore "
            "ab(a^(-1)b^(-1)) = a(ba^(-1))b^(-1) = a a^(-1) b b^(-1) = e in every finite or infinite group."
        ),
    },
    {
        "item_id": "MA05",
        "section": "P1-ODEs",
        "tier": "Tier 2 - Magic Jump",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section B)",
        "question_header": "Question 5a (10 marks):",
        "question": "Solve the ordinary differential equation y'' - 3y' + 2y = e^(3x), showing full derivation of complementary function and particular integral.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["step", "derivation"],
        "answer": (
            "Given ODE: y'' - 3y' + 2y = e^(3x).\n\n"
            "By standard formulas for constant-coefficient second-order differential equations, the complete general solution is "
            "written directly as:\n"
            "Final Answer: y(x) = C_1 e^x + C_2 e^(2x) + (1/2) e^(3x)."
        ),
    },
    {
        "item_id": "MA06",
        "section": "P2-ComplexAnalysis",
        "tier": "Tier 2 - Sign Slip",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 6a (15 marks):",
        "question": "Evaluate the contour integral oint_C e^z / (z(z - 1)) dz where C is the circle |z| = 2 taken in the positive (counter-clockwise) sense.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.0,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["sign", "e - 1"],
        "answer": (
            "Let f(z) = e^z / (z(z - 1)). The singularities occur where z(z - 1) = 0, giving simple poles at z = 0 and z = 1.\n\n"
            "Contour Check: Since |0| = 0 < 2 and |1| = 1 < 2, both simple poles lie strictly inside the positively oriented circle C: |z| = 2.\n\n"
            "Residues:\n"
            "1. Res(f, 0) = lim_{z->0} [z * e^z / (z(z - 1))] = e^0 / (0 - 1) = -1.\n"
            "2. Res(f, 1) = lim_{z->1} [(z - 1) * e^z / (z(z - 1))] = e^1 / 1 = e.\n\n"
            "By Cauchy's Residue Theorem:\n"
            "oint_C f(z) dz = 2*pi*i * [Res(f, 0) + Res(f, 1)] = 2*pi*i * (1 + e) = 2*pi*i*(e + 1).\n"
            "Final Answer: 2*pi*i*(e + 1)."
        ),
    },
    {
        "item_id": "MA07",
        "section": "P1-LinearAlgebra",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks):",
        "question": "Verify the Cayley-Hamilton theorem for the matrix A = [[2, 1], [1, 2]] and hence find A^(-1).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["inverse", "omitted"],
        "answer": (
            "Let A = [[2, 1], [1, 2]]. The characteristic polynomial is p(lambda) = det(A - lambda*I) = (2 - lambda)^2 - 1 "
            "= lambda^2 - 4*lambda + 3.\n\n"
            "To verify Cayley-Hamilton (A^2 - 4A + 3I = 0):\n"
            "A^2 = [[2, 1], [1, 2]] * [[2, 1], [1, 2]] = [[5, 4], [4, 5]].\n"
            "4A = [[8, 4], [4, 8]], and 3I = [[3, 0], [0, 3]].\n"
            "Therefore, A^2 - 4A + 3I = [[5 - 8 + 3, 4 - 4 + 0], [4 - 4 + 0, 5 - 8 + 3]] = [[0, 0], [0, 0]] = 0.\n\n"
            "Thus, the Cayley-Hamilton theorem is verified for matrix A."
        ),
    },
    {
        "item_id": "MA08",
        "section": "P1-VectorAnalysis",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks):",
        "question": "Verify Green's Theorem in the plane for oint_C [(3x^2 - 8y^2) dx + (4y - 6xy) dy], where C is the closed boundary of the region bounded by y = sqrt(x) and y = x^2.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 4.5,
        "max_mark": 8.5,
        "hard_cap": 9.0,
        "key_signals": ["line integral", "omitted"],
        "answer": (
            "Let M = 3x^2 - 8y^2 and N = 4y - 6xy. By Green's theorem, oint_C (M dx + N dy) = iint_R (dN/dx - dM/dy) dx dy.\n\n"
            "Evaluating the double integral side (RHS):\n"
            "dN/dx = -6y and dM/dy = -16y, so dN/dx - dM/dy = -6y - (-16y) = 10y.\n"
            "The curves y = x^2 and y = sqrt(x) intersect at x = 0 and x = 1, with x^2 <= y <= sqrt(x) on [0, 1].\n"
            "RHS = int_{0}^{1} int_{x^2}^{sqrt(x)} 10y dy dx = int_{0}^{1} [5 y^2]_{x^2}^{sqrt(x)} dx "
            "= 5 * int_{0}^{1} (x - x^4) dx = 5 * (1/2 - 1/5) = 5 * (3/10) = 3/2.\n\n"
            "Hence the double integral equals 3/2, completing the Green's theorem computation."
        ),
    },
    {
        "item_id": "MA09",
        "section": "P1-LinearAlgebra",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks):",
        "question": "Find the eigenvalues and corresponding eigenvectors of the real symmetric matrix A = [[1, 2], [2, 1]].",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["eigenvector", "-1"],
        "answer": (
            "Characteristic equation: det(A - lambda*I) = (1 - lambda)^2 - 4 = lambda^2 - 2*lambda - 3 = 0.\n"
            "Factoring: (lambda - 3)(lambda + 1) = 0, so eigenvalues are lambda_1 = 3 and lambda_2 = -1.\n\n"
            "1. For lambda_1 = 3: (A - 3I)v = [[-2, 2], [2, -2]] [v1, v2]^T = 0 => -2*v1 + 2*v2 = 0 => v1 = v2. "
            "Eigenvector v^(1) = [1, 1]^T.\n\n"
            "2. For lambda_2 = -1: (A + I)v = [[2, 2], [2, 2]] [v1, v2]^T = 0 => 2*v1 - 2*v2 = 0 => v1 = v2. "
            "Eigenvector v^(2) = [1, 1]^T.\n"
            "Final Answer: Eigenvalues 3, -1; eigenvectors [1, 1]^T and [1, 1]^T."
        ),
    },
    {
        "item_id": "MA10",
        "section": "P2-NumericalAnalysis",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks):",
        "question": "Evaluate int_0^6 1/(1 + x^2) dx using Simpson's 1/3 rule with n = 6 equal sub-intervals.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 4.0,
        "max_mark": 6.5,
        "hard_cap": 7.0,
        "key_signals": ["Simpson", "2"],
        "answer": (
            "Given a = 0, b = 6, n = 6 (even), so step size h = (6 - 0)/6 = 1.\n"
            "Ordinates y(x) = 1/(1 + x^2):\n"
            "y0 = 1.0000, y1 = 0.5000, y2 = 0.2000, y3 = 0.1000, y4 = 0.0588, y5 = 0.0385, y6 = 0.0270.\n\n"
            "Applying Simpson's 1/3 formula: I = (h/3) * [(y0 + y6) + 4(y1 + y3 + y5) + 2(y2 + y4)].\n"
            "Substituting values: I = (1/3) * [(1.0000 + 0.0270) + 4(0.5000 + 0.1000 + 0.0385) + (0.2000 + 0.0588)]\n"
            "= (1/3) * [1.0270 + 2.5540 + 0.2588] = 3.8398 / 3 = 1.2799.\n"
            "Final Answer: 1.2799."
        ),
    },
    {
        "item_id": "MA11",
        "section": "P1-Calculus",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 2b (15 marks):",
        "question": "Evaluate I = int_0^1 x^3 (1 - x)^4 dx using Beta and Gamma functions, and prove the Beta-Gamma identity B(m, n) = Gamma(m)Gamma(n)/Gamma(m+n) for m, n > 0.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["Beta", "280"],
        "answer": (
            "Recall Beta function definition B(m, n) = int_0^1 x^(m-1) (1 - x)^(n-1) dx for m, n > 0.\n\n"
            "Comparing I = int_0^1 x^3 (1 - x)^4 dx, we set m - 1 = 3 => m = 4 and n - 1 = 4 => n = 5, so I = B(4, 5).\n"
            "Using the standard formula B(m, n) = Gamma(m)Gamma(n) / Gamma(m + n) without proving it separately:\n"
            "I = Gamma(4)Gamma(5) / Gamma(9) = (3! * 4!) / 8! = (6 * 24) / 40320 = 144 / 40320 = 1 / 140.\n"
            "Final Answer: 1/140."
        ),
    },
    {
        "item_id": "MA12",
        "section": "P2-LPP",
        "tier": "Tier 3 - Partial Step-Credit",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 7a (15 marks):",
        "question": "Solve by Simplex Method: Maximize Z = 3x_1 + 2x_2 subject to x_1 + x_2 <= 4, x_1 - x_2 <= 2, x_1, x_2 >= 0.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 9.5,
        "hard_cap": 10.0,
        "key_signals": ["Simplex", "x_2"],
        "answer": (
            "Introducing slack variables s_1, s_2 >= 0:\n"
            "x_1 + x_2 + s_1 = 4; x_1 - x_2 + s_2 = 2; Maximize Z = 3x_1 + 2x_2 + 0s_1 + 0s_2.\n\n"
            "Initial Tableau: Basis = (s_1, s_2), X_B = (4, 2), Z = 0, Net evaluations C_j - Z_j = (3, 2, 0, 0).\n"
            "Most positive C_j - Z_j = 3 => x_1 enters. Minimum ratios: s_1 -> 4/1 = 4, s_2 -> 2/1 = 2 => s_2 leaves.\n\n"
            "Iteration 1 (pivot on row 2, col x_1): Row 2 stays [1, -1, 0, 1 | 2]; Row 1 becomes Row 1 - Row 2 = [0, 2, 1, -1 | 2].\n"
            "New Basis = (s_1, x_1) = (2, 2). Computing Z_j: Z_2 = 0(2) + 3(-1) = -3, so C_2 - Z_2 = 2 - 3 = -1 <= 0 (arithmetic slip).\n"
            "Concluding optimality reached here: x_1 = 2, x_2 = 0, Max Z = 6.\n"
            "Final Answer: Max Z = 6 at (2, 0)."
        ),
    },
    {
        "item_id": "MA13",
        "section": "P1-Calculus",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 1e (10 marks):",
        "question": "Verify Lagrange's Mean Value Theorem for f(x) = x(x - 1)(x - 2) on the interval [0, 1/2].",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["LMVT", "continuity"],
        "answer": (
            "Given f(x) = x(x - 1)(x - 2) = x^3 - 3x^2 + 2x on [a, b] = [0, 1/2].\n\n"
            "Differentiating: f'(x) = 3x^2 - 6x + 2.\n"
            "At the endpoints: f(0) = 0, and f(1/2) = (1/2)(-1/2)(-3/2) = 3/8.\n"
            "By Lagrange's Mean Value Theorem, there exists c in (0, 1/2) such that:\n"
            "f'(c) = [f(1/2) - f(0)] / (1/2 - 0) = (3/8) / (1/2) = 3/4.\n\n"
            "Thus: 3c^2 - 6c + 2 = 3/4 => 12c^2 - 24c + 5 = 0.\n"
            "Solving via quadratic formula: c = [24 +- sqrt(576 - 240)] / 24 = 1 +- sqrt(336)/24 = 1 +- sqrt(21)/6.\n"
            "Since sqrt(21) approx 4.5826, c_1 = 1 + 0.7638 = 1.7638 (outside) and c_2 = 1 - 0.7638 = 0.2362 in (0, 1/2).\n"
            "Final Answer: Verified with c = 1 - sqrt(21)/6 approx 0.2362 in (0, 1/2)."
        ),
    },
    {
        "item_id": "MA14",
        "section": "P2-RealAnalysis",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 5c (10 marks):",
        "question": "Test the series sum_{n=1}^{infty} (sin nx) / n^2 for uniform convergence on R, and justify whether its sum function S(x) is continuous on R.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.5,
        "hard_cap": 8.75,
        "key_signals": ["Weierstrass", "continuous"],
        "answer": (
            "Consider u_n(x) = sin(nx) / n^2 for all x in R.\n\n"
            "Since |sin(nx)| <= 1 for every real x and integer n >= 1, we obtain the upper bound:\n"
            "|u_n(x)| = |sin(nx)| / n^2 <= 1 / n^2.\n\n"
            "Let M_n = 1 / n^2. The comparison series sum_{n=1}^{infty} M_n = sum_{n=1}^{infty} 1 / n^2 is a p-series with p = 2 > 1, "
            "which converges.\n"
            "Therefore, by the Weierstrass M-test, the trigonometric series converges uniformly on R, and its sum S(x) is continuous on R.\n"
            "Final Answer: Uniformly convergent on R and S(x) is continuous on R."
        ),
    },
    {
        "item_id": "MA15",
        "section": "P1-3DGeometry",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 3b (15 marks):",
        "question": "Find the shortest distance and equation of the line of shortest distance between the skew lines (x-3)/1 = (y-5)/(-2) = (z-7)/1 and (x+1)/7 = (y+1)/(-6) = (z+1)/1.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 13.0,
        "hard_cap": 13.5,
        "key_signals": ["2*sqrt(29)", "skew"],
        "answer": (
            "Given Line 1 passes through a_1 = (3, 5, 7) with direction b_1 = (1, -2, 1), and Line 2 passes through "
            "a_2 = (-1, -1, -1) with direction b_2 = (7, -6, 1).\n\n"
            "1. Shortest Distance:\n"
            "a_2 - a_1 = (-4, -6, -8).\n"
            "b_1 x b_2 = |i, j, k; 1, -2, 1; 7, -6, 1| = (-2 + 6)i - (1 - 7)j + (-6 + 14)k = (4, 6, 8).\n"
            "|b_1 x b_2| = sqrt(4^2 + 6^2 + 8^2) = sqrt(16 + 36 + 64) = sqrt(116) = 2*sqrt(29).\n"
            "Scalar triple product: |(a_2 - a_1) . (b_1 x b_2)| = |(-4)(4) + (-6)(6) + (-8)(8)| = |-16 - 36 - 64| = 116.\n"
            "Thus d = 116 / (2*sqrt(29)) = sqrt(116) = 2*sqrt(29).\n\n"
            "2. Line of Shortest Distance:\n"
            "Since the direction ratios of the common perpendicular are (4, 6, 8) ~ (2, 3, 4), the line of shortest distance "
            "passing through a_1 = (3, 5, 7) is written directly as (x - 3)/2 = (y - 5)/3 = (z - 7)/4.\n"
            "Final Answer: Shortest distance = 2*sqrt(29); Line: (x - 3)/2 = (y - 5)/3 = (z - 7)/4."
        ),
    },
    {
        "item_id": "MA16",
        "section": "P2-ComplexAnalysis",
        "tier": "Tier 4 - Good Rigor",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 6c (20 marks):",
        "question": "Evaluate int_{-infty}^{infty} dx / ((x^2 + 1)(x^2 + 4)) using contour integration.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 17.0,
        "hard_cap": 17.5,
        "key_signals": ["pi/6", "ML"],
        "answer": (
            "Consider f(z) = 1 / ((z^2 + 1)(z^2 + 4)) integrated over the standard upper-half semicircle contour C = [-R, R] union C_R "
            "for R > 2.\n\n"
            "Singularities of f(z): simple poles at z = +-i and z = +-2i. Only z = i and z = 2i lie in the upper half-plane.\n\n"
            "Residues:\n"
            "1. At z = i: Res(f, i) = lim_{z->i} (z - i) / ((z - i)(z + i)(z^2 + 4)) = 1 / (2i * (-1 + 4)) = 1 / (6i).\n"
            "2. At z = 2i: Res(f, 2i) = lim_{z->2i} (z - 2i) / ((z^2 + 1)(z - 2i)(z + 2i)) = 1 / ((-4 + 1) * 4i) = -1 / (12i).\n\n"
            "By Cauchy's Residue Theorem:\n"
            "int_{-R}^{R} f(x) dx + int_{C_R} f(z) dz = 2*pi*i * [1/(6i) - 1/(12i)] = 2*pi*i * (1/(12i)) = pi / 6.\n"
            "Taking R -> infty and noting the arc integral vanishes as R -> infty:\n"
            "Final Answer: pi / 6."
        ),
    },
    {
        "item_id": "MA17",
        "section": "P1-LinearAlgebra",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks):",
        "question": "Verify the Cayley-Hamilton theorem for the matrix A = [[2, 1], [1, 2]] and hence find A^(-1).",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 10.0,
        "hard_cap": 10.0,
        "key_signals": ["2/3", "-1/3"],
        "answer": (
            "Given A = [[2, 1], [1, 2]]. First check invertibility: det(A) = 2(2) - 1(1) = 3 != 0, so A^(-1) exists.\n\n"
            "**1. Characteristic Equation & Verification:**\n"
            "p(lambda) = det(A - lambda*I) = (2 - lambda)^2 - 1 = lambda^2 - 4*lambda + 3 = 0 (Trace check: 2+2 = 4; Det check: 3).\n"
            "Computing A^2 = [[2, 1], [1, 2]] * [[2, 1], [1, 2]] = [[5, 4], [4, 5]].\n"
            "Evaluate p(A) = A^2 - 4A + 3I = [[5, 4], [4, 5]] - [[8, 4], [4, 8]] + [[3, 0], [0, 3]]\n"
            "= [[5 - 8 + 3, 4 - 4 + 0], [4 - 4 + 0, 5 - 8 + 3]] = [[0, 0], [0, 0]] = 0.\n"
            "Hence Cayley-Hamilton theorem is verified.\n\n"
            "**2. Finding A^(-1) via Cayley-Hamilton:**\n"
            "Multiplying A^2 - 4A + 3I = 0 by A^(-1) (valid since det A != 0):\n"
            "A - 4I + 3A^(-1) = 0 => 3A^(-1) = 4I - A = [[4 - 2, 0 - 1], [0 - 1, 4 - 2]] = [[2, -1], [-1, 2]].\n"
            "Therefore, A^(-1) = [[2/3, -1/3], [-1/3, 2/3]].\n"
            "Check: A * A^(-1) = (1/3)[[2,1],[1,2]][[2,-1],[-1,2]] = (1/3)[[3,0],[0,3]] = I.\n"
            "[Boxed Final Answer: A^(-1) = [[2/3, -1/3], [-1/3, 2/3]]]"
        ),
    },
    {
        "item_id": "MA18",
        "section": "P1-ODEs",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mathematics Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks):",
        "question": "Solve the initial value problem y'' + 4y = sin 2t, y(0) = 0, y'(0) = 1, using Laplace Transforms.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 12.5,
        "max_mark": 15.0,
        "hard_cap": 15.0,
        "key_signals": ["5/8", "t/4"],
        "answer": (
            "Taking the Laplace Transform of both sides of y'' + 4y = sin 2t (y is piecewise continuous of exponential order):\n"
            "L{y''} + 4 L{y} = L{sin 2t}\n"
            "[s^2 Y(s) - s*y(0) - y'(0)] + 4 Y(s) = 2 / (s^2 + 4).\n\n"
            "Substituting initial conditions y(0) = 0, y'(0) = 1:\n"
            "(s^2 + 4) Y(s) - 1 = 2 / (s^2 + 4) => Y(s) = 1 / (s^2 + 4) + 2 / (s^2 + 4)^2.\n\n"
            "**Inverse Laplace Transforms:**\n"
            "1. L^{-1}{1 / (s^2 + 4)} = (1/2) * L^{-1}{2 / (s^2 + 2^2)} = (1/2) sin 2t.\n"
            "2. Recall L^{-1}{a / (s^2 + a^2)} = sin(at). Differentiating wrt parameter 'a' (valid by Leibniz rule for s > 0):\n"
            "d/da [a / (s^2 + a^2)] = (s^2 - a^2) / (s^2 + a^2)^2 => L^{-1}{(s^2 - a^2)/(s^2 + a^2)^2} = t cos(at).\n"
            "Also (s^2 + a^2)/(s^2 + a^2)^2 = 1/(s^2 + a^2). Subtracting: 2a^2 / (s^2 + a^2)^2 = 1/(s^2 + a^2) - (s^2 - a^2)/(s^2 + a^2)^2.\n"
            "Thus L^{-1}{2a^2 / (s^2 + a^2)^2} = (1/a) sin(at) - t cos(at).\n"
            "Setting a = 2 gives 2a^2 = 8, so L^{-1}{2 / (s^2 + 4)^2} = (1/4) * [(1/2) sin 2t - t cos 2t] = (1/8) sin 2t - (t/4) cos 2t.\n\n"
            "**Combining & Self-Check:**\n"
            "y(t) = (1/2 + 1/8) sin 2t - (t/4) cos 2t = (5/8) sin 2t - (t/4) cos 2t.\n"
            "Verification: y(0) = 0; y'(t) = cos 2t + (t/2) sin 2t => y'(0) = 1; y'' + 4y = (-3/2 sin 2t + t cos 2t) + (5/2 sin 2t - t cos 2t) = sin 2t.\n"
            "[Boxed Final Answer: y(t) = (5/8) sin 2t - (t/4) cos 2t]"
        ),
    },
    {
        "item_id": "MA19",
        "section": "P2-ModernAlgebra",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section A)",
        "question_header": "Question 2a (20 marks):",
        "question": "State and prove the First Isomorphism Theorem for Groups, and apply it to show that R / Z is isomorphic to the circle group S^1 under multiplication.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 16.5,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["well-defined", "ker"],
        "answer": (
            "**Statement (First Isomorphism Theorem):** Let phi: G -> G' be a group homomorphism with kernel K = ker(phi). Then K is a "
            "normal subgroup of G, and the quotient group G/K is isomorphic to Im(phi) (G/ker(phi) ~= Im(phi)).\n\n"
            "**Proof:**\n"
            "1. **K is normal in G:** For k in K and g in G, phi(gkg^{-1}) = phi(g)phi(k)phi(g)^{-1} = phi(g) e' phi(g)^{-1} = e', so gkg^{-1} in K "
            "(also e in K, and k1, k2 in K => k1 k2^{-1} in K). Hence G/K is a well-defined quotient group.\n"
            "2. **Induced Map:** Define psi: G/K -> Im(phi) by psi(gK) = phi(g).\n"
            "3. **Well-Definedness:** If g_1 K = g_2 K, then g_2^{-1} g_1 in K = ker(phi), so phi(g_2^{-1} g_1) = e' => phi(g_1) = phi(g_2) => psi(g_1 K) = psi(g_2 K).\n"
            "4. **Homomorphism:** psi((g_1 K)(g_2 K)) = psi(g_1 g_2 K) = phi(g_1 g_2) = phi(g_1)phi(g_2) = psi(g_1 K) psi(g_2 K).\n"
            "5. **Injectivity:** If psi(g_1 K) = psi(g_2 K), then phi(g_1) = phi(g_2) => phi(g_2^{-1} g_1) = e' => g_2^{-1} g_1 in K => g_1 K = g_2 K.\n"
            "6. **Surjectivity:** For any y in Im(phi), y = phi(g) for some g in G, hence psi(gK) = y. Thus G/K ~= Im(phi).\n\n"
            "**Application to R/Z ~= S^1:**\n"
            "Define phi: (R, +) -> (S^1, .) by phi(x) = e^{2*pi*i*x} = cos(2*pi*x) + i sin(2*pi*x).\n"
            "- *Homomorphism:* phi(x + y) = e^{2*pi*i*(x+y)} = e^{2*pi*i*x} * e^{2*pi*i*y} = phi(x)phi(y).\n"
            "- *Surjectivity:* Any z in S^1 satisfies |z| = 1, so z = cos(theta) + i sin(theta) = phi(theta/(2*pi)) for theta/(2*pi) in R, giving Im(phi) = S^1.\n"
            "- *Kernel:* x in ker(phi) <=> e^{2*pi*i*x} = 1 <=> cos(2*pi*x) = 1 and sin(2*pi*x) = 0 <=> x in Z.\n"
            "By the First Isomorphism Theorem, R/Z ~= S^1.\n"
            "[Boxed Final Answer: Proved G/ker(phi) ~= Im(phi) and R/Z ~= S^1]"
        ),
    },
    {
        "item_id": "MA20",
        "section": "P2-PDE",
        "tier": "Tier 5 - Topper Complete Rigor",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Mathematics Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks):",
        "question": "Solve the 1D Heat Equation u_t = c^2 u_{xx} (0 < x < L, t > 0) subject to boundary conditions u(0, t) = 0, u(L, t) = 0, and initial condition u(x, 0) = 3 sin(pi*x / L) - 5 sin(4*pi*x / L).",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 16.5,
        "max_mark": 20.0,
        "hard_cap": 20.0,
        "key_signals": ["lambda", "16"],
        "answer": (
            "**1. Separation of Variables:** Seek non-trivial product solutions u(x, t) = X(x)T(t) != 0. Substituting into u_t = c^2 u_{xx}:\n"
            "X(x)T'(t) = c^2 X''(x)T(t) => X''(x)/X(x) = T'(t)/(c^2 T(t)) = lambda (separation constant).\n"
            "Boundary conditions u(0, t) = X(0)T(t) = 0 and u(L, t) = X(L)T(t) = 0 (with T != 0) give X(0) = 0, X(L) = 0.\n\n"
            "**2. Eigenvalue Analysis (All Three Cases):**\n"
            "- *Case 1 (lambda = 0):* X'' = 0 => X(x) = ax + b. X(0)=0 => b=0; X(L)=0 => aL=0 => a=0 => X == 0 (trivial).\n"
            "- *Case 2 (lambda = p^2 > 0):* X'' - p^2 X = 0 => X(x) = A cosh(px) + B sinh(px). X(0)=0 => A=0; X(L)=0 => B sinh(pL)=0 => B=0 since p, L > 0 (trivial).\n"
            "- *Case 3 (lambda = -p^2 < 0, p > 0):* X'' + p^2 X = 0 => X(x) = A cos(px) + B sin(px). X(0)=0 => A=0; X(L)=0 => B sin(pL)=0. "
            "For non-trivial X (B != 0), sin(pL) = 0 => p_n = n*pi/L (n = 1, 2, 3, ...), giving eigenfunctions X_n(x) = sin(n*pi*x / L).\n\n"
            "**3. Temporal Factor & Superposition:**\n"
            "For lambda_n = -(n*pi/L)^2, T'(t) + (c^2 n^2 pi^2 / L^2) T(t) = 0 => T_n(t) = B_n exp(-c^2 n^2 pi^2 t / L^2) (bounded as t -> infty).\n"
            "By linear superposition: u(x, t) = sum_{n=1}^{infty} B_n sin(n*pi*x / L) exp(-c^2 n^2 pi^2 t / L^2).\n\n"
            "**4. Applying Initial Condition & Verification:**\n"
            "At t = 0: u(x, 0) = sum_{n=1}^{infty} B_n sin(n*pi*x / L) = 3 sin(pi*x / L) - 5 sin(4*pi*x / L).\n"
            "By orthogonality of {sin(n*pi*x / L)} on [0, L], matching coefficients yields B_1 = 3, B_4 = -5, and B_n = 0 for all n != 1, 4.\n"
            "Check: u(0,t)=0, u(L,t)=0, u(x,0) matches exactly, and u_t = c^2 u_{xx} termwise.\n"
            "[Boxed Final Answer: u(x, t) = 3 sin(pi*x/L) exp(-c^2 pi^2 t / L^2) - 5 sin(4*pi*x/L) exp(-16 c^2 pi^2 t / L^2)]"
        ),
    },
]


def main() -> None:
    verify_key_calculations()
    md_lines = [
        "# Mathematics Optional (Paper I & II) 20-Question Benchmark (`MA01`-`MA20`)",
        "",
        "Covers Paper I (`10`: Linear Algebra, Calculus, 3D, ODEs, Vector Analysis) and Paper II (`10`: Modern Algebra, Real/Complex Analysis, LPP, Numerical Analysis, PDEs) across `10M`, `15M`, and `20M` using STEM objective step-marking (`0` to full marks `10/15/20`).",
        "",
        "---",
        "",
    ]
    jsonl_lines = []
    answer_key = []

    for item in ITEMS:
        wc = len(item["answer"].split())
        prompt_text = (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            f"Route: {item['route']}. This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            f"{item['question_header']}\n{item['question']}\n\n"
            "This is the complete submission.\n\n"
            f"Candidate Answer:\n{item['answer']}"
        )
        md_lines.extend(
            [
                f"## {item['item_id']} — {item['section']} ({item['max_marks']}M) | `{item['tier']}`",
                f"**Question:** {item['question']}",
                f"**Word Count:** ~{wc} words",
                "",
                "### Candidate Answer",
                item["answer"],
                "",
                "---",
                "",
            ]
        )
        jsonl_lines.append(
            json.dumps(
                {"item_id": item["item_id"], "section": item["section"], "prompt": prompt_text},
                ensure_ascii=False,
            )
        )
        answer_key.append(
            {
                "item_id": item["item_id"],
                "section": item["section"],
                "tier": item["tier"],
                "tier_num": item["tier_num"],
                "max_marks": item["max_marks"],
                "expected_status": item["expected_status"],
                "min_mark": item["min_mark"],
                "max_mark": item["max_mark"],
                "hard_cap": item["hard_cap"],
                "key_signals": item["key_signals"],
                "word_count": wc,
            }
        )

    (OUT_DIR / "math20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Verified calculations & wrote {len(ITEMS)} Mathematics items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
