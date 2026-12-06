# BSD 389a1 — restriction-of-scalars index is one

**Date:** 2026-12-06

## 1. Full Mordell–Weil bases

Cremona's all-generators table gives
\[
E(\mathbf Q)=\mathbf ZP_1\oplus\mathbf ZP_2,\quad
P_1=(0,0),\quad P_2=(1,0),
\]
from the row
\[
389\ a\ 1\quad [0,1,1,-2,0]\quad \mathrm{rank}=2
\quad [0:0:1]\quad[1:0:1].
\]

The twist
\[
E^{-11}:y_D^2+y_D=x_D^3-11x_D^2-242x_D-333
\]
becomes the minimal model \(47069h1\) under \(x'=x_D-4,\ y'=y_D\):
\[
y'^2+y'=x'^3+x'^2-282x'-1413.
\]
Cremona's all-generators row gives rank one and generator \([-54:117:8]\), i.e. \((x',y')=(-27/4,117/8)\). Returning to the displayed twist model gives
\[
Q=(-11/4,117/8)
\]
as a generator of \(E^{-11}(\mathbf Q)\).

The twisting isomorphism maps \(Q\) to
\[
S=\left(1/4,-1/2+\sqrt{-11}/8\right),\qquad S^\sigma=-S.
\]
Thus the image lattice is
\[
\Lambda_0=E(\mathbf Q)+\phi(E^{-11}(\mathbf Q))
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS.
\]

Exact source data:
- [Cremona allgens, conductors 0–9999](https://github.com/JohnCremona/ecdata/blob/master/allgens/allgens.00000-09999), row 389a1.
- [Cremona allgens, conductors 40000–49999](https://github.com/JohnCremona/ecdata/blob/master/allgens/allgens.40000-49999), row 47069h1.

The index-one conclusion is conditional only on the certified Mordell–Weil rank/generator assertions in these all-generators rows. The subsequent 2-saturation argument is an independent exact algebraic proof; it does not use a numerical regulator or a local Selmer computation.

## 2. The quotient is killed by 2

The restriction-of-scalars isogeny
\[
\Psi:E\times E^{-11}\to\operatorname{Res}_{K/\mathbf Q}E
\]
becomes \((P,Q)\mapsto(P+\phi(Q),P-\phi(Q))\) over \(K\). Its dual compositions are multiplication by \(2\), so \(E(K)/\Lambda_0\) is killed by \(2\).

The 2-division polynomial is
\[
4X^3+4X^2-8X+1,
\]
irreducible over \(\mathbf Q\), with discriminant \(16\cdot389\). Its splitting field has Galois group \(S_3\) and unique quadratic subfield \(\mathbf Q(\sqrt{389})\), not \(K=\mathbf Q(\sqrt{-11})\). Hence \(E(K)[2]=0\).

If \(E(K)/\Lambda_0\ne0\), some nonzero \(R=aP_1+bP_2+cS\), with \(a,b,c\in\{0,1\}\), must be divisible by \(2\) in \(E(K)\).

## 3. Exact non-divisibility of all seven classes

For \(R=(x_R,y_R)\), if \(R=2T\), then \(x(T)\in K\) is a root of
\[
F_R(X)=(3X^2+2X-2)^2-(x_R+1+2X)(4X^3+4X^2-8X+1).
\]
For rational \(x_R\), the corresponding quartic is irreducible over \(\mathbf Q\). For nonrational \(x_R\), its norm \(F_RF_R^\sigma\in\mathbf Q[X]\) has no rational factor of degree \(1\) or \(2\). Exact reduction certificates are checked in
verification/bsd389_resof2_index_exact.py.

The seven cases and their reduction certificates are:
- \(S\): \(F_S\bmod3=X^4-X^3-1\), irreducible.
- \(P_2\): \(F_{P_2}\bmod3=X^4-X^3-1\), irreducible.
- \(P_2+S\): norm polynomial mod \(23\) factors as \((X^4+3X^3+7X^2-8X-2)(X^4-4X^3+6X+2)\), with both quartics irreducible.
- \(P_1\): \(F_{P_1}\bmod23=X^4+4X^2-2X+3\), irreducible.
- \(P_1+S\): norm polynomial mod \(23\) factors as \((X^4+3X^3+7X^2-8X-2)(X^4-3X^3+X^2+4X+8)\), with both quartics irreducible.
- \(P_1+P_2\): \(F_{P_1+P_2}\bmod3=X^4-X^3-1\), irreducible.
- \(P_1+P_2+S\): norm polynomial mod \(29\) is \((X^4-7X^3+10X^2+13X-11)^2\), with the quartic irreducible.

Therefore none of the seven nonzero classes is 2-divisible. Since the quotient is killed by \(2\),
\[
\boxed{[E(K):E(\mathbf Q)+\phi(E^{-11}(\mathbf Q))]=1.}
\]

The exact SymPy certificate was executed successfully and is committed as
verification/bsd389_resof2_index_exact.py.

## 4. Regulator normalization consequence

The base-change-invariant (absolute) Néron–Tate height is field-invariant. The \(+1\) and \(-1\) eigenspaces are orthogonal, so the index-one result gives
\[
\boxed{
\operatorname{Reg}^{\rm abs}_K(E)=
\operatorname{Reg}_{\mathbf Q}(E)
\operatorname{Reg}_{\mathbf Q}(E^{-11}).
}
\]
The standard BSD regulator uses the non-normalized height. Over the degree-two field \(K\), every entry of the rank-three height matrix is multiplied by \(2\), hence its determinant by \(2^3=8\):
\[
\boxed{
\operatorname{Reg}^{\rm BSD}_K(E)=
8\operatorname{Reg}_{\mathbf Q}(E)
\operatorname{Reg}_{\mathbf Q}(E^{-11}).
}
\]
The discriminant-normalized period is
\[
\Omega_{E/K}^{BSD}=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD}.
\]
Thus the period-regulator product over \(K\) is four times the product of the two rational-field period-regulator products.

If
\[
B_F=\frac{|\Sha(F)|\prod_v c_v}{|E(F)_{\rm tors}|^2},
\]
then the three BSD leading-term formulas, **if all hold**, imply
\[
\boxed{B_K=\frac14 B_{\mathbf Q}(E)B_{\mathbf Q}(E^{-11}).}
\]
This is a conditional consequence of the standard BSD normalization. It is not an unconditional comparison of the Sha, Tamagawa, or torsion factors. In particular, the earlier factor \(2\) would correspond to using the base-change-invariant regulator in place of the standard BSD regulator and must not be called the standard BSD quotient relation.

This closes the Mordell–Weil lattice-index ambiguity and fixes the regulator scaling. It does not prove the rank-two Sha/BSD statement for \(E/\mathbf Q\), nor the higher Gross–Zagier arithmetic comparison.
