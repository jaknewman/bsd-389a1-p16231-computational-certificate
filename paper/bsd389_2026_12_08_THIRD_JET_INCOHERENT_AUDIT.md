# BSD 389a1 — 8 December 2026: third-jet support decomposition and the obstruction to the fixed split O(3,2) model

## Purpose

This note corrects the interpretation of the fixed split O(3,2) construction and isolates the exact higher-order arithmetic theorem required for the Monroe rank-three coefficient. It is a structural audit, not a BSD proof.

## 1. Local quadratic forms cannot be transported by the relative-trace map

For a quaternion algebra B/Q, let B^0 be its trace-zero subspace and let q_B be the reduced-norm ternary form, with the sign convention fixed consistently. The even Clifford algebra of this ternary form recovers B (up to the harmless opposite-algebra convention).

For the triple S={q_1,q_2,q_3}, the quaternion algebra B_S is division at every q_i and definite at infinity. In contrast, the ternary adjoint form on sl_2(Q) comes from the split quaternion algebra M_2(Q); it is split at every finite prime and has real signature (2,1).

Therefore, at every q_i, the two ternary forms have different Clifford invariants; at infinity they have different signatures. There is no local isometry
\[
(B_S^0,q_{B_S})\not\simeq
(\mathfrak{sl}_2(\mathbb Q_v),q_{\rm ad})
\]
at these places. Adding a hyperbolic plane cannot repair this: Witt cancellation would recover an isometry of the original ternary forms.

The previously constructed
\[
\Phi_\gamma:B_S^0\longrightarrow\mathfrak{sl}(K)
\]
is a rational linear isomorphism, not an isometry. Pulling back q_ad by Φ_γ gives a split local quadratic form on B_S^0, not the reduced norm of B_S. Thus the associated lattice in the fixed split space changes the integral level but does not change the local rational quadratic space. It cannot, by itself, transfer the division-quaternion local Whittaker factors.

## 2. What the Bruinier–Yang theorem actually evaluates for the fixed split cycle

Let V_0=W_U be the fixed rational quadratic space of signature (3,2). The incoherent quadratic space C_0 used in the Bruinier–Yang arithmetic Siegel–Weil formula has finite components
\[
(C_0)_p=(V_0)_p
\]
and positive-definite component at infinity.

The tuple x_γ=(x_1,...,x_4) in V_0^4(Q) constructed previously represents T_γ and lies in the chosen adelic lattice at every finite place. Hence every finite (C_0)_p represents T_γ. Since T_γ has signature (3,1), the positive-definite (C_0)_∞ does not represent it. Thus
\[
\operatorname{Diff}(C_0,T_\gamma)=\{\infty\}.
\]

Bruinier–Yang Theorem 1.2(2) is precisely the singleton-infinity case: the arithmetic degree is the archimedean contribution, and the Fourier coefficient has the factorization
\[
E'_{T_\gamma}(0)
=
\left(\prod_{p<\infty}W_{T_\gamma,p}(0)\right)
W'_{T_\gamma,\infty}(0)
\]
up to the fixed global normalization. This is a first derivative with one differentiated local factor, at infinity. It is not a third derivative with three finite simple zeros at q_1,q_2,q_3.

Conversely, if a proposed incoherent datum and index have Diff(C,T)=S with |S|=3, Bruinier–Yang Theorem 1.2(1) says that the first derivative vanishes. The third derivative is not covered by that theorem.

The characteristic function of the pair lattice also does not isolate the selected tuple: its Fourier coefficient sums over all rational tuples of the same moment matrix lying in the chosen adelic lattice. A separate orbital isolation or exact multiplicity formula would be needed to identify the coefficient with one decorated pair.

## 3. Exact third-jet support decomposition

Write the normalized archimedean factor as
\[
A_\gamma(s)=g_0(u_\gamma)+g_2(u_\gamma)s^2+O(s^4),
\]
and for each simple-zero finite place q, write
\[
F_q(s)=\ell_qs+a_qs^3+O(s^5).
\]

