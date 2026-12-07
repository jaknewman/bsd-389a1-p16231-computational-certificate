# BSD 389a1 — 7 December 2026: the diagonal adelic pair attached to a three-prime quaternionic element

**Purpose.** This note gives a candidate moduli interpretation for an element \(\gamma\in R_S\) when \(|S|=3\). It refines the one-prime Ribet construction without asserting a global supersingular elliptic curve with endomorphism algebra \(B_S\).

## 1. Local comparison of the quaternion algebras

Let \(S=\{q_1,q_2,q_3\}\), with each \(q\) inert in \(K=\mathbf Q(\sqrt{-11})\) or \(q=11\), and let
\[
B_S=K+Kj,\qquad j^2=-389\prod_{q\in S}q,\qquad ja=\bar a j.
\]
By Monroe's Theorem 18.4, \(B_S\) is ramified exactly at \(S\cup\{\infty\}\), and \(R_S\) is an Eichler order of level \(389\) with reduced discriminant \(389\prod_{q\in S}q\).

For each \(q\in S\), let \(B_q\) be the quaternion algebra ramified exactly at \(q\) and \(\infty\). Since the quaternion division algebra over \(\mathbf Q_q\) is unique,
\[
B_S\otimes\mathbf Q_q\simeq B_q\otimes\mathbf Q_q.
\tag{1.1}
\]
Moreover, \(R_S\otimes\mathbf Z_q\) is maximal because \(q\) divides the reduced discriminant of \(B_S\) to exponent one. Choose a local isomorphism
\[
\iota_q:B_S\otimes\mathbf Q_q\xrightarrow{\sim}B_q\otimes\mathbf Q_q
\]
carrying \(R_S\otimes\mathbf Z_q\) to the maximal order \(\mathcal O_q\) of \(B_q\). The choice is unique up to conjugacy by \(\mathcal O_q^\times\), which is the natural equivalence in the local moduli problem.

This is the precise local relation between the multi-prime order and the one-prime superspecial quaternion algebra.

## 2. A global element gives a diagonal tuple of local special homomorphisms

Write
\[
\gamma=\alpha+\beta j\in R_S,\qquad \alpha,\beta\in K.
\]
Its anti-commuting component is
\[
\gamma^-=\beta j,\qquad \gamma^-a=\bar a\,\gamma^-.
\]
For each \(q\in S\), define
\[
\phi_{q,\gamma}:=\iota_q(\gamma^-)
\in B_q\otimes\mathbf Q_q.
\tag{2.1}
\]
Under Deuring's identification \(B_q\simeq
\operatorname{End}^0(\widetilde E_q)\) for a supersingular elliptic curve in characteristic \(q\), this is a special quasi-endomorphism: it intertwines the CM embedding \(\iota_q(a)\) with its conjugate \(\iota_q(\bar a)\).

The one-prime Ribet bimodule \(\mathcal B_q\) realizes the corresponding superspecial abelian surface
\[
\widetilde A_q=\widetilde E_q\times\widetilde E_{I,q}
\]
with QM by \(O_0\). Its centralizer \(\operatorname{End}(\widetilde A_q,\widetilde i_q)\) is the level-\(389\) Eichler order in \(B_q\). The two optimal embeddings of \(\mathcal O_K\), related by conjugation, give the two local CM points; \(\phi_{q,\gamma}\) is the special quasi-isogeny between them. The level-\(389\) orientation must be matched to the local component of \(R_S\), as stated below.

Thus \(\gamma\) defines, at every \(q\in S\), a pair of supersingular CM configurations together with a special quasi-isogeny. The collection
\[
\mathfrak P_{S,\gamma}
=
\left(
(\widetilde E_q,\iota_q),
(\widetilde E_q,\bar\iota_q),
\phi_{q,\gamma}
\right)_{q\in S}
\tag{2.2}
\]
is a **pair of adelic CM configurations**. It is not a pair of points over one finite field. Its global coherence is the fact that every component is obtained from the same rational \(\gamma\in R_S\), via the localizations (1.1).

The one-prime Ribet bimodule \(\mathcal B_q\) supplies the superspecial level-\(389\) moduli object. To identify the action of \(\phi_{q,\gamma}\) with an actual correspondence on that level structure, the local optimal embedding and its orientation at \(389\) must be chosen compatibly. That compatibility is part of the global moduli construction, not automatic from the local algebra isomorphism. The global order \(R_S\) supplies the diagonal integrality condition. This is the natural candidate for the moduli interpretation of the \(|S|=3\) elements asked for in Monroe's open problem 14.

## 3. The local Gross lengths are exactly the first legs of the diagonal tuple

