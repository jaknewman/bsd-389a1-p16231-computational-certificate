# BSD 389a1 — an explicit non-torsion anti-invariant K=-7 point, a global height proof, and exact rank-three regulator factorization

**2026-12-02. NEW, executable global arithmetic certificate.** This note constructs an actual independent third point over the Heegner-split imaginary quadratic field K=Q(sqrt(-7)); it is not merely the conditional rank-one theorem or another local Selmer test. It gives an exact regulator factorization on a *specified rank-three Mordell–Weil sublattice*. It does **NOT** prove Sha-finiteness, strong BSD, nor saturation of the full rank-three MW lattice.

## 1. Explicit point and exact Galois anti-invariance

Let
\[
E/\mathbf Q:\quad y^2+y=x^3+x^2-2x,
\qquad
K=\mathbf Q(\eta),\ \eta^2=-7.
\]
Define
\[
\boxed{
Q=\left(-\frac{16}{7},-\frac12-\frac{51\eta}{98}\right)\in E(K).
}\tag{1}
\]
Write \(x=-16/7\), \(y=a+b\eta\) with \(a=-1/2,b=-51/98\). Direct rational verification:
\[
 a^2-7b^2+a=-736/343=x^3+x^2-2x,\qquad 2ab+b=0.
\]
Thus Q is **exactly on E**, not merely a floating-point approximation. Equivalently, writing \(Y=2y+1=-51\eta/49\),
\[
 Y^2=4x^3+4x^2-8x+1.
\]
The rational point \((x,w)=(-16/7,51/7)\) on the explicit \(-7\)-quadratic twist
\[
 \boxed{w^2=-7(4x^3+4x^2-8x+1)}\tag{2}
\]
maps to Q by \(Y=w/\eta\). Indeed \(w/\eta=-51\eta/49\).

Under the nontrivial \(\sigma\in\mathrm{Gal}(K/\mathbf Q)\), \(\sigma\eta=-\eta\). Since the group inverse on E is \((x,y)\mapsto(x,-1-y)\),
\[
\boxed{\sigma Q=-Q.}\tag{3}
\]

## 2. A prime-INDEPENDENT arithmetic HEIGHT certificate: Q has infinite order

The exact duplication formula on E is
\[
 x(2P)=\frac{F(A,B)}{G(A,B)}\quad\text{for }x(P)=A/B,\gcd(A,B)=1,
\]
with homogeneous forms
\[
\begin{aligned}
F(A,B)&=A^4+4A^2B^2-2AB^3+3B^4,\\
G(A,B)&=4A^3B+4A^2B^2-8AB^3+B^4.
\end{aligned}\tag{4}
\]
An exact 7-by-7 Sylvester/Bareiss determinant calculation gives
\[
\boxed{\mathrm{Res}(F(t,1),G(t,1))=389^2=151321.}\tag{5}
\]
For coprime A,B, the gcd of these homogeneous forms divides 389². With \(M=\max(|A|,|B|)\), direct Young/AM–GM and coefficient-sum estimates give
\[
 F(A,B)\ge\tfrac12M^4,\qquad
 \max(|F(A,B)|,|G(A,B)|)\le17M^4.
\]
Hence the ordinary absolute logarithmic x-height obeys
\[
 -\log(2\cdot389^2)
 \le h_x(2P)-4h_x(P)\le\log17,
\]
for points whose x-coordinate is rational (the duplication is rational as well).

Both absolute errors are <13, because \(e>8/3\), \((8/3)^{13}>2\cdot389^2\), and \((8/3)^3>17\). Therefore the canonical BSD-normalized height
\[
H(P):=\lim_{n\to\infty}4^{-n}h_x(2^nP)
\]
has the **uniform convergent tail estimate**
\[
\boxed{\left|H(P)-4^{-n}h_x(2^nP)\right|
 \le\frac{13}{3\cdot4^n}.}\tag{6}
\]

For Q, \(A=-16,B=7\) gives the exact primitive duplication
\[
F(-16,7)=133891,\quad G(-16,7)=-18207,\quad\gcd=1,
\]
hence \(x(2Q)=-133891/18207\) and \(h_x(2Q)=\log133891\).

