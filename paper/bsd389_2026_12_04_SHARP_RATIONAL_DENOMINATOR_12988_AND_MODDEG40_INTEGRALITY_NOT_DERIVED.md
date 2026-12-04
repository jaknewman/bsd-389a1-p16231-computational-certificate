# BSD 389a1 — A SHARP exact rational-denominator reconstruction theorem and independent audit of the proposed 1600-integrality

**4 December 2026. A rigorous, fully proved consequence of pre-existing certified analytic intervals; no claim that BSD has been solved.** This note addresses the exact challenge: *derive* \(1600\,\Xi_E\in\mathbf Z\) from the modular degree 40 and the analytic interval. That assertion remains UNPROVED. The interval isolates an integer **conditional** on an independently established arithmetic lattice theorem; it does not create one.

Let
\[
E:y^2+y=x^3+x^2-2x,\quad
\Xi_E=\frac{L''(E,1)/2}{\Omega_E\,\operatorname{Reg}(E)}
\]
with independently certified rational endpoints
\[
 \boxed{
 L:=\frac{9999230069151}{10^{13}}
 <\Xi_E<
 U:=\frac{10000761857286}{10^{13}}.
 }\tag{1}
\]
The bounds are given in [independent exact period/regulator/Mellin certificate](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).

## Theorem A — SHARP reduced denominator isolation threshold

**For EVERY rational number x=a/b in (L,U), in lowest terms with b≥1:**
\[
 \boxed{b\le12988\Longrightarrow x=1.}\tag{2}
\]
This bound 12988 is *best possible based solely on the interval*: the rational
\[
\boxed{x_-=1-\frac1{12989}=\frac{12988}{12989}}
\tag{3}
\]
is different from one and lies STRICTLY inside the certified interval. Its denominator is exactly 12989 in lowest terms.

**Proof.** From (1),
\[
 1-L=\frac{769930849}{10^{13}},
\quad
 U-1=\frac{761857286}{10^{13}}.
\]
The exact integer inequalities
\[
 12988\cdot769930849=9999861866812<10^{13},
\quad
 12988\cdot761857286=9895002430568<10^{13}
\]
imply \(|x-1|<1/12988\) for any x∈(L,U). If a/b≠1 and b≤12988 then \(|x-1|=|a-b|/b≥1/b≥1/12988\), contradiction. This proves (2). For sharpness,
\[
 12989(1-L)=10000631797661>10^{13};
\]
consequently \(L<1-1/12989<1<U\), proving (3).

This theorem is strictly more flexible than specifying D=1600: **any** proof that the reduced denominator of the TRUE \(\Xi_E\) is ≤12988 would settle the exact complex equality \(\Xi_E=1\). Such a denominator theorem remains unknown.

## Theorem B — an EXACT equivalence, not a cheap new sufficient condition

Multiply the certified interval by 1600:
\[
\boxed{
1599.87681106416<1600\Xi_E<1600.12189716576.
}\tag{4}
\]
Thus
\[
 \boxed{
 1600\Xi_E\in\mathbf Z\quad
 \Longleftrightarrow\quad
 \Xi_E=1.
 }\tag{5}
\]
The reverse implication is trivial; the forward follows because the unique integer in (4) is 1600. This means proving the proposed 1600-integrality **for this specific \(\Xi_E\) is already mathematically equivalent to proving the desired archimedean rank-two BSD equality with Sha factor 1**. It is not an easier independent ingredient merely because its conclusion uses the word "integer".

## Proposition C — exact counterexample to inference from numerical interval or degree-40 alone

The explicitly rational point
\[
x_0=1+\frac1{100000}
\]
satisfies \(L<x_0<U\), but
\[
 1600x_0=1600+\frac{2}{125}\notin\mathbf Z.
\]
This **does not** show the TRUE \(\Xi_E\) is nonintegral; it proves rigorously that the certified real interval carries no integer-lattice information by itself, even if an independent rationality statement alone were supplied with no denominator bound.

Moreover the modular degree 40 and Jacobian height identity
\[
 \operatorname{Reg}_{J_0(389),2\Theta}
   (\phi^\ast P,\phi^\ast Q)=1600\operatorname{Reg}_E(P,Q)
\]
are invariant geometric facts that do not compare the analytic L'' value to this height determinant.

For the legitimate, though non-saturated, pair (41P,Q), the regulator scales by 41². Denote the analogue of the quotient using this pair by
\[
 \Xi_{41}:=\frac{L''(E,1)/2}{\Omega_E\,\operatorname{Reg}_E(41P,Q)}
          =\frac{\Xi_E}{1681}.
\]
Even though the modular degree remains 40 and the **identical Jacobian functorial height identity** holds for these two rational points,
\[
 \boxed{0<1600\Xi_{41}<1,\quad\text{so }1600\Xi_{41}\notin\mathbf Z.}\tag{6}
\]
The strict upper inequality follows immediately from \(\Xi_E<U<1681/1600\), with ALL quantities rationally enclosed. Hence no proof based only on "40² divides the regulator determinant" and the existence of rational modular pullbacks can yield the desired integrality **without a further ingredient which detects saturation of the MW basis AND identifies the L-leading coefficient with an arithmetic determinant**.

## The genuine independent theorem that remains missing

One possible sufficient theorem is:
\[
 \boxed{\text{The actual rank-two analytic quotient }
 \Xi_E\text{ belongs to }\mathbf Q
 \text{ with reduced denominator }\le12988.}\tag{7}
\]
Another is the stronger assertion \(1600\Xi_E\in\mathbf Z\). Both would settle the complex equality via (1), but BOTH require a genuinely independent motivic/archimedean comparison and are currently not proved.

No relation among rational modular symbols, modular degree 40, the Néron--Tate regulator on a saturated lattice, or a numerical proximity of thousands of digits *alone* implies (7). Standard modular symbols control the rank-zero L-value/period ratio; central derivatives of order two involve logarithmic periods outside that elementary rational structure.

Sources:
- William Stein, *The Birch and Swinnerton-Dyer Conjecture*, Open Problem 2.18: directly asks that the rank-two quotient of 389a be proved rational:
  https://wstein.org/books/bsd/bsd.pdf
- Miquel Calonge Fabregat (Nov 2026), *Elliptic units, derived Heegner classes and the p-adic Birch and Swinnerton-Dyer quotient of CM elliptic curves of rank two*, arXiv:2611.09192: even there, the equality of the p-adic quotient with the *rational* complex quotient is formulated as a conjecture:
  https://arxiv.org/abs/2611.09192
- LMFDB 389.a1 displays numerical coincidence as a conjectural BSD formula:
  https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Existing [rigorous exact 389a1 analytic intervals](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).

**PROVED:** SHARP_DENOMINATOR_THRESHOLD_12988; INTEGER_ISOLATION_IF_1600_TIMES_XI_INTEGER; LOGICAL_EQUIVALENCE_1600_INTEGRALITY_TO_COMPLEX_IDENTITY; EXPLICIT_NONINTEGRAL_RATIONAL_IN_INTERVAL; DEGREE40_GEOMETRIC_SCALING_ALONE_INSUFFICIENT.

**OPEN:** independent rationality of the actual rank-two complex quotient with any finite controlled denominator; \(1600\Xi_E\in\mathbf Z\); \(\Xi_E=1\); full BSD.
