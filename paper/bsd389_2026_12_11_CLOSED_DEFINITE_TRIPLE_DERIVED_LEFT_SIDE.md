# BSD 389a1 — closing the left-hand derived determinant for the definite three-prime pair

Date: 2026-12-11

## Scope

This note closes the left-hand derived determinant for the explicit definite pair
\[
S=\{7,13,19\},\quad d=n=1729,\quad m=61154,
\]
\[
a'=10+\omega,\quad b'=1,\quad
\gamma=-\frac{a'+b'j}{\sqrt{-11}}.
\]
It does not address the Poincaré/Selmer comparison.

The correct object is a **three-place derived determinant**, not the ordinary determinant of a tensor product over \(\mathbb Z\) of torsion modules supported at distinct primes. The three local derived legs are linked by one integral Ribet bimodule.

## 1. One global integral moduli carrier

Put
\[
D_0=29\cdot7\cdot13\cdot19=50141.
\]
Let \(B_0\) be the indefinite quaternion algebra of discriminant \(D_0\), let \(B_{29}\) be the definite quaternion algebra ramified at \(29,\infty\), and let \(\mathcal O_0\) be an Eichler order of level \(389\) in \(B_0\). Let \(\mathcal S_{29}\) be a maximal order in \(B_{29}\).

The common ramification set is \(\Sigma=\{29\}\). Choose the admissible rank-eight Ribet–Molina bimodule
\[
\mathcal B_S
\]
of local type \((2,0)\) at 29. Molina's Theorem 3.7 gives
\[
\operatorname{End}^{\mathcal O_0}_{\mathcal S_{29}}(\mathcal B_S)
\simeq R_S,
\]
as oriented Eichler orders of discriminant
\[
D_0\cdot29/29=1729
\]
and level 389. The level is unchanged because type \((2,0)\), rather than \((1,1)\), is chosen at the common ramified prime.

This is an integral construction, not just the Brauer-class identity. See Molina, Theorem 3.7.

## 2. The element \(\gamma\) is an isogeny-decorated CM pair

Fix the optimal embedding
\[
\iota_K:\mathcal O_K\hookrightarrow R_S.
\]
For the displayed nonzero \(\gamma\in R_S\), put
\[
I_\gamma=R_S\gamma,\qquad
R_{S,\gamma}=\gamma^{-1}R_S\gamma,
\qquad
\iota_{K,\gamma}(a)=\gamma^{-1}\iota_K(a)\gamma.
\]
Since \(B_S\) is definite, it is a division algebra and \(\gamma\ne0\) is invertible. Hence \(I_\gamma\) is a locally free rank-one ideal with right order \(R_{S,\gamma}\), and conjugation preserves optimality.

Let \(J_\gamma=I_\gamma^{-1}\). Molina's Theorem 4.6 gives the ideal-twisted bimodule
\[
\mathcal B_{S,\gamma}
=J_\gamma\otimes_{R_S}\mathcal B_S,
\qquad
\operatorname{End}^{\mathcal O_0}_{\mathcal S_{29}}
(\mathcal B_{S,\gamma})
\simeq R_{S,\gamma}.
\]
Thus
\[
(\mathcal B_S,\iota_K)
\xleftarrow{\ I_\gamma\ }
(\mathcal B_{S,\gamma},\iota_{K,\gamma})
\]
is an integral isogeny-decorated pair of CM objects. The ideal is part of the arrow; the bare pair of conjugacy classes would not remember the chosen generator.

Moreover 29 is inert in \(K\), and 29 divides \(D_0\). Molina's Theorem 1.1(1)(iii) identifies the CM points on \(X_0(D_0,389)\) with two copies of the CM set for the definite algebra of discriminant \(D_0/29=1729\), level 389. The chosen local type \((2,0)\) fixes one of these two branches. Therefore the two CM objects above are genuine specializations of a pair of Heegner points on the same global Shimura curve.

This supplies the three-prime moduli interpretation absent from Monroe's original version 15, §18.5.

## 3. The three local Gross derived complexes