As \(e<3\) and \(133891>3^8\), we have the exact inequality \(\log133891>8\). By (6) at \(n=1\),
\[
\boxed{
H(Q)>\frac14\log133891-\frac{13}{12}
>2-\frac{13}{12}
=\frac{11}{12}>0.
}\tag{7}
\]
The Néron–Tate canonical height vanishes precisely on torsion points, so **Q has infinite order**. This is a purely **global height** proof, with NO new p-Selmer checks or local torsion computations.

## 3. Exact rank-three sublattice and regulator factorization

The known points \(P_1=(0,0)\), \(P_2=(1,0)\) form a saturated basis of \(E(\mathbf Q)/E(\mathbf Q)_{\rm tors}\) with rank 2. Because they are Galois invariant and Q is anti-invariant, any integer relation
\(aP_1+bP_2+cQ=0\) becomes \(aP_1+bP_2-cQ=0\) under \(\sigma\). Their difference forces \(2cQ=0\). Since Q has infinite order, \(c=0\), and then a=b=0 by the known rational Mordell–Weil basis.

Thus the explicit subgroup
\[
 \boxed{\Lambda=\langle P_1,P_2,Q\rangle\simeq\mathbf Z^3}
 \tag{8}
\]
is free of rank 3.

For the absolute Néron–Tate bilinear pairing \(\langle\cdot,\cdot\rangle\), Galois invariance gives
\[
 \langle P_i,Q\rangle
 =\langle \sigma P_i,\sigma Q\rangle
 =-\langle P_i,Q\rangle,
\]
hence the **exact archimedean orthogonality**
\[
 \boxed{\langle P_1,Q\rangle=\langle P_2,Q\rangle=0.}\tag{9}
\]
The Gram matrix on Lambda is block diagonal, so
\[
\boxed{
\operatorname{Reg}(\Lambda)
=\operatorname{Reg}(E/\mathbf Q)\cdot H(Q).
}\tag{10}
\]
This is an exact identity of *actual archimedean canonical-height determinants*, not a numerical agreement.

