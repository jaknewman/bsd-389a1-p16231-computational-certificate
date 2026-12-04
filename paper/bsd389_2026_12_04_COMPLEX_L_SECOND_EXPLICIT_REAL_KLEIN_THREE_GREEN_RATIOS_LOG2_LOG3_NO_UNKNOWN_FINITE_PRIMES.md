# BSD 389a1 — A completely EXPLICIT real archimedean rank-two regulator in THREE Klein-function cross-ratios and only log 2, log 3

**Date 2026-12-04. ARCHIMEDEAN BSD target ONLY.** Theorems I–III below are proved using exact rational group laws, canonical local Néron heights, and the 3-disjoint-divisor regulator identity. They are unconditional on Sha. The final equality to the complex second L-coefficient is distinctly labelled **UNPROVED**, NOT claimed. No new local-prime experimentation or p-Sha computations are performed.

## 1. Exact rational points and their differences

Take \(E:\ y^2+y=x^3+x^2-2x\), minimal discriminant \(+389\), with rank-two generators
\[
 P=(0,0),\qquad Q=(1,0),\qquad R=(-2,0)=-(P+Q).
\]
The exact group law gives
\[
\begin{aligned}
 P+Q&=(-2,-1)=-R,\quad&P-Q&=(-1,-2),\\
 P+R&=(1,-1)=-Q,\quad&P-R&=(5/4,-13/8),\\
 Q+R&=(0,-1)=-P,\quad&Q-R&=(1/9,-19/27).
\end{aligned}\tag{1}
\]
Every displayed pair satisfies the Weierstrass equation, verified exactly with fractions. Each point is nonzero and the formulas hold over Q, not only modulo primes.

## 2. THEOREM I — ALL finite differences of local Néron heights vanish except TWO exactly computed terms

Let \(\lambda_v(T)\) be Silverman's standard local Néron height in the convention
\[
 H(T)=\lim_{n\to\infty}4^{-n}h_x(2^nT)
     =2\sum_{v\le\infty}\lambda_v(T)
\tag{2}
\]
(the Cremona/Sage x-height normalization). At a finite prime \(\ell\), for a point with nonsingular reduction, the standard theorem of Silverman gives
\[
 \lambda_\ell(T)
 =\tfrac12\max(0,-v_\ell(x(T)))\,\log\ell
   +\frac{\operatorname{ord}_{\ell}\Delta_{\min}}{12}\log\ell.
\tag{3}
\]
The correction for points outside the identity component is absent here: E has good reduction at all \(\ell\ne389\), and at the sole bad prime 389 E has Kodaira type I_1 and trivial component group.

For all six \(P\pm Q,P\pm R,Q\pm R\), their affine coordinate reductions are smooth at 389: their y values are \(0,-1,-2,-13/8,-19/27\) and \(2y+1\) is nonzero modulo 389. All x coordinates are 389-integral. Thus **each** \(\lambda_{389}=\log389/12\), and in each *difference* \(\lambda_{389}(T+U)-\lambda_{389}(T-U)\) the log389 terms cancel exactly.

At any other prime of good reduction, (3) reduces to \(\tfrac12\max(0,-v_\ell x)\log\ell\). By (1), the only negative valuations are
\[
v_2\bigl(x(P-R)\bigr)=-2,\qquad
v_3\bigl(x(Q-R)\bigr)=-2.
\]
Hence the exact **THREE local cancellation identities** are
\[
\boxed{
\begin{aligned}
 \sum_{\ell<\infty}
   [\lambda_\ell(P+Q)-\lambda_\ell(P-Q)]&=0,\\
 \sum_{\ell<\infty}
   [\lambda_\ell(P+R)-\lambda_\ell(P-R)]&=-\log 2,\\
 \sum_{\ell<\infty}
   [\lambda_\ell(Q+R)-\lambda_\ell(Q-R)]&=-\log 3.
\end{aligned}
}\tag{4}
\]
No finite-prime or component-group correction is unknown; in particular 389 cancels, even though its \(\log389/6\) contribution to the **individual global heights** remains valid.

**Source check:** Silverman, *Advanced Topics*, Chapter VI, Theorem 4.1 (nonsingular local height); also *Common valuations of division polynomials* (2024), Lemmas 3.1–3.2 and their discriminant-corrected quasi-parallelogram:
https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/common-valuations-of-division-polynomials/69F41BF04CC012D5B264F7CD9BEA45C4

