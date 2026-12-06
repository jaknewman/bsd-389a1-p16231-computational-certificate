# BSD 389a1 — final archimedean and restriction-of-scalars status (2026-12-06)

## Exact results established

1. **Eisenstein source identified.** The relevant weight-one family is Gross–Zagier's \(E_t^{(1)}\) of level \(11\), dilated by \(N=389\), multiplied by \(\Theta_K\), and traced from level \(4279\) to level \(389\). The factor \(389^{-t}\) cancels the \(389^t\) in GZ unfolding.

2. **Correct projection level.** The \(389a1\)-newform projection is on \(\Gamma_0(389)\) after trace. The relevant cusp set has two elements, \(N_1=1,389\), not the four cusps of the untraced level-\(4279\) product.

3. **Exact cusp jets.** The two constant-term polynomials of the normalized trace family through order three are explicit in \(L^{(j)}(1,\chi_{-11})\), \(\log389\), \(\gamma\), and \(\zeta(3)\). The cusp matrix is
\[
C=\begin{pmatrix}1&389^{-2}\\1&1\end{pmatrix},
\qquad \det C=151320/151321.
\]
The corresponding order-three cusp-jet system is invertible.

4. **Ramified factor at 11.** Gross–Zagier's divisor formula gives exactly
\[
\sigma_0(n',t)(11^{vt}-\chi(n')11^{-vt})
\]
for the finite branch and
\[
\sigma_0(n',t)(11^{vt}+\chi(n')11^{-vt})
\]
for the archimedean branch, for \(n=11^vn'\). This closes Monroe Question 21.18.

5. **Archimedean special function.** The trilogarithmic expression for \(g_2\) is proved exactly from the integral and differential equation in Monroe Theorem 18.6 / Corollary 18.7.

6. **Canonical analytic projection.** Subtracting the unique two-cusp Eisenstein jets defines a canonical order-three holomorphic projection. Its \(389a1\)-component is
\[
\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1)
\]
by GZ unfolding and the rank-three vanishing. This proves the analytic identity for the canonical GZ analytic-continuation regularization. A compatibility proof with Monroe's numerical fitted finite-\(X\) prescription remains separate.

7. **Rational BSD period.** Including the global discriminant factor \(11^{-1/2}\), the correct BSD volume is
\[
\Omega_{E/K}^{BSD}=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD}.
\]
The earlier \(\sqrt{11}/2\) factor was the raw complex area relation, not the BSD volume.

8. **Restriction-of-scalars index.** Cremona's exact Mordell–Weil generator rows and seven exact 2-divisibility exclusions prove
\[
[E(K):E(\mathbf Q)+\phi(E^{-11}(\mathbf Q))]=1.
\]
The verification script is verification/bsd389_resof2_index_exact.py.

9. **Regulator factorization.** With absolute, field-invariant Néron–Tate heights,
\[
\operatorname{Reg}_K(E)=\operatorname{Reg}_{\mathbf Q}(E)\operatorname{Reg}_{\mathbf Q}(E^{-11}).
\]
Also
\[
\frac{L'''(E/K,1)}{3!}=
\frac{L''(E,1)}{2!}L'(E^{-11},1).
\]
Thus the BSD arithmetic quotients obey the exact reduction
\[
B_K=2B_{\mathbf Q}(E)B_{\mathbf Q}(E^{-11}).
\]

## Remaining global obstruction

The rank-one twist is the classical Gross–Zagier–Kolyvagin case. The global BSD/Sha finiteness problem therefore reduces to the rank-two curve \(E=389a1\) over \(\mathbf Q\), together with the arithmetic quotient comparison. The analytic/archimedean normalization and the Mordell–Weil lattice-index ambiguity are no longer blockers.

Monroe Question 17.5, the higher arithmetic determinant realization, is not proved by the analytic calculation. No proof of the rank-two Sha finiteness follows from the present certificates. This is the remaining genuinely global arithmetic obstruction.

## Repository

Branch: research/bsd389-archimedean-mellin-2026-12-06

- Exact two-cusp Eisenstein jets and ramified factor: paper/bsd389_2026_12_06_GZ_EISENSTEIN_CUSP_JETS_AND_RAMIFIED_11_FACTOR.md
- Canonical order-three projection: paper/bsd389_2026_12_06_CANONICAL_ORDER3_HOLOMORPHIC_PROJECTION.md
- Exact trilogarithmic Green function: paper/bsd389_2026_12_06_EXACT_TRILOGARITHMIC_GREEN_FUNCTION.md
- Rational period/regulator comparison: paper/bsd389_2026_12_06_RATIONAL_BSD_PERIOD_AND_REGULATOR_COMPARISON.md
- Restriction-of-scalars index one: paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md


10. **Integral determinant-line descent.** Since the Mordell–Weil index is one and \(Q_D=(-11/4,117/8)\) is a generator of \(E^{-11}(\mathbf Q)\), there is an integral isomorphism
\[
\det E(K)\simeq \det E(\mathbf Q)\otimes E^{-11}(\mathbf Q).
\]
Contraction by the dual of \(Q_D\) reduces a rank-three derived class over \(K\) to a rank-two determinant class over \(\mathbf Q\). This bypasses the need for a separate rank-three higher Gross–Zagier formula merely to formulate the final BSD problem. The exact target theorem is the existence and all-prime primitivity of this integral rank-two derived zeta element, equivalently a rank-two Euler-system / Perrin–Riou leading-term comparison.

See paper/bsd389_2026_12_06_DETERMINANT_LINE_DESCENT_TO_RANK2.md.


11. **K2 norm-kernel symbol.** The modular unit
\[
V=389^{-3}\left(\frac{\eta(z)}{\eta(389z)}\right)^{12}
\]
has \(\operatorname{Norm}_\phi(V)=1\), proved from the Fricke identity and \(\deg\phi=40\). For the explicit \(w_4\), the symbol \(\kappa_4=\{V,\phi^*w_4\}\) has at least two nontrivial tame residues: Riemann–Hurwitz gives at least 196 unramified preimages over its eight-point divisor, while \(\deg(V-1)=194\). Hence \(\kappa_4\ne0\) but \(\operatorname{Cor}(\kappa_4)=0\).

12. **Tame-residue height formula.** For the family of norm-kernel symbols attached to divisors containing \(nT\), the tame residue at an unramified point \(x_{n,T}\) is \(V(x_{n,T})\). Functorial height theory gives
\[
\lim_{n\to\infty}\frac{h(V(x_{n,T}))}{n^2}
=\frac{194}{40}\widehat h_E(T)
=\frac{97}{40}(2\widehat h_E(T)).
\]
Polarization recovers the Néron–Tate bilinear pairing and hence \(\operatorname{Reg}(E/\mathbf Q)\). This is an exact residue-height realization of the regulator, not a comparison with \(L''(E,1)\).

13. **Remaining reciprocity.** The K2 symbol is ramified, so the ordinary unramified Beilinson regulator does not apply directly. The missing theorem is a relative/secondary regulator identity comparing the tame-residue height determinant (with all archimedean and finite boundary terms) to the canonical third-order Gross–Zagier pairing. No global BSD or Sha-finiteness conclusion follows from the K2 result alone.

See:
- paper/bsd389_2026_12_06_K2_KERNEL_TRANSFER_AND_RESIDUE_HEIGHT_REGULATOR.md
- verification/bsd389_k2_residue_symbol_exact.py
- results/bsd389_k2_residue_symbol_and_height_PASS_2026-12-06.md
