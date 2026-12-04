# BSD 389a1 — Exact function-field equation of X_0(389) over its Fricke quotient; Prym norm-zero theorem and why quotient heights CANNOT give rank-two regulator

**Date 2026-12-04. Direct complex BSD geometry only.** Everything described as proved below follows from established 389a1 optimal modular-parametrization geometry, Fricke equivariance, the quadratic double cover, and the previous exact 22-CM branch + residual-16 fibre decomposition. The claimed L''/height reciprocity itself remains OPEN.

## Theorem A — a completely explicit quadratic EQUATION for the modular cover

Let
\[
 X=X_0(389),\quad W=W_{389},\quad
 Y=X/\langle W\rangle,\quad \pi:X\to Y.
\]
Let \(\phi:X\to E:y^2+y=x^3+x^2-2x\) be the degree-40 optimal parametrization normalized at cusp infinity. The Fricke sign of the newform gives \(\phi\circ W=-\phi\), because the opposite cusp maps to rational cuspidal torsion and E(Q)_tors=0.

Define
\[
  u\in\mathbf Q(Y),\quad u\circ\pi=x_E\circ\phi,
\qquad
  v=(2y_E+1)\circ\phi\in\mathbf Q(X).
\]
The two functions obey
\[
 \boxed{
 v^2=4u^3+4u^2-8u+1,\quad
 W^\ast u=u,\quad W^\ast v=-v.
 }\tag{1}
\]
Since \(\mathbf Q(X)/\mathbf Q(Y)\) is a quadratic extension and \(v\notin\mathbf Q(Y)\), we obtain the EQUALITY OF GLOBAL FUNCTION FIELDS
\[
 \boxed{\mathbf Q(X)=\mathbf Q(Y)(v),\qquad
 v^2=4u^3+4u^2-8u+1.}\tag{2}
\]
This says X is the normalization of the fibre product
\[
 Y\times_{\mathbb P^1_x}E
\]
under \(u:Y\to\mathbf P^1_x\) and \(x_E:E\to\mathbf P^1_x\). The map u has degree **40**: the function \(x_E\circ\phi\) has degree \(2\cdot40=80\) on X, whereas \(\pi\) has degree 2.

This representation is more informative than simply identifying the analytic Fricke-fixed point: it expresses the **entire modular double covering** over Q in terms of ONE rational function u on the genus-11 curve Y.

### The precise pole divisor of u

The previously proved zero-fibre theorem is
\[
 \phi^\ast[O]=F_{22}+[0]+[\infty]+R_{16},
\]
where \(F_{22}\) is the Galois orbit of all 22 Fricke-fixed CM points, each with multiplicity one, and \(R_{16}\) is the Fricke-invariant non-fixed effective divisor of degree 16 (possibly nonreduced). Put
\[
 B_{22}=\pi_\ast F_{22},\quad
 c=\pi(0)=\pi(\infty),\quad
 r_8:=\tfrac12\pi_\ast R_{16}.
\]
Here \(B_{22}\) is the rational reduced branch divisor of degree22 on Y, c is the rational cusp point, and \(r_8\) is an effective rational divisor of degree8. Since \(\pi\) has ramification index2 at each fixed CM point,
\[
 \pi^\ast B_{22}=2F_{22},\quad
 \pi^\ast[c]=[0]+[\infty],\quad
 \pi^\ast r_8=R_{16}.
\]
The x-coordinate on E has pole divisor \(2[O]\). Comparing pullback pole divisors of \(u\circ\pi=x_E\circ\phi\) yields
\[
\boxed{(u)_\infty=B_{22}+2[c]+2r_8,\qquad
       \deg (u)_\infty=22+2+16=40.}\tag{3}
\]
All branch poles are SIMPLE because the Fricke CM points have independently certified nonzero modular differential. The other poles are EVEN, as dictated by the unramified double cover. Formula (3) supplies an explicit branch-sensitive pole profile for an actual rational function on a genus-11 curve.

## Theorem B — a direct principal-divisor norm certificate for BOTH rank-two generators

For \(T\in\{P=(0,0),\,Q=(1,0),\,R=(-2,0)\}\), write \(t=x(T)\in\{0,1,-2\}\) and
\[
D_T=\phi^\ast([T]-[O])\in\mathrm{Div}^0(X)^\mathbf Q.
\]
On E, \(\operatorname{div}_E(x_E-t)=[T]+[-T]-2[O]\). Fricke exchanges the two T-fibres, and hence
\(\pi_\ast\phi^\ast[T]=\pi_\ast\phi^\ast[-T]\).
Apply \(\pi_\ast\) to the pullback of that principal divisor and use \(\pi_\ast\pi^\ast=2\) on divisors:
\[
2\operatorname{div}_Y(u-t)
 =2\pi_\ast\phi^\ast[T]-2\pi_\ast\phi^\ast[O].
\]
Therefore the stronger exact divisor identities hold:
\[
\boxed{
  \pi_\ast D_P=\operatorname{div}_Y(u),\qquad
  \pi_\ast D_Q=\operatorname{div}_Y(u-1),\qquad
  \pi_\ast D_R=\operatorname{div}_Y(u+2).
}\tag{4}
\]
These are ACTUAL principal divisors on Y, not merely norm-zero linear-equivalence statements.

