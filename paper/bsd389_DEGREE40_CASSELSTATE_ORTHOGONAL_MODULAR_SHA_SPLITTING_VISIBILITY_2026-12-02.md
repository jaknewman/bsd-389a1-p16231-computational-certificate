# BSD 389a1 — the degree-40 modular projector splits the TRUE Cassels–Tate pairing orthogonally at every p>5; larger-prime Sha is entirely invisible at level 389

**Date: 2026-12-02. Exact global theorem using modular degree, duality and Mazur visibility.**
**STATUS:** Proven *arithmetic geometry*, valid for the ACTUAL p-primary Sha WITHOUT assuming its finiteness. It is an independent clarification/correction to the hoped-for degree-40 universal annihilator; **it does NOT close Sha finiteness or exact complex BSD**. Part of the split-injection conclusion was already established in the repository note on the degree-40 modular projector; the genuinely additional statements here are the exact Cassels–Tate pairing transfer, integral Rosati-orthogonal decomposition, and visibility vanishing.

## 1. Optimal quotient and source-grounded exact degree

Let E/Q: y²+y=x³+x²−2x (389a1), J=J0(389), and let
\[
  \pi:J\twoheadrightarrow E,\qquad
  \iota=\pi^\dagger:E\hookrightarrow J
\]
be the optimal quotient and its dual under the principal polarizations of the Jacobians.

The LMFDB 389a1 record lists optimal modular degree **40**. Mazur's *Three lectures about the arithmetic of elliptic curves*, Proposition 10, identifies the dual composite with multiplication by the modular degree:
\[
  \boxed{\pi\iota=[40]_E.}\tag{1}
\]
This is the classical Jacobian identity \(\varphi_*\varphi^*=[\deg\varphi]\), and is independent of BSD.

## 2. THEOREM: exact Sha splitting for ALL primes p≥7, without Sha finiteness

Fix p≥7 (including p=389). Let
\[
  A_p=\Sha(E/\mathbf Q)[p^\infty],\qquad
  M_p=\Sha(J/\mathbf Q)[p^\infty].
\]
The morphisms \(\pi,\iota\) preserve local solubility, so they induce natural maps on Sha with
\[
 \pi_*\iota_*=[40]:A_p\to A_p.
\]
Because 40 is a p-adic unit, [40] is an AUTOMORPHISM of any p-primary torsion group, including an infinite cofinitely generated group and its divisible part. Define
\[
 e_p=[40]^{-1}\iota_*\pi_*:M_p\to M_p.
\]
Then \(e_p^2=e_p\), \(\operatorname{im}e_p=\operatorname{im}\iota_*\), and \(\ker e_p=\ker\pi_*\). Thus
\[
 \boxed{
 M_p=\iota_* A_p\ \oplus\ \ker(\pi_*:M_p\to A_p).
 }\tag{2}
\]
The inverse from \(\iota_*A_p\) to \(A_p\) is \([40]^{-1}\pi_*\). THIS IS A SPLIT EMBEDDING, not an upper bound or annihilator of Sha(E).

Equation (2) also holds for true p∞ Selmer groups (as shown in the previous modular projector note), and for H¹ Galois modules under the same functorial compositions. No assumption on Sha finiteness is made.

## 3. NEW: exact Rosati-orthogonality and Cassels–Tate pairing factor 40

For abelian varieties equipped with principal polarizations, the Cassels–Tate pairings (possibly degenerate before quotienting by the maximal divisible subgroup) are functorial under dual morphisms:
\[
 \langle f_*x,y\rangle_B=\langle x,f^\dagger_*y\rangle_A.
\]
Here \(\iota^\dagger=\pi\) and \(\pi^\dagger=\iota\). Consequently for every x,y in A_p:
\[
\begin{aligned}
 \langle\iota_*x,\iota_*y\rangle_{J}
 &=\langle x,\iota^\dagger_*\iota_*y\rangle_{E}\\
 &=\langle x,\pi_*\iota_*y\rangle_{E}\\
 &=\boxed{40\,\langle x,y\rangle_{E}.}
\end{aligned}\tag{3}
\]
The two summands in (2) are ORTHOGONAL for the Cassels–Tate pairing, since for \(z\in\ker\pi_*\):
\[
 \langle\iota_*x,z\rangle_J
 =\langle x,\pi_*z\rangle_E=0.
\]
Furthermore \(e_p^\dagger=e_p\) on the p-primary part by \(\iota=\pi^\dagger\).

Hence, as paired p-primary groups (or on their quotients modulo their maximal divisible subgroups, where the pairing is perfect for a principally polarized elliptic factor),
\[
 \boxed{
 (M_p,\mathrm{CT}_{J})\cong
 (A_p,40\,\mathrm{CT}_{E})
 \ \perp\
 (\ker\pi_*,\mathrm{CT}_{J}|_{\ker\pi_*}).
 }\tag{4}
\]
The scalar 40 is a p-adic UNIT for every p≥7, so this is not a loss of information on the E-component.

