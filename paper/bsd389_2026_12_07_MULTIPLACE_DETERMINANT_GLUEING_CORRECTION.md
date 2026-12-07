# BSD 389a1 — 7 December 2026: correction to the multi-place determinant gluing

**Scope.** This note corrects the interpretation of the three-prime terms in Monroe v15 and sharpens the missing global morphism. It does not claim that the arithmetic comparison or BSD is proved.

## 1. The three-prime term is an external product across places

For a definite pair with odd vanishing set \(S\), Monroe's local factors at \(q\in S\) are odd and have first jet
\[
F_{q,\gamma}(s)=\ell_{q,\gamma}s+O(s^3),
\qquad \ell_{q,\gamma}=2m_q\log q
\]
for inert \(q\), with the corrected ramified-\(11\) convention at \(q=11\). If
\(S=\{q_1,q_2,q_3\}\), Leibniz's rule gives
\[
\left.\frac{d^3}{ds^3}\prod_{q\in S}F_{q,\gamma}(s)\right|_{s=0}
=3!\,\ell_{q_1,\gamma}\ell_{q_2,\gamma}\ell_{q_3,\gamma}.
\tag{1.1}
\]
Thus the \(|S|=3\) contribution is a product of **three distinct one-place first-order legs**. It is not, in the first instance, a triple intersection of three divisors at one prime.

The rank-three local theorem of He–Zhu concerns three special divisors on one product of local Drinfeld spaces, for a rank-three lattice embedded in that one local special-homomorphism space. It is a genuine theorem, but it does not by itself realize (1.1): the latter has one first-order factor at each of three different primes. He–Zhu may be relevant to other one-place rank-three terms, but it must not be substituted for the multi-place tensor product in (1.1).

## 2. The correct local-to-global shape

For each pair \(\gamma\) and each \(q\in S(\gamma)\), the required local datum is a one-place derived complex
\[
\mathcal D_{q,\gamma}^{(1)}
\]
whose first determinant/Bockstein jet realizes \(\ell_{q,\gamma}\). The three-prime term is then the scalar realization of
\[
\mathcal D_{q_1,\gamma}^{(1)}
\otimes^{\mathbf L}
\mathcal D_{q_2,\gamma}^{(1)}
\otimes^{\mathbf L}
\mathcal D_{q_3,\gamma}^{(1)}.
\tag{2.1}
\]
But (2.1) alone is not the global object: arbitrary local complexes do not know that the three legs came from the same rational quaternionic pair \(\gamma\), and they do not carry a Mordell–Weil orientation. The missing construction is a **global descent/orientation morphism** for the tuple of local legs, compatible with the archimedean Green datum and with Poitou–Tate.


### 2.1 An actual one-place complex at inert primes

For an inert prime \(q\), Monroe's local deformation calculation supplies a concrete candidate for \(\mathcal D_{q,\gamma}^{(1)}\). Let
\[
R_q=W(\overline{\mathbf F}_q)[[t]]
\]
be the universal deformation ring, with \(t=0\) the canonical \(K_q\)-CM branch. Let \(f_{\phi_{q,\gamma}}\) cut out the special divisor attached to the local anti-commuting endomorphism. The derived intersection is
\[
\mathcal D_{q,\gamma}^{(1)}
=
R_q/(t)\otimes_{R_q}^{\mathbf L}R_q/(f_{\phi_{q,\gamma}}).
\]
It is represented by the two-term complex
\[
\left[
W(\overline{\mathbf F}_q)
\xrightarrow{\ f_{\phi_{q,\gamma}}(0)\ }
W(\overline{\mathbf F}_q)
\right].
\]
If \(m_q=(v_q(N(\phi_{q,\gamma}^{-}))+1)/2\), Gross's lifting filtration gives
\[
\operatorname{length}\mathcal D_{q,\gamma}^{(1)}=m_q.
\]
Thus its determinant section has \(q\)-adic valuation \(m_q\); the symmetrically normalized local Euler factor has first derivative
\[
F'_{q,\gamma}(0)=2m_q\log q=\ell_{q,\gamma}.
\]
This constructs the one-place derived leg for inert \(q\), rather than merely postulating a local complex. At the ramified prime \(11\), the CM branch is an Eisenstein DVR and the corrected local factor is \(\ell_{11}=v_{11}(n)\log 11\); its determinant normalization must be taken from that ramified branch, not copied from the inert formula.

