# BSD 389a1 — A rank-two ARCHIMEDEAN regulator using THREE PAIRWISE DISJOINT Prym divisors, one explicit norm-one function, and an exact log(389) finite-height correction

**4 December 2026. Direct complex BSD research only.** Everything described as a theorem below is an exact theorem of divisor arithmetic, Néron–Tate functoriality, the established modular parametrization, and local height theory. No Sha-finiteness assumption, p-primary computation, analytic BSD leading-term equality, or conjectural rationality of the complex quotient is used. **The final Mellin-to-height identity is still an OPEN rank-two comparison.**

## 1. Why the degree-16 unknown fibre can be REMOVED from the height calculation

Fix
\[
E/\mathbf Q:y^2+y=x^3+x^2-2x=x(x-1)(x+2),\quad N=389,\quad\Delta_{\min}=389.
\]
Let \(\phi:X=X_0(389)\to E\) be the degree-40 normalized strong Weil parametrization, and write \(J=J_0(389)\), \(W=W_{389}\).

Choose THREE distinct rational points on the **line \(y=0\)**:
\[
  P=(0,0),\quad Q=(1,0),\quad R=(-2,0).
\]
The chord-and-tangent group law gives \(R=-(P+Q)\) and \(P+Q=(-2,-1)\). Their negatives are \(-P=(0,-1)\), \(-Q=(1,-1)\), \(-R=(-2,-1)\). All six points are distinct.

The rational function \(y_E\) on E has divisor
\[
 \operatorname{div}_E(y_E)=[P]+[Q]+[R]-3[O],
\]
whereas \(y_E+1\) vanishes at the THREE negatives:
\[
 \operatorname{div}_E(y_E+1)=[-P]+[-Q]+[-R]-3[O].
\]
The equalities are exact: y and y+1 have poles of order 3 at O, and the cubic x(x-1)(x+2) has three simple roots.

Define the **three explicit rational skew-fibre divisors**
\[
\begin{aligned}
 A&=\phi^*([P]-[-P]),\\
 B&=\phi^*([Q]-[-Q]),\\
 C&=\phi^*([R]-[-R]).
\end{aligned}
\tag{1}
\]
They are degree-zero Q-rational divisors on X. Their supports are PAIRWISE DISJOINT over the algebraic closure, because their support points map under \(\phi\) to E-points with distinct x-coordinates \(0,1,-2\). In particular, there are NO common copies of the enormous \(\phi^{-1}(O)\) fibre, and none of the 22 CM branch points or unknown residual degree-16 fibre is needed to represent these cycles.

**THEOREM A — an EXPLICIT principal-divisor syzygy, norm one under Fricke.**

Define the rational modular function
\[
 \boxed{
 w=\frac{y_E\circ\phi}{(y_E+1)\circ\phi}\in\mathbf Q(X)^\times.
 }\tag{2}
\]
Then
\[
 \boxed{\operatorname{div}_X(w)=A+B+C.}\tag{3}
\]
Since \(W\) acts as negation on E and \(-(x,y)=(x,-y-1)\),
\[
 \boxed{w\circ W=w^{-1},\qquad \operatorname{Norm}_{X/(X/W)}(w)=1.}\tag{4}
\]
Consequently \([A]+[B]+[C]=0\) in \(J(\mathbf Q)\). Each of A,B,C is anti-invariant under Fricke even on the level of divisors, not merely modulo torsion.

This is a genuine explicit norm-one modular function whose zeros and poles are entirely the six ±-fibres of the known rank-two generators and their group-law relation.

## 2. THEOREM B — complete rank-two regulator from ONLY THREE CROSS HEIGHTS, all geometrically disjoint

Let \(\mathscr H(-,-)\) be the canonical Néron–Tate pairing on J attached to the symmetric bundle \(2\Theta\), normalized to agree with the rank-two Cremona/Sage regulator on E via
\[
 \mathscr H(\phi^*U,\phi^*V)=40\langle U,V\rangle_E
\quad(U,V\in E(\mathbf Q)).
\tag{5}
\]
Here \(\phi^*:E=\operatorname{Pic}^0(E)\to J=\operatorname{Pic}^0(X)\) is induced by the curve map.

The divisor class \([P]-[-P]\in \operatorname{Pic}^0(E)\) corresponds to the point \(2P\in E\); similarly for Q and R. Thus
\[
 [A]=2\phi^*P,\quad [B]=2\phi^*Q,\quad
 [C]=-2\phi^*(P+Q).
\tag{6}
\]
Set the three bona fide global, canonical, cross-height numbers
\[
 \alpha=\mathscr H([A],[B]),\quad
 \beta=\mathscr H([A],[C]),\quad
 \gamma=\mathscr H([B],[C]).
\tag{7}
\]

