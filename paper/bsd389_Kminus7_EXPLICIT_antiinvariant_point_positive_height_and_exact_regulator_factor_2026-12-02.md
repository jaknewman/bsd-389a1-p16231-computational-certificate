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


## 6. CORRECTION (2026-12-04): the old rank-three lattice is NOT 2-saturated

**This section entirely REPLACES the FALSE earlier addendum about seven irreducible quartics and odd J.**

The former claim that all seven duplication quartics for \(\Lambda=\langle P_1,P_2,Q\rangle\) are irreducible was incorrect. The quartic associated to \(P_2+Q\) has an explicit root in \(K=\mathbb Q(\eta)\), \(\eta^2=-7\), because the exact new point
\[
\boxed{S=(-\tfrac{1+\eta}{2},-\tfrac{5+\eta}{2})\in E(K)}
\]
satisfies
\[
\boxed{2S=P_2+Q,\quad \sigma(S)=P_2-S,\quad Q=2S-P_2.}
\]

Consequently the old lattice has a larger intermediate rank-three lattice
\(\Lambda_{\mathrm{new}}=\langle P_1,P_2,S\rangle\) with
\[
[\Lambda_{\mathrm{new}}:\Lambda]=2.
\]

**The corrected seven-quartic audit uses an independent exact Rabin irreducibility test over the split finite fields \(\mathbb F_{23}\) and \(\mathbb F_{29}\)**, not the unreliable symbolic expression-mode factorization that missed the above linear factor. The seven duplication quartics for the NEW lattice are all proven irreducible over \(K\), and \(E(K)[2]=0\). Thus \(\Lambda_{\mathrm{new}}\) is 2-saturated. Let
\[
I=[E(K)_{\rm free}:\Lambda_{\mathrm{new}}]\in2\mathbb Z+1.
\]
Then the OLD index \(J\) appearing in equation (11) satisfies
\[
\boxed{J=2I,\quad v_2(J)=1,}
\]
not \(v_2(J)=0\) as incorrectly stated in the previous addendum.

Consequently, the exact regulator comparison (11) is sharpened and CORRECTED to
\[
\boxed{\operatorname{Reg}(E/K)=
\frac{\operatorname{Reg}(E/\mathbb Q)\widehat h(Q)}{4I^2},
\qquad I\text{ odd but otherwise unknown}.}
\]
Equivalently \(\operatorname{Reg}(\Lambda_{\mathrm{new}})=\operatorname{Reg}(E/\mathbb Q)\widehat h(Q)/4\).

**Complete independent correction and the seven modular irreducibility certificates:**
[2026-12-04 half-point, corrected index and regulator](bsd389_2026_12_04_CORRECTION_Kminus7_TWO_SATURATION_halfpoint_S_mod23_29_and_regulator_factor4.md).
The actual former certificate at
[verification/bsd389_Kminus7_global_two_saturation_exact_quartics_2026_12_02.py](../verification/bsd389_Kminus7_global_two_saturation_exact_quartics_2026_12_02.py)
has been OVERWRITTEN by a true corrected program.

**Proof scope:** the independent point Q and \(\Lambda\)-sublattice identity in §§1–5 remain valid. The old conclusion "J odd" is retracted. No global Sha finiteness or exact strong BSD proof follows.
