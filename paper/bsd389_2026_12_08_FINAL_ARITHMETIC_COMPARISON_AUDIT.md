# BSD 389a1 — 8 December 2026: audit of the final arithmetic comparison

## Scope

This note addresses only the remaining global arithmetic comparison for
\[
E=389a1,\qquad K=\mathbf Q(\sqrt{-11}),\qquad
E(K)_{\rm free}=U\oplus V,\quad \operatorname{rank}U=2,\ \operatorname{rank}V=1.
\]
Assume the analytic third-derivative identity of Monroe's Conjecture 17.4(a) for the purpose of isolating the arithmetic part. No local-prime computations are reopened.

The target on the rank-two block is
\[
\mathfrak H^{(2)}_{f\otimes f}
\stackrel{?}{=}\lambda_{\rm NT,U}\circ\delta_U,
\qquad
\delta_U:(\Gamma^2U)^{\otimes2}\longrightarrow(\det U)^{\otimes2}.
\]
In the basis \(\gamma_2(P_1),\gamma_2(P_2),P_1P_2\), the target matrix is
\[
\operatorname{Reg}_{\mathbf Q}(E)
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\]
Tensoring its scalar with the rank-one Gross–Zagier factor for \(Q_D\) gives
\[
\det H_K^{\rm BSD}
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,\widehat h_{E^{-11}}(Q_D).
\]

## 1. Audit of the current candidates

### 1.1 The ordinary Poincaré biextension is not yet the missing object

The rigidified Poincaré biextension on \(E\times E^\vee\), with its canonical metric, realizes the ordinary Néron–Tate pairing. Its determinant metric on \(\det U\) is therefore the desired regulator by definition.

But this does not identify the third-order CM-pair coefficients with that metric. The relative-trace maps
\[
\Phi_{S,\gamma}:B_S^0\longrightarrow\mathfrak{sl}(K)
\]
are rational linear isomorphisms; their integral Fitting defects
\[
\mathfrak d_{S,\gamma}
=\frac{(389d)^2I_\gamma}{\operatorname{nrd}(\gamma)}
\]
measure lattice indices. They do not define a metric, a height, or a canonical \(s\)-deformation of the Poincaré biextension. In particular, they do not determine the scalar \(\operatorname{Reg}_{\mathbf Q}(E)\).

The notation \(\mathcal P_{X,q,s}\) for a deformed Poincaré metric must therefore not be treated as a constructed object until its line bundle, connection, metric, and descent data have actually been defined.

### 1.2 The ordinary first-order theta lift stops at rank one

For this curve \(L(E,1)=L'(E,1)=0\). Monroe's §11.1 explains that the trace-zero derived Heegner construction removes the trivial character; its nontrivial finite-order character components give first-derivative Gross–Zagier terms, but cannot recover \(L''(E,1)\). The ordinary arithmetic theta lift on \(X_0(389)\) likewise gives a first derivative, so changing its normalization cannot turn it into the required second-order class.

### 1.3 The ordinary product-cycle and higher-Chow shortcuts do not close the gap

The product of two degree-zero derived Heegner divisors on \(X_0(389)^2\) has zero Albanese image and is expected to be torsion in the Albanese kernel after tensoring with \(\mathbf Q\). The elementary higher-Chow regulator route targets a near-central value, not the central leading term needed here. These are structural obstructions, not missing finite calculations.

### 1.4 The new Kuga–Sato theorem is not the required theorem

Du's 2026 arithmetic inner-product theorem for Kuga–Sato cycles assumes \(\kappa\ge2\) and computes \(L'(G,\chi_\Delta,\kappa)\) for a weight-\(2\kappa\) newform \(G\). Its Kummer-surface case \(\kappa=2\) concerns weight four. The weight-two case \(\kappa=1\) is the ordinary Gross–Zagier first derivative. Neither case is the second derivative \(L''(E,1)\) of the weight-two form attached to 389a1. The Kummer graph geometry is useful input, but it does not supply the missing rank-two determinant comparison.

## 2. The exact object that would close the arithmetic part

The needed object is a **determinant-valued derived arithmetic theta class**, constructed without using any \(L\)-value:
\[
\widehat{\mathfrak Z}^{(2)}_{E,K}
\in
\widehat{\mathcal L}_{U},
\qquad
\mathcal L_U=(\det U)^{\otimes2},
\]
or, equivalently, a Hecke-equivariant arithmetic generating series with coefficients in this metrized determinant line.

Its construction must have all four properties as one theorem:

