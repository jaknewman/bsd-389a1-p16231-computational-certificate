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

## 3. Horizontal boundary formula and a nonzero moving family

For any non-torsion \(R\in E(K)\), choose fixed \(P,Q\in E(\mathbf Q)\) and put
\[
C_R=-(R+P+Q),\qquad D_R=[R]+[P]+[Q]+[C_R]-4[O].
\]
Choose \(g_R\) with \(\operatorname{div}(g_R)=D_R\), and set
\[
w_R(U)=\frac{g_R(U)}{g_R(-U)}.
\]
For \(R\) outside the finite collision set, \(w_R\) has a simple zero at \(R\). Define
\[
\Xi_R=\{p_1^*V,\ p_1^*(\phi^*w_R),\ p_2^*V\}.
\]
If \(x\) is an unramified point above \(R\), then along \(D_x=\{x\}\times X\),
\[
\partial_{D_x}\Xi_R=\{V(x),V\}
\in K_2^M(\overline{\mathbf Q}(X)).
\tag{3.1}
\]
At the cusp \(0\) on the second factor,
\[
\partial_0\{V(x),V\}=V(x)^{194}.
\tag{3.2}
\]
For \(R=nT\) and \(x=x_{n,T}\) as in the K2 height construction,
\[
h(V(x_{n,T}))=
\frac{97}{40}n^2\widehat h_E(T)+O(n).
\]
Thus \(V(x_{n,T})\) is not a root of unity for all sufficiently large \(n\), so (3.2) is nontrivial and
\[
\boxed{\Xi_{nT}\ne0\quad\text{for all sufficiently large }n.}
\tag{3.3}
\]
The fixed symbol \(\Xi_0\) in (1.2), built from \(w_4\), is the specialization \(R=2P\); its transfer identity is exact, but its nonvanishing is not inferred from the moving-height argument alone.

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


## 6. Nonvanishing correction: use the full moving-divisor family

For a fixed \(w_4\), the height-growth argument for arbitrary \(x_{n,T}\) does not apply, because the divisor of \(w_4\) is fixed. The rigorous nonvanishing statement is instead made for the moving family already constructed in the K2 residue-height argument.

For a non-torsion \(R\in E(K)\), choose fixed \(P,Q\in E(\mathbf Q)\) and put
\[
C_R=-(R+P+Q),\qquad
D_R=[R]+[P]+[Q]+[C_R]-4[O].
\]
Choose \(g_R\) with \(\operatorname{div}(g_R)=D_R\), and set
\[
w_R(U)=\frac{g_R(U)}{g_R(-U)}.
\]
For \(R\) outside the finite collision set, \(w_R\) has a simple zero at \(R\). Define
\[
\boxed{
\Xi_R=
\{p_1^*V,\ p_1^*(\phi^*w_R),\ p_2^*V\}.
}
\tag{6.1}
\]
The transfer identity remains exact:
\[
\operatorname{Cor}_{\phi\times\mathrm{id}}(\Xi_R)
=\{\operatorname{Norm}_\phi(V),w_R,V\}=0.
\]
For \(x_{n,T}\) above \(nT\), use \(R=nT\) in (6.1). At the horizontal divisor \(\{x_{n,T}\}\times X\),
\[
\partial\Xi_{nT}=\{V(x_{n,T}),V\},
\]
and its cusp tame symbol is \(V(x_{n,T})^{194}\). Since
\[
h(V(x_{n,T}))=
\frac{97}{40}n^2\widehat h_E(T)+O(n),
\]
this value is not a root of unity for all sufficiently large \(n\). Hence \(\Xi_{nT}\ne0\) for all sufficiently large \(n\).

The fixed \(w_4\) is the specialization \(R=2P\) (with the \(S\) of the K2 note equal to \(C_{2P}\)); the moving family is what supplies the rigorous height-growth nonvanishing argument. The global determinant construction must use the corresponding family for the three basis directions \(P_1,P_2,S\), then polarize.


## 7. The iterated boundary already recovers the Néron–Tate quadratic form

For \(R=nT\) and \(x=x_{n,T}\), the two successive boundaries in (3.1)–(3.2) give
\[
\partial_0\partial_{D_x}\Xi_{nT}=V(x_{n,T})^{194}.
\]
Therefore the height limit from the K2 residue-height construction becomes an iterated-boundary identity:
\[
\boxed{
\mathcal B(T):=
\lim_{n\to\infty}
\frac{1}{194n^2}
h\!\left(\partial_0\partial_{D_{x_{n,T}}}\Xi_{nT}\right)
=
\frac{194}{40}\widehat h_E(T)
=
\frac{97}{40}H(T),
}
\tag{7.1}
\]
where \(H(T)=2\widehat h_E(T)\). Polarization gives
\[
\boxed{
\langle P,Q\rangle_{\mathrm{NT}}
=
\frac{10}{97}
\big(\mathcal B(P+Q)-\mathcal B(P)-\mathcal B(Q)\big).
}
\tag{7.2}
\]
The height argument is functorial under base extension, so it applies to the \(K\)-rational basis \(P_1,P_2,S\). Consequently the iterated boundaries of the moving K3 family recover the entire rank-three Néron–Tate matrix and its determinant.

