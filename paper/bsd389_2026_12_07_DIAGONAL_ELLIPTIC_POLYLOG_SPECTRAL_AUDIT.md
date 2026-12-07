# BSD 389a1 — 7 December 2026: audit of the diagonal seed and the correct trilogarithmic object

## Scope

This note audits the proposed diagonal/polylogarithm route to the arithmetic comparison. It does **not** claim the BSD comparison is proved. It separates (i) the cohomological diagonal seed, (ii) the genuine order-two elliptic polylogarithm, and (iii) the still-missing Heegner-period identity.

## 1. Exact Künneth calculation: the bare diagonal is not the symmetric-square class

Let \(V=H^1(E_{\mathbb C},\mathbb Q)\), with symplectic basis \(a,b\) satisfying \(\int_E a\wedge b=1\). With the Künneth convention \(a\otimes b=\operatorname{pr}_1^*a\wedge\operatorname{pr}_2^*b\), the diagonal has
\[
[\Delta_E]_{1,1}=-a\otimes b+b\otimes a.
\]
Since \([-1]^*|_V=-1\),
\[
[\Gamma_{[-1]}]_{1,1}=a\otimes b-b\otimes a.
\]
Consequently
\[
\left[\frac{\Delta_E-\Gamma_{[-1]}}2\right]_{1,1}
=-a\otimes b+b\otimes a
\in \bigwedge\nolimits^2V\simeq\mathbb Q(-1),
\]
and its ordinary symmetric-square projection is zero:
\[
\operatorname{pr}_{\operatorname{Sym}^2V}
\left[\frac{\Delta_E-\Gamma_{[-1]}}2\right]_{1,1}=0.
\]

For \(E=389a1\), the \(f\)-isotypic \(H^1\)-space is two-dimensional. Thus the diagonal seed has a nonzero \(f\otimes f\) component, but that component is only the one-dimensional Tate line \(\bigwedge^2 H_f\); it does not supply the rank-three \(\operatorname{Sym}^2 H_f\) component needed by a trilogarithmic regulator.

This corrects the overly broad statement that “the diagonal has an \(f\otimes f\) component, therefore it solves the spectral obstruction.” It does not.

## 2. The correct object is the full order-two elliptic polylogarithm

The diagonal-minus-antidiagonal divisor is the zero-polylogarithm seed, not the whole weight-three class. Levin constructs the higher elliptic polylogarithm in higher K-theory: the symbol family has cancelling tame symbols, its adjacent residues recursively recover the lower polylogarithm, and its Hodge regulator realizes the elliptic polylogarithm. In particular, the diagonal/antidiagonal divisor appears in the proof of the zero-polylogarithm normalization, while the higher class is a distinct object.

For the trilogarithmic sector, the relevant coefficient is \(\operatorname{Sym}^2\mathcal H_f\), where \(\mathcal H_f\) is the \(f\)-isotypic rank-two local system. The elliptic-trilogarithm literature identifies two regulator functions on divisors, \(\mathcal L^E_{3,1}\) and \(\mathcal L^E_{3,2}\), and describes higher moment and local-height conditions conjecturally for the regulator lattice. This is the right representation-theoretic degree; it is not the bare Tate-valued diagonal class.

### A concrete Hecke check at \(2\)

For \(E: y^2+y=x^3+x^2-2x\), direct counting gives \(\#E(\mathbb F_2)=5\), hence \(a_2(f)=2+1-5=-2\). In the standard normalization, the symmetric-square Hecke coefficient is
\[
a_2(\operatorname{Sym}^2 f)=a_2(f)^2-2=2.
\]
The old modular unit \(V\) lies in the generalized \(T_2\)-eigenspace of eigenvalue \(3\). Thus the order-two symmetric-square coefficient is not in that Eisenstein generalized eigenspace: the particular \(T_2=3\) obstruction that killed the decomposable \(K_3\) symbol does not kill the \(\operatorname{Sym}^2 f\) coefficient. This is a spectral compatibility check, not yet a nonvanishing theorem for the specialized motivic class.

References:
- A. Levin, *Elliptic Polylogarithms in K-theory* (1994), §§1–3, especially Propositions 3.1–3.2: https://archive.mpim-bonn.mpg.de/id/eprint/4136/
- D. Zagier and H. Gangl, *Classical and Elliptic Polylogarithms and Special Values of L-Series* (MPIM 00-9), §10: https://people.mpim-bonn.mpg.de/zagier/files/mpim/00-9/fulltext.pdf

## 3. Why the standard \(E\times E'\) regulator theorem does not close the self-product case

Baba–Sreekantan construct classes in \(H^3_M(E\times E',\mathbb Q(2))\) and identify their regulators with \(L'(H^1(E)\otimes H^1(E'),1)\) when \(E\) and \(E'\) are non-isogenous. They explicitly treat the isogenous case separately: \(H^1(E)\otimes H^1(E)\) decomposes into the Tate factor and \(\operatorname{Sym}^2(E)\), and the corresponding Rankin convolution has a pole. Their non-isogenous theorem therefore cannot simply be specialized to \(E=E'\).

Reference: S. Baba and R. Sreekantan, *An analogue of circular units for products of elliptic curves*, Proc. Edinburgh Math. Soc. 47 (2004), Theorem 1.2 and §2.3, DOI 10.1017/S001309150200113X.

## 4. The single remaining comparison to test

The viable candidate is therefore not \((\Delta-\Gamma_{[-1]})/2\) by itself, nor the old decomposable symbol \(\Xi_R\). It is the **full order-two elliptic polylogarithm**, projected to \(\operatorname{Sym}^2\mathcal H_f\), then pulled/pushed through the actual Heegner-pair correspondence for \(389a1\).

The decisive identity to establish is the normalized real-period formula
\[
\mathscr R_{\mathrm{Heeg},f}
\bigl(\operatorname{pol}^{(2)}_{E}\bigr)(u)
=
-\int_0^{1/u}\operatorname{Li}_2(-t)\,d\log(1+t)
=g_2(u),
\]
including the cusp/end-point corrections and the exact rational period factor. The displayed integral identity for \(g_2\) is already known; what is not proved is that the Heegner-period transform of the motivic elliptic polylogarithm equals that integral.

After that identity, the same relative class must still be shown to have the prescribed three finite localization boundaries and to yield \(6\det(H_{ij})\). Those are not consequences of the Künneth calculation.

## Verdict

- **Proved in this audit:** the bare diagonal seed is Tate-valued in its \(f\otimes f\) Künneth component and has zero \(\operatorname{Sym}^2 H_f\)-projection.
- **Spectral compatibility check:** the order-two symmetric-square coefficient has \(T_2\)-eigenvalue \(2\), distinct from the old Eisenstein eigenvalue \(3\).
- **Available theoretical construction:** the full higher elliptic polylogarithm has a rational higher-K-theoretic realization with explicit tame-symbol cancellation. Levin's construction uses non-integral symbols/rational denominators; it does not supply the integral primitive lattice needed here.
- **Not proved:** its transfer to the \(389a1\) Heegner-pair correspondence, the exact \(g_2\) regulator identity, the three-place integral boundary compatibility, and the Néron–Tate determinant equality.

The route is narrowed to one precise object and one decisive period identity. The rational polylogarithm construction does not close integral primitivity, and no global BSD closure is claimed.
