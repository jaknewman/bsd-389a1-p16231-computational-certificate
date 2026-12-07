# BSD 389a1 — 7 December 2026: reduction to the mixed-order (2,1) determinant

## 1. The character decomposition is the decisive simplification

Let \(K=\mathbf Q(\sqrt{-11})\) and \(M=E(K)_{\mathrm{free}}\). Complex conjugation gives the integral index-one decomposition
\[
M=U\oplus V,\qquad
U=E(\mathbf Q)_{\mathrm{free}},\quad \operatorname{rank}U=2,\qquad
V=M^{-},\quad \operatorname{rank}V=1.
\]
Use the basis \(P_1,P_2\) of \(U\) and \(S\) of \(V\), with \(S\) corresponding to \(Q_D\in E^{-11}(\mathbf Q)\).

The two character spaces are orthogonal for the Néron–Tate pairing: if \(P\in U\) and \(T\in V\), then
\[
\langle P,T\rangle_K
=\langle\bar P,\bar T\rangle_K
=\langle P,-T\rangle_K
=-\langle P,T\rangle_K.
\]
Hence the pairing is block diagonal. With the BSD normalization already fixed in the project,
\[
H_K^{\mathrm{BSD}}=2
\begin{pmatrix}
H_E&0\\
0&\widehat h_{E^{-11}}(Q_D)
\end{pmatrix},
\]
so
\[
\det H_K^{\mathrm{BSD}}
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\]

The rank-one factor is the ordinary Gross–Zagier height of \(Q_D\). The only genuinely higher-order factor is
\[
\operatorname{Reg}_{\mathbf Q}(E)=\det H_E
\]
on the rank-two invariant block \(U\).

## 2. The analytic order profile is exactly (2,1)

Base change gives
\[
L(E/K,s)=L(E,s)L(E^{-11},s).
\]
The analytic orders are \(2\) and \(1\), respectively. Therefore
\[
\boxed{\frac{L^{(3)}(E/K,1)}{3!}
=\frac{L''(E,1)}{2!}\,L'(E^{-11},1).}
\]
This is the analytic counterpart of the orthogonal height decomposition above. The rank-one factor is already governed by Gross–Zagier. The missing arithmetic comparison is the second-order determinant formula for \(U\), matching \(L''(E,1)/2!\) with its Néron–Tate regulator and the BSD arithmetic factors.

Thus the rank-three problem is not an undifferentiated rank-three problem: it is a **mixed-order character profile \((2,1)\)**.

## 3. The rank-two divided-square determinant

For a free rank-two module \(U\), define
\[
\delta_U:(\Gamma^2U)^{\otimes2}\longrightarrow(\det U)^{\otimes2}
\]
by
\[
\delta_U\bigl(\gamma_2(P)\otimes\gamma_2(Q)\bigr)
=(P\wedge Q)^{\otimes2}.
\]
It is integral, symmetric and surjective.

Fix a basis \(e_1,e_2\) and put
\[
b_1=\gamma_2(e_1),\qquad
b_2=\gamma_2(e_2),\qquad
b_3=e_1e_2.
\]
The complete \(3\times3\) table of \(\delta_U\), in the generator
\((e_1\wedge e_2)^{\otimes2}\), is
\[
[\delta_U(b_i,b_j)]_{i,j}
=
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\]
Indeed \(b_3=\gamma_2(e_1+e_2)-\gamma_2(e_1)-\gamma_2(e_2)\). The table shows that \(\delta_U\) is primitive.

Consequently, a bilinear functional
\[
G_U:(\Gamma^2U)^{\otimes2}\to\mathbf R
\]
descends to the determinant line if and only if its nine basis values have the form
\[
[G_U(b_i,b_j)]
=c\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}
\]
for one scalar \(c\). This is the exact rank-two analogue of the 216-entry rank-three test. Over \(\mathbf Q\), the equivariant map to \((\det U)^2\) is unique up to scalar: the partition \((2,2)\) occurs with multiplicity one in \(s_{(2)}s_{(2)}\).

