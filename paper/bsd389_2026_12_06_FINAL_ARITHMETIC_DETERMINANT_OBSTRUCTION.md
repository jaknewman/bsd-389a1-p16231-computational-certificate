# BSD 389a1 — the single remaining arithmetic determinant obstruction

**Date:** 2026-12-06  
**Purpose:** state the exact arithmetic theorem still needed after the canonical analytic third-derivative identity.

## 1. Restriction of scalars removes no hidden Mordell–Weil index

Let \(K=\mathbb Q(\sqrt{-11})\), \(E=389a1\), and \(E^{-11}\) be the quadratic twist. The natural isogeny
\[
\Psi:E\times E^{-11}\longrightarrow \operatorname{Res}_{K/\mathbb Q}E
\]
has geometric kernel \(E[2]\) and degree \(4\). The rational Mordell–Weil decomposition has index one:
\[
E(K)_{\rm free}
=E(\mathbb Q)_{\rm free}\oplus
\phi(E^{-11}(\mathbb Q))_{\rm free}.
\]
The ranks are \(2\) and \(1\), respectively. Thus the rank-three regulator over \(K\) is the product of the rank-two and rank-one regulators, with only the standard degree-two height scaling.

## 2. Period and regulator factors are fixed

With the standard BSD normalization,
\[
\Omega_{E/K}^{BSD}
=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD},
\]
and
\[
\operatorname{Reg}^{BSD}_{K}(E)
=8\,\operatorname{Reg}_{\mathbb Q}(E)
\operatorname{Reg}_{\mathbb Q}(E^{-11}).
\]
Consequently, if the three BSD leading-term formulas hold and
\[
B_F=\frac{|\Sha(F)|\prod_v c_v}{|E(F)_{\rm tors}|^2},
\]
then
\[
\boxed{
B_K=\frac14 B_{\mathbb Q}(E)B_{\mathbb Q}(E^{-11}).
}
\tag{2.1}
\]
This is a conditional identity of BSD quotients; it is not an unconditional comparison of the Sha or Tamagawa factors.

The earlier factor \(2\) was the result of using the base-change-invariant height regulator in place of the standard BSD regulator. It is not the standard BSD quotient relation.

## 3. What the analytic theorem now supplies

The canonical Rankin/Hecke construction proves
\[
\frac{(f,H^{(3)})}{(f,f)}
=\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1)
\]
for the canonical cusp-corrected Hecke regularization. The archimedean normalization and all traced cusp jets are fixed. The \(p=5\) primitive Kummer wedge is also established conditionally on the exact Stage XXVII arithmetic certificate.

These facts determine the analytic leading term and one \(p\)-adic specialization. They do not determine the finite global group \(\Sha(E/\mathbb Q)\).

## 4. The one remaining theorem

Because the rank-one twist is in the Gross–Zagier–Kolyvagin range, the unresolved global arithmetic content is the rank-two BSD determinant for \(E/\mathbb Q\). In determinant-line language, one must construct, independently of \(\Sha\), a primitive integral derived zeta element
\[
\mathcal Z_E^{(2)}\in\Delta_{\rm mot}(E/\mathbb Q)\otimes_{\mathbb Q}\mathbb Q,
\qquad
\operatorname{real}_p(\mathcal Z_E^{(2)})
\in\det_{\mathbb Z_p}C_f(E/\mathbb Q,\mathbb Z_p)^{-1}

\]
whose \(p\)-adic realizations are integral and primitive at every relevant prime and whose archimedean realization is the Néron–Tate determinant of a basis of \(E(\mathbb Q)\).

The required reciprocity statement is not merely nonvanishing:
\[
\operatorname{per}_\infty(\mathcal Z_E^{(2)})
\quad\text{must equal the exact rank-two leading-term element,}
\]
with the already-fixed real period, Manin/isogeny, torsion, and Tamagawa normalizations. Its integral \(p\)-adic realizations must identify the finite cohomology of the Selmer complex, not just one specialization modulo \(5\).

If this theorem is proved, the determinant formula identifies the remaining finite Selmer factor and gives the rank-two BSD leading term. Conversely, proving the exact leading-term formula is precisely the arithmetic content of this theorem. It is therefore the higher Gross–Zagier/Bloch–Kato determinant comparison, not another local computation.

## 5. What does not close it

- The \(p=5\) class \(D_{5,K}\notin(5,T)M\) proves a primitive first-layer specialization, conditional on Stage XXVII. It does not construct a single global integral determinant-line element compatible at every prime.
- The norm-kernel \(K_2\) symbol is nonzero and has zero corestriction, but its residue-height identity is not a map to the full Bloch–Kato determinant line.
- The analytic third-derivative identity fixes the archimedean side but does not prove the arithmetic determinant comparison.

**Conclusion:** the analytic half is now closed under the canonical Hecke/cusp-corrected definition. The remaining global BSD obstruction is exactly the primitive integral rank-two derived zeta element and its archimedean Néron–Tate reciprocity. No global Sha finiteness or complete BSD proof is claimed.
