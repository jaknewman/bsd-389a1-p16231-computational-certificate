# BSD 389a1 — exact archimedean period normalization for K=Q(sqrt(-11))

**Date:** 2026-12-06  
**Scope:** exact Néron-differential and period comparison for E and its quadratic twist by -11. This is a component of the second property (archimedean realization); it does not prove the global third-order Gross–Zagier identity.

## 1. Correct minimal model and discriminant sign

Use the minimal model
\[
E:\quad y^2+y=x^3+x^2-2x,
\qquad \omega_E=\frac{dx}{2y+1}.
\]
Its minimal discriminant is
\[
\boxed{\Delta_E=+389,}
\]
not \(-389\). In particular \(E(\mathbb R)\) has two connected components. The LMFDB record for 389.a1 reports discriminant 389 and BSD real period \(4.98042512171011015\).

This sign matters: the BSD real period is twice the least positive period of the identity component.

## 2. The exact minimal quadratic twist

For \(D=-11\), define
\[
E^D:\quad y_D^2+y_D
=x_D^3+D x_D^2-2D^2x_D+\frac{D^3-1}{4}.
\]
Since \(D\equiv1\pmod4\), this is integral. Explicitly,
\[
\boxed{
E^{-11}:\quad y_D^2+y_D
=x_D^3-11x_D^2-242x_D-333.
}
\]
Its discriminant is
\[
\boxed{\Delta_{E^{-11}}=389\cdot11^6=689137229.}
\]
The valuations are \(v_{11}=6\), \(v_{389}=1\), and zero at all other primes. Since every valuation is below 12, this integral model is minimal at every prime. Its conductor is \(389\cdot11^2=47069\), as expected for twisting a curve of conductor 389 by the fundamental discriminant -11, coprime to 389.

Both discriminants are positive, so both real loci have two connected components.

## 3. Exact isomorphism and differential scaling

Complete the square on E:
\[
(2y+1)^2=4x^3+4x^2-8x+1.
\]
On \(E^D\),
\[
(2y_D+1)^2
=4x_D^3+4D x_D^2-8D^2x_D+D^3.
\]
Over \(K=\mathbb Q(\sqrt D)\), the map
\[
\phi:E^D\longrightarrow E,\qquad
x=\frac{x_D}{D},\quad
2y+1=\frac{2y_D+1}{D^{3/2}}
\]
is an isomorphism. Direct substitution verifies the equations. For the Néron differentials
\[
\omega_E=\frac{dx}{2y+1},\qquad
\omega_{E^D}=\frac{dx_D}{2y_D+1},
\]
one obtains the exact identity
\[
\boxed{\phi^*\omega_E=\sqrt D\,\omega_{E^D}
=i\sqrt{11}\,\omega_{E^{-11}}.}
\tag{3.1}
\]
There is no additional rational differential-scaling factor: both displayed models are globally minimal and (3.1) is exact.

Complex conjugation changes \(\sqrt D\) to \(-\sqrt D\), so \(\phi\) exchanges the plus and minus homology eigenspaces. If \(\Omega_E^+\) is the least positive real period and \(\Omega_E^-\) is the absolute primitive anti-invariant period, then
\[
\Omega_{E^{-11}}^+=\frac{\Omega_E^-}{\sqrt{11}}.
\tag{3.2}
\]
Because both real loci have two components, the BSD real periods are
\[
\Omega_E^{\rm BSD}=2\Omega_E^+,\qquad
\Omega_{E^{-11}}^{\rm BSD}=2\Omega_{E^{-11}}^+
=\frac{2\Omega_E^-}{\sqrt{11}}.
\tag{3.3}
\]

## 4. Raw complex volume versus the BSD period

There are two distinct archimedean quantities, and they must not be conflated.

