# BSD 389a1 — determinant-line descent from rank three over K to rank two over Q

**Date:** 2026-12-06

## 1. Integral Mordell–Weil decomposition

Let \(K=\mathbf Q(\sqrt{-11})\), \(E=389a1\), and \(E^D=E^{-11}\). The explicit restriction-of-scalars map
\[
\Psi:E\times E^D\longrightarrow\operatorname{Res}_{K/\mathbf Q}E
\]
has image
\[
E(\mathbf Q)+\phi(E^D(\mathbf Q)).
\]
The exact index-one theorem proved in
paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md
shows that this image is the entire free Mordell–Weil lattice.

Cremona's generators give
\[
M_E=E(\mathbf Q)/E(\mathbf Q)_{\rm tors}
=\mathbf ZP_1\oplus\mathbf ZP_2,
\]
\[
M_D=E^D(\mathbf Q)/E^D(\mathbf Q)_{\rm tors}
=\mathbf ZQ_D,
\qquad Q_D=(-11/4,117/8).
\]
Writing \(S=\phi(Q_D)\), the rank-three lattice is
\[
M_K=E(K)/E(K)_{\rm tors}
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS.
\]

Thus there is an **integral**, not merely rational, determinant-line isomorphism
\[
\boxed{
\det_{\mathbf Z}M_K
\simeq
\det_{\mathbf Z}M_E\otimes_{\mathbf Z}M_D,
\qquad
(P_1\wedge P_2\wedge S)
\longleftrightarrow
(P_1\wedge P_2)\otimes Q_D.
}
\tag{1}
\]
No unknown Mordell–Weil index occurs in this map.

## 2. Canonical contraction to the rank-two determinant line

Let \(Q_D^\vee\in\operatorname{Hom}_{\mathbf Z}(M_D,\mathbf Z)\) be the dual basis element, \(Q_D^\vee(Q_D)=1\). Define
\[
\operatorname{ctr}_{Q_D^\vee}:
\det M_K\longrightarrow\det M_E
\]
by the isomorphism (1) followed by
\[
u\otimes Q_D\longmapsto Q_D^\vee(Q_D)\,u=u.
\]
This is an integral contraction. It is the natural way to remove the rank-one twist factor from any rank-three derived Heegner/determinant class over \(K\).

At the level of the **base-change-invariant** Néron–Tate height, the \(+1\) and \(-1\) eigenspaces are orthogonal, so
\[
\operatorname{Reg}^{\rm abs}_K(E)=
\operatorname{Reg}_{\mathbf Q}(E)\operatorname{Reg}_{\mathbf Q}(E^D).
\]
The regulator in the standard BSD formula uses the non-normalized height; over a degree-two field it is multiplied by \([K:\mathbf Q]^r=2^3\), since \(r=3\). Hence
\[
\boxed{
\operatorname{Reg}^{\rm BSD}_K(E)
=8\operatorname{Reg}_{\mathbf Q}(E)\operatorname{Reg}_{\mathbf Q}(E^D).
}
\]
The discriminant-normalized BSD period is
\[
\Omega_{E/K}^{\rm BSD}=\frac12\Omega_E^{\rm BSD}\Omega_{E^D}^{\rm BSD}.
\]
Consequently
\[
\boxed{
\Omega_{E/K}^{\rm BSD}\operatorname{Reg}^{\rm BSD}_K(E)
=4\,\Omega_E^{\rm BSD}\operatorname{Reg}_{\mathbf Q}(E)
\,\Omega_{E^D}^{\rm BSD}\operatorname{Reg}_{\mathbf Q}(E^D).
}
\]
The integral contraction by \(Q_D^\vee\) removes the rank-one Mordell–Weil determinant factor, but it does not remove the factor \(2^3\) in the BSD regulator normalization.

## 3. Analytic leading term contracts in the same way