For an inert \(q\in S\), write \(b'=-11\beta\in\mathcal O_K\). In Monroe's notation the index is
\[
n=dN(b'),\qquad d=\prod_{q\in S}q.
\]
Because \(q\) is inert, \(v_q(N(b'))=2v_{\mathfrak q}(b')\). Hence
\[
v_q(n)=1+2v_{\mathfrak q}(b'),\qquad
m_q=\frac{v_q(n)+1}{2}=1+v_{\mathfrak q}(b').
\tag{3.1}
\]
The reduced norm of the local special homomorphism is
\[
\operatorname{Nrd}(\phi_{q,\gamma})
=389dN(\beta)
=\frac{389}{121}\,dN(b')
=\frac{389}{121}\,n.
\]
Since \(q\ne11,389\), the factor \(389/121\) is a \(q\)-adic unit, so
\[
v_q(\operatorname{Nrd}(\phi_{q,\gamma}))=v_q(n).
\]
Gross's lifting formula therefore gives the derived intersection length
\[
\operatorname{length}\mathcal D_{q,\gamma}^{(1)}
=\frac{v_q(\operatorname{Nrd}(\phi_{q,\gamma}))+1}{2}
=m_q.
\]
Its normalized first jet is
\[
\ell_{q,\gamma}=2m_q\log q.
\tag{3.2}
\]
At \(q=11\), use the separate corrected ramified factor
\[
\ell_{11,\gamma}=v_{11}(n)\log 11;
\]
one must not replace it by the inert formula.

Consequently, for \(S=\{q_1,q_2,q_3\}\), the external product of the three local derived intersections attached to the diagonal tuple (2.2) has scalar third-order coefficient
\[
3!\prod_{q\in S}\ell_{q,\gamma}.
\tag{3.3}
\]
This recovers the exact Leibniz coefficient in Monroe's Proposition 17.2. It also explains why the three-prime term is a product of three distinct one-place intersections, not a rank-three intersection at a single prime.

## 4. The adelic derived object

Let \(\mathcal D_{q,\gamma}^{(1)}\) denote the one-place Gross derived intersection complex at \(q\). The finite part attached to \(\gamma\) is
\[
\mathcal D_{S,\gamma}^{\mathrm{ad}}
:=
\bigotimes_{q\in S}^{\mathbf L}\mathcal D_{q,\gamma}^{(1)}.
\tag{4.1}
\]
The diagonal lattice \(R_S\) indexes the family of such complexes:
\[
\mathcal D_S^{\mathrm{ad}}
:=
\bigoplus_{\gamma\in R_S/\{\pm1\}}
\mathcal D_{S,\gamma}^{\mathrm{ad}},
\]
with norm/index grading as in Theorem 18.4. This is a candidate adelic derived moduli object. Its localizations are geometric; its common index \(\gamma\) is global.

The archimedean component must be kept separate by sector. For indefinite pairs in the split algebra, the relative hyperbolic distance gives the Green term \(g_2(u_\gamma)\). For definite pairs with \(|S|=1\), the compact real angle gives the term involving \(-6\operatorname{Li}_2(-\cot^2\theta_\gamma)\). For \(|S|=3\), Monroe's third-order coefficient is exactly the finite product (3.3), with no additional angular term in that per-pair coefficient. The real and finite components are still required to belong to one global arithmetic pairing, but their formulas are not to be conflated.

## 5. What this does and does not solve

**Constructed at the level of local algebra:** the local identifications (1.1), the diagonal local special homomorphisms (2.1), the adelic pair datum (2.2), the Gross lengths (3.1)–(3.2), and the external product (4.1) with coefficient (3.3).

**Not yet constructed:** a canonical global algebraic/derived moduli stack representing (2.2), a motivic class on the regular model of \(X_0(389)^2\) whose localization components are exactly these three local complexes, and the \(f\otimes f\) determinant comparison with the Selmer complex. In particular, the diagonal tuple is not yet a cycle class on \(X_0(389)^2\).

The exact next morphism is therefore a global descent map
\[
\Delta_{S,\gamma}:
C_{\mathrm{mot},f\otimes f}^{(3)}(\mathcal Y)
\longrightarrow
\mathcal D_{S,\gamma}^{\mathrm{ad}},
\qquad \mathcal Y\models X_0(389)^2,
\]
compatible with the real Green realization, the étale Kummer realization, and the determinant of \(E(K)_{\mathrm{free}}\). Establishing this map—not finding another local length—is the remaining arithmetic problem.

**Status:** this is a precise candidate moduli interpretation for the three-prime terms and a concrete global-to-local diagram. It is not yet a proof of Question 17.5 or BSD.