For three distinct simple-zero places S={q_1,q_2,q_3},
\[
A_\gamma(s)\prod_{q\in S}F_q(s)
=
g_0(u_\gamma)\ell_{q_1}\ell_{q_2}\ell_{q_3}s^3+O(s^5),
\]
so
\[
\boxed{
\left.\frac{d^3}{ds^3}
\left(A_\gamma(s)\prod_{q\in S}F_q(s)\right)\right|_{s=0}
=
6g_0(u_\gamma)\prod_{q\in S}\ell_q.
}
\]
The archimedean g_2 term and the cubic local corrections a_q first enter at order five. The quadratic gamma-normalization and the λ(γ) correction likewise cannot contribute to this third-order, three-zero term.

For a single simple-zero place, after normalizing its linear coefficient to one, put
\[
D_\gamma(s)=s\exp(C_\gamma s^2/2).
\]
Then
\[
\boxed{
(A_\gamma D_\gamma)'''(0)
=
6g_2(u_\gamma)+3C_\gamma g_0(u_\gamma).
}
\]
This is the one-simple-zero sector. It must not be assigned to the triple-S sector.

More generally, for local factors W_v(s), the complete third derivative is the sum over the three partitions of 3:
\[
\begin{aligned}
\left(\prod_vW_v\right)'''(0)
={}&\sum_v W_v'''(0)\prod_{u\ne v}W_u(0)\\
&+3\sum_{v\ne w}W_v''(0)W_w'(0)
       \prod_{u\ne v,w}W_u(0)\\
&+6\sum_{v<w<z}W_v'(0)W_w'(0)W_z'(0)
       \prod_{u\ne v,w,z}W_u(0).
\end{aligned}
\]
Thus a genuine third-order arithmetic object must carry the 3, 2+1, and 1+1+1 jet strata, not just a single third derivative of one Green function.

## 4. Corrected arithmetic target

The right global object is a canonical third-jet determinant class for the incoherent local adjoint datum
\[
\mathbb W_{S,v}=\mathbb B_{S,v}^{\,0}\oplus H,
\]
with division quaternionic components at the three finite places and split signature (3,2) at infinity. Its local determinant sections must have the prescribed first and second jets, and its archimedean realization must be the exact Kummer/polylogarithmic Green period.

Its arithmetic realization must be built from the three coherent neighbors
\[
W_{S,q_i}=B_{S,q_i}^{\,0}\oplus H
\]
by a derived gluing/correspondence construction. Ordinary Hecke-level intersections on the fixed split W_U do not supply this gluing, because the coherent neighbors are different rational inner forms.

The desired theorem is an arithmetic Siegel–Weil identity of order three:
\[
\widehat{\deg}\bigl(\widehat{\mathcal Z}^{[3]}_{S,\gamma}\bigr)
=
c\cdot
\left.\frac{d^3}{ds^3}
\prod_v W_{T_\gamma,v}^{(S,\gamma)}(s)\right|_{s=0},
\]
with all local normalizations fixed independently of the right-hand side. Its f⊗f-projection must then be shown to equal
\(\lambda_{\rm NT,U}\circ\delta_U\) in the common determinant line.

This is the one global theorem still missing. The fixed split O(3,2) cycle remains a useful auxiliary lattice construction, but the standard Bruinier–Yang first-derivative formula does not close the third-order comparison.

## 5. Literature boundary

Bruinier–Yang prove the first-derivative arithmetic formula in the number-field orthogonal setting, including the Diff-set alternatives above.

Feng–Yun–Zhang prove a genuine higher Siegel–Weil formula for arbitrary derivative order on moduli of Hermitian shtukas over function fields. Their construction uses multi-leg shtukas, virtual zero-cycles, and graded perverse sheaves. They explicitly note that for r>1 no analogue of these shtuka spaces is presently known over number fields. This is a blueprint for the type of derived geometry needed here, not a theorem that can be imported into the BSD problem.

## References

- Bruinier–Yang, Arithmetic degrees of special cycles and derivatives of Siegel Eisenstein series, JEMS 23 (2021), Theorem 1.2 and Theorem 1.4.
- Feng–Yun–Zhang, Higher Siegel–Weil formula for unitary groups: the non-singular terms, Invent. Math. 235 (2024), especially Theorem 1.1 and §1.1.3.
- Pair-dependent relative-trace map and exact determinant: paper/bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md.
- Exact Kummer-polylogarithmic period: paper/bsd389_2026_12_08_KUMMER_POLYLOG_DERIVED_PERIOD.md.
