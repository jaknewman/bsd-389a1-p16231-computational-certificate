# 389a1 — triple-prime Ribet centralizer and CM-pair realization

**Date:** 2026-12-07  
**Scope:** close the |S|=3 moduli-interpretation problem in Monroe's Question 17.5; isolate, without overstating it, the still-open global height comparison.

## 1. Exact quaternion algebra identity

Let (S=\{q_0,q_1,q_2\}) be a three-element set of distinct primes, none equal to (389), occurring in Monroe's definite-pair formula. Put (d=q_0q_1q_2). Let

- (C=C_{q_1q_2}) be the indefinite quaternion algebra ramified exactly at (q_1,q_2);
- (H=D_{q_0}) be the definite quaternion algebra ramified exactly at (q_0,\infty);
- (B_S) be the definite quaternion algebra ramified exactly at (q_0,q_1,q_2,\infty).

The local Brauer invariants give
\[
[C]+[B_S]=[H]\quad\text{in }\operatorname{Br}(\mathbf Q),
\]
hence
\[
\boxed{C\otimes_{\mathbf Q}B_S\simeq M_2(H).}
\tag{1}
\]
At (q_1,q_2), the two division invariants on the left cancel; at (q_0) and (\infty), the invariant is that of (H). This explains why (B_S) is a centralizer algebra, not the endomorphism algebra of a supersingular elliptic curve.

## 2. Integral realization by Molina's rank-eight theorem

The rational identity (1) is not by itself an integral-order theorem. The missing integral step is supplied by the actual hypotheses and conclusion of Molina, *Ribet bimodules and the specialization of Heegner points*, §§3.1–3.2.

Choose an Eichler order (\mathcal O\subset C) of level (N=389), and a maximal order (\mathcal S\subset H). In Molina's notation,
\[
D_C=q_1q_2,\qquad D_H=q_0,\qquad
\Sigma=\{p:p\mid D_C\text{ and }p\mid D_H\}=\varnothing.
\]
For a rank-eight ((\mathcal O,\mathcal S))-bimodule (M), the centralizer
\[
\Lambda_M=\operatorname{End}^{\mathcal O}_{\mathcal S}(M)
\]
is an Eichler order in the quaternion algebra of reduced discriminant
\[
D'_M=\prod_{p\mid D_CD_H,\ p\notin\Sigma}p=q_0q_1q_2=d.
\]
Its level is (N N'_M=389), because (N'_M=1) when (\Sigma=\varnothing). Molina's Theorem 3.7 says that the map (M\mapsto\Lambda_M) gives a bijection from isomorphism classes of admissible rank-eight bimodules to oriented Eichler-order classes of discriminant (d) and level (389). Since there are no common ramified primes, admissibility and the local-type conditions are vacuous.

Therefore, for the particular oriented Eichler order (R_S) appearing in Monroe's formula, there exists such an (M) with
\[
\boxed{\Lambda_M\simeq R_S
\quad\text{as an oriented Eichler order.}}
\tag{2}
\]
The level-(389) orientation is part of the isomorphism class in Molina's theorem; it is not being inferred from the rational algebra identity.

Because (M\) is free of rank two as a right (\mathcal S\)-module, write (M\simeq\mathcal S^2). Let \(\widetilde E_{q_0}\) be supersingular with \(\operatorname{End}(\widetilde E_{q_0})=\mathcal S\), and set \(\widetilde A_{q_0}=\widetilde E_{q_0}^{\\,2}\). The left \(\mathcal O\)-action gives optimal QM on this superspecial abelian surface, and Molina's identity (3.5) identifies its \(\mathcal O\)-linear endomorphism ring with \(\Lambda_M\). Thus
\[
\boxed{
\operatorname{End}(\widetilde A_{q_0},\iota_C)
=\operatorname{End}_{\mathcal S}^{\mathcal O}(M)
\simeq R_S.
}
\tag{3}
\]
This proves the integral centralizer realization for each distinguished prime (q_0\in S). The construction is one-prime-at-a-time: for different choices of (q_0), the superspecial surface is in a different residue characteristic, while the oriented order (R_S) is the same.