This is the strongest arithmetic part already obtained from the K3 construction: its boundary regulator recovers the quadratic height independently of \(\Sha\). The remaining theorem is to show that the **full** relative regulator (all finite boundaries plus the real trilogarithmic current) is exactly Monroe's complete third-order pair sum, not merely that one iterated boundary recovers the height quadratic form.


## 8. Exact iterated-integral shape of the archimedean regulator

The proved differential identity for the trilogarithmic kernel, with \(x=1/u\), is
\[
\boxed{
g_2(u)
=
-\int_0^{1/u}\operatorname{Li}_2(-t)\,d\log(1+t).
}
\tag{8.1}
\]
Indeed \(g_2(1/x)=F(x)\), \(F(0)=0\), and
\[
F'(x)=-\frac{\operatorname{Li}_2(-x)}{1+x}.
\]
Equation (8.1) is a weight-three iterated regulator: a weight-two dilogarithmic class is integrated against a weight-one logarithmic differential.

This is structurally compatible with (1.2):
\[
\Xi_R=p_1^*\kappa_R\cup p_2^*\{V\},
\qquad
\kappa_R=\{V,\phi^*w_R\}.
\]
The remaining archimedean calculation is now specific: under the Heegner-pair parameter \(t\), identify the real regulator of \(\kappa_R\) with \(\operatorname{Li}_2(-t)\), identify the second-factor K1 regulator with \(d\log(1+t)\), and verify the endpoint/boundary terms. If these identifications hold, the regulator of the explicit K3 symbol gives exactly \(g_2\), not merely a function with the same differential equation.

This is a concrete regulator computation still to be carried out; (8.1) alone does not establish that the modular-symbol regulator has the required parameterization.


## 9. The determinant target in the certified integral basis

For the integral basis \(M=E(K)_{\mathrm{free}}=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS\), define
\[
H_{ij}:=
\frac{10}{97}
\left(
\mathcal B(P_i+P_j)-\mathcal B(P_i)-\mathcal B(P_j)
\right),
\qquad (P_1,P_2,P_3)=(P_1,P_2,S).
\]
By (7.2), \(H_{ij}=\langle P_i,P_j\rangle_{\mathrm{NT},K}\), so
\[
\operatorname{Reg}^{\mathrm{abs}}_K(E)=\det(H_{ij}),
\qquad
\operatorname{Reg}^{\mathrm{BSD}}_K(E)=8\det(H_{ij}).
\]
Thus the arithmetic comparison is now the single explicit identity
\[
\boxed{
\widehat h^{(3)}(c_f)
\stackrel{?}{=}
3!\det\!\left[
\frac{10}{97}
\big(
\mathcal B(P_i+P_j)-\mathcal B(P_i)-\mathcal B(P_j)
\big)
\right]_{1\le i,j\le3}.
}
\tag{9.1}
\]
The right-hand side is already fixed by the K3 iterated-boundary height construction and the integral Mordell–Weil basis. What remains is to prove that the full relative regulator of the \(\Xi_R\)-family, after the \(f\otimes f\) projection and the complete Heegner-pair summation, is exactly the left-hand side of (9.1).


## 10. Explicit Goncharov current to be integrated over the Heegner-pair correspondence

For a triple of rational functions \(f_1,f_2,f_3\) on a complex surface, the real weight-three regulator current is represented (with the standard Goncharov normalization) by
\[
r_2(f_1,f_2,f_3)
=
\operatorname{Alt}_3\left[
\frac16\log|f_1|\,d\log|f_2|\wedge d\log|f_3|
-\frac12\log|f_1|\,d\arg(f_2)\wedge d\arg(f_3)
\right],
\tag{10.1}
\]
where \(\operatorname{Alt}_3\) denotes antisymmetrization in the three entries. This is the real regulator for a Milnor \(K_3\) symbol; see Goncharov's regulator formula as recalled in the higher-cycle regulator literature.

For the explicit family (6.1), the current to be computed is therefore
\[
r_2\big(V(z),\,w_R(\phi(z)),\,V(w)\big).
\tag{10.2}
\]
The remaining archimedean task is no longer an unspecified appeal to a trilogarithm: pull (10.2) back to the Heegner-pair correspondence, include its boundary currents at the cusps, and evaluate its period. The target is exactly
\[
-\int_0^{1/u}\operatorname{Li}_2(-t)\,d\log(1+t)=g_2(u).
\]
The dependence \(u=\sinh^2(d(z,w)/2)\) must emerge from the period calculation; it is not inserted by definition. Until that calculation is carried out, the equality of the K3 regulator with Monroe's archimedean pair term remains open.
