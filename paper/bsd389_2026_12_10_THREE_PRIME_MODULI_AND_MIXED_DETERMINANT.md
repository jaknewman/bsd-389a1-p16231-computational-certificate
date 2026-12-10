# BSD 389a1 — the three-prime moduli object and the determinant-line expansion

Date: 2026-12-10

## Scope

This note addresses the exact open question in §17.5 of the rank-two Heegner paper:
construct an L-function-independent arithmetic pairing on Heegner data whose
three-prime terms are the \(6\prod_{q\in S}\ell_q\) terms of Proposition 17.2
and whose value on the \(f\)-component is the determinant of the Néron–Tate
pairing on the rank-three group \(E(K)\), with \(E=389a1\) and
\(K=\mathbb Q(\sqrt{-11})\).

The result below closes the **moduli interpretation of the three-prime
quaternionic elements** and gives an exact determinant-line algebra explaining
the coefficient 6. It does not claim the global height comparison or BSD.

## 1. Moduli realization of the |S|=3 terms

Let \(S=\{q_1,q_2,q_3\}\) be one of the odd-cardinality vanishing sets in
Proposition 17.2, and let \(q_0\in S\). Put
\[
D_0=\prod_{q\in S\setminus\{q_0\}}q.
\]
The quaternion algebra \(B_0\) of discriminant \(D_0\) is **indefinite**:
it is ramified at the two finite primes in \(S\setminus\{q_0\}\) and split
at infinity. Let \(\mathcal O_0\) be an Eichler order of level 389 in
\(B_0\). Let \(B_{q_0}\) be the definite quaternion algebra ramified exactly
at \(q_0\) and infinity, and let \(\mathcal S_{q_0}\) be a maximal order.

Since \(q_0\nmid D_0\cdot389\), the rank-eight Ribet–Molina bimodule theorem
applies to an admissible \((\mathcal O_0,\mathcal S_{q_0})\)-bimodule
\(M_{q_0}\). Its centralizer algebra has reduced discriminant
\[
\operatorname{disc}\!\left(
\operatorname{End}^{\mathcal S_{q_0}}_{\mathcal O_0}(M_{q_0})
\right)=D_0q_0=\prod_{q\in S}q.
\]
The centralizer order is an oriented Eichler order of level 389. Thus, after
choosing the orientation, it is the prescribed order \(R_S\) in the definite
algebra \(B_S\) ramified exactly at \(S\cup\{\infty\}\).

This is not just an abstract order identification. The bimodule is the
superspecial moduli object:
\[
\widetilde A_{q_0}=\widetilde E_{q_0}^{\,2},\qquad
\operatorname{End}(\widetilde A_{q_0},\mathcal O_0)=R_S,
\]
where \(\widetilde E_{q_0}\) is supersingular with endomorphism order
\(\mathcal S_{q_0}\). This is the centralizer description in Molina's
Theorem 3.7.

Now take \(\gamma\in R_S\) with reduced norm \(m\) and index \(n\).
The left ideal and its right order are
\[
I_\gamma=R_S\gamma,\qquad
R_\gamma=\gamma^{-1}R_S\gamma.
\]
For the tensor construction, use the inverse right ideal
\[
J_\gamma=I_\gamma^{-1}=\gamma^{-1}R_S,
\]
which is a locally free rank-one right \(R_S\)-module and whose left order is
\(R_\gamma\). Molina's Theorem 4.6 identifies the corresponding new bimodule
as
\[
M_\gamma=J_\gamma\otimes_{R_S}M_{q_0},
\qquad
\operatorname{End}^{\mathcal S_{q_0}}_{\mathcal O_0}(M_\gamma)=R_\gamma.
\]
The rank-one ideal correspondence supplies the isogeny arrow between the
corresponding superspecial \(\mathcal O_0\)-QM abelian surfaces.

If \(\iota:\mathcal O_K\hookrightarrow R_S\) is an optimal embedding, then
\[
\iota_\gamma(a)=\gamma^{-1}\iota(a)\gamma
\]
is an optimal embedding into \(R_\gamma\). By the CM-point/optimal-embedding
correspondence and its superspecial specialization, the two oriented embeddings
give two CM points on the Shimura curve \(X_0(D_0,389)\), joined at the
superspecial fiber by the isogeny encoded by \(I_\gamma\).

Hence a three-prime element \(\gamma\in R_S\) is an
**isogeny-decorated pair of CM points**, not merely a vector in a quaternion
lattice. This construction is valid for each choice \(q_0\in S\). The
abstract oriented pair \((R_S,\iota,\iota_\gamma,I_\gamma)\) is independent
of that auxiliary choice; a canonical comparison between the derived local
deformation complexes obtained from different choices of \(q_0\) is not
claimed.

References:
- S. Molina, *Ribet bimodules and the specialization of Heegner points*,
  §§2–4, especially Theorems 3.7, 4.3 and 4.6:
  https://upcommons.upc.edu/bitstreams/cbd09118-d1a8-4b5a-84b0-31d4d86e506e/download
- Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module...*,
  §17.2 and Theorem 18.4 (the exact norm/index count and the three-prime
  coefficient).

## 2. The determinant-line pairing and its mixed-place expansion

