# BSD 389a1 — consolidated research checkpoint (2026-12-06)

## Exact results advanced in this checkpoint

1. **Primitive \(p=5\) rank-three Kummer wedge.** Conditional on the exact Stage XXVII identity and Monroe v15 Proposition 7.5, the finite-layer specialization is \(\kappa_1(P_1+2P_2)\). The relation-space calculation proves \(\kappa_1(P_1),\kappa_1(P_2),\kappa_1(P_3)\) independent, hence
   \[
   \Phi_1(T^3z_\infty)\wedge\kappa_1(P_2)\wedge\kappa_1(P_3)
   =\kappa_1(P_1)\wedge\kappa_1(P_2)\wedge\kappa_1(P_3)\ne0.
   \]
   A chosen contraction exists on this three-dimensional Kummer span, but it is not a canonical contraction on the full Selmer determinant line. See paper/bsd389_2026_12_06_P5_PRIMITIVE_DETERMINANT_WEDGE.md.

2. **Canonical Rankin/Hecke regularization and exact third-derivative scalar.** With \(N=389\), \(D=-11\), \(t=s-1\), Gross–Zagier Proposition (1.2) gives the traced family
   \[
   \Phi_t=N^{-t}\operatorname{Tr}_{N}^{11N}
   \bigl(\Theta_K(z)E_t^{(1)}(Nz)\bigr)
   \]
   and
   \[
   (f,\Phi_t)=\frac{\Gamma(1+t)}{(4\pi)^{1+t}}
   L^{(389)}(1+2t,\chi)L(E,1+t)L(E^{-11},1+t).
   \]
   Define
   \[
   \mathscr F_t=\frac{\sqrt{11}}{2\pi L^{(389)}(1+2t,\chi)}\Phi_t.
   \]
   Since \(L(E,s)L(E^{-11},s)\) has order \(3\) at \(s=1\),
   \[
   \boxed{(f,\mathscr F^{(3)}_0)=
   \frac{\sqrt{11}}{8\pi^2}L'''(E/K,1).}
   \]
   The two cusp constants of the normalized family and their cubic jets are exact; the unnormalized cusp prefactor is \(1/(2N)\), confirmed against Gross–Zagier Proposition (6.8). The level-389 old-Eisenstein cusp matrix is
   \[
   \begin{pmatrix}1&389^{-2}\\1&1\end{pmatrix},
   \quad \det=1-389^{-2}\ne0,
   \]
   so the degree-three cusp correction is uniquely solvable. Gross–Zagier's Hecke-trick projection then gives a canonical coefficientwise finite part of the full Fourier expansion, retaining \(r(11m\pm389n)\). An exact Rankin pairing is proved for the **new canonical cusp-corrected Hecke holomorphic projection**. This is not yet a proof of Monroe v15 Conjecture 17.4(a) for the per-pair object of Definition 17.3: coefficientwise equality between that pair decomposition (including all finite, archimedean, three-prime and cusp terms) and the canonical projection remains to be proved. The original finite exponential cutoff with fitted nuisance terms is not yet proved equivalent to this canonical definition. An earlier local-only two-pole Mellin residue calculation is withdrawn because it omitted the shifted theta factor \(r(11m+389n)\) and used the finite-term ramified-\(11\) sign instead of the archimedean one. Full proof and exact jets: paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md; symbolic audit: results/bsd389_canonical_rankin_hecke_regularization_PASS_2026-12-06.md.

3. **Three-prime local normalization.** At \(n=154\), the ramified factor is \(\ell_{11}=\log 11\), not \(2\log 11\). With \(\ell_2=2\log2\), \(\ell_7=2\log7\), Proposition 17.2 gives \(6\ell_2\ell_7\ell_{11}\) per pair. Theorem 18.4 counts two pairs, so the aggregate is \(155.2457404664\ldots\), exactly the §18.3 value. There is no factor-two contradiction. See paper/bsd389_2026_12_06_THREE_PRIME_FACTOR_TWO_AUDIT.md.

4. **BSD period and regulator conventions corrected.** The raw complex volume is
   \[
   \Omega_\infty(E/K)=\frac{\sqrt{11}}2\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD},
   \]
   while the discriminant-normalized BSD period is
   \[
   \Omega_{E/K}^{BSD}=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD}.
   \]
   The standard BSD regulator uses the non-normalized height; over a degree-two field and rank three it is
   \[
   \operatorname{Reg}^{BSD}_K=8\operatorname{Reg}_{\mathbf Q}(E)
   \operatorname{Reg}_{\mathbf Q}(E^{-11}).
   \]
   Hence, conditional on the three BSD formulas, \(B_K=\frac14 B_{\mathbf Q}(E)B_{\mathbf Q}(E^{-11})\). The earlier \(B_K=2\) statement used the base-change-invariant regulator and was not the standard BSD quotient relation. See the corrected period and determinant notes.

5. **Norm-kernel \(K_2\) symbol.** The modular-unit symbol \(\kappa_4=\{V,\phi^*w_4\}\) is nonzero by the \(196>194\) tame-residue count and has zero corestriction because \(\operatorname{Norm}_\phi(V)=1\). Its Fricke partner has the same nontrivial tame residue (not the inverse). The associated residue-height family recovers the Néron–Tate quadratic form by the exact degree ratio \(194/40\). This is a height identity, not yet a secondary regulator or higher Gross–Zagier reciprocity. See paper/bsd389_2026_12_06_K2_KERNEL_TRANSFER_AND_RESIDUE_HEIGHT_REGULATOR.md.

## Exact remaining obstructions

- **Analytic identification:** prove coefficientwise that the per-pair object of Monroe v15 Definition 17.3 (all finite and archimedean terms, the complete shifted theta factor, ramified-11 signs, three-prime terms and cusp constants) equals the new canonical Hecke projection. The original fitted exponential cutoff is not proved to converge to it. Until this is done, Conjecture 17.4(a) as stated remains open.
- **Derived p-adic coefficient:** the global primitive Mordell–Weil determinant \(\Theta_E=P_1\wedge P_2\) and, for every good non-anomalous p, a primitive strict Selmer line \(Z_p\) are already constructed. What is missing is the integral comparison of the actual generalized-Kato/derived Heegner class \(\kappa_p^{DR}=c_p^{DR}Z_p\): prove \(c_p^{DR}\ne0\) for all but finitely many p, determine its exact valuation against the Selmer Fitting ideal, and cover ordinary, supersingular and residual-exceptional primes. Nonzero gives p-primary finiteness under the published auxiliary hypotheses; the correct unit/valuation is needed to determine the finite Sha order.
- **Archimedean arithmetic reciprocity:** construct the higher Gross–Zagier pairing of Question 17.5 and prove that its real realization is the Néron–Tate determinant, with exact finite local and period factors. This is the rank-two BSD leading-term obstruction.
- **Quadratic descent at 2:** the Mordell–Weil lattice index and period/regulator conventions are now fixed, but the degree-four restriction-of-scalars isogeny does not identify the 2-primary Sha factors. A descent to E/Q must treat that comparison separately.

The exact frontier is recorded in paper/bsd389_2026_12_06_FINAL_ARITHMETIC_DETERMINANT_OBSTRUCTION.md.

**Status:** the canonical Rankin pairing, global Mordell–Weil determinant, index-one base-change lattice and primitive strict Selmer shadows are established in their stated scopes. The original per-pair analytic identification, derived coefficient/Fitting comparison, higher Gross–Zagier reciprocity, all-prime Sha finiteness and complete BSD remain open.


## 2026-12-06 addendum — exact local Green function

The trilogarithmic closed form for the archimedean coefficient \(g_2\), which Monroe v15 §18.5 had marked as a numerical identification, is now proved exactly by differentiating the polylogarithmic expression, using the dilogarithm identity
\[
\operatorname{Li}_2\!\left(\frac{x}{1+x}\right)
=-\operatorname{Li}_2(-x)-\frac12\log^2(1+x),
\]
and imposing the \(O(u^{-2})\) boundary condition selected by the hypergeometric family. The exact proof is committed in
paper/bsd389_2026_12_06_EXACT_TRILOGARITHMIC_GREEN_PROOF.md.

This removes the local special-function uncertainty. It does **not** prove the global arithmetic pairing of Question 17.5, the equality of Monroe's original finite-cutoff regularization with the canonical Hecke finite part, or BSD.


## 2026-12-06 — rank-three special-homomorphism construction

A canonical rank-three quadratic lattice has now been extracted from each definite quaternionic pair. For
\[
B_S=K+Kj,\quad j^2=-389d,\quad
\gamma=\alpha+\beta j,\quad
m=N(\alpha)+389dN(\beta),\quad
A=N(\alpha)-389dN(\beta),
\]
the three elements \(\gamma,\gamma\sqrt{-11},\sqrt{-11}\gamma\) have Gram matrix
\[
T_\gamma=
\begin{pmatrix}
m&0&0\\
0&11m&11A\\
0&11A&11m
\end{pmatrix},
\qquad
\det T_\gamma=44\cdot389\,m\,n\,N(\alpha).
\]
Here \(n=11dN(\beta)\). This is the explicit rank-three quadratic datum for the desired derived Heegner intersection.

A new exact local input is available: He–Zhu, arXiv:2612.03101, prove that on the product of two Drinfeld spaces, the derived intersection of the three special divisors attached to any nondegenerate rank-three lattice equals the derivative of the corresponding local representation density (Theorem 1.2.1(ii)). This is the correct kind of local geometry for a rank-three comparison at odd ramified places.

The construction and the precise unproved dictionary/global identity are documented in
paper/bsd389_2026_12_06_ARITHMETIC_COMPARISON_RANK3_SPECIAL_CYCLES.md.

Still open: global moduli realization of \(L_\gamma\), local integral embeddings and matching to Monroe's factors (including 2 and 11), archimedean Green-current identification, and the global \(f\otimes f\) arithmetic theta/height identity. No BSD conclusion is claimed.


### Clifford invariant and standard-cycle obstruction

The ternary lattice \(L_\gamma\) diagonalizes as
\[
\langle m,44N(\alpha),44\cdot389d\,N(\beta)\rangle.
\]
Its even Clifford algebra is exactly
\[
C^+(L_\gamma)\simeq(-11,-389d)=B_S.
\]
Therefore the standard rank-three special cycle on \(\mathrm{Ell}\times\mathrm{Ell}\) has local obstruction set \(S\); Chen–Zhu's Lemma 8.2.2(d) allows a nonempty rank-three cycle only when this set is a singleton. For \(|S|=3\), the ordinary split modular-surface cycle is empty and cannot account for the nonzero \(6\prod_{q\in S}\ell_q\) contribution.

This rules out the naive ordinary special-cycle construction. The desired object must be a genuinely multi-place inner-form/relative derived class retaining all three ramified places. The full Clifford calculation and the exact scope limitation of the He–Zhu split local model are recorded in
paper/bsd389_2026_12_06_ARITHMETIC_COMPARISON_RANK3_SPECIAL_CYCLES.md.


## 2026-12-06 — multi-place motivic comparison target

The ordinary rank-three special cycle on \(\mathrm{Ell}\times\mathrm{Ell}\) is insufficient for \(|S|=3\): Chen–Zhu Theorem 14.2.1 gives \(g(T,y)=0\) for positive-definite rank-three \(T\), and if \(Z(T)=\varnothing\) the arithmetic degree is zero. Our \(T_\gamma\) is positive definite and has \(C^+(T_\gamma)=B_S\). Thus the nonzero three-prime term requires a genuinely relative/multi-place object.

A precise candidate is a relative \(K_3\)/weight-three higher-Chow class on the arithmetic threefold \(Y=\mathcal X_0(389)^2\), with vertical \(K_2\)-boundaries at all \(q\in S\), archimedean regulator \(g_2\) (and the compact angular term), and an \(f\otimes f\) regulator equal to \(3!\det H_{\rm NT,K}\). The earlier norm-kernel \(K_2\) symbol \(\kappa_4\) supplies candidate boundary data, but the global lift and its primitivity are not proved.

The determinant expansion gives an exact sub-target: write the local Néron height matrices \(H_v\) on the basis \(P_1,P_2,S\), so \(H_{\rm NT}=\sum_vH_v\). The fully mixed contribution of three rank-one local forms \(H_{q_i}=\ell_{q_i}u_{q_i}u_{q_i}^t\) to \(3!\det H_{\rm NT}\) is
\[
6\ell_{q_1}\ell_{q_2}\ell_{q_3}\det[u_{q_1},u_{q_2},u_{q_3}]^2.
\]
Thus Monroe's \(6\prod\ell_q\) predicts a local rank-one primitivity/unimodularity condition on the three local directions. This condition is not yet proved.

Full formulation: paper/bsd389_2026_12_06_MULTIPLACE_RELATIVE_K3_REGULATOR_TARGET.md.


### Explicit K3 transfer-kernel lift

On \(Y=X_0(389)^2\), for each non-torsion \(R\in E(K)\) the moving K2 symbol
\[
\kappa_R=\{V,\phi^*w_R\}
\]
lifts to the explicit Milnor K3 symbol
\[
\Xi_R=\{p_1^*V,p_1^*(\phi^*w_R),p_2^*V\}.
\]
The projection formula and \(\operatorname{Norm}_\phi(V)=1\) give the exact identity
\[
\operatorname{Cor}_{\phi\times\mathrm{id}}(\Xi_R)=0.
\]
At \(x_{n,T}\) above \(nT\), its iterated horizontal/cusp boundary is \(V(x_{n,T})^{194}\), whose normalized Weil height recovers
\[
\mathcal B(T)=\frac{194}{40}\widehat h_E(T)=\frac{97}{40}H(T).
\]
Polarization recovers the full Néron–Tate bilinear pairing. Thus the K3 family is nonzero for sufficiently large multiples and its boundary regulator already recovers the rank-three height matrix.

The exact trilogarithmic kernel also has the iterated-integral form
\[
g_2(u)=-\int_0^{1/u}\operatorname{Li}_2(-t)\,d\log(1+t),
\]
which is structurally compatible with the K2–K1 cup product defining \(\Xi_R\).

The remaining comparison is now precise: compute the full relative regulator of \(\Xi_R\), including all vertical boundaries and endpoint corrections, identify its archimedean component with \(g_2\), and prove that its \(f\otimes f\) regulator is \(3!\det H_{\rm NT,K}\). See
paper/bsd389_2026_12_06_EXPLICIT_TRANSFER_KERNEL_K3_SYMBOL.md.


The exact comparison target is now expressed in the certified basis \(P_1,P_2,S\):
\[
H_{ij}=\frac{10}{97}\big(\mathcal B(P_i+P_j)-\mathcal B(P_i)-\mathcal B(P_j)\big)
=\langle P_i,P_j\rangle_{\mathrm{NT},K},
\]
and the desired identity is
\[
\widehat h^{(3)}(c_f)\stackrel{?}{=}3!\det(H_{ij}).
\]
The right-hand determinant is fixed by the iterated-boundary height construction; the unproved step is the equality of the full relative K3 regulator (including vertical and archimedean terms) with Monroe's complete \(f\otimes f\)-projected pair sum.
