# BSD 389a1 — 2026-12-07 : quadratic biextension and the determinant on divided squares

## 1. A scaling test rules out the naive Deligne triple

Let M be the rank-three Mordell–Weil lattice and h a symmetric bilinear height form. Its Gram determinant
\[
G_h(P_1,P_2,P_3)=\det(h(P_i,P_j))_{1\leq i,j\leq3}
\]
has degree two in each P_i separately. In particular,
\[
G_h(nP_1,P_2,P_3)=n^2G_h(P_1,P_2,P_3).
\]

A Deligne pairing of three line bundles obtained from homomorphisms P_i -> L_{P_i} in a Picard group is additive in each input. Its value scales by n, not n^2, when P_i is replaced by nP_i. Therefore an ordinary trilinear Deligne pairing of three line bundles attached additively to the three Mordell–Weil generators cannot directly equal the rank-three regulator determinant. This rules out the naive version of the previous Deligne-pairing proposal.

## 2. The correct algebraic input is the divided square

For a free rank-three lattice M, let Gamma^2(M) denote its second divided-power module, with universal quadratic map
\[
\gamma_2:M\longrightarrow\Gamma^2(M),\qquad
\gamma_2(nP)=n^2\gamma_2(P).
\]
The determinant polynomial is separately quadratic in P_1,P_2,P_3. Hence it factors uniquely through a trilinear map
\[
\widetilde G_h:
\Gamma^2(M)^{\otimes3}\longrightarrow\mathbb Z
\]
after choosing a basis of det(M), or invariantly through the determinant line.

More canonically, there is a universal trilinear map
\[
\mathfrak d_M:\Gamma^2(M)^{\otimes3}
\longrightarrow (\det M)^{\otimes2}
\]
characterized on pure divided squares by
\[
\mathfrak d_M(\gamma_2(P_1)\otimes\gamma_2(P_2)\otimes\gamma_2(P_3))
=(P_1\wedge P_2\wedge P_3)^{\otimes2}.
\]
The determinant tensor of h lies in ((det M)^vee)^{tensor 2}; pairing it with this universal wedge-square gives exactly
\[
\det(h(P_i,P_j)).
\]
This is the integral, basis-covariant form of the regulator determinant. Divided powers, rather than an unqualified symmetric square, keep the quadratic scaling integral without silently introducing factors of 2.

## 3. Poincaré biextension supplies the quadratic height, not the triple comparison

Let lambda:E -> E^vee be the principal polarization and P the rigidified Poincaré biextension on E x E^vee. Pulling P back along (id,lambda):E -> E x E^vee gives the diagonal quadratic line. Its canonical metric yields the canonical quadratic height (with the convention-dependent factor fixed by the BSD normalization); polarization recovers the Néron–Tate bilinear form. The Poincaré height pairing is biadditive, as in the standard height-pairing construction.

Thus the appropriate architecture is:
- Poincaré biextension / its diagonal cubical structure: quadratic height data on M;
- divided-square determinant: canonical trilinear target on Gamma^2(M);
- a new global arithmetic/derived pairing on Gamma^2(M)^{tensor 3}: the missing comparison with Monroe's third-order kernel.

## 4. Local comparison in the correct degree

For each place v, let H_v be the local symmetric bilinear height form on M. The determinant tensor of H=sum_v H_v expands by mixed polarization:
\[
\det(H)=\sum_{v_1,v_2,v_3}
\operatorname{MD}(H_{v_1},H_{v_2},H_{v_3}),
\]
where
\[
\operatorname{MD}(A,B,C)=\frac16[t_1t_2t_3]\det(t_1A+t_2B+t_3C).
\]
For three distinct auxiliary places, the six orderings contribute 6 MD. Monroe's 6 product ell_q coefficient must therefore be realized by this mixed determinant tensor on the same integral Mordell–Weil lattice, not by three scalar Gross lengths alone.

The required local theorem is a tensor-valued comparison from the Gross–Ribet specializations to H_q (or directly to their mixed determinant tensor), compatible with the diagonal Poincaré quadratic structure and the divided-square lattice.

## 5. Status: corrected target, not a proof

This closes a structural defect in the naive Deligne-pairing proposal: a trilinear pairing on three additive Picard classes has the wrong scaling law. The correct target has quadratic inputs Gamma^2(M), matching the degree of the regulator determinant exactly.

It does not yet construct the global arithmetic pairing on Gamma^2(M)^{tensor 3}, nor prove its finite Gross–Ribet and archimedean g_2 comparisons. Those are still the single global reciprocity theorem required for BSD. No BSD closure is claimed.


## 6. Explicit rank-three Gram formula

Write q(P)=h(P,P), q_i=q(P_i), and
\[
b_{ij}=h(P_i,P_j)
=\frac{q(P_i+P_j)-q(P_i)-q(P_j)}2.
\]
Then
\[
\boxed{
\det(h(P_i,P_j))
=q_1q_2q_3+2b_{12}b_{13}b_{23}
-q_1b_{23}^2-q_2b_{13}^2-q_3b_{12}^2.
}
\]
Thus the full rank-three regulator is determined by the diagonal quadratic height function and its polarization. If q=\sum_v q_v is decomposed into local quadratic height functions, each local bilinear form H_v is recovered by polarization, and the mixed determinant expansion is forced algebraically.

This gives a concrete test for any proposed Monroe class: its diagonal evaluations and their polarizations on the actual Mordell–Weil lattice must reproduce this Gram determinant, with the established BSD normalization. A scalar equality for a single auxiliary triple is not enough; the equality must hold as a tensor-valued identity on the divided-square lattice.