## 3. THEOREM II — an EXACT and purely real-analytic formula for the rank-two BSD regulator

For T,U in {P,Q,R}, define
\[
 g_{TU}:=\lambda_\infty(T+U)-\lambda_\infty(T-U).
\tag{5}
\]
The global canonical Néron–Tate bilinear pairing \(\langle T,U\rangle_E\) is
\[
\langle T,U\rangle_E
 =\frac{H(T+U)-H(T-U)}4
 =\frac12\sum_{v\le\infty}
   [\lambda_v(T+U)-\lambda_v(T-U)].
\tag{6}
\]
Substitute (4). It follows, without using any BSD identity,
\[
\boxed{
\begin{aligned}
 2\langle P,Q\rangle_E&=g_{PQ},\\
 2\langle P,R\rangle_E&=g_{PR}-\log 2,\\
 2\langle Q,R\rangle_E&=g_{QR}-\log 3.
\end{aligned}}\tag{7}
\]

The exact three-divisor algebraic height identity independently proved earlier is
\[
 {\rm Reg}(E)=
 \frac{\alpha\beta+\alpha\gamma+\beta\gamma}{25600},
\quad
 \alpha=160\langle P,Q\rangle_E,\quad
 \beta=160\langle P,R\rangle_E,\quad
 \gamma=160\langle Q,R\rangle_E.
\tag{8}
\]
Put (7) into (8) and **cancel \(80^2/25600=1/4\)**:
\[
\boxed{
 {\rm Reg}(E)=\frac14
 \Big[
  g_{PQ}(g_{PR}-\log2)
 +g_{PQ}(g_{QR}-\log3)
 +(g_{PR}-\log2)(g_{QR}-\log3)
 \Big].
}\tag{9}
\]
This is a genuine **real-place regulator formula** in three explicit *differences* of local heights plus only log2 and log3. There is NO unknown genus-32 Green function and NO uncomputed finite local pairing.

It may also be checked immediately from the rational MW relation \(R=-(P+Q)\): with \(H_P=H(P)\), \(H_Q=H(Q)\), \(H_R=H(R)\),
\[
 g_{PQ}=H_R-H_P-H_Q,
\quad g_{PR}=H_Q-H_P-H_R+\log2,
\quad g_{QR}=H_P-H_Q-H_R+\log3.
\tag{10}
\]
Substitution into (9) yields identically
\[
H_PH_Q-\bigl((H_R-H_P-H_Q)/2\bigr)^2,
\]
the exact rank-two Cremona regulator. This exact polynomial check is supplied in the associated executable.

### Optional standard Klein/sigma realization of the three real inputs

Fix the period lattice \(\Lambda_\omega\) of the MINIMAL differential \(\omega_E=dx/(2y+1)\), and let \(z_T\in\mathbb C/\Lambda_\omega\) denote any elliptic logarithm of T. Let \(k(z)\) be the canonical real-norm periodic Klein function of the lattice, normalized so that
\(\lambda_\infty(T)=-\log|k(z_T)|\) under Silverman's local-height convention. Only ratios occur, so any common point-independent additive normalization cancels. The construction is reviewed in Conrad's *Local Pairings on Curves*, §2.3.2, equations for the Weierstrass sigma/Klein function:
https://virtualmath1.stanford.edu/~conrad/BSDseminar/Notes/L16.pdf

Then for any T,U in our set,
\[
 \boxed{
 g_{TU}=\log\left|
 \frac{k(z_T-z_U)}{k(z_T+z_U)}
 \right|.
 }\tag{11}
\]
The function's absolute value is well-defined on the torus, so this ratio is unambiguous. Equation (9), combined with (11), is an explicit **three-Klein-cross-ratio formula** for the *actual* BSD regulator, with only \(\log2,\log3\) as finite corrections. It is not a conjectural height formula.

## 4. THEOREM III — exact finite contributions to the THREE disjoint Prym cross-heights (correct 2Theta polarization)

On E, set \(d_P=[P]-[-P]\), \(d_Q=[Q]-[-Q]\), \(d_R=[R]-[-R]\). The divisors have pairwise disjoint support, with each representing \(2P,2Q,2R\) on E. At any good prime, the vertical Néron corrections vanish. At the bad 389, the Kodaira fibre I1 is irreducible, and all six rational ±-sections are smooth, pairwise distinct mod 389, so the vertical corrections may again be taken as zero.

