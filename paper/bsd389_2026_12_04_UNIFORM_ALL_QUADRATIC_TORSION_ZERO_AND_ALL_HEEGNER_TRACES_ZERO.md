# BSD 389a1 — Two *global* theorems: torsion vanishes over EVERY quadratic field, and the classical Heegner trace vanishes over EVERY Heegner field

**4 December 2026. This is a self-contained theorem using established input facts, not a proof of BSD.** It strictly strengthens the earlier calculation for the single field K=Q(sqrt(-11)) and, decisively, excludes the entire **untwisted classical Heegner trace** strategy (as opposed to derived/ring-class-character Heegner classes).

## Setup: two independent established inputs

Let
\[
E/\mathbf Q:\quad y^2+y=x^3+x^2-2x,
\quad N_E=389,\quad \Delta_{\rm min}=389.
\]

The necessary established properties are:

- **Galois:** for every rational prime \(\ell\), \(\rho_{E,\ell}(G_{\mathbf Q})=\mathrm{GL}_2(\mathbf F_\ell)\). The LMFDB entry 389.a1 explicitly states that every \(\ell\)-adic representation has maximal image (in particular, every mod-\(\ell\) image is full), and records its adelic image of index 2 (a Serre-curve phenomenon). This is an external input, NOT derived from computations in this note. https://www.lmfdb.org/EllipticCurve/Q/389a1/
- **Analytic:** \(\operatorname{ord}_{s=1}L(E,s)=2\). The same LMFDB entry lists analytic rank 2. Its established rank-two functional equation gives \(w(E/\mathbf Q)=+1\).

Both items have independent supporting certificates in this repository. No BSD leading-coefficient identity or Sha-finiteness assumption is made.

## Theorem A — uniform quadratic torsion rigidity

**For EVERY quadratic number field F/Q, real or imaginary, \(E(F)_{\rm tors}=0\).**

**Proof.** Suppose a nonidentity torsion point \(P\in E(F)\) exists. Multiplying by an integer yields a nonidentity \(\ell\)-torsion point \(Q\in E(F)[\ell]\) for some prime \(\ell\). By full surjectivity of \(\rho_{E,\ell}\), the orbit of each nonzero vector in \(E[\ell]\cong\mathbf F_\ell^2\) is the entire set of \(\ell^2-1\) nonzero vectors; hence
\[
  [\mathbf Q(Q):\mathbf Q]=\ell^2-1\ge3.
\]
But \(\mathbf Q(Q)\subseteq F\) implies \([\mathbf Q(Q):\mathbf Q]\le2\). Contradiction. \(\square\)

**Scope:** This theorem treats all quadratic number fields *simultaneously*, not just the previously checked K=-11. It is not a theorem about full torsion in extensions of degree >=3, and in fact this curve acquires 2-torsion over a cubic field, consistent with \(\ell^2-1=3\) for \(\ell=2\).

## Theorem B — global annihilation of the ordinary Heegner trace

Let \(K=\mathbf Q(\sqrt D)\), where \(D<0\) is a fundamental discriminant, \(\gcd(D,389)=1\), and \(\chi_D(389)=+1\); this is exactly the classical Heegner hypothesis for conductor \(389\).

Let \(P_K\in E(K)\) be the **untwisted, conductor-one classical Heegner trace** obtained from the modular parametrisation \(X_0(389)\to E\) and a Heegner divisor over the Hilbert class field, with the usual Heegner/Gross–Zagier normalization (changing the trace by rational torsion would not affect the conclusion since no torsion exists).

**Claim:**
\[
\boxed{P_K=O_E \quad\text{for EVERY such }K.}
\]

**Proof.**

(1) By Artin formalism,
\[
 L(E/K,s)=L(E/\mathbf Q,s)\,L(E^{(D)}/\mathbf Q,s).
\]
Since \(\operatorname{ord}_{s=1}L(E,s)=2\), the product vanishes to order **at least two**, independently of *any* arithmetic or analytical property of the twist. Hence \(L'(E/K,1)=0\). In fact the Heegner root-number hypothesis gives a stronger vanishing order at least 3, as shown below.

(2) The original Gross–Zagier theorem relates
\[
  L'(E/K,1)=c_{E,K}\,\widehat h(P_K),
  \qquad c_{E,K}\ne0.
\]
All regulator and period normalisations can be absorbed in \(c_{E,K}\), and it is unnecessary to know its numerical value; nonzero is enough. Thus \(\widehat h(P_K)=0\), so \(P_K\) is a torsion point.

(3) By Theorem A, \(E(K)_{\rm tors}=0\). Hence \(P_K=O_E\). \(\square\)

**Independent root-number refinement.** For any negative fundamental D coprime to 389,
\[
 w(E^{(D)}/\mathbf Q)
 = w(E/\mathbf Q)\chi_D(-389).
\]
For a Heegner field \(\chi_D(389)=+1\) and \(\chi_D(-1)=-1\), so
\[
 w(E^{(D)}/\mathbf Q)=-1.
\]
Therefore the analytic order of the twist is at least one (indeed odd), and
\[
 \boxed{\operatorname{ord}_{s=1}L(E/K,s)\ge3}
\]
for *every* such K. More specifically, the base-change order is 3 exactly when the twist has analytic rank 1, but no such additional equality is needed to prove \(P_K=0\).

References on the sign under the Heegner hypothesis:
- *Root numbers and parity phenomena*, Bulletin LMS (2023), §2.3: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.12931
- LMFDB 389a1, Galois image and BSD invariant data: https://www.lmfdb.org/EllipticCurve/Q/389a1/

## What this proves for the *actual* Iwasawa research programme

It is **false** to infer from \(P_K=0\) that the big Heegner class \(y_\infty\in\mathrm{Sel}(\mathbb T)\) is zero, or that its first derivative at augmentation is zero. In fact nontrivial ring-class characters may give nonzero Heegner classes, and a class vanishing at augmentation can still have a nontrivial derivative. Our theorems say only:
\[
 \text{classical Heegner specialization }y_0=0
 \quad\text{for EVERY Heegner }K,
\]
with a proof independent of \(\Sha\).

**Global obstruction eliminated:** changing K within the Heegner hypothesis will NEVER produce a nonzero *classical* base Heegner trace for E=389a1. The correctly targeted first nontrivial derived coefficient is therefore intrinsically necessary. One must construct its nonvanishing by genuinely new arithmetic, without equating its order to the (already known) complex analytic rank or assuming Sha-finiteness.

This is a structural theorem about the **entire family of Heegner fields**, not a finite local-prime check. It also removes the need to repeat the two-place torsion counting previously done for K=-11 in analogous fields.

**What remains UNPROVED:** derived Heegner/Kato low-degree nonvanishing, all-prime finiteness of Sha(E/Q), and the independent exact complex BSD equality
\[
 L''(E,1)/2=\Omega_E\,\mathrm{Reg}(E)\#\Sha(E/\mathbf Q).
\]

**VERDICT:** ALL_QUADRATIC_TORSION_RIGIDITY_PASS; ALL_CLASSICAL_HEEGNER_TRACES_IDENTICALLY_ZERO_PASS; ALL_TRUE_DERIVED_HEEGNER_FIRST_ORDER_NONVANISHING_OPEN; GLOBAL_SHA_FINITE_OPEN; EXACT_COMPLEX_BSD_OPEN.