Each \(q\in S\) is inert in \(K\) and divides \(D_0\). Complete the integral Shimura curve at the intersection of the two Heegner sections attached to the CM pair above. In a regular local chart of the corresponding Drinfeld formal model, write
\[
R_q=\breve{\mathbb Z}_q[[t]],\qquad
Z_{q,0}=(t),\qquad
Z_{q,\gamma}=(t-f_q(t)).
\]
Gross's local deformation calculation gives
\[
v_q(f_q(0))=m_q,
\qquad
m_q=\frac{v_q(n)+1}{2}.
\]
Here \(v_q(n)=1\), so \(m_q=1\) for all three primes.

Define the perfect derived intersection
\[
G_{q,\gamma}
=R/(t)\otimes_R^{\mathbb L}R/(t-f_q(t)).
\]
After restricting to the first section, its two-term Koszul representative is
\[
G_{q,\gamma}\simeq
[\,\breve{\mathbb Z}_q
\xrightarrow{\ u_q q^{m_q}\ }
\breve{\mathbb Z}_q\,]
\]
in degrees 0 and 1, with \(u_q\in\breve{\mathbb Z}_q^\times\). Thus
\[
H^1(G_{q,\gamma})\simeq
\breve{\mathbb Z}_q/q^{m_q},
\qquad
\operatorname{length}H^1(G_{q,\gamma})=m_q=1.
\]

The local factor in Monroe's differentiated kernel is
\[
\ell_q=2m_q\log q.
\]
The factor 2 is the symmetric normalization of the local Euler factor; it is not an extra intersection length.

## 4. Why the global Ribet bimodule gives exactly two copies locally

At each \(q\in S\):
- \(B_{0,q}\) is the quaternion division algebra;
- \(B_{S,q}\) is the same quaternion division algebra;
- \(B_{29,q}\simeq M_2(\mathbb Q_q)\), since 29 is the only finite ramified prime of \(B_{29}\).

Consequently
\[
B_{0,q}\otimes B_{S,q}^{\mathrm{op}}
\simeq M_4(\mathbb Q_q).
\]
Its simple module has dimension 4 over \(\mathbb Q_q\). The rank-eight bimodule \(\mathcal B_S\) is free of rank two as a right \(\mathcal S_{29,q}\)-module. Since
\[
\mathcal S_{29,q}\simeq M_2(\mathbb Z_q),
\]
integral Morita theory gives
\[
\mathcal B_{S,q}\simeq U_q\otimes_{\mathbb Z_q}\mathbb Z_q^2,
\qquad U_q=e_{11}\mathcal B_{S,q},
\]
with \(U_q\) a rank-four integral lattice. The left \(\mathcal O_{0,q}\)-action and the commuting \(R_{S,q}\)-action act on \(U_q\); over \(\mathbb Q_q\), it is the simple module for
\(B_{0,q}\otimes B_{S,q}^{\mathrm{op}}\simeq M_4(\mathbb Q_q)\).
Thus the two copies are an **integral** consequence of the split auxiliary matrix order at 29, not an inference from rational dimension alone.

The local derived complex carried by the rank-eight bimodule is consequently
\[
C^{\mathrm{quat,der}}_{q,\gamma}
=G_{q,\gamma}\otimes_{\breve{\mathbb Z}_q}W_q
\simeq G_{q,\gamma}^{\oplus2}.
\]
Its only cohomology is
\[
H^1(C^{\mathrm{quat,der}}_{q,\gamma})
\simeq (\breve{\mathbb Z}_q/q)^{\oplus2},
\]
and its determinant lattice is
\[
\det C^{\mathrm{quat,der}}_{q,\gamma}
=q^2\breve{\mathbb Z}_q.
\]
The two copies are forced by the rank-two multiplicity space of the same global Ribet bimodule.

## 5. Exact comparison with the integral relative-trace complex

