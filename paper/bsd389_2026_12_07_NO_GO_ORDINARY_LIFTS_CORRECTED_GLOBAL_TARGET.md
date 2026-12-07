# BSD 389a1 — 7 December 2026: no-go for ordinary lifts and the corrected global comparison target

## Purpose

This note corrects the interpretation of the proposed Kummer/ordinary-theta routes. The correction is important: the missing rank-two comparison is not obtained by differentiating an already existing first-order height identity, nor by taking a naive product of Heegner divisors. The correct target is the Néron–Tate determinant on the rank-two Mordell–Weil lattice itself.

## 1. Du's first-order arithmetic doubling theorem has a rigorous null-line obstruction

Du's all-level arithmetic doubling theorem identifies the ordinary arithmetic theta product with a first derivative of a genus-two Eisenstein kernel. Its full cusp lift is a Mordell–Weil lift. But Corollary 9.30 gives, on an attainable Jacobi newform line \(G\),
\[
\operatorname{rad}B_G=
\begin{cases}
\ker T,&L'(G,1)\ne0,\\
\mathcal E_G,&L'(G,1)=0.
\end{cases}
\]
In the second case the entire full standard lift on that line is zero.

For \(E=389a1\), the invariant form has root number \(+1\) and analytic order two:
\[
L(E,1)=L'(E,1)=0,\qquad L''(E,1)\ne0.
\]
Consequently the ordinary first-order theta lift is zero on the \(E\)-line. Its height identity cannot produce the nonzero rank-two regulator. Changing the scalar normalization, trace correction, or Petersson norm cannot remove this radical: a genuinely new derived arithmetic class is required.

This does not rule out a deformation of the arithmetic cycle itself. It rules out treating a derivative of the *existing numerical identity* as if it supplied such a class.

## 2. Derived Heegner-point heights do not see the trivial character

Monroe's §11.1 constructs generator-independent quadratic invariants from derived Heegner points in ring-class fields. The trace-zero condition removes the trivial character. The remaining character components are governed by first-derivative Gross–Zagier formulas for nontrivial finite-order characters.

But
\[
L'''(E/K,1)=3L''(E,1)L'(E^{-11},1)
\]
comes from the trivial character of the anticyclotomic family. Finite-order characters do not form a complex-analytic family in which one can differentiate. Hence those quadratic invariants cannot recover \(L''(E,1)\) without a new comparison theorem.

## 3. The naive product-cycle and higher-Chow shortcuts are blocked

For degree-zero divisors \(A,B\) on \(X_0(389)\), the exterior product \(A\boxtimes B\) has zero Albanese image. Under the Bloch–Beilinson expectation that the Albanese kernel is torsion, it vanishes in \(\mathrm{CH}^2\otimes\mathbf Q\) and carries no ordinary height.

The corresponding higher-Chow regulator route is also at the wrong point: the cited Beilinson regulator concerns the near-central value of the relevant \(h^2\)-motive, not the central leading term. Thus neither the naive product of derived Heegner divisors nor its higher-Chow witness supplies the desired central regulator.

This is a specific warning about the earlier Kummer proposal: Kummer graph cycles can realize the geometry and the three-prime pair groupoid, but an ordinary Chow product of them is not, by itself, the missing central height class.

## 4. The correct analytic family is Monroe's Gross–Zagier kernel

The kernel is obtained by unfolding
\[
\int_{\Gamma_0(11\cdot389)\backslash\mathbb H}
 f_E(z)\,\Theta_K(z)\,E_\chi(z,s-1)\,y^k\,\frac{dx\,dy}{y^2},
\]
up to the explicit gamma and level factors. Its analytic side contains
\[
L(\chi,2s-1)L(E,s)L(E^{-11},s).
\]
At the central point the first nonzero coefficient is third order, and
\[
\frac{L'''(E/K,1)}{3!}
=\frac{L''(E,1)}{2!}\,L'(E^{-11},1).
\]
The local third-order coefficients are already decomposed into:
- the archimedean \(g_2\) term and the compact angular dilogarithm;
- squared finite Gross-length weights;
- the \(|S|=3\) terms \(6\prod_{q\in S}\ell_q\).