1. **Geometric definition independent of \(L\)-functions.** It is built from the isogeny-decorated CM-pair groupoid, the pair-dependent relative-trace maps, and a genuine derived arithmetic cycle/complex. It cannot be defined by declaring its degree to equal the regulator.
2. **Finite realization.** Its local determinant/Fitting data are the Gross lengths, their higher moments, the centered Gross–Keating profiles where needed, and the exact pair-dependent integral defects. The normalizations at the ramified prime 11 must be retained.
3. **Archimedean realization.** Its canonical metric has second Green coefficient \(g_2\) on the indefinite neighbor and the compact angular dilogarithm on the definite neighbor, with the same rational normalization as the finite components.
4. **Global determinant identity.** Its arithmetic degree is exactly
   \[
   \widehat{\deg}\bigl(\widehat{\mathfrak Z}^{(2)}_{E,K}\bigr)
   =
   \operatorname{Reg}_{\mathbf Q}(E)
   \]
   in the BSD normalization, equivalently its induced bilinear form on \((\Gamma^2U)^{\otimes2}\) is \(\lambda_{\rm NT,U}\circ\delta_U\).

This is a higher arithmetic Gross–Zagier/Siegel–Weil identity over a number field. It is the arithmetic content of Monroe's Question 17.5, not a consequence of the quaternionic relative-trace isomorphism alone.

### 2.1 The algebraic determinant-complex skeleton

For each decorated pair define the two-term integral complex
\[
\mathcal C_{S,\gamma}^{\bullet}
=
\left[
R_S^0\xrightarrow{\ \Theta^\flat_\gamma\ }
\operatorname{Bil}_0(\mathcal O_K,\mathbf Z)
\right],
\]
in degrees \(0,1\), where
\[
\Theta^\flat_\gamma(x)(a,b)
=\operatorname{trd}_{B_S}
\!\left(x\,\bar\gamma\,\iota(b)\gamma\iota(a)\right).
\]
It is injective with finite cokernel, and
\[
\#H^1(\mathcal C_{S,\gamma}^{\bullet})
=\mathfrak d_{S,\gamma}
=\frac{(389d)^2I_\gamma}{\operatorname{nrd}(\gamma)}.
\]
Its determinant line is
\[
\det\mathcal C_{S,\gamma}^{\bullet}
=
\det\operatorname{Bil}_0(\mathcal O_K,\mathbf Z)
\otimes
\det(R_S^0)^{-1}.
\]
Thus the relative-trace construction does give a genuine integral determinant-complex skeleton, rather than only a rational vector-space map.

For a fixed Hecke index \(r\), let \(\mathcal P_r\) be the finite set of decorated pairs contributing to that coefficient and form
\[
\mathcal C_r^\bullet=\bigoplus_{(S,\gamma)\in\mathcal P_r}
\mathcal C_{S,\gamma}^{\bullet}.
\]
The determinant functor is multiplicative under direct sums, while arithmetic degree is additive. Consequently, if each pair-complex is equipped with a canonical adelic determinant metric, the degree of \(\det\mathcal C_r^\bullet\) is the sum of the per-pair contributions in Monroe's coefficient.

This identifies exactly where the missing structure must enter: a canonical spectral/Green metric on these determinant complexes, varying in the Rankin parameter \(s\), whose finite jets are the local Gross moments and whose archimedean second jet is \(g_2\). The underlying integral complexes and their Fitting ideals are defined; the metric family and its compatibility with Hecke correspondences are not yet constructed. This distinction prevents the Fitting index from being mistaken for the height comparison.

## 3. A concrete archimedean structure: the Green-coordinate second moment

Monroe's Green-coordinate identity gives, with
\[
G_0=\log(1+u^{-1}),\qquad
w(G)=(e^G-1)^{-1},\qquad
\ell(G)=\log\frac{w(G)}{w(G_0-G)},
\]
the exact expression
\[
g_2(u)=\frac12\int_0^{G_0}\ell(G)^2\,dG-\zeta(2)G_0.
\]
Thus \(g_2\) is a renormalized second moment of the log-ratio of the two reflected Green coordinates. The finite local factors likewise have explicit logarithmic moments. This gives a precise candidate for the archimedean component of the derived arithmetic theta class: it must be the second jet of a canonical adelic Green/resolvent object, not an arbitrary metric perturbation.

The third-order local product has the formal jet identity
\[
6[s^3]\prod_v\left(\sum_{j=0}^3
\frac{W_{v,S,\gamma}^{(j)}(0)}{j!}s^j\right).
\]
The product rule explains the \(|S|=3\) coefficient \(6\prod_{q\in S}\ell_q\), the one-prime higher moments, and the archimedean terms. What is not established is that this analytic local product is the metric realization of the determinant-valued arithmetic class in §2.

