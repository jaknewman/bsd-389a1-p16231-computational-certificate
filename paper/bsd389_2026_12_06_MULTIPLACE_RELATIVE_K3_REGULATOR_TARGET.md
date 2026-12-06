# BSD 389a1 — the required multi-place motivic lift: relative K3 / higher Chow target

**Date:** 2026-12-06  
**Scope:** isolate the arithmetic object that can survive the three-prime Clifford obstruction. This is a construction target, not a claim that the class or comparison theorem has already been proved.

## 1. Why ordinary arithmetic special cycles cannot close the three-prime case

For each quaternionic pair \(\gamma=\alpha+\beta j\), the rank-three lattice
\[
L_\gamma=\langle\gamma,\gamma a,a\gamma\rangle,\qquad a=\sqrt{-11},
\]
has Gram matrix
\[
T_\gamma=
\begin{pmatrix}
m&0&0\\0&11m&11A\\0&11A&11m
\end{pmatrix},
\quad
m=N(\alpha)+389dN(\beta),\quad A=N(\alpha)-389dN(\beta),
\]
and
\[
C^+(L_\gamma)\simeq B_S=(-11,-389d).
\]
For \(\alpha\beta\ne0\), \(T_\gamma\) is positive definite. The finite obstruction set for the standard split quadratic space on \(\mathrm{Ell}\times\mathrm{Ell}\) is the finite ramification set \(S\).

Chen–Zhu's genus-three arithmetic Siegel–Weil theorem is a strong global result, but it does not solve this case by itself. Their Theorem 14.2.1 states that for positive-definite nonsingular \(T\), the Green current \(g(T,y)\) is zero; if \(Z(T)\) is empty, the full arithmetic degree is zero. Their Lemma 8.2.2(d) says a nonempty rank-three special cycle on the split modular surface requires \(|\operatorname{Diff}(T)|=1\). Hence for \(|S|=3\), the ordinary arithmetic special-cycle class is zero. It cannot equal Monroe's nonzero three-prime contribution.

This is stronger than merely saying that the algebraic support is empty: in this positive-definite rank-three case the ordinary Green-current completion is also zero.

## 2. The motivic degree suggested by the archimedean term

The exact archimedean kernel contains a genuine trilogarithmic component:
\[
g_2(u)=\frac13G^3+\operatorname{Li}_2(-u^{-1})G
-2\operatorname{Li}_3(-u^{-1})
-2\operatorname{Li}_3((1+u)^{-1}),
\quad G=\log(1+u^{-1}).
\]
A trilogarithmic regulator on an arithmetic surface naturally points beyond ordinary arithmetic Chow groups to a higher Chow / relative \(K\)-theory class.

Let \(\mathcal X\) be a regular integral model of \(X_0(389)\), and let
\[
\mathcal Y=\mathcal X\times_{\mathbf Z}\mathcal X
\]
be its arithmetic threefold. The natural candidate is a relative class represented generically by a \(K_3\)-symbol, or equivalently by a class in the appropriate higher Chow group of weight three:
\[
\Xi_{S,\gamma}\in K_3(\mathbf Q(\mathcal Y))
\quad\text{with a controlled localization boundary.}
\]
The localization boundary has the form
\[
\partial:\ K_3(\mathbf Q(\mathcal Y))
\longrightarrow
\bigoplus_{D\in\mathcal Y^{(1)}}K_2(\mathbf Q(D)).
\]
For each \(q\in S\), its vertical component should be a \(K_2\)-class
\[
\partial_q\Xi_{S,\gamma}=\kappa_{\gamma,q}
\]
whose arithmetic degree is the local Gross length \(2m_q\log q\), after the normalization of the local cycle.

The existing norm-kernel symbol
\[
\kappa_4=\{V,\phi^*w_4\}\in K_2^M(\mathbf Q(X_0(389)))
\]
is a concrete source of candidate boundary data: its corestriction is zero, its tame residues are nontrivial, and their Weil heights recover the Néron–Tate quadratic form. A lift to \(K_3\) on \(\mathcal Y\) would have to satisfy the full localization reciprocity relation, not merely the single norm-kernel identity.

## 3. The three-place product and the \(3!\) coefficient

For three distinct places \(q_1,q_2,q_3\), the local first-order factors are
\[
F_q(s)=\ell_qs+O(s^3),\qquad \ell_q=2m_q\log q.
\]
Their fully mixed third jet is
\[
\left.\frac{d^3}{ds^3}
F_{q_1}(s)F_{q_2}(s)F_{q_3}(s)\right|_{s=0}
=6\ell_{q_1}\ell_{q_2}\ell_{q_3}.
\]
Thus the three-prime term is naturally the fully polarized contribution of three boundary legs. It is not the degree of one ordinary special cycle supported at a single prime.

The proposed relative class must therefore carry all three boundary components simultaneously. Its regulator must retain their external product and the archimedean trilogarithmic term.

## 4. The exact comparison theorem to prove

**Multi-place motivic reciprocity (target).** There should exist a canonical integral family \(\Xi_{S,\gamma}\) on \(\mathcal Y\), functorial in the rank-three lattice \(L_\gamma\), satisfying:

