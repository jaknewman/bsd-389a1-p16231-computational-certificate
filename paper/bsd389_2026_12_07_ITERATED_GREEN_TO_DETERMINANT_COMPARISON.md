# BSD 389a1 — 7 December 2026: the arithmetic comparison as a vector-valued Green/Bockstein lift

**Scope.** This note replaces the speculative self-product elliptic-polylog route as the primary archimedean model. It isolates the exact scalar local data already present in Monroe's third-order kernel and the precise vector-valued lift required for a Néron–Tate determinant. It does not claim the global comparison is proved.

## 1. The archimedean term is an exact iterated Green kernel

Write
\[
u=\sinh^2(d/2),\qquad G_0=\log(1+1/u),\qquad
w(G)=\frac1{e^G-1},
\]
and
\[
\ell_u(G)=\log\frac{w(G)}{w(G_0-G)}.
\]
The Green-coordinate convolution identity (Monroe, Theorem 18.6) is
\[
\Gamma(1+s)\Gamma(1-s)g(u,s)
=\int_0^{G_0}e^{s\ell_u(G)}\,dG.
\]
Since \(\ell_u(G_0-G)=-\ell_u(G)\), the right side is even in \(s\). Expanding
\(\Gamma(1+s)\Gamma(1-s)=1+\zeta(2)s^2+O(s^4)\) gives the exact identity
\[
\boxed{\quad
g_2(u)=\frac12\int_0^{G_0}\ell_u(G)^2\,dG-\zeta(2)G_0.
\quad}
\]
Equivalently, with
\[
\Delta_u=\frac{d}{du}\left(u(u+1)\frac{d}{du}\right),
\]
the normalized boundary-value problem is
\[
\Delta_u g_0=0,\qquad
\Delta_u g_2=\frac{g_0}{u},\qquad
g_0=\log(1+1/u).
\]
Thus the archimedean datum required by the comparison is canonically an **iterated Green operator**. It is not necessary to identify it with an elliptic polylogarithm on the fibre of \(E\). Such an identification may exist in a larger motivic realization, but it is not supplied by the diagonal or by Levin's general construction.

## 2. The finite terms are the other jets of the same scalar local family

For an indefinite pair \(\gamma\), Monroe's third-order term is
\[
6g_2(u_\gamma)+
3\bigl(\gamma_E^2+\zeta(2)+\lambda(\gamma)\bigr)g_0(u_\gamma),
\]
where \(\lambda(\gamma)\) is the sum of the split, inert and ramified valuation-square terms.

For a definite pair, the terms are
\[
\begin{cases}
\ell_p\kappa_p+3\lambda'(\gamma)
+3\bigl(\gamma_E^2+\zeta(2)-6\operatorname{Li}_2(-\cot^2\theta_\gamma)\bigr),
& S=\{p\},\\[2mm]
6\displaystyle\prod_{q\in S}\ell_q,& |S|=3,\\
0,& |S|\ge5,
\end{cases}
\]
with \(\ell_q=2m_q\log q\) for inert \(q\), and
\(\ell_{11}=v_{11}(n)\log 11\). These are exact pairwise local terms once the counting identities of Theorems 18.2 and 18.4 are used. They define scalar third jets; they do not, by themselves, define a bilinear form on the rank-three Mordell–Weil lattice.

## 3. The determinant identity forces a vector-valued lift

Let
\[
M=E(K)_{\mathrm{free}},\qquad
H_{\mathrm{NT}}=\sum_v H_v\in\operatorname{Sym}^2(M^\vee_{\mathbb R})
\]
be the canonically normalized global height matrix, decomposed into local height matrices. For symmetric \(3\times3\) matrices define the mixed discriminant
\[
D_3(A,B,C)=\frac16[t_1t_2t_3]\det(t_1A+t_2B+t_3C).
\]
Then the exact polarization identity is
\[
\det(H_{\mathrm{NT}})
=\sum_{v_1,v_2,v_3}D_3(H_{v_1},H_{v_2},H_{v_3}).
\]
This includes repeated places and all terms involving the archimedean place. A formula containing only the distinct three-prime terms cannot equal the full determinant unless the \(|S|=1\), mixed and archimedean terms supply the remaining mixed discriminants.

In particular, suppose the three-prime local pieces were rank one:
\[
H_q=\ell_q\,u_qu_q^{\,t}.
\]
For three distinct primes \(q_1,q_2,q_3\), their contribution to \(6\det(H_{\mathrm{NT}})\) is
\[
6\ell_{q_1}\ell_{q_2}\ell_{q_3}
\det[u_{q_1},u_{q_2},u_{q_3}]^2.
\]
Monroe's per-pair term is \(6\ell_{q_1}\ell_{q_2}\ell_{q_3}\). Therefore the required integral lift must prove
\[
\boxed{\det[u_{q_1},u_{q_2},u_{q_3}]=\pm1}
\]
for every contributing triple, if the rank-one model is the correct one. This is not a cosmetic normalization: it is exactly the local unimodularity condition. If the local pieces are not rank one, the correct replacement is the corresponding mixed-discriminant identity, not an assumed rank-one decomposition.