Since
\[
L(E/K,s)=L(E,s)L(E^D,s),\qquad
\operatorname{ord}_{s=1}L(E,s)=2,\quad
\operatorname{ord}_{s=1}L(E^D,s)=1,
\]
we have
\[
\boxed{
\frac{L'''(E/K,1)}{3!}
=
\frac{L''(E,1)}{2!}L'(E^D,1).
}
\tag{2}
\]
The classical rank-one Gross–Zagier formula for \(E^D\) identifies the factor \(L'(E^D,1)\) with the height of the generator \(Q_D\), with its exact period and local normalization. Dividing (2) by that rank-one factor leaves precisely the rank-two leading coefficient \(L''(E,1)/2!\).

Equations (1) and (2) show that a rank-three derived zeta element over \(K\), if constructed in the determinant line, should contract to a rank-two derived zeta element over \(\mathbf Q\). This gives a route to the rank-two BSD formula that does not require proving a new independent rank-three height formula over \(K\).

## 4. The exact missing theorem

Let \(C_f(E/\mathbf Q,T_p)\) denote the Bloch–Kato Selmer complex and \(\Delta_p(E)\) its determinant line. The required new theorem is:

**Primitive determinant descent theorem (target).** There exists a canonical integral derived zeta element
\[
z_E^{(2)}\in\det_{\mathbf Z_p} C_f(E/\mathbf Q,\mathbf Z_p)
\]
for every prime \(p\), compatible under change of \(p\), such that:
1. its \(p\)-adic realization is the contraction by \(Q_D^\vee\) of the rank-three derived Heegner class over \(K\);
2. it is primitive in the integral determinant lattice;
3. its real regulator is \(L''(E,1)/(2\Omega_E^{BSD})\), with the exact Tamagawa and torsion normalizations.

The first two properties, together with the determinant-line comparison, would determine the finite Selmer quotient and hence the exact order of \(\Sha(E/\mathbf Q)[p^\infty]\) at every \(p\) (in this example the numerical BSD prediction is order one). Compatibility with the real regulator would give the exact rank-two BSD leading-term formula. Since the rank-one twist is already controlled by Gross–Zagier–Kolyvagin, this would close the global BSD formula over \(K\) as well.

For clarity, if
\[
B_F=\frac{|\Sha(F)|\prod_v c_v}{|E(F)_{\rm tors}|^2},
\]
the standard BSD conventions above imply, **conditional on the BSD leading-term formulas for all three fields**,
\[
\boxed{B_K=\frac14 B_{\mathbf Q}(E)B_{\mathbf Q}(E^D).}
\]
Indeed
\[
\Omega_{E/K}^{BSD}=\frac12\Omega_E^{BSD}\Omega_{E^D}^{BSD},
\qquad
\operatorname{Reg}^{BSD}_K
=8\operatorname{Reg}_{\mathbf Q}(E)\operatorname{Reg}_{\mathbf Q}(E^D),
\]
so the period-regulator product over \(K\) is four times the product over \(\mathbf Q\). This is a conditional consequence of the standard normalization, not an unconditional comparison of the Sha/Tamagawa/torsion factors.

## 5. What the p=5 result contributes

The previously proved p=5 specialization
\[
D_{5,K}\notin(5,T)M
\]
is an exact non-divisibility statement for the rank-three derived class, conditional only on the archived Stage XXVII arithmetic certificate. Its finite-layer image is the Kummer class of \(P_1+2P_2\), which lies in the \(E(\mathbf Q)\)-part. The index-one decomposition therefore identifies the relevant rank-two component without an unknown Mordell–Weil denominator.

This supplies a genuine p=5 non-divisibility test compatible with the rank-two descent. It does **not** by itself construct a determinant-line element, prove the existence of a compatible integral class over \(\mathbf Z\), or establish primitivity for all primes.

## 6. Final status

The following components are now closed exactly:
- archimedean BSD period normalization, distinguishing raw complex volume from the discriminant-normalized BSD period;
- exact trilogarithmic Green function;
- the ramified factor at 11 and the first three-prime coefficient normalization;
- the canonical Gross–Zagier trace Eisenstein family and its level-11 cusp jets.

The coefficientwise identification of Monroe's Mellin finite part with the traced family is **not** yet closed. Nor is the arithmetic higher Gross–Zagier comparison.

The remaining global obstruction is one theorem: the **primitive integral rank-two derived zeta element** (or an equivalent rank-two Euler-system / Perrin–Riou leading-term comparison) for \(389a1/\mathbf Q\). This is the point at which the global Sha finiteness problem remains genuinely open. No further archimedean or small-prime calculation can replace it.


## Normalization audit addendum (2026-12-06)

The raw complex-place volume and the discriminant-normalized BSD period are different:
\[
\Omega_{\infty}(E/K)=\frac{\sqrt{11}}2\Omega_E^{BSD}\Omega_{E^D}^{BSD},
\qquad
\Omega_{E/K}^{BSD}=\frac{\Omega_{\infty}(E/K)}{\sqrt{11}}
=\frac12\Omega_E^{BSD}\Omega_{E^D}^{BSD}.
\]
For the standard non-normalized BSD regulator over \(K\), the height pairing is twice the base-change-invariant pairing; in rank three this multiplies the regulator by \(2^3\). Therefore the product of the BSD period and BSD regulator is four times the product of the two rational-field period-regulator products. Any use of Monroe v15, Conjecture 17.4(b), must reconcile its displayed factor 2 and its undefined \(\Omega_{E/K}\) convention with this normalization before asserting the arithmetic leading-term identity.
