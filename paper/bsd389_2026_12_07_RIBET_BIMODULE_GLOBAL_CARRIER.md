# BSD 389a1 — 7 December 2026: the Ribet bimodule as a global carrier

**Scope.** This note identifies a concrete integral global object that can carry the multi-place local legs. It is a construction of the algebraic carrier, not yet the derived height comparison or BSD proof.

## 1. The inner form attached to a three-prime pair

For an odd set \(S\) of inert primes (allowing \(11\) with the corrected ramified convention), put
\[
d=\prod_{q\in S}q,\qquad
B_S=(-11,-389d).
\]
Then \(B_S\) is ramified at \(S\cup\{\infty\}\). Let \(R_S\) be Monroe's Eichler order of level \(389\), with
\[
R_S\cap K=\mathcal O_K.
\]
For a pair \(\gamma\in R_S\), Monroe's rank-three lattice
\[
L_\gamma=\langle\gamma,\gamma a,a\gamma\rangle,\qquad a=\sqrt{-11},
\]
has the already computed Gram matrix \(T_\gamma\) and even Clifford algebra \(C^+(L_\gamma)\simeq B_S\).

The point is that \(R_S\) can be realized as an endomorphism order of a **single global integral bimodule**, rather than treated as an isolated quaternionic order.

## 2. Apply Ribet's bimodule theorem with the split level-\(389\) order

Let
\[
O_0=\begin{pmatrix}\mathbf Z&\mathbf Z\\389\mathbf Z&\mathbf Z\end{pmatrix}
\subset M_2(\mathbf Q)
\]
be the split Eichler order of level \(389\), and choose a maximal order \(\mathcal O_S\) in \(B_S\).

Ribet's theory, in the form of Molina's Theorem 3.7, classifies admissible rank-eight \((O_0,\mathcal O_S)\)-bimodules by oriented Eichler orders in the quaternion algebra whose Brauer class is the sum of those of \(M_2(\mathbf Q)\) and \(B_S\). In the present case:
- the common finite ramification set is empty;
- the resulting quaternion algebra has finite discriminant \(d\);
- since \(|S|\) is odd, it is definite at infinity;
- the resulting Eichler level is \(389\).

Consequently, for the oriented class represented by \(R_S\), there is a rank-eight integral bimodule
\[
\mathcal B_S
\]
with left \(O_0\)-action and right \(\mathcal O_S\)-action whose bimodule endomorphism order is isomorphic, with the chosen orientations, to \(R_S\).

This is a genuine global algebraic construction. The local pieces at the different \(q\in S\) are now localizations of the **same** \(\mathcal B_S\); they are not independently selected local modules.

## 3. How the local Gross legs enter

For \(q\in S\) inert in \(K\), the local deformation calculation gives
\[
R_q=W(\overline{\mathbf F}_q)[[t]],\qquad
\mathcal D_{q,\gamma}^{(1)}
=
R_q/(t)\otimes_{R_q}^{\mathbf L}R_q/(f_{\phi_{q,\gamma}}),
\]
represented by
\[
[\,W(\overline{\mathbf F}_q)
\xrightarrow{f_{\phi_{q,\gamma}}(0)}
W(\overline{\mathbf F}_q)\,].
\]
Its length is \(m_q\), and its symmetrically normalized first jet is
\[
\ell_{q,\gamma}=2m_q\log q.
\]
At \(q=11\), the analogous local complex must be formed on the ramified Eisenstein CM branch and normalized by the corrected factor
\[
\ell_{11,\gamma}=v_{11}(n)\log 11.
\]

The bimodule \(\mathcal B_S\) supplies the common integral object in which the source and target CM actions, and the special homomorphism \(\gamma\), are defined. The three-prime contribution is the external product of the three local first jets attached to this one global datum:
\[
3!\prod_{q\in S}\ell_{q,\gamma}.
\]
Thus the Ribet bimodule is a candidate for the missing descent datum that was absent from an arbitrary tensor product of local complexes.

## 4. The archimedean realization is also part of this carrier

At infinity,
\[
\mathcal B_S\otimes_{\mathbf Z}\mathbf R
\]
is a bimodule between the split algebra \(M_2(\mathbf R)\) and the Hamilton quaternion algebra \(\mathbf H\). The two real CM actions and \(\gamma\) determine the relative angle \(\theta_\gamma\) used in Monroe's definite-pair term.

This gives a common real representation in which the angular term could be constructed. It does **not** yet prove that its Green/regulator value is
\[
-6\operatorname{Li}_2(-\cot^2\theta_\gamma)
\]
with the required normalization, nor does it produce \(g_2\) for the indefinite sector. Those identities remain part of the comparison theorem.

## 5. The precise next morphism

The bimodule gives a candidate global source for the sought construction:
- its left \(O_0\)-action is compatible with the integral modular correspondence and the optimal quotient \(J_0(389)\twoheadrightarrow E\);
- its right quaternionic action gives the global order \(R_S\);
- its localizations carry the Gross derived complexes;
- its real realization carries the compact or split archimedean geometry.

The required morphism is now a derived, integral **bimodule-to-Selmer determinant realization**
\[
\Phi_{S,p}:
\mathcal C_{\mathrm{Heg}}(\mathcal B_S)
\longrightarrow
\det_{\mathbf Z_p}C_{f,p}(\operatorname{Res}_{K/\mathbf Q}E),
\]
where \(\mathcal C_{\mathrm{Heg}}(\mathcal B_S)\) must be constructed from the derived special-homomorphism complexes of \(\mathcal B_S\), not merely from its underlying rank-eight lattice.

After the integral graph correspondence to \(E\), this morphism must:
1. induce the local symmetric forms \(H_{q,\gamma}\) on \(M=E(K)_{\rm free}\);
2. satisfy \(6D_3(H_{q_1,\gamma},H_{q_2,\gamma},H_{q_3,\gamma})=\prod_{q\in S}\ell_{q,\gamma}\);
3. have the prescribed real Green jets \(g_0,g_2\) and definite angular term;
4. be compatible with the Selmer Bockstein determinant and the real Néron–Tate determinant.

A necessary representation-theoretic check remains: the \(f\)-quotient must survive on the split side of this bimodule construction. It cannot simply be assumed from Jacquet–Langlands transfer to \(B_S\), since \(E\) has good reduction at the primes in \(S\).

## 6. Status

**Newly identified:** a canonical type of global integral carrier, \(\mathcal B_S\), whose bimodule endomorphism order is the quaternionic order \(R_S\) and whose localizations are linked by one global object. This is stronger than the previous abstract proposal to tensor unrelated local complexes.

**Still open:** construct the derived special-homomorphism complex on \(\mathcal B_S\), prove its \(f\)-isotypic realization is nonzero and integral, identify its archimedean regulator, and prove the determinant identity with the Néron–Tate form.

The global bimodule is therefore a concrete construction target and a plausible route to the required recollement; it is not yet the missing morphism itself.