The same lift must explain the \(\ell_p\kappa_p\), \(\lambda'(\gamma)\), and \(g_2\)-terms as the repeated-place and archimedean mixed discriminants of the *same* vector-valued local height family. Assigning these scalar terms independently would not prove the determinant identity.

## 4. The global target reduces integrally to rank two times rank one

The index-one decomposition
\[
M=\mathbb ZP_1\oplus\mathbb ZP_2\oplus\mathbb ZS
\]
is orthogonal for the absolute height, with the first block the rational curve \(E\) and the last line the quadratic twist \(E^{-11}\). In the standard BSD normalization over \(K\),
\[
H_K^{BSD}=2
\begin{pmatrix}
H_E&0\\0&\widehat h_{E^{-11}}(Q_D)
\end{pmatrix}.
\]
Consequently
\[
\boxed{\quad
6\det(H_K^{BSD})
=48\,\det(H_E)\,\widehat h_{E^{-11}}(Q_D).
\quad}
\]
This is an unconditional identity of arithmetic height lattices; it uses neither \(\Sha\) nor BSD. It gives the scalar which the proposed Heegner-pair construction must recover. It also shows why the self-product diagonal route is not forced: the determinant line already splits as the rank-two \(E/\mathbb Q\) determinant times the rank-one twist line.

## 5. The one missing comparison map

The remaining object is a canonical, integral, vector-valued lift of the scalar Heegner-pair data to
\[
\{H_{\gamma,v}\}_{\gamma,v}
\subset\operatorname{Sym}^2(M^\vee_{\mathbb Z}\otimes\mathbb Q)
\]
(or to a derived determinant-line object with the same mixed-discriminant realization), satisfying all of the following as one compatibility statement:

1. its sum over places is the actual Néron–Tate matrix on \(M\);
2. its archimedean component is the iterated Green kernel above, with the fixed cusp normalization;
3. its finite components have the Gross lengths and split-prime valuation weights in Propositions 17.1–17.2;
4. its mixed discriminants reproduce every per-pair term, including repeated-place and \(|S|=3\) terms;
5. the resulting determinant is integral and primitive in \(\det_{\mathbb Z}M\), independently of \(\Sha\).

This is the arithmetic comparison sought in Question 17.5. The scalar kernel and its local counting are already explicit; what is absent is the map from the scalar pair data to the rank-three determinant lattice. The full elliptic-polylogarithm proposal does not supply that map, and the bare diagonal is already excluded by the Künneth calculation.

**Status:** exact reduction and necessary local determinant condition established; the vector-valued lift and its compatibility theorem remain unproved. No BSD closure is claimed.


## 6. The finite local input is now available in the correct rank

He and Zhu, arXiv:2612.03101 (submitted 2 December 2026), prove a local arithmetic Siegel–Weil identity on the product of two Drinfeld Rapoport–Zink spaces. Their Theorem 1.2.1(ii) treats every non-degenerate rank-three lattice \(L\subset V\), and identifies the derived intersection of its three special divisors with the corresponding derived local density:
\[
\operatorname{Int}_{\mathcal N^2}^{\mathcal Z}(L)
=\partial\operatorname{Den}_{2,2}^{-,-}(L).
\]
This is the right local theorem for a rank-three leg; it is stronger than the rank-two local formula and is not merely a heuristic.

Its scope must nevertheless be kept exact. It is a theorem at one ramified local place, for a lattice actually embedded in that local special-homomorphism space. It does not construct a global object whose three distinct local factors at \(q_1,q_2,q_3\) are tensored together, and it does not identify their product with the global Mordell–Weil determinant. In particular it does not by itself settle the simultaneous multi-place \(B_S\) problem.

The useful consequence is structural: the finite leg of the desired construction should use the derived rank-three local intersection complexes supplied by He–Zhu, rather than trying to force the three-prime term into an ordinary split arithmetic special cycle. The missing global operation is a canonical **multi-place determinant gluing**
\[
\bigotimes_{q\in S}^{\mathbb L}\mathcal I_{q,\gamma}
\quad\longrightarrow\quad
\det_{\mathbb Z}M,
\]
compatible with the archimedean iterated Green complex and with the global Selmer/height determinant. Its Euler characteristic must reproduce \(6\prod_{q\in S}\ell_q\). This is the precise place where the local theorem stops and the global arithmetic comparison begins.
