# BSD 389a1 — 8 December 2026: global reduction and scalar obstruction

## Scope

This note proves the global algebraic reduction and records exactly why the current local, lattice, and period calculations do not yet prove the rank-two BSD leading-term identity. It does not claim that BSD is closed.

Let
\[
E=389a1,\qquad K=\mathbf Q(\sqrt{-11}),\qquad E^D=E^{-11},
\]
and put
\[
U=E(\mathbf Q)_{\mathrm{free}},\qquad
V=E(K)_{\mathrm{free}}^{-}.
\]
The established integral decomposition is
\[
E(K)_{\mathrm{free}}=U\oplus V,\qquad
U=\mathbf ZP_1\oplus\mathbf ZP_2,\quad V=\mathbf ZS,
\]
where \(S\) is the image of the rank-one point \(Q_D\in E^D(\mathbf Q)\).

## 1. Exact analytic factorization

Quadratic base change gives
\[
L(E/K,s)=L(E,s)L(E^D,s).
\]
The orders at the central point are \(2\) and \(1\), respectively. Expanding the product at \(s=1\) therefore gives the exact identity
\[
\boxed{\quad
\frac{L^{(3)}(E/K,1)}{3!}
=
\frac{L''(E,1)}{2!}\,L'(E^D,1).
\quad}
\]
No higher Leibniz terms survive because the lower derivatives of both factors vanish.

## 2. Exact regulator factor

The nontrivial Galois involution acts by \(+1\) on \(U\) and by \(-1\) on \(V\). Galois invariance of the Néron–Tate pairing gives
\[
\langle U,V\rangle_K=0.
\]
With the BSD height normalization, restriction from \(\mathbf Q\) to \(K\) multiplies the height pairing on each eigenspace by \(2\). Thus, in the basis \((P_1,P_2,S)\),
\[
H_K^{\mathrm{BSD}}
=
2\begin{pmatrix}
H_E&0\\
0&\widehat h_{E^D}(Q_D)
\end{pmatrix}.
\]
Taking determinants,
\[
\boxed{\quad
\operatorname{Reg}_K
=
8\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^D}(Q_D).
\quad}
\]
The factor \(8=2^3\) is fixed by the rank-three lattice and is not an adjustable normalization.

## 3. What the adjoint calculation proves

For \(U\) of rank two, the integral identification
\[
\Gamma^2U\simeq\mathfrak{sl}(U)\otimes\det U
\]
and the invariant trace form determine the determinant pairing
\[
\delta_U:(\Gamma^2U)^{\otimes2}\longrightarrow(\det U)^{\otimes2}.
\]
Consequently any basis-independent, Hecke-equivariant symmetric pairing on this irreducible adjoint module has the form
\[
\mathcal H_{\mathrm{ar}}=c_E\,\delta_U.
\]
This is a genuine reduction: the three-by-three matrix comparison has only one undetermined scalar. The BSD assertion is precisely
\[
c_E=\operatorname{Reg}_{\mathbf Q}(E).
\]
Schur's lemma determines the shape, not the scalar.

## 4. Conditional global closure theorem

Assume both of the following statements, with the same integral and archimedean normalization.

**(A) Exact analytic kernel identity.** The fully regularized third derivative of the Rankin kernel equals the sum of Monroe's decorated-pair third-order coefficients, with the exact factor relating that kernel to \(L^{(3)}(E/K,1)\).

**(B) Full arithmetic determinant identity.** The pairwise derived arithmetic class exists independently of all \(L\)-values, is Hecke-equivariant and integral, and has the finite determinant and archimedean Kummer/Green realizations with one common normalization. Its archimedean \(f\otimes f\) component is
\[
\mathcal H_{\mathrm{ar},\infty}
=
\lambda_{\mathrm{NT},U}\circ\delta_U,
\]
while its finite determinant is exactly the global Selmer/Tamagawa/torsion factor required in the BSD determinant line (in particular, it must account for the full Tate–Shafarevich contribution, not merely the finitely many certified primary parts).

Then (A) identifies the analytic leading coefficient with the sum of pair coefficients; (B) identifies the same global determinant with the complete BSD arithmetic line. The rank-one Gross–Zagier factor for \(E^D\), together with the exact regulator factor in §2, separates the rank-one contribution and leaves the full rank-two BSD leading-term identity for \(E/\mathbf Q\).

This proves that the proposed global theorem is sufficient. It does **not** prove (A) or (B).

## 5. Why the denominator \(1600\) does not prove the missing integrality

The modular projection
\[
(e_f\otimes e_f)(L\otimes L)
=\frac1{1600}\mathbf Z(f\otimes f)
\]
is an algebraic statement about a rational Hecke projector and an integral lattice. It does not by itself imply that a real period ratio satisfies
\[
1600\,\Xi_E\in\mathbf Z.
\]

The distinction is formal. Fix an integral determinant line and all its finite Fitting ideals. A metric on its real realization is additional data. Replacing a metric \(\|\cdot\|_\infty\) by
\[
\|\,\cdot\,\|_{\infty,t}=e^t\|\,\cdot\,\|_\infty
\]
leaves the integral lattice, Hecke projector, and every finite Fitting ideal unchanged, while shifting the Arakelov degree by a nonzero multiple of \(t\). Hence no assertion about the real determinant norm follows from those finite data alone. What is missing is not another determinant calculation: it is the canonical global comparison that glues the finite determinant complex to the archimedean Kummer period with one fixed normalization.

The existing interval
\[
0.9999230069151<\Xi_E<1.0000761857286
\]
does give a sharp final implication:
\[
1600\Xi_E\in\mathbf Z
\quad\Longrightarrow\quad
1599.87681106416<1600\Xi_E<1600.12189716576
\quad\Longrightarrow\quad
1600\Xi_E=1600
\quad\Longrightarrow\quad \Xi_E=1.
\]
The interval proves uniqueness **after** integrality; it does not prove integrality.

## 6. Exact status

Already established in the project:
- the quadratic analytic factorization and the rank-three/rank-two regulator decomposition;
- the pair-dependent relative-trace isomorphism and its exact integral Fitting defect;
- the integral adjoint identification and the one-scalar reduction;
- the exact Kummer second-jet period and its weight-three polylogarithmic expression;
- the pairwise rational cross-ratio and the exact local second-moment identities.

Still unproved:
- the exact global regularization/normalization in (A);
- the Hecke-equivariant integral derived morphism in (B), including its full finite Selmer determinant and its archimedean height identity;
- consequently, the equality \(c_E=\operatorname{Reg}_{\mathbf Q}(E)\) and the integrality \(1600\Xi_E\in\mathbf Z\).

Monroe's Version 15 explicitly leaves the analytic part of Conjecture 17.4 open, states that its arithmetic part is equivalent to BSD for \(E/K\), and leaves Question 17.5—the construction of the arithmetic pairing—open. The new calculations in this repository close several ingredients of that question, but they do not establish the missing global morphism.

**Conclusion:** the global reduction is proved; the global BSD equality is not yet proved. Declaring it closed at this point would identify an unconstructed arithmetic comparison with the desired answer, which would be circular.
