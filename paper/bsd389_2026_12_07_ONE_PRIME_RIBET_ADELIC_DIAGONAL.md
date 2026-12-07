# BSD 389a1 — 7 December 2026: one-prime Ribet specializations and the global adelic diagonal

**Purpose.** This note replaces the unsupported idea that one quaternion algebra ramified at all primes in \(S\) is the geometric carrier for all local factors. The correct geometry is one-prime-at-a-time, while the global coupling must come from one motivic class on the split modular model.

## 1. The valid Ribet object at a single prime

Let
\[
O_0=\begin{pmatrix}\mathbf Z&\mathbf Z\\389\mathbf Z&\mathbf Z\end{pmatrix}
\subset M_2(\mathbf Q)
\]
be the Eichler order of level \(389\). For a prime \(q\nmid389\), let \(B_q\) be the definite quaternion algebra ramified exactly at \(q\) and \(\infty\), and let \(\mathcal O_q\) be a maximal order.

Molina's Ribet bimodule classification applies with the split algebra \(M_2(\mathbf Q)\) on the left and \(B_q\) on the right. Since the common finite ramification set is empty, the algebra \(C\) in the classification has reduced discriminant \(q\), and the endomorphism order has level \(389\). Thus an oriented Eichler order
\[
R_q\subset B_q,\qquad \operatorname{disc}(B_q)=q,\quad
\operatorname{level}(R_q)=389
\]
determines a rank-eight integral bimodule
\[
\mathcal B_q,\qquad
\operatorname{End}_{\mathcal O_q}^{O_0}(\mathcal B_q)\simeq R_q.
\tag{1.1}
\]
This is the algebraic form of the one-prime superspecial specialization construction. In the geometric interpretation, \(\mathcal O_q\) is the endomorphism ring of a supersingular elliptic curve in characteristic \(q\); its quaternion algebra has discriminant \(q\), exactly one finite ramified prime.

For \(q\) inert or ramified in \(K=\mathbf Q(\sqrt{-11})\), the CM reduction is supersingular when \(q\) is prime to the CM conductor and to \(389\). The one-prime specialization construction therefore applies with the appropriate inert or ramified local normalization.

## 2. Why a single \(B_S\) is not the geometric carrier

For \(S=\{q_1,q_2,q_3\}\), the quaternion algebra \(B_S\) ramified at all \(q_i\) and at \(\infty\) can be used as an abstract auxiliary algebra. The rank-eight bimodule classification may produce an order-theoretic bimodule with right order in \(B_S\). But no supersingular elliptic curve in one residue characteristic has endomorphism algebra of discriminant \(q_1q_2q_3\): in characteristic \(q_i\), the supersingular endomorphism algebra has discriminant \(q_i\).

Consequently, a bimodule with right order in \(B_S\) is not, merely by existence, a simultaneous geometric specialization object at all three primes. The valid geometric objects are the separate
\[
\mathcal B_{q_1},\quad \mathcal B_{q_2},\quad \mathcal B_{q_3}.
\]
Their common source is the split modular order \(O_0\), not a global Jacquet–Langlands transfer to \(B_S^\times\).

## 3. The local Jacquet–Langlands obstruction and how to avoid misusing it

At each \(q\in S\), \(E\) has good reduction, so the local automorphic representation \(\pi_{f,q}\) is unramified. Local Jacquet–Langlands from \(B_q^\times\) has image the essentially square-integrable representations of \(\mathrm{GL}_2(\mathbf Q_q)\), not the unramified principal series. Therefore \(\pi_{f,q}\) cannot be transferred to \(B_q^\times\).

This rules out a construction whose only mechanism is to transfer the \(f\)-automorphic representation to the quaternionic division group at \(q\), whether in degree zero or by a derived enhancement of that same transfer.

It does **not** rule out the Ribet specialization map. That map is a geometric specialization of CM points and endomorphism orders; it is not local Jacquet–Langlands. The \(f\)-projection must remain on the split modular source \(X_0(389)\) (and on its product), and the compatibility of this projection with the local derived specialization is an additional theorem to prove.

