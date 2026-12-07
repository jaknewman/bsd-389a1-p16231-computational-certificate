# 389a1 — triple-prime Ribet centralizer realization

**Date:** 2026-12-07  
**Scope:** only the geometric interpretation of the |S|=3 terms in Monroe's third-order kernel, and its relation to the single global arithmetic-height comparison.

## 1. The algebraic construction

Let (S=\{q_1,q_2,q_3\}) be a three-element set of primes occurring in the definite-pair formula, each inert in (K=\mathbf Q(\sqrt{-11})), or equal to the ramified prime (11). Put (d=\prod_{q\in S}q).

Let (B_S) be the definite quaternion algebra ramified exactly at (S\cup\{\infty\}), as in Monroe, §17.2. Fix (q_0\in S), and define:

- (C_{S\setminus\{q_0\}}): the **indefinite** quaternion algebra ramified exactly at the two finite primes in (S\setminus\{q_0\});
- (D_{q_0}): the definite quaternion algebra ramified exactly at (q_0) and (\infty).

The local Brauer invariants give, at every place (v),
\[
\operatorname{inv}_v(C_{S\setminus\{q_0\}})
+\operatorname{inv}_v(B_S)
=\operatorname{inv}_v(D_{q_0}).
\]
Indeed, at the two primes in (S\setminus\{q_0\}) the two division invariants cancel; at (q_0) and at (\infty), only (B_S) is ramified. Consequently
\[
\boxed{\quad
C_{S\setminus\{q_0\}}\otimes_{\mathbf Q} B_S
\simeq M_2(D_{q_0}).
\quad}
\tag{1}
\]

This is the key change of viewpoint. (B_S) is **not** being treated as the endomorphism algebra of a supersingular elliptic curve. It is the centralizer algebra of an indefinite quaternion action on a superspecial abelian surface in characteristic (q_0).

## 2. Rank-eight bimodule and the superspecial surface

Choose a supersingular elliptic curve \(\widetilde E_{q_0}\) over \(\overline{\mathbf F}_{q_0}\), so that
\[
\operatorname{End}^0(\widetilde E_{q_0})=D_{q_0}.
\]
The simple module of the algebra in (1) is a rank-eight rational bimodule. After choosing compatible maximal orders, it gives an integral rank-eight Ribet bimodule and an embedding
\[
\mathcal O_C\hookrightarrow
M_2(\mathcal O_{q_0})
=\operatorname{End}(\widetilde E_{q_0}^{,2}),
\]
where \(\mathcal O_C\) is an order in \(C_{S\setminus\{q_0\}}\) and \(\mathcal O_{q_0}=\operatorname{End}(\widetilde E_{q_0})\).

The centralizer of this \(\mathcal O_C\)-action is an order in (B_S). Adding the \(\Gamma_0(389)\)-level structure makes this centralizer an Eichler order of level (389). The Ribet--Molina classification of rank-eight bimodules and superspecial QM surfaces identifies the resulting oriented centralizer orders with the corresponding oriented Eichler-order classes. Thus one can choose the level orientation so that the centralizer is precisely Monroe's order:
\[
\boxed{
\operatorname{End}
(\widetilde A_{q_0},\iota_C,\mathcal C_{389})
\simeq R_S,
\qquad
\widetilde A_{q_0}\simeq\widetilde E_{q_0}^{,2}.
}
\tag{2}
\]
Here \(\mathcal C_{389}\) denotes the chosen \(\Gamma_0(389)\)-structure. The order-class matching is part of the oriented Eichler-order classification, not an assertion that the different global quaternion algebras are isomorphic.

**Reference for the geometric input:** Molina, *Ribet bimodules and the specialization of Heegner points*, §§3.1–3.2, especially Theorem 3.7 and its proof. The theorem realizes superspecial abelian surfaces with QM by an Eichler order as rank-eight bimodules and identifies their centralizer orders, including the extra level structure.

## 3. What an element of (R_S) means geometrically

The fixed optimal embedding \(\iota_K:\mathcal O_K\hookrightarrow R_S\) gives a second (K)-action in the centralizer of \(\mathcal O_C\). Therefore every
\[
\gamma=\alpha+\beta j\in R_S
\]
is an \(\mathcal O_C\)-linear quasi-endomorphism of the superspecial surface, and its anti-commuting part satisfies
\[
(\beta j)a=\bar a(\beta j),\qquad a\in K.
\]
Transporting the integral lattice and level structure by \(\gamma\) gives the corresponding pair of (K)-enhanced objects, joined by this quasi-isogeny. Thus the elements counted in (R_S/\{\pm1\}) are not merely abstract quaternionic lattice vectors: they are special quasi-isogenies between CM-enhanced superspecial QM objects.