**Scope clarification:** The pairing statement is an exact functorial isometry up to the factor 40; it does not prove that the underlying p-primary groups are finite or that their pairings are nondegenerate before quotienting divisible parts.

## 4. NEW: unconditional absolute invisibility at level 389 for ALL p≥7

For an optimal embedding \(\iota:E\hookrightarrow J\), the subgroup of classes of Sha(E) *visible in this fixed Jacobian J* is
\[
  \mathrm{Vis}_J(\Sha(E))=\ker\left(\iota_*:\Sha(E)\to\Sha(J)\right).
\]
Mazur, *Three lectures*, Proposition 13 and Corollary, proves generally that the visible part is annihilated by the modular degree \(\delta_E\).

For E=389a1, (1) gives a self-contained one-line proof: if \(x\in\ker\iota_*\), then
\[
 [40]x=\pi_*\iota_*x=0.
\]
Thus
\[
 \boxed{40\,\mathrm{Vis}_J(\Sha(E))=0,\qquad
 \mathrm{Vis}_J(\Sha(E))[p^\infty]=0\quad(p\ge7).}\tag{5}
\]

The SAME degree-40 geometry therefore implies the exact OPPOSITE of a hoped-for p-uniform Sha annihilator: *a possible p-primary Sha class for p≥7 must survive as a nonzero and orthogonal class in Sha(J); it CANNOT be killed by level-389 visibility.*

Do NOT confuse (5) with \(\Sha(E)[p^\infty]=0\); it concerns only the visible subgroup, which is zero automatically at those primes.

## 5. Why even the WHOLE fixed J0(389) is not a rank-zero shortcut

A detailed, historically established decomposition of the genus-32 Jacobian is
\[
 \boxed{
 J_0(389)\sim_{\mathbf Q} A_1\times A_2\times A_3\times A_6\times A_{20},
 \quad\dim A_d=d,
 }\tag{6}
\]
where \(A_1=E\). Stein's *The Modular Curve X0(389)*, Proposition 26.1.2, gives Mordell–Weil ranks **over their coefficient/Hecke rings** of \(2,1,1,1,0\) respectively; the associated Z-rank of J(Q) is
\[
  2\cdot1 + 1\cdot2 + 1\cdot3 + 1\cdot6 + 0\cdot20 = \boxed{13}.
\]
Thus J is NOT a rank-zero abelian variety for which one could invoke low-rank Euler-system arguments to annihilate all of Sha(J). In particular proving \(\Sha(J)[p^\infty]=0\) for large p would itself include, via (2), proving the same fact for E. Passing from E to J just embeds the open rank-two component into a larger object.

There is a separate rank-zero 20-dimensional factor \(A_{20}\), but (4) proves its p-primary Cassels–Tate contribution cannot cancel the E factor at p≥7 by a formal determinant or pairing argument. Numerical/order data for \(A_{20}\) do not imply vanishing of the separate E summand.

## 6. Consequence for the project's two actual BSD locks

- The modular degree 40 and its exterior square factor 1600 are **fully accounted for** by geometry and the exact Cassels–Tate polarization scaling, but this supplies neither a global annihilator of Sha(E) nor a denominator theorem for \(L''(E,1)/(2\Omega_E\,\mathrm{Reg}(E))\).
- A fixed modular object J and a Z[1/40]-idempotent do not supply the missing independent *rank-two derived zeta element* whose integral specializations would bound the genuine Selmer complexes at all p.
- The independently constructed unramified p² classfields in the previous note describe the inevitable Mordell–Weil contribution to the E[p]-isotypic part of the class groups, but do not constrain possible extra Sha characters; the modular splitting does not change this.

**Verdict:** this note closes an exact *Rosati–Cassels–Tate comparison* and rules out the fallacy "degree40 kills all Sha", but the globally uniform vanishing/finiteness and exact complex BSD coefficient equality remain unproved. It must NOT be advertised as a BSD proof.

## Sources
- LMFDB, modular degree 40, conductor, rank: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Mazur, *Three lectures about the arithmetic of elliptic curves*, Proposition 10 (modular degree), Proposition 13 and Corollary (visibility killed by degree): https://swc-math.github.io/aws/1998/98MazurLN.pdf
- Stein, *The Modular Curve X0(389)*, factor dimensions and ranks: https://wstein.org/Tables/389/389/node1.html ; full statement also in *Lectures on Modular Forms and Hecke Operators*, §26.1.3, https://wstein.org/books/ribet-stein/main.pdf
- Prasad–Shekhar on p-division-field class groups: https://arxiv.org/abs/1912.12928
- Existing [degree40 projector proof](bsd389_modular_degree40_global_projector_and_archimedean_measure_2026-12-02.md).
