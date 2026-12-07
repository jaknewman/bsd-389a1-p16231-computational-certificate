# BSD 389a1 — 2026-12-07 : good-reduction no-go for identifying Gross lengths with ordinary local heights

## 1. The proposed identification is false at almost every auxiliary prime

The previous candidate comparison tried to identify the local Gross–Ribet tensor H_{q,gamma} with the ordinary q-adic component of the Néron–Tate height pairing on E(K).

This cannot be the general comparison.

The curve
\[
E:\ y^2+y=x^3+x^2-2x
\]
has discriminant supported at 389, so it has good reduction at every rational prime q != 389. The fixed Mordell–Weil basis
\[
P_1=(0,0),\quad P_2=(1,0),\quad
S=(1/4,-1/2+\sqrt{-11}/8)
\]
and the finite set of points needed to polarize the Gram matrix,
\[
P_1,\ P_2,\ S,\ P_1+P_2,\ P_1+S,\ P_2+S,
\]
have integral affine coordinates outside a finite set of primes. (The set is finite because these are fixed algebraic points.)

For a good-reduction place v and an integral point P != O, the normalized local canonical height is
\[
\widehat\lambda_v(P)
=\frac12\max\{-v(x(P)),0\}+\frac1{12}v(\Delta_{\min}).
\]
Thus it is zero when x(P) is integral and \Delta_min is a unit. See Silverman's local-height formula, for example the statement reproduced in the cited paper below.

Consequently, outside a finite set of places, all six local height values above vanish. Their polarizations therefore give the zero matrix:
\[
H_v^{NT}(P_i,P_j)=0
\qquad (1\le i,j\le3)
\]
for all but finitely many good auxiliary places.

## 2. Gross lengths are nevertheless positive

For an inert auxiliary prime q in S, q != 11,389, the established Gross normalization is
\[
\ell_{q,\gamma}=2m_q\log q,\qquad
m_q=\frac{v_q(n)+1}{2}.
\]
Since q divides d and d divides n, we have v_q(n) >= 1, hence m_q >= 1 and
\[
\ell_{q,\gamma}>0.
\]

There are infinitely many inert primes, so one can choose admissible q outside the finite exceptional set of denominators above. At such q,
\[
H_q^{NT}=0\quad\text{but}\quad \ell_{q,\gamma}>0.
\]

Therefore the Gross length cannot be the scalar coefficient or the entries of the ordinary q-local Néron–Tate height form. The local Gross–Ribet terms in Monroe's third-order kernel are genuinely different derived intersection data.

## 3. Corrected target: a determinant-valued derived comparison, not a decomposition of ordinary local heights

The mixed-determinant identity
\[
\det\Big(\sum_v H_v^{NT}\Big)
=\sum_{v_1,v_2,v_3}\operatorname{MD}
(H_{v_1}^{NT},H_{v_2}^{NT},H_{v_3}^{NT})
\]
remains a valid algebraic identity for the ordinary local height forms. But it does not identify Monroe's products of Gross lengths with those mixed terms.

The comparison must instead construct a genuinely higher arithmetic object. A local deformation complex C_{q,gamma}^{def} for the special quasi-isogeny should carry a determinant line
\[
\mathscr D_{q,\gamma}=\det C_{q,\gamma}^{\mathrm{def}}
\]
and a canonical integral section whose q-adic order records the Gross lifting length m_q. Its arithmetic normalization must account for the factor 2 log q. The product over three distinct q's is then a coefficient of a derived trilinear/determinant construction, not a product of ordinary local height forms.

The global theorem still required is a single comparison from the integral derived Heegner/Selmer determinant line to these local deformation determinant lines, together with the archimedean Green realization g_2(u_gamma). It must identify the resulting global determinant with the Néron–Tate determinant on
\[
M=E(K)_{\mathrm{free}}.
\]

## 4. Status

Closed:
- the proposed identification of Gross lengths with ordinary local Néron–Tate components is ruled out at almost all admissible good primes;
- the mixed-determinant expansion is retained only as an algebraic identity, not as the missing arithmetic comparison.

Still open:
- construction and global descent of the derived local deformation determinant lines;
- the determinant-valued comparison with the Selmer complex and the archimedean g_2 realization.

This corrects the candidate in bsd389_2026_12_07_EXTERNAL_PRODUCT_GROSS_TENSOR_CONSTRUCTION.md: its H_{q,gamma} must not be interpreted as the ordinary local Néron–Tate height form. No BSD closure is claimed.


## 5. Keep the two degree normalizations distinct

Let \(u=\pi^*:E=\operatorname{Pic}^0(E)\to J_X\) and \(v=\pi_*:J_X\to E\). The divisor push-pull identity gives
\[
v\circ u=[40].
\]
The norm map \(v\) is the dual of \(u\) under the canonical principal polarizations. Hence
\[
u^\vee\lambda_{J_X}u
=\lambda_E\circ v\circ u
=40\lambda_E.
\]
Thus the canonical height pairing of the pulled-back classes \(D_P=u(P)\) on \(J_X\) scales by \(40\), not by \(1600\):
\[
\langle D_P,D_R\rangle_{J_X}
=40\langle P,R\rangle_E.
\]

There is a different, also exact, product-cycle identity:
\[
(\pi\times\pi)_*(D_P\boxtimes D_R)
=1600\bigl(((P)-(O))\boxtimes((R)-(O))\bigr).
\]
But for a correspondence \(\mathcal Z\) on \(X\times X\), the projection formula reads
\[
\deg\bigl(\mathcal Z\cdot(\pi\times\pi)^*\alpha\bigr)
=\deg\bigl((\pi\times\pi)_*\mathcal Z\cdot\alpha\bigr).
\]
It does not replace \((\pi\times\pi)_*\mathcal Z\) by \(1600\mathcal Z\). Therefore the product push-pull factor 1600 is not, by itself, the normalization of the induced height pairing and does not prove \(1600\Xi_E\in\mathbb Z\). The latter still requires the separate integral transfer from the motivic determinant class to the modular congruence lattice.
