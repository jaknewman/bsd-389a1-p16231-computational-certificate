# BSD 389a1 — rational BSD period and regulator normalization over Q(sqrt(-11))

**Date:** 2026-12-06  
**Scope:** exact archimedean volume and regulator comparison under restriction of scalars. The Mordell–Weil lattice index is now proved to be one; see paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md.

## 1. Discriminant-normalized BSD volume

Let \(K=\mathbf Q(\sqrt{-11})\), so \(|\operatorname{disc}K|=11\). The archimedean period part of the BSD volume (with the finite Tamagawa product kept separate) contains the global factor \(|\operatorname{disc}K|^{-1/2}\). At the unique complex place the standard measure is twice the area measure \((i/2)\omega_E\wedge\overline{\omega_E}\). Since the model is globally minimal over \(K\),
\[
\Omega_{E/K}^{BSD}
=
\frac{2}{\sqrt{11}}
\int_{E(\mathbf C)}\frac{i}{2}\omega_E\wedge\overline{\omega_E}.
\]
The raw complex area alone is not the BSD volume.

Write the period lattice as \((\Omega_E^+,\Omega_E^-)\), with \(\Omega_E^-\) purely imaginary. Then
\[
\int_{E(\mathbf C)}\frac{i}{2}\omega_E\wedge\overline{\omega_E}
=\Omega_E^+|\Omega_E^-|.
\]
Both \(E\) and its \(-11\)-twist have positive minimal discriminant, hence two real components. The twisting isomorphism satisfies
\[
\phi^*\omega_E=i\sqrt{11}\,\omega_{E^{-11}},
\]
so
\[
\Omega_E^{BSD}=2\Omega_E^+,\qquad
\Omega_{E^{-11}}^{BSD}=\frac{2|\Omega_E^-|}{\sqrt{11}}.
\]
Therefore
\[
\boxed{
\Omega_{E/K}^{BSD}
=\frac{2\Omega_E^+|\Omega_E^-|}{\sqrt{11}}
=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD}.
}
\]
The earlier \(\sqrt{11}/2\) relation was for the raw complex area and omitted the global discriminant factor. It is not the BSD volume relation.

The discriminant factor and complex-place factor \(2\) are given in Brian Conrad's notes, formula (6.3). [Brian Conrad, notes on Néron models and BSD, §6, formula (6.3), pp. 21–22](https://math.stanford.edu/~conrad/BSDseminar/Notes/L3.pdf#page=21).

## 2. Exact regulator factorization

The restriction-of-scalars isogeny
\[
\Psi:E\times E^{-11}\longrightarrow\operatorname{Res}_{K/\mathbf Q}E
\]
has image on rational points \(E(\mathbf Q)+\phi(E^{-11}(\mathbf Q))\). The exact Mordell–Weil index is now proved to be one:
\[
[E(K):E(\mathbf Q)+\phi(E^{-11}(\mathbf Q))]=1.
\]
The proof uses the Cremona all-generators rows for \(389a1\) and \(47069h1\), the dual-isogeny relation \(\widehat\Psi\Psi=[2]\), and seven exact 2-divisibility exclusions. See the dedicated proof note.

The absolute Néron–Tate height is invariant under extension of the ground field. The \(+1\) and \(-1\) eigenspaces of complex conjugation are orthogonal. Since the index is one, the height matrix on \(E(K)\) is block diagonal with the rank-two \(E(\mathbf Q)\) height matrix and the rank-one \(E^{-11}(\mathbf Q)\) height. Thus
\[
\boxed{
\operatorname{Reg}_{K}(E)
=
\operatorname{Reg}_{\mathbf Q}(E)
\operatorname{Reg}_{\mathbf Q}(E^{-11}).
}
\]

## 3. Exact factorization of the rank-three leading term

The quadratic factorization gives
\[
L(E/K,s)=L(E,s)L(E^{-11},s).
\]
Since the analytic ranks are \(2\) and \(1\),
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
\Omega_{E/K}^{BSD}\operatorname{Reg}_{K}(E)
=
\frac12
\left(\Omega_E^{BSD}\operatorname{Reg}_{\mathbf Q}(E)\right)
\left(\Omega_{E^{-11}}^{BSD}\operatorname{Reg}_{\mathbf Q}(E^{-11})\right).
}
\]
Consequently the arithmetic BSD quotients must satisfy
\[
\boxed{
B_K=2B_{\mathbf Q}(E)\,B_{\mathbf Q}(E^{-11}),
}
\]
where \(B_F=\#\Sha(F)\prod c_v/\#E(F)_{\rm tors}^2\).

## 4. Global consequence

The archimedean volume, the Mordell–Weil regulator, and the restriction-of-scalars lattice index are now all fixed exactly. The rank-three BSD leading term over \(K\) is reduced to the product of the rank-two BSD leading term for \(E/\mathbf Q\) and the rank-one leading term for \(E^{-11}/\mathbf Q\), with the explicit rational factor \(2\) in the arithmetic quotient.

The rank-one twist is the classical Gross–Zagier–Kolyvagin case. The remaining global obstruction is the rank-two BSD/Sha finiteness statement for \(E=389a1\) over \(\mathbf Q\). The archimedean calculation cannot prove that arithmetic finiteness statement.

## References

- Brian Conrad, *Néron models, Tamagawa factors, and Tate–Shafarevich groups*, §6, especially (6.2)–(6.3).
- John Cremona, ecdata, all-generators data for 389a1 and 47069h1.
- Exact restriction-of-scalars index proof in paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md.