**EXACT THEOREM:**
\[
\boxed{
  \operatorname{Reg}(E)
  =\frac{\alpha\beta+\alpha\gamma+\beta\gamma}{25600}.
}\tag{8}
\]

**Proof.** From (3), \([C]=-[A]-[B]\). Consequently
\[
 \mathscr H(A,A)=-\alpha-\beta,\qquad
 \mathscr H(B,B)=-\alpha-\gamma.
\]
The Gram determinant on \(([A],[B])\) therefore equals
\[
 (-\alpha-\beta)(-\alpha-\gamma)-\alpha^2
 =\alpha\beta+\alpha\gamma+\beta\gamma.
\]
On the other hand (5)-(6) imply that **each** entry of this 2x2 Gram matrix is exactly \(4\cdot40=160\) times the corresponding entry of the Néron–Tate Gram matrix on \((P,Q)\). Its determinant is hence \(160^2=25600\) times the BSD-normalized \(\operatorname{Reg}(E)\). Equating the two gives (8). QED.

**Why this matters:** before this result, all 2x2 self-pairings of \(\phi^*([P]-[O])\) were represented by enormous divisors sharing the complicated O-fibre. Equation (8) needs **NO SELF-PAIRINGS** and uses only three PAIRWISE DISJOINT divisors A,B,C. Their complete cross-heights are accessible directly to the Faltings–Hriljac arithmetic intersection formula, WITHOUT moving a divisor to eliminate common support.

In the convention of the normalized 2Theta height, the Faltings–Hriljac theorem expresses each of \(\alpha,\beta,\gamma\) as a sum of archimedean Green-function intersections **and finite-prime arithmetic intersections**. The finite terms are NOT automatically zero even though the supports are disjoint on the generic curve: their closures may meet in special fibres. The theorem is genuinely global. Source: van Bommel–Holmes–Müller, *Explicit arithmetic intersection theory and computation of Néron–Tate heights*, introduction and Faltings–Hriljac local decomposition:
https://raymondvanbommel.nl/talks/JMM_2020.pdf.

## 3. THEOREM C — the only finite local correction for the THREE relevant rational points is an explicit log(389)

This theorem is on E itself, using **standard Silverman local Néron functions**, not the geometry of the 40-fold modular pullbacks.

Let \(\lambda_v^{\rm Sil}(T)\) denote the conventional Silverman local Néron height at each place v (degree-one theta-polarization normalization), so that the **Cremona/Sage height** used in the archived BSD regulator satisfies
\[
\widehat h_E(T)=2\sum_{v\le\infty}\lambda_v^{\rm Sil}(T).
\tag{9}
\]
The factor 2 must be included: the archived definition is \(\widehat h_E(T)=\lim4^{-n}h_x(2^nT)\), exactly twice Silverman's height; see PARI/GP \`ellheight\` height normalization (Cremona twice Silverman): https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html.

For each of \(T=P,Q,R\), its coordinates are integers and it has nonsingular affine reduction at ALL finite primes:
- at every prime \(\ell\ne389\), E has good reduction and T has an integral affine nonsingular reduction;
- at 389, the partial derivative \(2y+1\) of the Weierstrass equation is ±1 for y(T)∈{0,-1}, so T also has nonsingular reduction at the unique bad prime;
- none of these T reduce to O (they have integral affine x coordinates).

The standard local-height lemma for nonsingular reduction says
\[
 \lambda_\ell^{\rm Sil}(T)
 =\tfrac1{12}\log|\Delta_{\rm min}|_\ell^{-1}
   +\tfrac12(T.O)_\ell.
\]
Since \((T.O)_\ell=0\), \(\Delta_{\rm min}=389\), this specializes to
\[
\boxed{
 \lambda_\ell^{\rm Sil}(T)
 =
 \begin{cases}
  \tfrac1{12}\log389,&\ell=389,\\
  0,&\ell\ne389.
 \end{cases}
 }\tag{10}
\]
It is the global local-height theorem of Silverman/ Lang, independently reproduced as Lemma 3.2 in
*Common valuations of division polynomials*:
https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/common-valuations-of-division-polynomials/69F41BF04CC012D5B264F7CD9BEA45C4

Define \(h_\infty(T)=2\lambda_\infty^{\rm Sil}(T)\) and
\[
 c:=\frac{\log389}{6}.
\]
Then in EXACT CREMONA/LMFDB height normalization:
\[
\boxed{
 \widehat h_E(T)=h_\infty(T)+c
 \qquad(T=P,Q,R).
 }\tag{11}
\]