The split-prime terms in \(\lambda(\gamma)\) and \(\lambda'(\gamma)\) are different: they are second-order valuation-difference data, not first-order vanishing legs. They must enter the second jet of the same matrix-valued family.


## 3. Determinant polarization gives the exact test

Put
\[
M=E(K)_{\mathrm{free}}
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS,
\qquad \Theta_K=P_1\wedge P_2\wedge S.
\]
For symmetric forms \(A,B,C\in\operatorname{Sym}^2(M^\vee_{\mathbf R})\), define
\[
D_3(A,B,C)=\frac16[t_1t_2t_3]\det(t_1A+t_2B+t_3C).
\]
If \(H=\sum_vH_v\) is the Néron–Tate height matrix decomposed into local matrices, then
\[
\det H=\sum_{v_1,v_2,v_3}D_3(H_{v_1},H_{v_2},H_{v_3}).
\tag{3.1}
\]
For three distinct places, the six orderings contribute
\[
6D_3(H_{q_1},H_{q_2},H_{q_3})
\]
to \(\det H\), hence \(36D_3\) to \(6\det H\). Monroe's corresponding scalar term is \(6\ell_{q_1,\gamma}\ell_{q_2,\gamma}\ell_{q_3,\gamma}\). Therefore the exact matrix-valued refinement must satisfy
\[
\boxed{
6D_3(H_{q_1,\gamma},H_{q_2,\gamma},H_{q_3,\gamma})
=\ell_{q_1,\gamma}\ell_{q_2,\gamma}\ell_{q_3,\gamma}.
}
\tag{3.2}
\]
This is the necessary and sufficient coefficient identity for that triple once the local matrices have been defined.

If, as a special case, each local form is rank one,
\[
H_{q,\gamma}=\ell_{q,\gamma}u_{q,\gamma}u_{q,\gamma}^{t},
\]
then (3.2) is equivalent to
\[
\det[u_{q_1,\gamma},u_{q_2,\gamma},u_{q_3,\gamma}]^2=1.
\tag{3.3}
\]
The rank-one assumption is not established and must not be built into the theorem. In general (3.2), not (3.3), is the correct mixed-discriminant condition.

## 4. The archimedean and one-place terms must be jets of the same matrix-valued object

For indefinite pairs the scalar third-order term is
\[
6g_2(u_\gamma)
+3\bigl(\gamma_E^2+\zeta(2)+\lambda(\gamma)\bigr)g_0(u_\gamma).
\]
For definite pairs with \(|S|=1\), it is
\[
\ell_p\kappa_p+3\lambda'(\gamma)
+3\bigl(\gamma_E^2+\zeta(2)-6\operatorname{Li}_2(-\cot^2\theta_\gamma)\bigr).
\]
These are not independent scalar corrections that can be added after the finite product. They must be the archimedean and repeated-place jets of the **same matrix-valued height family** whose mixed discriminants give (3.1). In particular, its archimedean regulator must have coefficients \(g_0\) and \(g_2\) with the fixed cusp normalization.

## 5. The single morphism, now stated without the false local-rank-three shortcut

The sought object is a global, oriented Heegner correspondence whose local realizations induce symmetric forms
\[
\rho_{q,\gamma}:\mathcal D_{q,\gamma}^{(1)}
\longrightarrow
\operatorname{Sym}^2(M^\vee)
\]
(or their derived determinant-line analogues), together with an archimedean realization inducing the \(g_0/g_2\) matrix-valued jet. These local maps must descend from the same rational pair \(\gamma\), not be chosen independently.

After summing over the pair data and applying the level-\(389\) \(f\)-projection, the resulting global form must be the Néron–Tate form on \(M\). Equivalently, the global determinant morphism must land in
\[
\operatorname{Hom}_{\mathbf Z}(\det M,\det M^\vee)
\]
and evaluate on \(\Theta_K\) as
\[
6\det H_K^{\mathrm{BSD}}
=48\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\tag{5.1}
\]
Its \(p\)-adic realization must be compatible with the already constructed Selmer/Poitou–Tate determinant and Bockstein pairing. The \(p\)-adic Bockstein height is not to be identified with the real Néron–Tate height without this comparison theorem.

## 6. Exact status and the only remaining construction

**Proved inputs:** the pair-counting identities; the local scalar factors; the \(3!\) Leibniz coefficient; the exact \(g_2\) Green-coordinate formula; the rank-three Mordell–Weil lattice and its determinant normalization; the formal Selmer/Poitou–Tate determinant gluing.

**Not constructed:** the global descent/orientation morphism that turns each one-place local derived leg into a matrix on \(M\), makes the distinct-place tensor products satisfy (3.2), and makes the archimedean \(g_2\) term the real realization of that same matrix-valued family.

This is the precise arithmetic higher Gross–Zagier comparison asked for in Monroe's Question 17.5. The correction removes an incorrect shortcut: the three-prime terms are multi-place products, not a single local rank-three intersection. No BSD closure is claimed.