**Corollary:** the rational divisor classes \([D_P],[D_Q]\) lie in the kernel of the Jacobian norm
\[
 \operatorname{Nm}_\pi:J(X)\longrightarrow J(Y),
\]
hence in the rational Prym subspace after tensoring with Q.

## Theorem C — the entire Q-rational anti-invariant Mordell–Weil regulator sits in E, not in the genus-11 quotient

The relevant established decomposition, recorded by William Stein in *The unusual Hecke algebra X(389)*, is
\[
 g(X)=32,\quad g(Y)=11,\qquad
 \operatorname{Prym}(X/Y)\sim_{\mathbf Q} E\times A_{20}.
\]
The factor \(A_{20}\) has \(L(A_{20},1)\ne0\), hence \(\operatorname{rank}A_{20}(\mathbf Q)=0\) by the rank-zero result for modular GL2-type abelian varieties. Since \(E(\mathbf Q)\) has rank2,
\[
 \boxed{
 \operatorname{Prym}(X/Y)(\mathbf Q)\otimes\mathbf Q
   \simeq E(\mathbf Q)\otimes\mathbf Q
   \simeq\mathbf Q^2.
 }\tag{5}
\]
In particular the two nonzero independent rational anti-classes \([D_P],[D_Q]\) already span ALL Q-rational Prym points after rationalization; all other rational anti classes are rational linear combinations of them.

**Strict no-go:** Equation (4) says BOTH classes map to ZERO in \(J(Y)(\mathbf Q)\). Any Néron–Tate bilinear pairing evaluated ONLY on their norms in \(J(Y)\) is zero, while \(\operatorname{Reg}(E)>0\). Thus NO formula using just the genus-11 quotient norm images, or just Fricke-invariant branch divisors without anti sheet information, can recover the positive rank-two height regulator. One must retain the skew divisors on the double cover and their *global* intersection pairing.

The three explicitly constructed pairwise disjoint skew divisors in [the disjoint-prym-height theorem](bsd389_2026_12_04_COMPLEX_BSD_THREE_DISJOINT_PRYM_DIVISORS_NORM_ONE_AND_ONLY_LOG389_FINITE_CORRECTION.md) are therefore precisely adapted to the genuinely nontrivial anti-invariant arithmetic part. The principal norm-one modular function \((y_E/(y_E+1))\circ\phi\) relates them.

## The remaining ARCHIMEDEAN question, properly scoped

The complex leading coefficient \(L''(E,1)/2\) has already been independently expressed exactly as the log² Mellin moment of f, and the rank-two regulator has been expressed as a polynomial of three disjoint Prym cross-heights. Nothing here proves that these analytic and arithmetic invariants agree.

The result closes **which factor of the modular Jacobian**, **which divisor supports**, **which branch information**, and **which norm function** must be used. The residual challenge is a higher-rank archimedean reciprocity comparing
\[
 \frac{L''(E,1)}{2\Omega_E}\quad\text{and}\quad
 \frac{\alpha\beta+\alpha\gamma+\beta\gamma}{25600},
\]
with each of \(\alpha,\beta,\gamma\) being a genuine GLOBAL Faltings–Hriljac height (archimedean Green terms PLUS finite-prime intersections). A purely quotient-invariant Green pairing cannot solve it.

### Sources

- Stein, *The unusual Hecke algebra X(389)*, genus and decomposition:
  https://wstein.org/Tables/389/389/node1.html
- Canonical Prym as connected kernel of norm: https://link.springer.com/article/10.1007/s00013-020-01550-4
- Previous exact [22 fixed CM points and residual 16](bsd389_2026_12_04_FRICKE_FIXED_CM_22_ZERO_FIBRE_DEG40_RESIDUAL_DEG16.md).
- Previous [three disjoint skew divisors and norm-one syzygy](bsd389_2026_12_04_COMPLEX_BSD_THREE_DISJOINT_PRYM_DIVISORS_NORM_ONE_AND_ONLY_LOG389_FINITE_CORRECTION.md).

**PROOF STATUS:** EXACT_FRICKE_QUADRATIC_FUNCTION_FIELD_COVER_PASS; EXPLICIT_GENUS11_POLE_DIVISOR_PASS; EXPLICIT_PRINCIPAL_NORM_DIVISOR_THREE_GATES_PASS; PRYM_RANK2_ALL_ARITHMETIC_ON_E_PASS; QUOTIENT_ONLY_HEIGHT_NO_GO_PASS; TRUE_COMPLEX_MELLIN_VS_HEIGHT_RECIPROCITY_OPEN; EXACT_COMPLEX_BSD_OPEN.
