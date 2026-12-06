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

- If the original Monroe finite cutoff is retained unchanged, prove its coefficientwise convergence to the canonical Hecke/cusp-corrected finite part. This is a regularization-equivalence issue, not an obstruction to the canonical Rankin identity.
- Construct a primitive integral rank-two derived zeta element in the full Bloch–Kato determinant line, independently of \(\Sha\), and prove its archimedean realization is the rank-two Néron–Tate determinant. The \(p=5\) Kummer wedge is one specialization test, not a global determinant-line element.
- Prove the higher Gross–Zagier arithmetic determinant comparison. This is the remaining BSD leading-term obstruction; the nonzero norm-kernel \(K_2\) symbol and the canonical analytic identity do not supply it.

The final arithmetic reduction and exact missing theorem are stated in paper/bsd389_2026_12_06_FINAL_ARITHMETIC_DETERMINANT_OBSTRUCTION.md.

**Status:** the Rankin pairing for the newly defined canonical projection is exact. The identification with Monroe's original per-pair regularization (hence Conjecture 17.4(a) as stated) and, decisively, the arithmetic determinant comparison remain open. Global BSD and global finiteness of \(\Sha(389a1/\mathbb Q)\) are not claimed.