Let
\[
U=E(K)_{\mathrm{free}},\qquad \operatorname{rank}U=3,
\]
and let \(H_{\mathrm{NT}}\) be the Néron–Tate bilinear form. There is a
canonical pairing on the determinant line:
\[
\mathcal D_{\mathrm{NT}}:
\det U\otimes\det U\longrightarrow\mathbb R,
\]
\[
(u_1\wedge u_2\wedge u_3,\,
 v_1\wedge v_2\wedge v_3)
\longmapsto
\det\bigl(\langle u_i,v_j\rangle_{\mathrm{NT}}\bigr).
\]
It is independent of a basis and, on a basis wedge, has value
\(\operatorname{Reg}(E/K)\). This is the intrinsic L-function-independent
determinant pairing that the arithmetic construction must realize.

Choose admissible degree-zero divisor representatives of a basis of \(U\)
(using the moving lemma so the local Néron symbols are defined). Write
\(H_v\) for the corresponding 3-by-3 matrix of local Néron symbols at a
place \(v\), normalized so that
\[
H_{\mathrm{NT}}=\sum_v H_v.
\]
For three 3-by-3 matrices define the mixed determinant
\[
D(A,B,C)=[xyz]\det(xA+yB+zC).
\]
It is symmetric and trilinear, and \(D(A,A,A)=6\det A\). Elementary
polarization gives the exact identity
\[
\begin{aligned}
\det\Bigl(\sum_v H_v\Bigr)
={}&\sum_v\det(H_v)
+\frac12\sum_{v\ne w}D(H_v,H_v,H_w)\\
&+\sum_{v<w<u}D(H_v,H_w,H_u).
\end{aligned}
\]
Thus the determinant has precisely the three place-multiplicity strata:
\(3\), \(2+1\), and \(1+1+1\). Products of local contributions at
**different** primes are not mysterious extra intersection numbers: they are
the mixed-determinant terms in the expansion of a global determinant.

### Exact match of the three-prime coefficient, conditional only on primitivity

Suppose the first local jet at a finite place \(q\in S\) is represented by a
rank-one symmetric matrix
\[
H_q^{[1]}=\ell_q\,a_q a_q^{\mathsf T},
\]
where \(a_q\in U^\vee\) is the local covector supplied by the
isogeny-decorated CM pair. Then
\[
D(H_{q_1}^{[1]},H_{q_2}^{[1]},H_{q_3}^{[1]})
=
\ell_{q_1}\ell_{q_2}\ell_{q_3}
\det(a_{q_1},a_{q_2},a_{q_3})^2.
\]
The third derivative of the corresponding cubic determinant is six times
this quantity. Consequently the exact term in Proposition 17.2,
\[
6\prod_{q\in S}\ell_q,
\]
is exactly the \(1+1+1\) mixed-determinant contribution **if and only if**
the three local covectors form a primitive unimodular frame:
\[
\det(a_{q_1},a_{q_2},a_{q_3})=\pm1.
\]
This explains the coefficient 6 and identifies the precise integral
normalization condition. It is not enough to count the \(\gamma\)'s: the
local covectors must be saturated before taking their determinant.

The \(2+1\) and \(3\) strata are the repeated-place terms. Their required
second and third local jets are the terms denoted by \(\kappa_q\),
\(\lambda'(\gamma)\), and the archimedean third Green coefficient \(g_2\)
in Propositions 17.1–17.2. The exact closed form for \(g_2\) fixes the
archimedean scalar, but not the integral comparison of its determinant-line
realization with the finite local modules.

## 3. The saturation defect is now explicit

For the project's test triple
\[
S=\{7,13,19\},\qquad n=1729,\qquad m=61154,
\]
with split auxiliary prime 113, the recorded relative-trace determinant is
\[
|\det\Phi_\gamma|
=\frac{113(389\cdot1729)^2}{121\cdot61154^2},
\qquad
(v_7,v_{13},v_{19})(\det\Phi_\gamma)=(2,2,2).
\]
Thus the raw relative-trace lattice is not a primitive determinant frame at
the three inert primes. The correct object must be the **saturated**
determinant lattice of the three local covectors. Its saturation index has to
be tracked through the bimodule/CM correspondence; simply declaring the
relative-trace determinant to be a unit would be false.

This gives a concrete test for the integral comparison: after saturation, the
determinant of the three local covectors must be a unit, and the induced
determinant morphism must carry the third-order local product to
\(6\prod\ell_q\) without an extra factor.

## 4. What is closed and what is not

Closed here:
1. The \(|S|=3\) quaternionic elements have a genuine moduli realization
   through a rank-eight Ribet–Molina bimodule and a pair of CM points joined
   by an isogeny.
2. The determinant pairing on \(\det U\) is canonical and L-function
   independent.
3. Its mixed-place determinant expansion has exactly the required
   \(3\), \(2+1\), and \(1+1+1\) strata.
4. The coefficient 6 in the three-prime formula is the determinant
   polarization coefficient, with the primitive-frame condition made explicit.

Not closed:
- the construction of the local covectors and higher jets as a single
  homotopy-coherent object, independent of the auxiliary \(q_0\);
- the proof that their saturated determinant is exactly the integral
  Néron–Tate determinant lattice, including the relative-trace defect;
- the exact archimedean-to-finite compatibility of the \(g_2\) Green term.

These three statements are one comparison theorem: the determinant-line
realization of the multi-place CM/Ribet groupoid. Until that theorem is proved,
the equality with the Néron–Tate regulator and BSD remain unproved.
