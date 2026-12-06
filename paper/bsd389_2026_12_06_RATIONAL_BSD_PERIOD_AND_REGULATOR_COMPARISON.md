# BSD 389a1 — corrected rational BSD period and regulator comparison over Q(sqrt(-11))

**Audit correction:** 2026-12-06. This replaces the earlier inconsistent use of the base-change-invariant regulator as though it were the standard BSD regulator.

## 1. Period conventions

Let \(K=\mathbf Q(\sqrt{-11})\), so \(|D_K|=11\), and \(E^D=E^{-11}\). The raw complex area is
\[
\int_{E(\mathbf C)}\frac{i}{2}\omega_E\wedge\overline{\omega_E}
=\Omega_E^+|\Omega_E^-|.
\]
The BSD volume over a number field includes the global discriminant factor \(|D_K|^{-1/2}\) and the standard factor \(2\) at the complex place. Hence
\[
\Omega_{E/K}^{BSD}
=\frac{2}{\sqrt{11}}\Omega_E^+|\Omega_E^-|.
\]
Both \(E\) and \(E^D\) have positive minimal discriminant, so their real BSD periods include both real components:
\[
\Omega_E^{BSD}=2\Omega_E^+,\qquad
\Omega_{E^D}^{BSD}=\frac{2|\Omega_E^-|}{\sqrt{11}},
\]
using \(\phi^*\omega_E=i\sqrt{11}\,\omega_{E^D}\). Therefore
\[
\boxed{\Omega_{E/K}^{BSD}
=\frac12\Omega_E^{BSD}\Omega_{E^D}^{BSD}.}
\]
The raw complex area without the discriminant factor is \(\frac{\sqrt{11}}2\Omega_E^{BSD}\Omega_{E^D}^{BSD}\); it is not the discriminant-normalized BSD volume.

## 2. Mordell–Weil lattice index and both regulator conventions

The exact restriction-of-scalars calculation is now recorded in
paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md:
\[
E(K)_{\rm free}
=E(\mathbf Q)_{\rm free}\oplus\phi(E^D(\mathbf Q)_{\rm free})
\]
integrally, with index exactly one. The generators are
\[
P_1=(0,0),\quad P_2=(1,0),\quad
Q_D=(-11/4,117/8),\quad
S=\phi(Q_D)=(1/4,-1/2+\sqrt{-11}/8).
\]

The **absolute, base-change-invariant** Néron–Tate height satisfies
\[
\operatorname{Reg}^{abs}_{K}(E)
=\operatorname{Reg}_{\mathbf Q}(E)
 \operatorname{Reg}_{\mathbf Q}(E^D),
\]
because the \(+1\) and \(-1\) eigenspaces are orthogonal and the integral index is one.

The **standard BSD regulator over \(K\)** uses the non-normalized height. Every entry of the rank-three height matrix is twice the absolute height, so its determinant is multiplied by \(2^3=8\):
\[
\boxed{\operatorname{Reg}^{BSD}_{K}(E)
=8\operatorname{Reg}_{\mathbf Q}(E)
  \operatorname{Reg}_{\mathbf Q}(E^D).}
\]
Consequently,
\[
\boxed{\Omega_{E/K}^{BSD}\operatorname{Reg}^{BSD}_{K}(E)
=4\,
(\Omega_E^{BSD}\operatorname{Reg}_{\mathbf Q}(E))
(\Omega_{E^D}^{BSD}\operatorname{Reg}_{\mathbf Q}(E^D)).}
\]

**Correction of the previous version:** it stated \(\operatorname{Reg}_K=\operatorname{Reg}_E\operatorname{Reg}_{E^D}\) and deduced \(B_K=2B_EB_{E^D}\). That regulator was the absolute/base-change-invariant regulator, not the standard BSD regulator. The factor \(2\) is withdrawn as a standard-BSD quotient formula.

## 3. Conditional leading-term quotient identity

Artin formalism gives
\[
L(E/K,s)=L(E,s)L(E^D,s).
\]
Since the analytic ranks are \(2\) and \(1\),
\[
\frac{L'''(E/K,1)}{3!}
=\frac{L''(E,1)}{2!}L'(E^D,1).
\]
If the three BSD leading-term formulas hold and
\[
B_F=\frac{|\Sha(F)|\prod_v c_v}{|E(F)_{\rm tors}|^2},
\]
then the period-regulator identity above forces
\[
\boxed{B_K=\frac14 B_{\mathbf Q}(E)B_{\mathbf Q}(E^D).}
\]
This is conditional on the three BSD formulas; it is not an unconditional relation between the finite Sha, Tamagawa, or torsion factors.

## 4. What this closes—and what it does not

Closed exactly:
- the integral Mordell–Weil index in the restriction-of-scalars decomposition;
- the rank-three determinant-line decomposition
  \(\det M_K\simeq\det M_E\otimes M_D\);
- the raw complex area versus discriminant-normalized BSD period;
- the factor \(8\) in the standard BSD regulator and the resulting conditional quotient factor \(1/4\).

Not closed:
- the 2-primary comparison of \(\Sha(E/K)\) with the two rational-field Sha groups (the degree-four isogeny is not prime to \(2\));
- the rank-two BSD/Sha finiteness statement for \(E/\mathbf Q\);
- the higher Gross–Zagier arithmetic determinant comparison.

The exact index-one theorem removes the Mordell–Weil lattice ambiguity. It does not remove the finite Sha comparison or prove BSD.

## References
- paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md
- paper/bsd389_2026_12_06_DETERMINANT_LINE_DESCENT_TO_RANK2.md
- Brian Conrad, notes on Néron models and BSD, §6, formula (6.3), for the discriminant and complex-place factors: https://math.stanford.edu/~conrad/BSDseminar/Notes/L3.pdf#page=21
