# BSD 389a1 — consolidated research checkpoint (2026-12-06)

## Exact results advanced in this checkpoint

1. **Primitive \(p=5\) rank-three Kummer wedge.** Conditional on the exact Stage XXVII identity and Monroe v15 Proposition 7.5, the finite-layer specialization is \(\kappa_1(P_1+2P_2)\). The relation-space calculation proves \(\kappa_1(P_1),\kappa_1(P_2),\kappa_1(P_3)\) independent, hence
   \[
   \Phi_1(T^3z_\infty)\wedge\kappa_1(P_2)\wedge\kappa_1(P_3)
   =\kappa_1(P_1)\wedge\kappa_1(P_2)\wedge\kappa_1(P_3)\ne0.
   \]
   A chosen contraction exists on this three-dimensional Kummer span, but it is not a canonical contraction on the full Selmer determinant line. See paper/bsd389_2026_12_06_P5_PRIMITIVE_DETERMINANT_WEDGE.md.

2. **Canonical Gross–Zagier trace Eisenstein family.** For \(D=-11,N=389,k=1\), Gross–Zagier Proposition 2.4 gives
   \[
   \mathcal E_u(z)=E_u^{(1)}(11z)+\frac{1}{i\,11^{u+1/2}}E_u^{(-11)}(z)
   =i\,11^{-u-1/2}E_u^{(-11)}(z).
   \]
   The trace to level \(389\) reduces the four level-\(4279\) cusp classes to two cusp classes for the newform pairing. The constant term at infinity of the traced family is
   \[
   C_\infty^{GZ}(u;y)=\frac12\left[
   L(1+2u,\chi)(389y)^u
   -\left(\frac{\pi}{11}\right)^{2u}
   \Gamma(1+u)\Gamma(1-u)L(1-2u,\chi)(389y)^{-u}
   \right].
   \]
   The second traced cusp constant, including all \(12\) trace cosets, is
   \[
   C_0^{GZ}(u;y)=\frac1{2\cdot389}\left[
   (11^u-11)L(1+2u,\chi)y^u
   -\left(\frac{\pi}{11}\right)^{2u}
   \Gamma(1+u)\Gamma(1-u)L(1-2u,\chi)(11y)^{-u}
   \right].
   \]
   Both third-order jets are exact cubic logarithmic polynomials recorded in paper/bsd389_2026_12_06_GROSS_ZAGIER_TRACE_CUSP_JET.md.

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

- Prove coefficientwise that Monroe's Mellin finite part (with the scalar fixed by the exact §11.2 convention) equals the \(f_{389a1}\)-isotypic projection of the traced Gross–Zagier family, including the complete theta factor and all cusp/scattering terms.
- Construct the global arithmetic intersection or relative-regulator object for the derived Heegner data and prove that its archimedean realization is the rank-two Néron–Tate determinant. The nonzero function-field \(K_2\) symbol does not supply this comparison.
- Construct a primitive integral rank-two derived zeta element in the full Bloch–Kato determinant line, compatible for every prime. The \(p=5\) Kummer wedge is one specialization test, not a global determinant-line element.

**Status:** several normalization and specialization subproblems are now exact, but Conjecture 17.4(a), the higher Gross–Zagier arithmetic comparison, and global BSD/Sha finiteness for \(389a1/\mathbf Q\) remain open. No global BSD proof is claimed.