These formulas identify the exact analytic object and its local terms. They do not yet identify the arithmetic height represented by their sum.

## 5. The arithmetic object is the Mordell–Weil lattice, not a new cycle

Monroe's §11.3 states the key point: for \(h^1(E)\), the central Beilinson–Bloch height regulator is the Néron–Tate determinant on \(E(\mathbf Q)\). The cycle predicted to account for \(L''(E,1)\) is \(E(\mathbf Q)\) itself. The missing theorem is a rank-two higher Gross–Zagier comparison over \(\mathbf Q\).

There is also a useful arithmetic formulation through a rank-two Gross–Zagier subgroup \(W\subset E(\mathbf Q)\). If
\[
I=[E(\mathbf Q):W],
\]
then, for any basis change matrix \(B\) from a basis of \(W\) to one of \(E(\mathbf Q)\),
\[
H_W=B^{\!t}H_EB,\qquad
\det H_W=I^2\operatorname{Reg}_{\mathbf Q}(E).
\]
The persistent Heegner modules and their saturation defects give a point-independent way to formulate the candidate subgroup and its index. At \(p=5\), Monroe's calculation gives the corresponding vanishing obstruction \(\eta_{\mathrm{Kol},5}=0\). This is the arithmetic/index side; it is not the missing real comparison.

## 6. Exact reduction from the rank-three field to the rank-two rational problem

For \(K=\mathbf Q(\sqrt{-11})\), the orthogonal character decomposition has ranks \((2,1)\):
\[
E(K)_{\mathrm{free}}=U\oplus V,\qquad
U=E(\mathbf Q)_{\mathrm{free}},\quad \operatorname{rank}U=2,\quad
V\simeq E^{-11}(\mathbf Q)_{\mathrm{free}}.
\]
The BSD-normalized determinant is
\[
\det H_K^{\mathrm{BSD}}
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\]
The rank-one factor is governed by Gross–Zagier. Thus the sole archimedean content left after the \((2,1)\) decomposition is the rank-two determinant on \(U\).

The exact global comparison to prove is therefore
\[
\boxed{
\mathcal P_{\mathrm{Heeg}}^{(3)}(f)
=
C_{\mathrm{known}}\,
\operatorname{Reg}_{\mathbf Q}(E)
}
\]
where \(\mathcal P_{\mathrm{Heeg}}^{(3)}(f)\) is the \(f\)-projection of Monroe's coefficient-by-coefficient third-order pair sum, including all finite, archimedean and cusp terms, and \(C_{\mathrm{known}}\) is the explicitly normalized factor from the rank-one Gross–Zagier identity and the modular parametrization. The identity must be proved coefficientwise or by a global arithmetic reciprocity theorem; matching a truncated numerical sum is not enough.

## 7. What the earlier geometric work still contributes

The three-prime centralizer construction and the isogeny-decorated CM-pair interpretation remain useful: they supply a moduli realization of the definite \(|S|=3\) terms that Monroe's original version left without one. They solve a genuine geometric subproblem.

They do **not** prove the determinant comparison in §6. The remaining correspondence must connect the full pair groupoid, with its \(g_2\), squared Gross lengths, triple products and cusp regularization, to the Néron–Tate determinant on \(U\). This is the single missing higher Gross–Zagier theorem.

## Status

**Closed:** the ordinary first-order lift is insufficient; the naive product-cycle and higher-Chow routes do not give the central term; the exact analytic kernel and its third-order local coefficients are identified; the rank-three BSD determinant reduces to the rank-two regulator on \(E(\mathbf Q)\).

**Open:** the global arithmetic reciprocity identity equating the complete third-order Heegner pair sum with the Néron–Tate determinant. No full BSD proof is claimed.

## References

- T. Du, *Arithmetic theta products and doubling at arbitrary level*, arXiv:2611.08243, especially Corollary 9.30 and §§9.9–9.13: https://arxiv.org/abs/2611.08243
- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15 (3 Dec 2026), especially §§10–11 and 16–18: https://doi.org/10.5281/ZENODO.24812054
- Z. Yun and W. Zhang, *Shtukas and the Taylor expansion of L-functions (II)*, Annals of Mathematics 189 (2019), 393–526: https://doi.org/10.4007/annals.2019.189.2.2