## 4. The 1600 criterion: what it does and does not prove

The modular projection denominator \(40^2=1600\) is an algebraic lattice fact. By itself it does not imply
\[
1600\,\Xi_E\in\mathbf Z.
\]
An integral projector is unchanged if the real metric on its image is rescaled by an arbitrary positive real number; the regulator metric is archimedean data. Therefore the integrality statement requires the global derived class, a primitive integral structure, and an exact archimedean reciprocity/product formula. It cannot be inferred from modular degree and congruence number alone.

If that exact integrality theorem is proved, the existing rigorous interval
\[
0.9999230069151<\Xi_E<1.0000761857286
\]
does force \(1600\Xi_E=1600\), hence \(\Xi_E=1\). The interval is a final uniqueness step, not a proof of integrality.

## 5. Status

**Closed:** the algebraic relative-trace correspondence and its pair-dependent integral defect; the determinant-line target; the exact local third-jet formula; the explicit Green-coordinate second moment.

**Not closed:** the existence of the determinant-valued derived arithmetic theta class with the finite and archimedean realizations in §2, and its global degree identity.

Consequently the arithmetic comparison is not yet proved, and BSD must not be declared complete. The next and only task is to construct that one class and prove its determinant identity. No new small-prime work, no return to \(p=16231\), and no further auxiliary local computations are called for.

## References

