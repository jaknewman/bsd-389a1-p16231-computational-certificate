# BSD 389a1 — 7 December 2026: the adjoint trace-form bridge

## 1. The divided-square determinant is the adjoint trace form

Let \(U\) be free of rank two and \(D=\det U\). There is a canonical isomorphism
\[
\Psi:\Gamma^2U\xrightarrow{\sim}\mathfrak{sl}(U)\otimes D
\]
defined by
\[
\begin{aligned}
\Psi(\gamma_2(v))(x)&=(v\wedge x)\otimes v,\\
\Psi(vw)(x)&=(v\wedge x)\otimes w+(w\wedge x)\otimes v.
\end{aligned}
\]
The right sides have trace zero. The divided-power relation
\[
\gamma_2(v+w)=\gamma_2(v)+vw+\gamma_2(w)
\]
is respected, so the map is well-defined.

For a basis \(e_1,e_2\), with \(\omega=e_1\wedge e_2\), put
\[
b_1=\gamma_2(e_1),\quad b_2=\gamma_2(e_2),\quad b_3=e_1e_2.
\]
Then
\[
\Psi(b_1)=E_{12}\otimes\omega,\quad
\Psi(b_2)=-E_{21}\otimes\omega,\quad
\Psi(b_3)=-\begin{pmatrix}1&0\\0&-1\end{pmatrix}\otimes\omega.
\]
These form a basis of \(\mathfrak{sl}(U)\otimes D\).

The trace form
\[
B(X\otimes\omega,Y\otimes\eta)
=-\operatorname{tr}(XY)\,\omega\otimes\eta
\]
therefore gives
\[
[B(\Psi(b_i),\Psi(b_j))]
=
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\]
This is exactly the canonical divided-square determinant map \(\delta_U\). In particular,
\[
\boxed{\delta_U=B\circ(\Psi\otimes\Psi).}
\]
Thus \(\delta_U\) is not an ad hoc bilinear form: it is the invariant trace/Killing form on the three-dimensional adjoint representation \(\mathfrak{sl}_2\).

## 2. Kummer graph intersections are the same trace form

For an elliptic curve \(A\) and endomorphisms \(\alpha,\beta\), define the mixed graph divisors on \(A\times A\)
\[
D_\alpha=[\Gamma_\alpha]-[A\times\{0\}]
-\deg(\alpha)[\{0\}\times A].
\]
They are orthogonal to the two axes. The graph-intersection calculation gives
\[
D_\alpha\cdot D_\beta
=\deg(\alpha-\beta)-\deg(\alpha)-\deg(\beta)
=-\operatorname{Tr}(\alpha^\vee\beta),
\]
where \(\alpha^\vee\) is the Rosati dual. In particular,
\[
D_\alpha^2=-2\deg(\alpha).
\]

At a supersingular CM fibre, \(\operatorname{End}^0(A)\) is a quaternion algebra and Rosati is quaternionic conjugation. Its trace-zero subspace is three-dimensional; the pairing above is the reduced-trace form on that subspace. The Kummer construction transports these mixed graph classes to the orthogonal Picard lattice of the Kummer surface.

This is the geometric reason the Kummer graph construction is compatible with the rank-two determinant representation: both sides carry the unique invariant bilinear form on a three-dimensional adjoint representation.

## 3. What the three-prime centralizer contributes

For the three-prime order \(R_S\), its trace-zero lattice
\[
R_S^0=\{x\in R_S:\operatorname{trd}(x)=0\}
\]
has rank three and carries the reduced-trace quadratic form. The isogeny-decorated CM pair attached to \(\gamma\) gives the corresponding mixed graph/Kummer class. The centralizer construction therefore supplies a geometric realization of the quaternionic adjoint module \(R_S^0\).

The desired global comparison is an integral, Hecke-compatible derived correspondence
\[
\boxed{
\iota_{f,S}:\Gamma^2U
\longrightarrow
\bigl(\text{the }f\otimes f\text{ isotypic Kummer graph module}\bigr)
}
\]
whose CM-fibre realization is \(R_S^0\), and whose trace form agrees with the determinant-line form after the common normalization. If this correspondence is equivariant for the change-of-frame action, the nine-entry determinant table follows from the uniqueness of the adjoint trace form; it need not be checked by nine unrelated arithmetic computations.

## 4. Why this is not a direct lattice isometry

The split adjoint quadratic space \(\mathfrak{sl}_2\) has signature \((2,1)\) over \(\mathbf R\), whereas the trace-zero subspace of the definite quaternion algebra \(B_S\) is definite at infinity. Their local inner forms differ at the places in \(S\cup\{\infty\}\). Therefore \(\iota_{f,S}\) cannot simply be an isometry of rational quadratic spaces.

The correct bridge must be a derived theta/relative-trace correspondence between these inner forms. This is consistent with the earlier local Jacquet–Langlands obstruction: the construction keeps \(f\otimes f\) on the split modular source and uses the quaternionic trace-zero lattice only on the CM/Kummer fibres. It does not transfer the unramified representation \(f\) directly to \(B_S^\times\).

## 5. Arithmetic completion required

Once the derived correspondence is constructed, its arithmetic pairing must have:
- finite terms equal to the Gross intersection lengths and the \(|S|=3\) products;
- archimedean realization equal to Monroe's second Green cumulant \(g_2\);
- integral \(f\otimes f\) normalization compatible with \(40^2=1600\);
- scalar equal to \(\operatorname{Reg}_{\mathbf Q}(E)\).

The first two are the local realizations of one arithmetic trace pairing. The last two identify its determinant-line normalization. This is the single remaining theorem for the rank-two invariant block.

## Status

**Proved algebraically:** the canonical isomorphism \(\Gamma^2U\simeq\mathfrak{sl}(U)\otimes\det U\), the trace-form identity for \(\delta_U\), and the Kummer graph intersection formula \(D_\alpha\cdot D_\beta=-\operatorname{Tr}(\alpha^\vee\beta)\).

**Not proved:** the global derived theta/relative-trace map \(\iota_{f,S}\), its integral \(1600\)-normalization, and the equality of its arithmetic trace pairing with the Néron–Tate determinant.

## References

- T. Du, *Modularity of Heegner Cycles and Arithmetic Inner Products on Kuga–Sato Varieties*, arXiv:2611.31153v1, §§1.1, 3–6, 9. https://arxiv.org/abs/2611.31153
- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15, §§16–18. https://doi.org/10.5281/ZENODO.24812054
- Existing project notes: \`bsd389_2026_12_07_MIXED_ORDER_2_1_DETERMINANT_REDUCTION.md\` and \`bsd389_2026_12_07_KUMMER_HEEGNER_RANK2_DERIVED_PAIRING.md\`.
