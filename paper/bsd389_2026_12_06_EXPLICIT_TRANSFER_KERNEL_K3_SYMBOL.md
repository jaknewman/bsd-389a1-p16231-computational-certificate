# BSD 389a1 — explicit transfer-kernel K3 symbol lifting the K2 residue class

**Date:** 2026-12-06  
**Scope:** construct an explicit Milnor \(K_3\) symbol on the product surface from the already certified norm-kernel \(K_2\) symbol. This gives a concrete candidate for the relative motivic class. It does not yet prove the regulator is Monroe's \(g_2\) or that its cuspidal projection is the Néron–Tate determinant.

## 1. The surface and the three functions

Let \(X=X_0(389)\), \(E=389a1\), and \(\phi:X\to E\) the optimal parametrization. Recall the modular unit
\[
V=389^{-3}\left(\frac{\eta(z)}{\eta(389z)}\right)^{12},
\qquad
\operatorname{div}(V)=194([0]-[\infty]),
\]
and the rational function \(w_4\in\mathbf Q(E)^\times\) with
\[
\operatorname{div}(w_4)
=[P]+[Q]+[2P]+[S]
-[-P]-[-Q]-[-2P]-[-S].
\]
The exact norm identity is
\[
\operatorname{Norm}_{\phi}(V)=1.
\tag{1.1}
\]
The associated \(K_2\)-symbol
\[
\kappa_4=\{V,\phi^*w_4\}\in K_2^M(\mathbf Q(X))
\]
has zero corestriction and nontrivial tame residues.

Put \(Y=X\times X\), with projections \(p_1,p_2\). Define the explicit triple symbol
\[
\boxed{
\Xi_0=
\{p_1^*V,\ p_1^*(\phi^*w_4),\ p_2^*V\}
\in K_3^M(\mathbf Q(Y)).
}
\tag{1.2}
\]
It is the exterior cup product of the K2 norm-kernel symbol with the K1 modular unit on the second factor.

## 2. Exact transfer-kernel identity

Let \(\Phi=\phi\times\operatorname{id}_X:Y\to E\times X\). The projection formula for Milnor \(K\)-theory gives
\[
\begin{aligned}
\operatorname{Cor}_{\Phi}(\Xi_0)
&=
\{\operatorname{Norm}_{\phi}(V),\,w_4,\,V\}\\
&=\{1,w_4,V\}=0.
\end{aligned}
\]
Hence
\[
\boxed{\operatorname{Cor}_{\Phi}(\Xi_0)=0.}
\tag{2.1}
\]
This is an exact \(K_3\) lift of the same norm-kernel mechanism that produced \(\kappa_4\).

## 3. A nontrivial horizontal boundary

Let \(x\in X(\overline{\mathbf Q})\) be an unramified point above a simple zero or pole \(R\) of \(w_4\), and assume \(V(x)\ne0,\infty\). Along the divisor \(D_x=\{x\}\times X\), the tame boundary formula gives
\[
\partial_{D_x}\Xi_0
=
\{V(x),V\}^{\operatorname{ord}_x(\phi^*w_4)}
\in K_2^M(\overline{\mathbf Q}(X)).
\tag{3.1}
\]
At the cusp \(0\) on the second factor, its next tame symbol is
\[
\partial_0\{V(x),V\}=V(x)^{194}.
\tag{3.2}
\]
For sufficiently large multiples \(x=x_{n,T}\) in the height construction of the K2 note,
\[
h(V(x_{n,T}))=
\frac{97}{40}n^2\widehat h_E(T)+O(n),
\]
so \(V(x_{n,T})\) is not a root of unity. Therefore (3.2) is nontrivial, and
\[
\boxed{\Xi_0\ne0.}
\tag{3.3}
\]
Thus \(\Xi_0\) is a nonzero transfer-kernel \(K_3\) symbol with explicitly controlled horizontal K2 boundaries.

## 4. Why this is the right motivic degree

The real regulator of a Milnor \(K_3\) symbol on a surface is a weight-three regulator. Its current is expressed through logarithms and dilogarithms, and its primitives contain trilogarithms. This is the correct motivic degree for the exact kernel
\[
g_2(u)=\frac13G^3+\operatorname{Li}_2(-u^{-1})G
-2\operatorname{Li}_3(-u^{-1})
-2\operatorname{Li}_3((1+u)^{-1}).
\]
The identity \(\operatorname{Cor}_{\Phi}\Xi_0=0\) supplies the norm reciprocity needed for a relative lift; the nontrivial boundary (3.1) supplies the K2 residue data.

## 5. The remaining comparison tests

The explicit symbol (1.2) is a candidate, not yet the required integral class. Four identities remain:

1. **Vertical boundary calculation.** Compute the localization boundary of \(\Xi_0\) on every vertical fibre \(Y_{\mathbf F_q}\), especially the three-place fibres \(q\in S\), and compare its derived degree with \(\ell_q=2m_q\log q\).
2. **Archimedean regulator identity.** Compute the real regulator of \(\Xi_0\), integrate it against the Heegner-pair correspondence, and prove that the resulting kernel is exactly \(g_2(u)\) (with the compact angular term in the definite case), including all boundary corrections.
3. **Integral relative lift.** Show that the full boundary tuple satisfies the localization reciprocity relation in \(K_2(Y)\), so that \(\Xi_0\) admits the required integral relative \(K_3\)/higher-Chow refinement.
4. **Cuspidal determinant identity.** Prove that the \(f\otimes f\) regulator of the summed relative class equals
\[
3!\det\big(\langle P_i,P_j\rangle_{\mathrm{NT},K}\big)_{1\le i,j\le3}.
\]

The construction (1.2), the transfer identity (2.1), and the nonzero boundary (3.1)–(3.3) are exact. The vertical, archimedean, integral-lift and determinant identities remain open. This is the concrete next object for the arithmetic comparison.