- S. Monroe, Version 15 (3 Dec 2026), §§11.1–11.3, 17.3–17.5, 18.6: https://www.academia.edu/182814262/Explicit_Kolyvagin_classes_and_the_anticyclotomic_Selmer_module_of_the_rank_two_curve_389a1_at_p_5
- T. Du, *Modularity of Heegner Cycles and Arithmetic Inner Products on Kuga–Sato Varieties*, arXiv:2611.31153v1 (23 Nov 2026): https://arxiv.org/abs/2611.31153
- Existing project note: \`bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md\`.


## 5. Pairwise Kummer symbol and exact local/archimedean matching (8 Dec update)

The new Kummer calculation gives a closed classical-polylogarithm expression:
\[
g_2(u)=\frac16G^3+\zeta(2)G+G\operatorname{Li}_2(y)
+2\operatorname{Li}_3(y)-2\zeta(3),
\quad
G=-\log y,\quad y=\frac{u}{1+u}.
\]
For Monroe's indefinite pair \(\gamma\), Theorem 18.2 gives
\[
N(\xi_\gamma)=389n,\quad
N(\eta_\gamma)-N(\xi_\gamma)=11m,\quad
u_\gamma=\frac{N(\xi_\gamma)}{11m}.
\]
Consequently
\[
y_\gamma=\frac{N(\xi_\gamma)}{N(\eta_\gamma)}
=\frac{389n}{11m+389n}\in\mathbf Q^\times.
\]
The same theorem gives the ideal
\(\mathfrak a_\gamma=\xi_\gamma\mathfrak n^{-1}\) of norm \(n\), whose local valuations produce Monroe's exact quadratic profile \(\lambda(\gamma)\). The first-order product formula is therefore
\[
g_0(u_\gamma)=\log\frac{N(\eta_\gamma)}{N(\xi_\gamma)}
=-\log y_\gamma=-\sum_p v_p(y_\gamma)\log p.
\]
Thus the rational Kummer argument and the finite ideal are attached to the same decorated pair.

For inert \(q\), the indefinite and definite local second moments obey
\[
\lambda_q=(4m_q^2-1)\log^2q=\ell_q^2-\log^2q,
\qquad
\kappa_q=(4m_q^2-3)\log^2q=\ell_q^2-3\log^2q,
\]
so \(\kappa_q=\lambda_q-2\log^2q\). At \(11\), both are \(v_{11}(n)^2\log^2 11\). This is an exact local rank-defect identity; its interpretation as the two additional adjoint directions is plausible, but its identification with the normalized Whittaker factor is not yet proved.

The pairwise archimedean-plus-mixed coefficient is now explicitly
\[
G_\gamma^3+6G_\gamma\operatorname{Li}_2(y_\gamma)
+12\operatorname{Li}_3(y_\gamma)-12\zeta(3)
+3\bigl(\gamma_E^2+3\zeta(2)+\lambda(\gamma)\bigr)G_\gamma,
\quad G_\gamma=-\log y_\gamma.
\]
No unevaluated archimedean integral remains.

The trace-splitting audit also identifies a canonical index \(2\):
\(\mathbf ZI+\mathfrak{sl}(\mathcal O_K)\) has index \(2\) in
\(\operatorname{End}_{\mathbf Z}(\mathcal O_K)\), because
\(\operatorname{tr}(I)=2\). This is the integral source of the half-trace in \(\Phi_\gamma\), and must be combined with the index-two divided-power Kummer lattice before fixing the final determinant normalization.

**Updated status:** the pairwise scalar Kummer period, rational argument, ideal-theoretic local second moments, and the two index-two lattice defects are now explicit. The only remaining mathematical statement is still the Hecke-equivariant global determinant identity identifying the sum of these pairwise classes with \(\lambda_{\rm NT,U}\circ\delta_U\), together with the exact analytic normalization in Monroe's Conjecture 17.4(a). This remains open; it is not a consequence of the local formulas or of the interval for \(\Xi_E\).

See bsd389_2026_12_08_KUMMER_POLYLOG_DERIVED_PERIOD.md, §§8–14, for the detailed derivations.



## 6. Exact determinant of the relative-trace map (8 Dec continuation)

In the basis \((1,\omega)\) of \(\mathcal O_K\), the trace Gram matrix is
\[
G_K=\begin{pmatrix}2&1\\1&-5\end{pmatrix},\qquad \det G_K=-11.
\]
Writing \(\beta\in\operatorname{Bil}_0\) as
\(B=\left(\begin{smallmatrix}0&b\\c&d\end{smallmatrix}\right)\), the map
\(B\mapsto T-\frac12\operatorname{tr}(T)I\), \(T=G_K^{-1}B\), has determinant
\[
-\frac1{121}
\]
in the integral bases \((b,c,d)\) and \((H,E,F)\). Consequently
\[
|\det\Phi_\gamma|
=\frac{\mathfrak d_{S,\gamma}}{121m^3}
=\frac{(389d)^2I_\gamma}{121m^4}.
\]
This proves that the half-trace does not contribute an additional factor \(2\) to the actual rank-three relative-trace determinant. The remaining explicit lattice correction is the index-two divided-power Kummer lattice.

The calculation is recorded in section 7 of bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md and cross-referenced in section 14 of the Kummer-period note.



## 7. The divided-power index cancels in the pulled-back adjoint determinant

The invariant trace-form Gram determinant is \(2\) in the divided-power adjoint basis and \(8\) in the index-two jet basis. The relative-trace map determinant simultaneously changes from \(1/121\) to \(1/242\). Therefore
\[
2(1/121)^2=8(1/242)^2.
\]
So the Kummer index-two lattice is essential for integral monodromy, but it does not automatically introduce a factor \(4\) into the pulled-back rank-three determinant. The modular denominator should not be changed from \(1600\) to \(6400\) by this lattice change alone. The remaining integrality statement is \(1600\Xi_E\in\mathbf Z\), which is still not proved.



## 8. Rational shape of the BSD pairing is now forced

The integral adjoint identification
\[
\Gamma^2U\simeq\mathfrak{sl}(U)\otimes\det U
\]
takes the invariant form \(-\operatorname{tr}(XY)\) exactly to \(\delta_U\). The \(3\)-dimensional \(\operatorname{Sym}^2\) representation of \(\operatorname{SL}_2\) is irreducible, so its invariant symmetric bilinear form is unique up to scalar. Hence a basis-independent Hecke-equivariant global arithmetic pairing on this determinant module must be
\[
\mathcal H_{\rm ar}=c_E\,\delta_U.
\]
The full matrix comparison is reduced to one scalar. The required scalar is \(\operatorname{Reg}_{\mathbf Q}(E)\); the remaining proof is to construct the integral Hecke-projected derived class and establish the scalar's exact normalization. The interval for \(\Xi_E\) then forces equality if \(1600\Xi_E\in\mathbf Z\) is proved. That integrality is still open.



## 9. Status against Monroe v15

The current public Version 15 of Monroe's paper still labels the closed trilogarithmic form of \(g_2\) as a numerical identification (checked to 12 digits), while Conjecture 17.4(a) remains open pending exact kernel normalization/regularization and Question 17.5 remains open. The differential-equation integration in the Kummer note now gives an exact proof of the classical formula
\[
g_2(u)=\frac16G^3+\zeta(2)G+G\operatorname{Li}_2(y)+2\operatorname{Li}_3(y)-2\zeta(3),
\quad G=-\log y,\quad y=u/(1+u).
\]
This closes that specific archimedean closed-form identification. It does **not** close the exact regularization of the full Rankin–Selberg kernel or the global arithmetic intersection identity.