The raw complex-place volume is
\[
\Omega_{\infty}(E/K)
=2\int_{E(\mathbf C)}\frac{i}{2}\omega_E\wedge\overline{\omega_E}
=2\Omega_E^+\Omega_E^-.
\]
From the exact differential relation (3.1) and the real-period identities (3.3),
\[
\Omega_E^{\rm BSD}=2\Omega_E^+,
\qquad
\Omega_{E^{-11}}^{\rm BSD}=\frac{2\Omega_E^-}{\sqrt{11}},
\]
so
\[
\boxed{
\Omega_{\infty}(E/K)
=\frac{\sqrt{11}}{2}
\Omega_E^{\rm BSD}\Omega_{E^{-11}}^{\rm BSD}.
}
\tag{4.1}
\]

In the standard number-field BSD formula written with Néron differentials, the global period factor is the archimedean volume divided by \(\sqrt{|D_K|}\). For \(D_K=-11\), define
\[
\Omega_{E/K}^{\rm BSD}
:=\frac{\Omega_{\infty}(E/K)}{\sqrt{11}}.
\]
Therefore the period factor that actually enters the BSD quotient is
\[
\boxed{
\Omega_{E/K}^{\rm BSD}
=\frac12\,
\Omega_E^{\rm BSD}\Omega_{E^{-11}}^{\rm BSD}.
}
\tag{4.2}
\]
This is the common rational normalization. The factor \(\sqrt{11}/2\) belongs to the *raw complex volume* (4.1), not to the discriminant-normalized BSD period (4.2).

A numerical consistency check using the period lattice of 389a1 gives
\[
\Omega_E^{\rm BSD}=4.98042512171011,
\quad
\Omega_{E^{-11}}^{\rm BSD}=1.18900257109901,
\]
\[
\Omega_{\infty}(E/K)=9.82009198223077,
\quad
\Omega_{E/K}^{\rm BSD}=2.96086913743972 
\]
where the last quantity is the raw volume divided by \(\sqrt{11}\). The exact relation is (4.2); no numerical approximation is needed for it.

## 5. The 2-isogeny accounting is also explicit

Let \(A=\operatorname{Res}_{K/\mathbb Q}E\). The map
\[
\Psi:E\times E^{-11}\longrightarrow A,\qquad
(P,Q)\longmapsto P+\phi(Q)
\]
is defined over \(\mathbb Q\). After base change to K and identifying \(A_K\simeq E\times E\), it becomes
\[
(P,Q)\longmapsto(P+R,P-R),\qquad R=\phi(Q).
\]
Its kernel is \(E[2]\), so
\[
\boxed{\deg\Psi=4.}
\]
On invariant differentials the matrix is
\[
\begin{pmatrix}1&\sqrt D\\1&-\sqrt D\end{pmatrix},
\qquad \det=-2\sqrt D.
\]
Thus the 2-primary lattice index is not mysterious: it is the explicit degree-four isogeny. It must still be included when comparing integral determinant lines, torsion, and Tamagawa factors; it cannot be discarded merely because the period relation (4.1) is exact.

For completeness, the 2-division polynomial of E is
\[
4x^3+4x^2-8x+1,
\]
whose discriminant is \(2^4\cdot389\). It is irreducible over Q and its S_3 splitting field has quadratic subfield \(\mathbb Q(\sqrt{389})\), not K. Hence \(E(K)[2]=0\), although the geometric kernel of \(\Psi\) has order four.

## 6. What this closes and what it does not

**Closed:** the twist model, its minimality and discriminant, the exact Néron-differential scaling, the plus/minus period exchange, the factor of 2 from the two real components, and the raw-volume identity (4.1) and discriminant-normalized BSD period identity (4.2).

**Still open:** identifying the period/determinant normalization in the third-order Heegner-pair identity with this BSD normalization, and comparing the integral 2-primary determinant/Tamagawa/torsion factors through \(\Psi\). The local period identity alone does not prove Conjecture 17.4(a), its arithmetic part, or BSD.

## References

- LMFDB, elliptic curve 389.a1: minimal model, discriminant and real period, https://www.lmfdb.org/EllipticCurve/Q/389/a/1/
- T. and V. Dokchitser, *Local invariants of isogenous elliptic curves*, §7, for real and complex BSD period conventions.
- S. Monroe, v15, §§16–19 and Conjecture 17.4, for the proposed third-order kernel and its normalization target.