**Precise source:** Molina, Theorem 3.7 and its proof, especially the formula for (D'_M), the centralizer identification (3.5), and the passage from a maximal QM order plus a (\Gamma_0(N))-structure to an oriented Eichler order of level (N). See also Theorem 4.3 for specialization of CM embeddings when (q_0) is inert or ramified in (K), prime to the CM conductor and to (389).

## 3. Moduli interpretation of an element of (R_S)

Fix the optimal embedding \(\iota_K:\mathcal O_K\hookrightarrow R_S\) occurring in Monroe's Heegner data. In the superspecial realization (3), it is an additional CM action commuting with the \(\mathcal O\)-action.

For any nonzero \(\gamma\in R_S\), define
\[
I_\gamma=R_S\gamma,\qquad
R_{S,\gamma}=\{x\in B_S:I_\gamma x\subseteq I_\gamma\}
=\gamma^{-1}R_S\gamma,
\]
and
\[
\iota_{K,\gamma}(a)=\gamma^{-1}\iota_K(a)\gamma.
\]
Since \(B_S\) is a division algebra, \(\gamma\ne0\) is invertible in \(B_S\); hence \(I_\gamma\) is a projective left ideal. Conjugation preserves optimality:
\[
\iota_{K,\gamma}(K)\cap R_{S,\gamma}
=\gamma^{-1}\bigl(\iota_K(K)\cap R_S\bigr)\gamma
=\iota_{K,\gamma}(\mathcal O_K).
\]
Transport the local orientations through the local generators of (I_\gamma), exactly as in Molina's definition of the right order of an oriented Eichler ideal.

Consequently
\[
P=(R_S,\iota_K),\qquad
P_\gamma=(R_{S,\gamma},\iota_{K,\gamma})
\]
are two CM points in the definite Shimura set of discriminant (d) and level (389), and (I_\gamma) is the Hecke/ideal correspondence joining them. In the superspecial realization, \(\gamma\) is an \(\mathcal O\)-linear isogeny of \(\widetilde A_{q_0}\); the intertwining identity is
\[
\iota_K(a)\gamma=\gamma\iota_{K,\gamma}(a).
\]
Thus an element of (R_S) is realized as an **isogeny-decorated pair of CM points**, not merely as a lattice vector. Keeping the isogeny/ideal as part of the datum is important: the bare pair of conjugacy classes need not remember a chosen generator.

This supplies the moduli interpretation that Monroe lists as open in the final paragraph of §18.5 / item 14 of §21. It is the three-prime analogue of Gross's one-prime description, using a superspecial abelian surface and a complementary indefinite quaternion action rather than a supersingular elliptic curve with endomorphism algebra (B_S).

## 4. What this proves about the three-prime coefficients

The algebraic construction realizes the same (R_S) and its elements geometrically. The numerical coefficient itself is already proved by Monroe's counting theorem and the Leibniz rule: for three vanishing local factors,
\[
\left.\frac{d^3}{ds^3}\prod_{q\in S}\sigma_q(s)\right|_{s=0}
=3!\prod_{q\in S}\sigma'_q(0)
=6\prod_{q\in S}\ell_q.
\]
For inert (q\ne11), \(\ell_q=2m_q\log q\), with \(m_q=(v_q(n)+1)/2\); at the ramified prime (11), use Monroe's separate normalization. This product is a derivative identity, not an ordinary intersection of vertical cycles in distinct fibres and not the norm of a tensor product of determinant lines.

## 5. The single remaining global comparison

The moduli-interpretation item is now supplied by (2)–(3) and the ideal correspondence above. It does **not** prove Monroe's full Question 17.5. His §11.3 explains why the naive products of derived Heegner divisors and higher-Chow regulators do not produce the central leading term: the expected central regulator is the Beilinson–Bloch height regulator of the Mordell–Weil motive itself. For (E/K), that is the determinant of the Néron–Tate pairing on
\[
M=E(K)_{\mathrm{free}},\qquad \operatorname{rank}M=3.
\]

The exact target is the determinant pairing
\[
h_{\mathrm{NT}}^{\det}:
\det M\times\det M\longrightarrow\mathbf R,
\qquad
(P_1\wedge P_2\wedge P_3,Q_1\wedge Q_2\wedge Q_3)
\longmapsto
\det\bigl(\langle P_i,Q_j\rangle_{\mathrm{NT}}\bigr).
\]
The missing theorem is a canonical, (L)-function-independent arithmetic comparison from the global Heegner-pair kernel (finite Gross terms plus the archimedean (g_2)-Green term) to this determinant pairing, compatible with the integral (f\otimes f) projector. It must prove the equality; defining the target by the Néron–Tate pairing does not prove that the kernel maps to it.

The local data required by Question 17.5 are more specific than the three-prime count alone: indefinite pairs carry the (g_2)-Green term with weights (4m_q^2-1) and ((v_q-v_{\bar q})^2), while definite triples carry products of three Gross lengths.

There is also a precise obstruction to the obvious transfer. The complementary indefinite algebra (C_{q_1q_2}) is ramified at (q_1,q_2), whereas (E) has good reduction there and (pi_{f,q_i}) is unramified. Its local Jacquet--Langlands transfer is therefore not (pi_{f,q_i}). The centralizer construction cannot be projected to (f) by ordinary Jacquet--Langlands on this auxiliary Shimura curve. The global comparison must use a different derived theta/relative-trace or motivic correspondence from the isogeny-decorated CM-pair groupoid to the split modular (f\otimes f) component. No such correspondence has been constructed here.

For the basis (P_1,P_2,S), the already-fixed normalization is
\[
\det H_K^{\mathrm{BSD}}
=8\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\]
If the integral transfer gives \(1600\Xi_E\in\mathbf Z\), the rigorous interval
\[
0.9999230069151<\Xi_E<1.0000761857286
\]
forces \(1600\Xi_E=1600\), hence \(\Xi_E=1\). The transfer and the arithmetic comparison are not consequences of the centralizer theorem.

## 6. The exact algebraic target: a trilinear determinant form on divided squares

Let (M=E(K)_{\mathrm{free}}), a free module of rank three. The determinant of the Néron--Tate pairing is not naturally a trilinear form on (M); it is naturally a trilinear form on the divided-square module (\Gamma^2 M).

The divided-power map satisfies
\[
\gamma_2(nP)=n^2\gamma_2(P).
\]
There is a canonical symmetric trilinear map
\[
\delta_M:(\Gamma^2M)^{\otimes3}\longrightarrow(\det M)^{\otimes2}
\]
characterized on pure divided squares by
\[
\delta_M\bigl(\gamma_2(P)\otimes\gamma_2(Q)\otimes\gamma_2(R)\bigr)
=(P\wedge Q\wedge R)^{\otimes2}.
\]
It is well-defined because the right-hand side is homogeneous of degree two in each of (P,Q,R), and the square removes the sign from permutations.

The Néron--Tate pairing induces a linear functional
\[
\lambda_{\mathrm{NT}}:(\det M)^{\otimes2}\longrightarrow\mathbf R,
\qquad
\lambda_{\mathrm{NT}}\bigl((P_1\wedge P_2\wedge P_3)^{\otimes2}\bigr)
=\det\bigl(\langle P_i,P_j\rangle_{\mathrm{NT}}\bigr).
\]
Consequently
\[
\boxed{
\mathfrak D_{\mathrm{NT}}
:=\lambda_{\mathrm{NT}}\circ\delta_M:
(\Gamma^2M)^{\otimes3}\longrightarrow\mathbf R
}
\tag{4}
\]
is the canonical determinant trilinear form. For the basis (P_1,P_2,S),
\[
\mathfrak D_{\mathrm{NT}}
\bigl(\gamma_2(P_1),\gamma_2(P_2),\gamma_2(S)\bigr)
=\det H_K^{\mathrm{BSD}}
=8\operatorname{Reg}_{\mathbf Q}(E)\widehat h_{E^{-11}}(Q_D).
\]

This is the right target for the Heegner kernel. The sought arithmetic object should be a symmetric trilinear functional
\[
\mathfrak G^{(3)}_{\mathrm{Heeg}}:(\Gamma^2M)^{\otimes3}\to\mathbf R
\]
constructed from the isogeny-decorated CM-pair groupoid, not from (L)-values. Its local terms are precisely the indefinite (g_2)-terms with the weights (4m_q^2-1) and ((v_q-v_{\bar q})^2), and the definite triple terms (6\prod_{q\in S}\ell_q). The global comparison is the single identity
\[
\boxed{\mathfrak G^{(3)}_{\mathrm{Heeg}}=\mathfrak D_{\mathrm{NT}}.}
\tag{5}
\]
This formulation explains both the cubic logarithmic terms and the quadratic scaling in each Mordell--Weil input. It also avoids confusing the new trilinear operation with ordinary local Néron--Tate height matrices.

## 7. Why ordinary Gross--Keating intersection is not enough

The arithmetic threefold (\mathcal X=X_0(389)\times X_0(389)) and the Gross--Keating formula are a close geometric analogue: triple Hecke correspondences have arithmetic degree
\[
\sum_p a_p\log p.
\]
That is a standard arithmetic intersection, linear in the logarithms of the residue characteristics. Monroe's definite |S|=3 term instead contains
\[
6\prod_{q\in S}\ell_q,
\]
which, for three distinct primes, is cubic in the logarithms (\log q). Thus the ordinary Gross--Keating triple intersection cannot by itself be the required pairing. It can inform the construction of the indefinite/special-cycle part, but the definite triple contribution requires an iterated or multivariate arithmetic degree whose output multiplies the three local degrees. The same higher-order structure must carry the archimedean (g_2)-Green term.

The product of logarithms is not an objection to the determinant target itself: expanding a (3\times3) determinant gives
\[
\det H=\sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)
\prod_{i=1}^3 h(P_i,P_{\sigma(i)}),
\]
so the determinant is an external product of three bilinear height values. Products of local logarithms can therefore occur after expanding three height factors. What fails is identifying the Monroe term with one ordinary local height entry or with one ordinary arithmetic intersection number. The needed reciprocity must reorganize the cubic Gross expansion into the determinant of three global heights.

This is the precise new theorem to prove: construct that multivariate arithmetic theta/height functional on (\Gamma^2M), using the CM-pair moduli realization in §§2–3, and prove (5). The integral (f\otimes f) transfer then puts the normalized coefficient in (\frac1{1600}\mathbf Z); the already established interval forces it to be (1). No ordinary triple intersection, local height matrix, or tensor-product norm supplies this missing operation.

## References

- S. Molina, *Ribet bimodules and the specialization of Heegner points*, §§2.1, 3.1–3.2, Theorems 3.5, 3.7, 4.3: [PDF](https://upcommons.upc.edu/server/api/core/bitstreams/cbd09118-d1a8-4b5a-84b0-31d4d86e506e/content).
- S. M. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p = 5*, version 15, §§17.2, 18.4–18.5, 11.3: [version 15](https://www.academia.edu/182814262/Explicit_Kolyvagin_classes_and_the_anticyclotomic_Selmer_module_of_the_rank_two_curve_389a1_at_p_5).
