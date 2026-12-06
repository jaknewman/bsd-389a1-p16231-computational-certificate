# BSD 389a1 — rational BSD period and regulator normalization over Q(sqrt(-11))

**Date:** 2026-12-06  
**Scope:** correct the archimedean BSD volume by the number-field discriminant factor, and compute the exact regulator comparison under the restriction-of-scalars isogeny. This replaces the earlier raw-complex-area comparison. It is an exact normalization result, not a proof of finiteness of Sha.

## 1. The BSD volume is not the raw complex area

Let \(K=\mathbf Q(\sqrt{-11})\), so \(|\operatorname{disc}K|=11\). For a globally minimal Néron differential \(\omega_E\), the BSD volume factor over a number field contains
\[
|\operatorname{disc}K|^{-1/2}
\int_{E(K_\infty)}|\omega_E|_\infty.
\]
At the unique complex place, the standard complex measure is the traditional \(|\omega_E\wedge\overline{\omega_E}|\), i.e. twice the area measure \((i/2)\omega_E\wedge\overline{\omega_E}\). Therefore
\[
\boxed{
\Omega_{E/K}^{BSD}
=
\frac{2}{\sqrt{11}}
\int_{E(\mathbf C)}\frac{i}{2}\omega_E\wedge\overline{\omega_E}.
}
\]
The factor \(11^{-1/2}\) is essential. The raw complex area alone is not the BSD volume.

Write the period lattice of \(E=389a1\) as \((\Omega_E^+,\Omega_E^-)\), with \(\Omega_E^-\) purely imaginary and positive absolute value. Then
\[
\int_{E(\mathbf C)}\frac{i}{2}\omega_E\wedge\overline{\omega_E}
=\Omega_E^+|\Omega_E^-|.
\]
Both \(E\) and its \(-11\)-twist have positive minimal discriminant, hence two real components. The real BSD periods are
\[
\Omega_E^{BSD}=2\Omega_E^+,\qquad
\Omega_{E^{-11}}^{BSD}=\frac{2|\Omega_E^-|}{\sqrt{11}},
\]
because the twisting isomorphism satisfies
\[
\phi^*\omega_E=i\sqrt{11}\,\omega_{E^{-11}}.
\]
It follows that
\[
\boxed{
\Omega_{E/K}^{BSD}
=\frac{2\Omega_E^+|\Omega_E^-|}{\sqrt{11}}
=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD}.
}
\]
This is the rational normalization required by Artin formalism. The earlier formula with \(\sqrt{11}/2\) was the raw complex area relation and omitted the global discriminant factor; it is not the BSD volume relation.

The discriminant factor in the BSD volume is stated in Brian Conrad's notes, formula (6.3), with the factor \(2\) at complex places explicitly specified. <Cite refs={["turn846800view0","turn846800view1"]}/>

## 2. Restriction-of-scalars isogeny and regulator

Let \(A=\operatorname{Res}_{K/\mathbf Q}E\). The twisting isomorphism \(\phi:E^{-11}\to E\) defines a \(\mathbf Q\)-isogeny
\[
\Psi:E\times E^{-11}\longrightarrow A,\qquad
(P,Q)\longmapsto P+\phi(Q).
\]
Over \(K\), since \(\phi^\sigma=[-1]\phi\), this is
\[
(P,Q)\longmapsto(P+\phi(Q),P-\phi(Q)).
\]
Its kernel is \(E[2]\), its degree is \(4\), and its dual satisfies
\[
\widehat\Psi\Psi=[2],\qquad \Psi\widehat\Psi=[2].
\]
In particular, the cokernel on Mordell–Weil groups is killed by \(2\).

Let
\[
I=\left[E(K):
E(\mathbf Q)+\phi(E^{-11}(\mathbf Q))\right]
\]
on the free parts. Since \(E(K)\) has rank \(3=2+1\), this is finite and \(I\mid 2^3\), so \(I\in\{1,2,4,8\}\).

