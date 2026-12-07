# BSD 389a1 — 7 December 2026: Kummer–Heegner realization of the rank-two block

## 1. Why use the Kummer surface rather than direct Jacquet–Langlands?

The rank-two comparison has source \(\Gamma^2U\), where \(U=E(\mathbf Q)_{\mathrm{free}}\). The direct transfer of the weight-two form \(f\) to the division quaternion algebra ramified at \(q_1,q_2\) is impossible: \(f\) is unramified at those good primes, while local Jacquet–Langlands from a division algebra has discrete-series image.

The geometric source should therefore remain split:
\[
X_0(389)\times X_0(389),
\]
with the isogeny graph retained as a correspondence. The three-prime CM-pair construction already supplies an isogeny-decorated pair of CM points, so it can be placed on an appropriate Hecke/isogeny correspondence of this split product.

## 2. The Kummer graph cycle

Let \(\mathscr D_n\) be a marked cyclic-isogeny correspondence in
\(X_0(389)\times X_0(389)\), with universal elliptic curves
\(\mathcal E,\mathcal E'\) and universal isogeny \(\eta:\mathcal E\to\mathcal E'\) of degree \(n\). After adding the finite markings needed for descent, form the Kummer family associated to
\[
A_\phi=(\mathcal E\times\mathcal E')/\operatorname{graph}(\phi)
\]
over \(\mathscr D_n\).

On a geometric fibre, the mixed graph divisor is
\[
D_\eta=[\Gamma_\eta]-[\mathcal E\times\{0\}]
-n[\{0\}\times\mathcal E'].
\]
It is orthogonal to both elliptic axes and has
\[
D_\eta^2=-2n.
\]
After the quotient and Kummer resolution, the normalized mixed class is the extra Picard direction \(z\); in Du's marked model its square is \(-n/h\), where \(h\) is the order of the quotient graph. The axes and the sixteen exceptional curves give the fixed Picard lattice, and \(z\) lies in its orthogonal complement.

These are not merely abstract lattice vectors. A decorated CM pair \((x,\eta,y)\) gives a CM point of \(\mathscr D_n\) together with the mixed divisor \(D_\eta\) on the Kummer fibre. Restricting the Kummer family to the isogeny curve \(\mathscr D_n\), the divisor over a CM point defines a codimension-two cycle on the resulting arithmetic threefold.

## 3. The candidate arithmetic pairing

For each \(\gamma\) in the three-prime groupoid, use the isogeny attached to
\[
I_\gamma=R_S\gamma,\qquad
R_{S,\gamma}=\gamma^{-1}R_S\gamma
\]
to form the corresponding marked Kummer-fibre cycle \(Z_\gamma\). Apply the two split modular projectors on the base:
\[
e_f\boxtimes e_f.
\]
This keeps the construction on the split modular product and avoids the invalid local JL transfer.

The proposed derived arithmetic intersection of these projected cycles should define
\[
\mathfrak G^{(2)}_{\mathrm{Kum-Heeg}}:
(\Gamma^2U)^{\otimes2}\longrightarrow\mathbf R.
\]
Its finite intersections are to be the two-prime Gross contributions. Its archimedean Green current must be the second Green cumulant \(g_2\), not the ordinary first-order Poincaré Green function. The rank-one \(q_0\)/anti-invariant factor is then paired with the already-known Gross–Zagier point \(S\).

The exact target is the rank-two determinant form
\[
\mathfrak G^{(2)}_{\mathrm{Kum-Heeg}}
=\lambda_{\mathrm{NT},U}\circ\delta_U,
\qquad
\delta_U:(\Gamma^2U)^{\otimes2}\to(\det U)^{\otimes2}.
\]
In the basis \(b_1=\gamma_2(P_1)\), \(b_2=\gamma_2(P_2)\),
\(b_3=P_1P_2\), its matrix must be
\[
\operatorname{Reg}_{\mathbf Q}(E)
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\]
This nine-entry identity is the exact finite certificate that the arithmetic pairing descends to the determinant line.

## 4. Why the 2026 Kuga–Sato results are relevant—and what they do not prove

Du's arXiv:2611.31153 provides three concrete geometric ingredients:

1. The mixed graph divisor \(D_u\) and its Scholl-projected powers are the actual geometric Heegner cycles, not formal lattice labels.
2. Isogeny graphs on families of Kummer surfaces satisfy Chow relations; the paper uses these relations to prove Chow-valued modularity and Abel–Jacobi modularity.
3. The arithmetic height of these cycles is computed by finite intersections and an archimedean Green kernel.

In particular, its Kummer construction over the product of two modular curves gives the correct split geometric setting for the isogeny-decorated CM pairs. Its isogeny-graph relations provide a possible replacement for direct quaternionic JL transfer.

There is, however, a precise limitation. Du's weight-two modular-curve formula is a first-derivative formula for a twist with root number \(-1\). For the trivial character of \(E=389a1\), \(L'(E,1)=0\), so the first-order Heegner lift vanishes. The theorem does not supply the required second-order class for the rank-two invariant block. The higher Kuga–Sato formulas concern \(\kappa\geq2\) newforms and do not automatically identify this weight-two \(f\otimes f\) component.

Thus the new object required here is a **derived Kummer–Heegner class**: the second-order arithmetic lift of the isogeny-graph series, with its Green current fixed by Monroe's \(g_2\).

## 5. The one remaining comparison theorem

The construction must prove that the derived Kummer class:
- is integral after the \(f\otimes f\) projector and the known \(40^2=1600\) normalization;
- has finite local intersections equal to the prescribed Gross weights;
- has real Green realization \(g_2\);
- induces the nine-entry determinant matrix above.

These are the finite, archimedean and integral realizations of one class, not separate research programmes. If the theorem holds, its scalar is \(\operatorname{Reg}_{\mathbf Q}(E)\); tensoring with the Gross–Zagier factor for \(S\) gives
\[
\det H_K^{\mathrm{BSD}}
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\]

**Status:** the Kummer graph cycle and the determinant target are explicit; the derived \(f\otimes f\)-projected arithmetic class and its height identity have not been constructed or proved. No full BSD conclusion is claimed.

## References

- T. Du, *Modularity of Heegner Cycles and Arithmetic Inner Products on Kuga–Sato Varieties*, arXiv:2611.31153v1 (23 Nov 2026): §§1.1–1.4, 4, 6, 9. In particular, the graph divisor and its Scholl powers are defined in §1.1; the Kummer construction and mixed Picard class are in §6.1; the isogeny-graph relations are in §§3–6; the local/archimedean height formula is in §9.2. https://arxiv.org/abs/2611.31153
- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15, §§16–18. https://doi.org/10.5281/ZENODO.24812054
- Existing project note: \`bsd389_2026_12_07_MIXED_ORDER_2_1_DETERMINANT_REDUCTION.md\`.