The saturated relative-trace complex is
\[
K_\gamma^{\mathrm{lin}}
=[L^\sharp\xrightarrow{\Phi_\gamma}\mathfrak{sl}_2(\mathbb Z)]
\]
in degrees 0 and 1. In the fixed integral bases its matrix is
\[
N=
\begin{pmatrix}
-61154&1284121&1223080\\
305657&-16508190&-16201855\\
122308&-1223080&-1100998
\end{pmatrix}.
\]
Its Smith form is
\[
\operatorname{diag}(1,672581,152003306).
\]
For each \(q\in\{7,13,19\}\), the local Smith exponents are
\[
(0,1,1).
\]
Equivalently, the local complex splits as one contractible unit summand and
\[
[\,\mathbb Z_q^2\xrightarrow{q I_2}\mathbb Z_q^2\,].
\]
This is exactly the local form of \(G_{q,\gamma}\otimes W_q\). The fixed integral relative-trace transfer identifies the obstruction module with the rank-two Morita multiplicity module modulo \(q\); equivalently, after the local Smith changes of basis, the unit summand contracts and the remaining two-term complex is the two-copy Gross complex. Hence, after the cohomological shift matching the Koszul convention,
\[
\boxed{
K_\gamma^{\mathrm{lin}}\otimes\breve{\mathbb Z}_q
\simeq
C^{\mathrm{quat,der}}_{q,\gamma}[-1]
}
\]
in the local derived category. In particular the determinant-line identification is canonical up to a local unit, and the integral determinant lattice is exactly the same.

For an arithmetic check, the gcd of the entries of \(N\) is 1, the gcd of its \(2\times2\) minors is
\[
672581=7\cdot13\cdot19\cdot389,
\]
and
\[
\det N
=2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2.
\]
Thus the valuation pair at each \(q\in S\) is indeed \((1,2)\) for the gcd of the minors and determinant, giving Smith exponents \((0,1,1)\).

## 6. The correct three-place derived determinant

The three local complexes are not tensorized over \(\mathbb Z\): tensoring finite modules supported at distinct primes would erase them. Instead the global object is the multi-local determinant carried by the single integral CM-pair groupoid:
\[
\boxed{
\mathscr D^{(3)}_\gamma
=
\left(
\det C^{\mathrm{quat,der}}_{7,\gamma},
\det C^{\mathrm{quat,der}}_{13,\gamma},
\det C^{\mathrm{quat,der}}_{19,\gamma}
\right).
}
\]
It lives in the product of the three local determinant Picard groupoids. Its normalized symmetric third-degree functional is
\[
\operatorname{Deg}^{(3)}(\mathscr D^{(3)}_\gamma)
=
3!\prod_{q\in S}
\left(2\,\operatorname{length}H^1(G_{q,\gamma})\log q\right).
\]
Since all three lengths are 1,
\[
\boxed{
\operatorname{Deg}^{(3)}(\mathscr D^{(3)}_\gamma)
=6(2\log7)(2\log13)(2\log19)
=48\log7\log13\log19.
}
\]
This is exactly Monroe's definite \(|S|=3\) coefficient. No archimedean \(g_2\)-term occurs in this definite-triple sector; \(g_2\) belongs to the separate indefinite-pair sector.

The global relative-trace determinant lattice remains
\[
2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2\,\mathbb Z.
\]
Its three \(S\)-adic factors are precisely the determinants above; the remaining factors \(2,113,389^2\) are the other integral support of the same global transfer lattice.

## 7. Closure statement

For the displayed definite three-prime pair, the left-hand derived determinant is now constructed:
1. one global integral Ribet bimodule realizes the oriented Eichler order;
2. \(\gamma\) defines an integral ideal isogeny and a pair of CM objects;
3. the three local Gross intersections are defined on the corresponding Drinfeld formal models;
4. the rank-two local Morita multiplicity gives the two copies required by the integral relative-trace complex;
5. the local derived complexes and relative-trace complexes are quasi-isomorphic after the canonical Morita identification;
6. their determinant lattices agree at all three primes;
7. the symmetric third-degree functional is exactly \(48\log7\log13\log19\).

This closes the **left-hand derived determinant for this definite \(|S|=3\) summand**. It makes no claim about the separate indefinite-pair summands or the later Poincaré/Selmer comparison.

## References

- S. Molina, *Ribet bimodules and the specialization of Heegner points*, Theorems 1.1(1)(iii), 3.7 and 4.6.
- S. M. Monroe, v15 (3 Dec 2026), §§17.2 and 18.4–18.5: \(\ell_q=2m_q\log q\), the \(|S|=3\) coefficient \(6\prod\ell_q\), and the original statement that a moduli interpretation for the three-prime Eichler order was missing.