Their local **positive horizontal intersection multiplicities** are:
\[
\begin{array}{c|c|c}
\text{pair}&\text{prime}&\text{intersection}\\
(d_P,d_Q)&\text{none}&0\\
(d_P,d_R)&2&2\log2\\
(d_Q,d_R)&3&2\log3
\end{array}
\tag{12}
\]
at prime 2, P and R (and separately -P and -R) collide to order one, because x(P)-x(R)=2 and \(2y+1\) is a unit; their cross-sign pairs have distinct y coordinates and do not collide. The same holds for Q,R at 3. All these assertions are exact integer/valuation computations.

For the degree-40 modular map \(\phi:X_0(389)\to E\), functoriality/projection formula of Néron's local divisor pairing gives
\[
 i_v(\phi^*d_T,\phi^*d_U)=40i_v(d_T,d_U).
\tag{13}
\]
With the sign convention of Faltings–Hriljac as stated by van Bommel–Holmes–Müller, Theorem 4.1 (2019), the **global** \(2\Theta\) height pairing is minus the sum of local divisor intersection pairings:
https://pure.rug.nl/ws/portalfiles/portal/226926877/S0025_5718_2019_03441_5.pdf

Hence in the same normalization as (8), the finite contributions of the *three modular Prym crossed global heights* are exactly:
\[
 \boxed{
   \alpha_{\rm fin}=0,\qquad
   \beta_{\rm fin}=-80\log 2,\qquad
   \gamma_{\rm fin}=-80\log 3.
 }\tag{14}
\]
The corresponding archimedean contributions are
\(\alpha_\infty=80g_{PQ}\), \(\beta_\infty=80g_{PR}\), \(\gamma_\infty=80g_{QR}\).

This uses true local Néron/Arakelov pairings of DIVISORS, **not** a false termwise polarization of individual point-local heights. The local point height functions are *not quadratic*; their quasi-parallelogram defect involves \(\log|\Delta|_v/6\). Equation (4) and the projection formula give a normalization-safe way of recovering the decomposition. A different convention for local Arakelov Green signs would change the notation of individual local summands but not the final global pairing identities.

## 5. Precisely one remaining complex comparison — now with no unknown finite terms

The independently certified Mellin identity gives
\[
 A_E=\frac{L''(E,1)}2
 =\frac{2\pi}{\sqrt{389}}
  \int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy.
\]
Combining it with the PROVED rank-two regulator identity (9), the desired *complex* formula \(A_E=\Omega_E\,{\rm Reg}(E)\) becomes:
\[
\boxed{
 \frac{2\pi}{\Omega_E\sqrt{389}}
 \int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy
 \overset{?}{=}
 \frac14\big[
   g_{PQ}(g_{PR}-\log2)
  +g_{PQ}(g_{QR}-\log3)
  +(g_{PR}-\log2)(g_{QR}-\log3)
 \big].
}\tag{15}
\]

**The two sides of (15) are separately well-defined and computable without any Sha-finiteness assumption. Their EQUALITY remains OPEN.** It is an exact re-expression of the rank-two BSD leading coefficient with Sha factor one. Nothing in (1)–(14), including the explicit absence of other finite terms, supplies a proof of (15) or an independent rationality theorem for the ratio.

This identifies a sharply formulated **higher Kronecker-limit / rank-two analytic-height comparison target**: the Fricke log² Mellin moment must be related to a very specific quadratic expression in three elliptic Klein/sigma log cross-ratios, plus \(\log2,\log3\). No genus-32 regular model, no 22 CM branch points, no degree-16 unknown fibre and no \(\Sha\) enters this explicit statement.

**STATUS:** EXACT_RATIONAL_THREE_ADDITION_FORMULAS_PASS; ALL_FINITE_LOCAL_HEIGHT_DIFFERENCES_REDUCED_TO_LOG2_LOG3_PASS; THREE_KLEIN_REAL_REGULATOR_IDENTITY_PROVED; THREE_PRYM_CROSS_HEIGHT_FINITE_INTERSECTIONS_PROVED; COMPLEX_SECOND_MELLIN_VS_REAL_KLEIN_QUADRATIC_IDENTITY_OPEN; BSD_COMPLEX_EXACT_OPEN.