The Néron–Tate determinant is the functional
\[
\mathfrak D_{\mathrm{NT},U}
=\lambda_{\mathrm{NT},U}\circ\delta_U,
\]
where \(\lambda_{\mathrm{NT},U}\) sends
\((P_1\wedge P_2)^{\otimes2}\) to
\(\det(\langle P_i,P_j\rangle_{\mathbf Q})\).
Its scalar \(c\) in the displayed table is precisely
\(\operatorname{Reg}_{\mathbf Q}(E)\).

## 4. The one theorem that now has to be constructed

The arithmetic object to construct is no longer an arbitrary trilinear form on all of \(M\). It is the second-order Heegner determinant
\[
\boxed{
\mathfrak G_{\mathrm{Heeg},U}^{(2)}
=\mathfrak D_{\mathrm{NT},U}
=\lambda_{\mathrm{NT},U}\circ\delta_U.
}
\]
It must be built independently of \(L(E,s)\) from the two-dimensional invariant Heegner sector, with:
- the finite two-prime Gross contributions;
- the archimedean second Green cumulant \(g_2\);
- integral descent through the \(f\otimes f\) projector;
- the common rational normalization fixed by the modular degree/congruence number.

Once this rank-two determinant is obtained, tensoring with the already-known rank-one Gross–Zagier factor on \(V\) gives the full rank-three determinant on \(M\). No additional local-prime programme is required.

## 5. How the three-prime Ribet construction fits the (2,1) profile

For \(S=\{q_0,q_1,q_2\}\), the already constructed centralizer realization used
\[
C=C_{q_1q_2}\quad\text{(indefinite)},\qquad
H=D_{q_0}\quad\text{(definite)}.
\]
This is structurally compatible with the character split:
- the pair \(q_1,q_2\) is the candidate carrier of the rank-two determinant on \(U\);
- the remaining \(q_0\) factor is the candidate rank-one direction on \(V\);
- the common centralizer \(R_S\) packages both into the isogeny-decorated CM-pair groupoid.

This is a geometric organization of the desired comparison, not yet a proof that the corresponding arithmetic functional factors as the product of the two character blocks. That factorization is precisely what the new mixed-order theorem must establish.

The direct local Jacquet–Langlands route remains unavailable because the weight-two form is unramified at \(q_1,q_2\). The construction must use the derived/isogeny-graph or theta correspondence on the split modular source, not a direct transfer of \(f\) to the division quaternion algebra.

## 6. Relation to the recent multiquadratic determinant theorem

Tuoping Du's arXiv:2611.31153, Theorem 7.6, proves a determinant formula when the Galois character components over a totally real multiquadratic field are all treated by first-order Heegner lifts. The resulting determinant is the product of orthogonal rank-one character heights and matches the corresponding higher derivative.

That theorem is a model, but it does not apply to the present field/profile: \(K\) is imaginary quadratic and its character decomposition has ranks \((2,1)\), not \((1,1)\). The required extension is exactly one second-order character block. The rank-two map \(\delta_U\) above gives its precise determinant-line target.

## 7. Status

**Closed algebraically:** the integral decomposition \(M=U\oplus V\), the factorization of the BSD determinant, the analytic order identity \((2,1)\), and the explicit rank-two divided-square determinant table.

**Not yet proved arithmetically:** construction of \(\mathfrak G_{\mathrm{Heeg},U}^{(2)}\) from the decorated CM-pair groupoid and proof that its nine values satisfy the determinant table with the correct scalar and normalization.

This is the single remaining comparison in the rank-two block. No claim of full BSD closure is made.

## References

- T. Du, *Modularity of Heegner Cycles and Arithmetic Inner Products on Kuga–Sato Varieties*, arXiv:2611.31153v1 (23 Nov 2026), especially Theorem 7.6 and the arithmetic inner-product formulas in §§7–10: https://arxiv.org/abs/2611.31153
- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15, §§17–18: https://doi.org/10.5281/ZENODO.24812054
- Existing project note: \`bsd389_2026_12_07_TRIPLE_PRIME_RIBET_CENTRALIZER_REALIZATION.md\`.