1. **Boundary compatibility.** For every \(q\in S\), the localization boundary \(\partial_q\Xi_{S,\gamma}\) is the local \(K_2\)-class attached to the \(q\)-adic rank-three datum, with degree \(2m_q\log q\). The complete boundary tuple satisfies the global localization reciprocity relation.
2. **Archimedean regulator.** The real regulator of \(\Xi_{S,\gamma}\) is the exact Green term \(g_2\) in the indefinite case and the compact angular dilogarithmic term in the definite case, with no additive ambiguity.
3. **Integral primitivity.** The family is primitive in the integral relative \(K\)-theory / higher Chow lattice, independently of \(\Sha\).
4. **Cuspidal determinant identity.** After applying the level-\(389\) Hecke projector \(e_f\) on both modular-curve factors and summing over the quaternionic pair data,
\[
\operatorname{Reg}_{\infty}\!\left(
(e_f\otimes e_f)\sum_{S,\gamma}\Xi_{S,\gamma}
\right)
=
3!\,\det\big(\langle P_i,P_j\rangle_{\mathrm{NT},K}\big)_{1\le i,j\le3},
\]
with the exact standard BSD period and local normalizations.

The last identity is the desired arithmetic comparison. It is a cuspidal, multi-place regulator theorem, not the ordinary arithmetic Siegel–Weil degree formula.

## 5. What is known and what remains

**Known exact inputs**
- The rank-three lattice \(L_\gamma\), its Gram matrix, determinant and Clifford algebra \(B_S\).
- The norm-kernel \(K_2\) symbol \(\kappa_4\), its zero corestriction, nontrivial tame residues and exact height limit.
- The exact trilogarithmic archimedean kernel \(g_2\).
- The factor \(3!\) in the three-place mixed derivative.

**Still open**
- Construct the integral relative \(K_3\)/higher-Chow lift with all three local boundaries.
- Prove the boundary tuple satisfies the required global localization relation and that the lift is primitive.
- Compute its regulator and identify it coefficientwise with Monroe's full pair object.
- Prove the level-\(389\), \(f\otimes f\)-projected regulator identity with the Néron–Tate determinant.

This is the precise new object needed to bypass the multi-prime obstruction. No claim is made that the class exists or that the target theorem has been established.


## 6. Determinant polarization: the exact algebraic shape of the desired reciprocity

Let
\[
M=E(K)_{\mathrm{free}}
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS,
\]
and let \(H_v\in\operatorname{Sym}^2(M^\vee\otimes\mathbf R)\) be the canonically normalized local Néron height matrix at a place \(v\) of \(K\). The global height matrix is
\[
H_{\mathrm{NT}}=\sum_v H_v.
\]
Define the symmetric trilinear polarization of the determinant by
\[
D_3(A,B,C)=\frac16[t_1t_2t_3]\det(t_1A+t_2B+t_3C).
\]
Then
\[
\det(H_{\mathrm{NT}})
=D_3\!\left(\sum_vH_v,\sum_vH_v,\sum_vH_v\right)
=\sum_{v_1,v_2,v_3}D_3(H_{v_1},H_{v_2},H_{v_3}).
\tag{6.1}
\]
For an unordered triple of distinct places \(q_1,q_2,q_3\), the six orderings contribute
\[
6D_3(H_{q_1},H_{q_2},H_{q_3}).
\]
If the three local forms are rank one,
\[
H_{q_i}=\ell_{q_i}u_{q_i}u_{q_i}^{\,t},
\]
then
\[
6D_3(H_{q_1},H_{q_2},H_{q_3})
=
\ell_{q_1}\ell_{q_2}\ell_{q_3}
\det[u_{q_1},u_{q_2},u_{q_3}]^2.
\tag{6.2}
\]
Thus Monroe's \(6\prod_{q\in S}\ell_q\) is exactly the corresponding term in \(3!\det(H_{\mathrm{NT}})\) if the three primitive local directions form a unimodular basis. This gives a concrete local primitivity condition to prove, rather than treating the coefficient \(3!\) as a normalization accident.

The proposed relative \(K_3\) class should construct the local forms \(H_v\) and prove that their sum is the canonical Néron–Tate form. Its real regulator must supply the archimedean component, including the \(g_2\) term; its vertical boundaries must supply the finite \(H_q\). Once this local-height identity is proved, (6.1) gives the global determinant comparison formally.

**New precise sub-conjecture (local rank-one primitivity).** For every contributing inert prime \(q\in S\), the \(q\)-component of the derived Heegner correspondence induces a rank-one local height form \(H_q=\ell_q u_qu_q^t\) on \(M\), and for every contributing triple \(S=\{q_1,q_2,q_3\}\), the matrix with columns \(u_{q_i}\) has determinant \(\pm1\). This is exactly the condition under which the three-prime term in Monroe's formula matches the corresponding term of \(3!\det H_{\mathrm{NT}}\).

The rank-one statement and the unimodularity statement are not yet proved; they are the next concrete arithmetic tests for the relative motivic lift.