For each distinguished (q_0\in S), the same rational algebra (B_S), the same oriented order (R_S), and the same element \(\gamma\) are realized on the corresponding superspecial surface in characteristic (q_0). This gives a coherent **three-place family of local moduli realizations**. It avoids the false requirement that one supersingular elliptic curve have endomorphism algebra (B_S).

## 3.1 The pair is encoded by a principal Eichler ideal

There is also a direct algebraic description of the pair. For \(\gamma\in R_S\setminus\{0\}\), put
\[
I_\gamma=R_S\gamma,
\qquad
R_{S,\gamma}=\gamma^{-1}R_S\gamma,
\qquad
\iota_{K,\gamma}(a)=\gamma^{-1}\iota_K(a)\gamma.
\]
Then \(I_\gamma\) is a left \(R_S\)-ideal with right order \(R_{S,\gamma}\); the transported embedding \(\iota_{K,\gamma}\) is optimal in that right order. The identity
\[
\iota_K(a)\gamma=\gamma\iota_{K,\gamma}(a)
\]
says exactly that \(\gamma\) is the quasi-isogeny joining the two CM-enhanced objects. Thus the pair is encoded by
\[
(R_S,\iota_K)
\xleftarrow{\ I_\gamma\ }
(R_{S,\gamma},\iota_{K,\gamma}).
\]
The level-389 orientation is transported with the ideal. Under the rank-eight bimodule realization above, this ideal correspondence becomes an \(\mathcal O_C\)-linear quasi-isogeny between the corresponding superspecial abelian surfaces. This is the precise sense in which an element of \(R_S\) gives a pair of points, rather than merely a lattice vector.

The optimality and level-orientation matching must be carried together: the target order is the conjugate order \(R_{S,\gamma}\), not a claim that \(\gamma\) preserves the source order or its level structure.

## 4. Recovery of the finite three-prime term

At an inert distinguished prime (q_0\ne11), the local anti-commuting quasi-isogeny has Gross lifting length
\[
m_{q_0}=\frac{v_{q_0}(n)+1}{2},
\qquad
\ell_{q_0}=2m_{q_0}\log q_0.
\]
At (q_0=11), use Monroe's separate ramified normalization
\[
\ell_{11}=v_{11}(n)\log 11.
\]
The three local deformation problems are attached to the same global \(\gamma\). Their external, multi-place degree is the product of the three local arithmetic degrees. The third derivative assigns one derivative to each of the three vanishing local factors, so the six orderings give
\[
\boxed{
6\prod_{q\in S}\ell_q.
}
\tag{3}
\]
This is exactly Monroe's |S|=3 contribution. It is a product of three local degrees coming from one coherent quaternionic datum; it is **not** the norm of a tensor product of determinant lines, and it is not an ordinary intersection of vertical cycles in three distinct fibres.

Monroe proves the counting identity for (R_S) and the Leibniz formula for the |S|=3 terms in §§17.2 and 18.4–18.5. The present construction supplies a candidate moduli realization of those order elements by using the complementary indefinite quaternion algebra.

## 5. Exact boundary of what this closes

The construction above gives a concrete geometric carrier for (R_S) and for its elements as special quasi-isogenies. It also explains why the three-prime term has three local factors. It does **not yet** construct the global arithmetic height functional on the Mordell--Weil lattice, nor prove that its archimedean component is the same global class whose Green contribution is (g_2(u_\gamma)).

There is one remaining theorem, not a new list of independent tasks:

> **Arithmetic third-order Gross--Zagier determinant comparison.** Construct, independently of the (L)-function, a canonical global pairing on the Heegner/CM-enhanced moduli data whose finite components are the one-prime and three-prime terms of Monroe, whose archimedean component is the (g_2)-Green term and its prescribed mixed (g_0)-weights, and whose value on the (f\otimes f)-component is the Néron--Tate determinant on (E(K)_{\mathrm{free}}). The construction must be integral with respect to the level-(389) modular projector.

If that integral transfer places the normalized coefficient \(\Xi_E\) in \(\frac1{1600}\mathbf Z\), the already established interval
\[
0.9999230069151<\Xi_E<1.0000761857286
\]
forces \(1600\Xi_E=1600\), hence \(\Xi_E=1\). The centralizer construction is a geometric input toward this theorem; it does not by itself establish the integral transfer or BSD.

## References

- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p = 5*, version 15 (3 Dec 2026), §§17.2, 18.4–18.5: [version 15](https://www.academia.edu/182814262/Explicit_Kolyvagin_classes_and_the_anticyclotomic_Selmer_module_of_the_rank_two_curve_389a1_at_p_5).
- S. Molina, *Ribet bimodules and the specialization of Heegner points*, especially §§3.1–3.2 and Theorem 3.7: [PDF](https://upcommons.upc.edu/bitstreams/cbd09118-d1a8-4b5a-84b0-31d4d86e506e/download).