The \(+1\) and \(-1\) eigenspaces of complex conjugation are orthogonal for the Néron–Tate pairing. For \(P\in E(\mathbf Q)\) and \(Q\in E^{-11}(\mathbf Q)\),
\[
\langle P,\phi(Q)\rangle_K
=\langle P^\sigma,\phi(Q)^\sigma\rangle_K
=-\langle P,\phi(Q)\rangle_K=0.
\]
The height pairing on points defined over \(\mathbf Q\) doubles after extension to \(K\). The same holds for the twist points transported by \(\phi\). Thus the height matrix on the sublattice \(E(\mathbf Q)\oplus E^{-11}(\mathbf Q)\) is block diagonal with blocks \(2H_E\) and \(2H_{E^{-11}}\). Its determinant is \(2^3\operatorname{Reg}_{\mathbf Q}(E)\operatorname{Reg}_{\mathbf Q}(E^{-11})\). Passing to the full lattice of index \(I\) gives
\[
\boxed{
\operatorname{Reg}_{K}(E)
=
\frac{8}{I^2}
\operatorname{Reg}_{\mathbf Q}(E)
\operatorname{Reg}_{\mathbf Q}(E^{-11}).
}
\]

## 3. Exact factorization of the rank-three leading term

The quadratic factorization gives
\[
L(E/K,s)=L(E,s)L(E^{-11},s).
\]
Since the analytic ranks are \(2\) and \(1\), respectively,
\[
\boxed{
\frac{L'''(E/K,1)}{3!}
=
\frac{L''(E,1)}{2!}\,L'(E^{-11},1).
}
\]
Combining this with the period and regulator identities,
\[
\boxed{
\Omega_{E/K}^{BSD}\operatorname{Reg}_K(E)
=
\frac{1}{2I^2}
\left(\Omega_E^{BSD}\operatorname{Reg}_{\mathbf Q}(E)\right)
\left(\Omega_{E^{-11}}^{BSD}\operatorname{Reg}_{\mathbf Q}(E^{-11})\right).
}
\]
Thus the archimedean and regulator normalizations over \(K\) reduce exactly to the product of the rank-two and rank-one normalizations over \(\mathbf Q\), with a single finite index \(I\) (a power of \(2\)).

Equivalently, if \(B_F\) denotes the arithmetic BSD quotient \(\#\Sha(F)\prod c_v/\#E(F)_{\rm tors}^2\), the rank-three BSD formula over \(K\) is equivalent to
\[
\boxed{
B_K=\frac{I^2}{4}\,B_{\mathbf Q}(E)\,B_{\mathbf Q}(E^{-11}).
}
\]
The isogeny has degree \(4\), so the odd-primary comparisons are isomorphisms; the remaining isogeny discrepancy is \(2\)-primary.

## 4. Consequence for the global objective

The archimedean normalization is now rational and exact:
\[
\Omega_{E/K}^{BSD}=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD}.
\]
The rank-three regulator is also reduced exactly to the product of the rank-two and rank-one regulators, up to \(I^2\).

The remaining global arithmetic obstruction is therefore not an archimedean period or a new real metric. It is:
1. the rank-two BSD/Sha statement for \(E/\mathbf Q\);
2. the finite \(2\)-isogeny index \(I\) and the associated \(2\)-primary Sha/torsion/Tamagawa comparison.

The rank-one twist \(E^{-11}/\mathbf Q\) is the classical Gross–Zagier–Kolyvagin case. No amount of further archimedean kernel computation can by itself prove the missing rank-two Sha finiteness.

## References

- Brian Conrad, *Néron models, Tamagawa factors, and Tate–Shafarevich groups*, §6, especially (6.2)–(6.3), for the discriminant-normalized BSD volume.
- The explicit \(\mathbf Q\)-isogeny \(\Psi:E\times E^{-11}\to\operatorname{Res}_{K/\mathbf Q}E\) and differential scaling \(\phi^*\omega_E=i\sqrt{11}\omega_{E^{-11}}\).