Because \(\widehat h_E(P+Q)=\widehat h_E(R)\), polarization gives the fully explicit **archimedean regulator identity**
\[
\boxed{
 \operatorname{Reg}(E)
 =(h_\infty(P)+c)(h_\infty(Q)+c)
 -\frac14
  (h_\infty(R)-h_\infty(P)-h_\infty(Q)-c)^2,
 \quad c=\tfrac{\log389}{6}.
 }\tag{12}
\]
The quantities \(h_\infty(P),h_\infty(Q),h_\infty(R)\) can in principle be evaluated by the elliptic Weierstrass sigma/theta function, with the minimal differential fixing their normalization. This formula is a **proved equality for the regulator**, not an equality with an analytic L-derivative.

Equation (12) proves that, for the ACTUAL three rational points carrying the two-dimensional regulator, the entire finite contribution is one explicitly known real constant log(389)/6 per point. **The global modular-Jacobian intersection terms may still have more complicated finite supports** due to \(\phi\), so do not import the simple elliptic-curve finite correction as a term-by-term local decomposition of the three divisor pairings on X. Only their GLOBAL sum is functorially fixed.

## 4. Correct formulation of the single MISSING complex identity

The independently proved exact analytic Mellin equality is
\[
 A_E:=\frac{L''(E,1)}2
 =\frac{2\pi}{\sqrt{389}}
  \int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy.
\]
Combining it with PROVED equations (8) or (12), the conjectural rank-two COMPLEX BSD equality with Sha-factor one becomes either:

**Disjoint arithmetic-intersection form**
\[
 \boxed{
 \frac{25600}{\Omega_E}\frac{2\pi}{\sqrt{389}}
 \int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy
 \quad\overset{?}{=}\quad
 \alpha\beta+\alpha\gamma+\beta\gamma.
 }\tag{13}
\]

**Entirely real-local-height form**
\[
\boxed{
 \frac{L''(E,1)}{2\Omega_E}
 \quad\overset{?}{=}\quad
 (h_\infty(P)+c)(h_\infty(Q)+c)
 -\tfrac14(h_\infty(R)-h_\infty(P)-h_\infty(Q)-c)^2.
 }\tag{14}
\]

Both target equations are equivalent to the original BSD complex leading-coefficient identity; neither is proven by formulas (1)–(12). They give two concrete ways of seeking a genuine higher-rank **analytic–arithmetic reciprocity**, with no unknown modular zero-fibre and no ambiguous modular-degree denominator:
- (13) requires comparing the exact Fricke Mellin log² kernel with **three disjoint-pair arithmetic intersections**; finite terms must be included or cancelled by a theorem.
- (14) requires an analytic comparison of the log² Mellin moment with **three explicitly normalized real elliptic Néron functions plus log389/6**.

The 40² and 160² factors in (13) are only functorial regulator scaling, not proofs of any rationality or integral bound for the analytic ratio.

## 5. Optional quotient/Prym perspective — concrete norm functions

The ratio \(w=y/(y+1)\) satisfies \(W^\ast w=w^{-1}\), so it is naturally a norm-one function for the double covering \(X\to Y=X/W\). Its three degree-40 skew zero/pole fibre pairs are literally the three marked rational x-values \(0,1,-2\); on the elliptic curve these points are related by a single chord.

The rank-two regulator is carried by the Prym anti-factor, not by the Fricke-fixed CM branch divisor. Stein's historical computation states
\[
 J_0(389)^-\sim E\times A_{20},\qquad \mathrm{rank}\,A_{20}(\mathbf Q)=0.
\]
Hence the rational Mordell–Weil anti-invariant space is entirely the two-dimensional E-factor, and the explicitly constructed A,B,C already account for it. No fourth independent rational anti-invariant point can be obtained from the unknown degree-16 residual or by adding more fixed CM points. Source: https://wstein.org/Tables/389/389/node1.html

## 6. Status and source verification

PROVED:
- completely explicit Q-rational norm-one modular function \(w\) and principal relation \(A+B+C=\operatorname{div}(w)\);
- rational pairwise disjoint supports of the THREE anti-invariant skew divisors;
- exact 25600 rank-two regulator reconstruction from only THREE CROSS heights on J;
- exact finite-prime correction log389/6 for each of the three rational points in the chosen canonical-height normalization;
- exact archimedean-only regulator formula (12).

NOT PROVED:
- analytic Mellin-to-global arithmetic intersection comparison (13);
- analytic Mellin-to-three-real-Néron-function comparison (14);
- rationality/integrality of \(L''(E,1)/(2\Omega_E\operatorname{Reg}(E))\);
- exact complex BSD equality.

**VERDICT:** DISJOINT_THREE_DIVISOR_HEIGHT_REGULATOR_PASS; NORM_ONE_FUNCTION_PRINCIPAL_SYZYGY_PASS; FINITE_HEIGHT_CORRECTION_LOG389_OVER6_PASS; COMPLEX_RANK2_SECONDARY_RECIPROCITY_OPEN; EXACT_COMPLEX_BSD_OPEN.