## 4. The one global source and its local boundary legs

Let \(\mathcal Y\) be a regular proper model, after resolving the fibre at \(389\), of
\[
Y=X_0(389)\times X_0(389).
\]
The candidate global source is the \(f\otimes f\) part of its weight-three motivic complex
\[
C_{\mathrm{mot},f\otimes f}^{(3)}(\mathcal Y).
\]
A single global class \(\xi_\gamma\) in the appropriate motivic cohomology group must have localization boundary components at every \(q\in S\):
\[
\partial_q(\xi_\gamma)\in
R\Gamma_{\mathrm{mot}}(Y_{\mathbf F_q},\mathbf Z(2))[\text{localization shift}].
\tag{4.1}
\]
The shift is fixed by the chosen convention for the localization triangle.

Each one-prime bimodule \(\mathcal B_q\) should then provide a specialization/realization map
\[
\operatorname{sp}_{q,\gamma}^{\mathrm{der}}:
\partial_q(\xi_\gamma)\longrightarrow
\mathcal D_{q,\gamma}^{(1)},
\tag{4.2}
\]
where \(\mathcal D_{q,\gamma}^{(1)}\) is the Gross derived intersection complex. The key condition is that the three local images in (4.2) arise from the **same** \(\xi_\gamma\) and the same rational pair \(\gamma\). They may not be selected independently.

Their determinant sections must have first jets
\[
\ell_{q,\gamma}=2m_{q,\gamma}\log q
\]
at inert primes, with the separate ramified normalization at \(q=11\). For \(S=\{q_1,q_2,q_3\}\), their external product then gives the scalar coefficient
\[
3!\prod_{q\in S}\ell_{q,\gamma}.
\tag{4.3}
\]
Equation (4.3) is a product of distinct one-place specializations of one global class, not a local triple intersection at a single prime.

## 5. The precise new map to construct

The missing object is the global **adelic diagonal/specialization lift**
\[
\delta_{S,\gamma}:
C_{\mathrm{mot},f\otimes f}^{(3)}(\mathcal Y)
\longrightarrow
\bigotimes_{q\in S}^{\mathbf L}\mathcal D_{q,\gamma}^{(1)}
\tag{5.1}
\]
(or a canonically equivalent determinant-line map), whose components are the localization maps (4.1) followed by the one-prime Ribet specializations (4.2). The existence of the individual \(\mathcal B_q\) does not itself construct (5.1); the diagonal compatibility across the different primes is exactly the missing global arithmetic statement.

The same source must also admit:
- an étale realization compatible with the Kummer map and the Selmer/Poitou–Tate determinant of \(A=\operatorname{Res}_{K/\mathbf Q}E\);
- a real Deligne realization whose archimedean component is Monroe's \(g_2\) Green term, including the prescribed cusp and definite angular corrections;
- a determinant comparison identifying the resulting symmetric form with the Néron–Tate form on \(M=E(K)_{\mathrm{free}}\).

In particular, one must prove, not assume, that the \(f\otimes f\) projection of the global class survives and that its localizations have the required Gross lengths. The \(p\)-adic Bockstein regulator and the real Néron–Tate regulator remain distinct until this common-source comparison is established.

## 6. Status

**Established input:** for every individual \(q\), the one-prime Ribet bimodule \(\mathcal B_q\) exists and describes the corresponding superspecial specialization; the local Gross derived leg and its scalar length are known; the formal Selmer/Poitou–Tate determinant gluing is available.

**Still open:** construct the common global motivic class \(\xi_\gamma\), the diagonal lift (5.1), prove its \(f\otimes f\) primitivity, and identify its real and \(p\)-adic determinant realizations.

This is the corrected single target. It replaces the unsupported simultaneous \(B_S\)-geometry by separate one-prime specializations tied together by one global motivic source. No claim of BSD closure is made.