The previously archived certified nonvanishing \(L'(E^{-7},1)>0\) and classical Gross–Zagier–Kolyvagin give rank \(E^{-7}(\mathbf Q)=1\) and Sha(E^{-7}) finite; the quadratic rank formula thus gives \(\operatorname{rank}E(K)=2+1=3\). Therefore \(\Lambda\) has finite index \(J=[E(K)_{\rm free}:\Lambda]\), and the **full K-regulator** is
\[
\boxed{
\operatorname{Reg}(E/K)=\frac{\operatorname{Reg}(E/\mathbf Q)\,H(Q)}{J^2}.
}\tag{11}
\]

**Crucial scope:** J is an **uncomputed positive integer**. We do NOT assume J=1 or claim that Q is a saturated Mordell–Weil generator of the twist. Identity (10) is unconditional; identity (11) keeps the required index explicit.

## 4. A genuinely exact base-change identity at rank three

Artin formalism and Taylor multiplication give, without any Sha finiteness assumption,
\[
\boxed{
\frac{L^{(3)}(E/K,1)}{6}
=
\frac{L''(E,1)}2\,L'(E^{-7},1).
}\tag{12}
\]
Combining (10) and (12) proves the **explicit sublattice-normalized analytic factorization**
\[
\boxed{
\frac{L^{(3)}(E/K,1)/6}{\operatorname{Reg}(\Lambda)}
=
\left[\frac{L''(E,1)/2}{\operatorname{Reg}(E/\mathbf Q)}\right]
\left[\frac{L'(E^{-7},1)}{H(Q)}\right].
}\tag{13}
\]
For the full regulator over K, multiply its right-hand side by \(J^2\). These identities are exact and true independently of BSD, and show that the archimedean *Mordell–Weil* comparison involves no mixed-height correction. Period/Tamagawa factors and Sha still remain to be addressed for strong BSD.

## 5. What this closes; what is genuinely open

**Closed:** direct construction of a third independent rank-three point on the fixed Heegner-split K; proof of positive canonical height using a global polynomial resultant; exact separation of positive/negative Galois directions in the full real regulator; exact factorization of the rank-three leading term normalized by the explicit sublattice regulator.

**Still open:** full index J (not required for the sublattice identity, but required for full K-BSD normalization); uniform prime support/finiteness of Sha(E/Q); and an independent arithmetic-to-archimedean equality relating L''(E,1)/2 to Néron regulator and Sha. A rational rank-three point and regulator factorization cannot by themselves control the Selmer H² torsion.

**Reproduction:** [pure integer/rational exact witness](../verification/bsd389_Kminus7_explicit_antiinvariant_global_witness_2026_12_02.py); no Sage, floating point, or new local Selmer computation needed.

## References

- This repository: [previous exact-rational rank-one twist nonvanishing](../verification/bsd389_twist_minus7_exact_rank1.py).
- Standard duplication, canonical heights, and their quadratic limit: Silverman, *The Arithmetic of Elliptic Curves*, Chapter VIII.
- [LMFDB: E=389a1](https://www.lmfdb.org/EllipticCurve/Q/389a1/), rational MW basis and conductor/discriminant.
- Existing modular-degree/archimedean discussion: [global projector note](bsd389_modular_degree40_global_projector_and_archimedean_measure_2026-12-02.md).


## 6. ADDENDUM: full 2-saturation of the displayed rank-three lattice (global quartic test)

A further **exact global division calculation** certifies that the finite index \(J\) in (11) is **ODD**. This eliminates the 2-power component of the unknown MW index in the rank-three archimedean regulator normalization.

For each of the seven nonzero classes
\[
  S\in\{P_1,P_2,P_1+P_2,Q,P_1+Q,P_2+Q,P_1+P_2+Q\}\subset\Lambda/2\Lambda,
\]
write \(x(S)=\alpha_S+\beta_S\eta\). Exact group-law arithmetic yields:
\[
\begin{array}{c|c}
S&(\alpha_S,\beta_S)\\\hline
P_1&(0,0)\\
P_2&(1,0)\\
P_1+P_2&(-2,0)\\
Q&(-16/7,0)\\
P_1+Q&(497/512,\ 51/512)\\
P_2+Q&(141/1058,\ 51/1058)\\
P_1+P_2+Q&(-135/8,\ -51/8)
\end{array}
\]

If some S were equal to \(2R\) for \(R\in E(K)\), its half-point x-coordinate \(z=x(R)\in K\) would satisfy the exact quartic
\[
 \Phi_S(z):=
  z^4+4z^2-2z+3
 -x(S)\big(4z^3+4z^2-8z+1\big)=0.
\]
We have factored **all seven** \(\Phi_S\) over the exact quadratic number field \(\mathbf Q(\sqrt{-7})\). Each is *irreducible of degree four*, so none has a root in K. Thus:
\[
\boxed{\Lambda\cap 2E(K)=2\Lambda.}\tag{14}
\]

For care regarding the quotient by torsion, \(E(K)[2]=0\): a nontrivial 2-torsion point must satisfy \(2y+1=0\) and its x-coordinate would be a root of
\[
 4x^3+4x^2-8x+1=0.
\]
The rational-root test at \(\pm1,\pm1/2,\pm1/4\) proves this cubic irreducible over Q; no root of degree three can lie in the quadratic field K. Hence \(E(K)\) has **odd-order torsion only**; multiplication by 2 is bijective on it. Therefore saturation (14) also holds for the free Mordell–Weil lattice and gives
\[
\boxed{2\nmid J.}\tag{15}
\]

This result is **NOT** a local 2-Selmer/Sha calculation: it is exact 2-division of seven *specific known global points* in a number field, checking the arithmetic lattice index appearing in the regulator formula.

In particular equation (11) is now the sharper statement
\[
\boxed{
\operatorname{Reg}(E/K)=\frac{\operatorname{Reg}(E/\mathbf Q)H(Q)}{J^2}
\qquad \text{with }J\text{ a positive odd integer}.
}\tag{16}
\]
The odd part of J is NOT bounded or determined in this note; do not silently set J=1.

**Independent reproducible audit:**
[verification/bsd389_Kminus7_global_two_saturation_exact_quartics_2026_12_02.py](../verification/bsd389_Kminus7_global_two_saturation_exact_quartics_2026_12_02.py)
requires only Python plus SymPy's exact algebraic-number-field factorization. It verifies all point additions and all seven quartics. The separate pure-standard-library script proves the point, its positive height and the duplication resultant. Together they close this new **global lattice normalization** subproblem, not the rank-two BSD conjecture.
