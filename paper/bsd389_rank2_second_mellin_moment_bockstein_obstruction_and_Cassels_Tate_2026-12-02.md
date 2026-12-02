# 389a1: exact second Mellin moment, T²-Bockstein obstruction, and degree-40 Cassels–Tate compatibility

> **2026-12-02 CORRECTION — proper rank-two arithmetic target.** The $T^2$-Tor lemma below is a correct **generic algebraic obstruction to dividing a class by $T^2$**, but it is **NOT** the divisibility required by the actual rank-two cyclotomic Kato/Darmon construction. Burns–Kurihara–Sano (2024), §4.2 (arXiv:1910.07404, Proposition 4.5 and Definition 4.6), use cohomological augmentation order $r-1=1$ for rank $r=2$, and define a class in $H^1\otimes I/I^2$. The scalar analytic coefficient has order $2$ only *after* applying a regulator and taking another derivative. The correct two-stage construction, precise hypotheses, and the Sha-circularity audit are given in [rank-two FIRST derivative and two-stage regulator](bsd389_rank_two_Iwasawa_Darmon_FIRST_derivative_two_stage_regulator_2026-12-02.md). Do not use Section 2 below as a reason to require $z_\infty/T^2$ in $H^1_{\mathrm{Iw}}$.


**2026-12-02. Status: three independent rigorous reductions or algebraic lemmas, not a proof of Sha-finiteness or of the rank-two complex BSD formula.**

This note is intentionally **global** (analytic/comparison and prime-independent algebra); it does not revisit p=16231 or rerun already closed local certificates.

## 1. Exact analytic formula for the second complex leading coefficient

Fix the optimal curve
\[
E:\quad y^2+y=x^3+x^2-2x,\qquad N=389,
\]
and its normalized weight-two newform \(f(z)=\sum_{n\ge1}a_n e^{2\pi i n z}\).
The functional-equation sign is \(+1\), so the Fricke eigenvalue of \(f\) is \(-1\). Define
\[
\kappa=\frac{2\pi}{\sqrt{389}},\qquad F(y)=f(iy/\sqrt{389})=\sum_{n\ge1}a_ne^{-\kappa n y}.
\]
The Fricke relation reads \(F(1/y)=y^2 F(y)\).

With the standard completed function
\[
\Lambda(E,s)=389^{s/2}(2\pi)^{-s}\Gamma(s)L(E,s)
=\int_0^\infty F(y)y^{s-1}\,dy,
\]
split at \(y=1\) and substitute \(y\mapsto 1/y\) in the lower half:
\[
\boxed{\Lambda(E,s)
=\int_1^\infty F(y)(y^{s-1}+y^{1-s})\,dy.}\tag{1}
\]
The integral is absolutely convergent locally uniformly in \(s\), so differentiating twice gives
\[
\boxed{\Lambda''(E,1)=2\int_1^\infty F(y)(\log y)^2\,dy.}\tag{2}
\]
Here \(L(E,1)=0\) (the independently established exact analytic-rank-two input); by functional-equation parity \(L'(E,1)=0\). Thus the first two derivatives of the completion factor contribute nothing to \(\Lambda''(1)\), and \(\Lambda''(E,1)=\sqrt{389}\,L''(E,1)/(2\pi)\).

**Proposition 1 (exact complex coefficient):**
\[
\boxed{
\frac{L''(E,1)}{2}=
\kappa\int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy
=\kappa\sum_{n=1}^{\infty}a_n
\int_1^\infty e^{-\kappa ny}(\log y)^2\,dy.}\tag{3}
\]
This is an exact archimedean realization in the modular-form normalization; **no BSD statement is used**.

### A closed-form rigorous truncation error (no numerical extrapolation)

Let
\[
S_M=\kappa\sum_{n=1}^M a_n
\int_1^\infty e^{-\kappa ny}(\log y)^2\,dy.
\]
The standard bound \(|a_n|\le d(n)\sqrt n\le2n\) holds for a normalized weight-two eigenform with integral coefficients (Deligne at good primes, the local Hecke recurrences, and the bound \(d(n)\le2\sqrt n\)); the bad prime \(389\) satisfies the same crude bound.

For \(y\ge1\), \((\log y)^2\le(y-1)^2\), so
\[
\int_1^\infty e^{-\kappa ny}(\log y)^2dy
\le \frac{2e^{-\kappa n}}{(\kappa n)^3}.
\]
Therefore, for every \(M\ge1\),
\[
\boxed{
\left|\frac{L''(E,1)}2-S_M\right|
\le \frac{4e^{-\kappa(M+1)}}
{\kappa^2(M+1)^2(1-e^{-\kappa})}.}\tag{4}
\]
In particular, one can certify the second complex leading coefficient with explicit error using only finite modular-form coefficients and controlled transcendental evaluations. This does **not** make the resulting value rational or relate it to canonical heights.

### Combined normalization with modular degree

Let \(A_E=\frac i2\int_{E(\mathbf C)}\omega_E\wedge\bar\omega_E\). From modular degree 40 and Manin constant 1, the preceding branch proved
\[
4\pi^2\|f\|^2_{\mathrm{Pet}}=40A_E. \tag{5}
\]
Equations (3) and (5) provide independently normalized expressions for both the \(L''\)-term and the complex **area**. But neither equation contains the Néron–Tate height determinant \(\operatorname{Reg}(E)\); deriving
\(L''(1)/2=\Omega_E\operatorname{Reg}(E)\) from them would require a new, substantive global height/re\-ciprocity identity, not just changing variables.

## 2. Exact obstruction to lifting analytic T²-vanishing to a derived integral class

Let \(R=\mathbf Z_p[[T]]\), let \(M,N\) be finite free \(R\)-modules, and let
\[
\mathcal L:M\hookrightarrow N
\]
be an injective \(R\)-linear map. Put \(C=\operatorname{coker}(\mathcal L)\).

**Proposition 2 (second-order Bockstein/Tor obstruction).**
The map induced modulo \(T^2\) has kernel naturally identified with
\[
\boxed{
\ker(M/T^2M\to N/T^2N)
\simeq \operatorname{Tor}_1^R(C,R/(T^2))
\simeq C[T^2].}\tag{6}
\]
Consequently, for \(z\in M\) with \(\mathcal L(z)\in T^2N\):
\[
\boxed{
z\in T^2M
\quad\Longleftrightarrow\quad
[z]=0\text{ in }\operatorname{Tor}_1^R(C,R/(T^2)).}\tag{7}
\]

**Proof.**
Tensor the exact sequence \(0\to M\to N\to C\to0\) with \(R/(T^2)\).
Since \(N\) is free, the resulting long Tor sequence begins
\(0\to\operatorname{Tor}_1^R(C,R/(T^2))
\to M/T^2M\to N/T^2N\).
Also \(0\to R\xrightarrow{\cdot T^2}R\to R/(T^2)\to0\) is a free resolution because \(T\) is regular. Tensoring that resolution with \(C\) gives
\(\operatorname{Tor}_1^R(C,R/(T^2))=\ker(T^2:C\to C)=C[T^2]\). QED.

**Uniform formal countermodel** (valid over \(\mathbf Z[[T]]\), hence every \(\mathbf Z_p[[T]]\)):
\[
M=N=R,\qquad \mathcal L(x)=T^2x,\qquad z=1.
\]
Then \(\mathcal L(z)=T^2\) has a second-order zero, yet \(z\notin T^2M\). Indeed \(C=R/(T^2)\) and \(C[T^2]\ne0\).

**Meaning for derived zeta constructions.**
The vanishing of a scalar Coleman/Perrin–Riou image, even to exact order two, does not *by itself* divide an integral global Kato class by \(T^2\). For a real arithmetic regulator map, one must first exhibit an appropriate injective map (or work with the full derived Selmer complex), then determine the genuine kernel/obstruction rather than infer divisibility from the analytic zero. Proposition 2 is a **formal diagnostic**, not an assertion that the actual Kato map is injective or has this particular cokernel.

For a finite free \(N\), if \(\mathcal L(z)\in T^2N\), the **scalar/vector regulator derivative**
\[
\mathcal L^{(2)}(z):=\mathcal L(z)/T^2\in N
\]
is well-defined. It is **not** automatically a cohomological derivative \(z/T^2\in M\). This distinction is the exact bridge that a rank-two refined reciprocity theorem must establish.

A sufficient algebraic condition for *every* order-two regulator vanishing to lift is
\[
C[T^2]=0.
\]
It cannot be assumed: the above rank-one example disproves its automatic validity. Nor does it itself give a p-uniform Sha bound; a further comparison with the actual Selmer determinant/Fitting ideal is essential.

## 3. New exact Rosati/Cassels–Tate compatibility of the degree-40 projector

Write \(J=J_0(389)\), \(\pi:J\to E\) for the modular quotient, \(\iota:E\to J\) for its dual embedding under principal polarizations, and
\[
\pi\iota=[40]_E,\qquad e=\iota\pi/40.
\]
The Rosati adjoint of \(e\) is \(e^\dagger=e\), since \(\pi\) is adjoint to \(\iota\). Therefore the projector is self-adjoint over \(\mathbf Z_p\) for any \(p\nmid40\).

**Proposition 3 (pairing identity).**
For any prime \(p\) and \(x,y\in\Sha(E/\mathbf Q)[p^\infty]\), Cassels–Tate functoriality yields
\[
\boxed{
\langle \iota_*x,\iota_*y\rangle_J
=\langle x,(\pi\iota)_*y\rangle_E
=40\,\langle x,y\rangle_E.}\tag{8}
\]
For \(p\nmid40\), the direct summand \(\iota_*\Sha(E)[p^\infty]\) is orthogonal to \(\ker(\pi_*:\Sha(J)[p^\infty]\to\Sha(E)[p^\infty])\); the split decomposition follows from \((40^{-1}\pi_*)\iota_*=\mathrm{id}\).

**Proof.**
Functoriality for Cassels–Tate pairings on an abelian variety and its dual gives
\(\langle f_*x,y\rangle_B=\langle x,f^\vee_*y\rangle_A\), identifying dual abelian varieties via the chosen polarizations. Take \(f=\iota\), \(f^\vee=\pi\), and then \(y=\iota_* y'\), proving (8). If \(\pi_*w=0\) then \(\langle \iota_*x,w\rangle_J=\langle x,\pi_*w\rangle_E=0\). The splitting is already established by the degree relation. QED.

At the level of finite p-primary groups (or the nondegenerate Cassels–Tate quotients by the maximal divisible subgroups), the splitting is therefore compatible with the self-dual pairing. Nonetheless the identity remains compatible with **arbitrarily large or nonzero** \(\Sha(E)[p^\infty]\), and hence proves no nontrivial upper bound on its size.

## 4. Corrected comparison target: two separately needed nonformal inputs

The modular projector and equations (3)–(8) are established. To prove complete BSD for this curve, it is still necessary to:

1. Construct an **independent global integral derived Selmer/zeta object** (not merely divide a scalar image by \(T^2\)), and prove a uniform comparison with the *true*
\(\operatorname{Fitt}_{2,\mathbf Z_p}(\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee)\)
at all but finitely many \(p\), without assuming Sha-finiteness. The order-two lifting issue is now sharply expressed by (6) in models where a regulator map is injective. For actual Nekovář complexes a derived-category version, not a guessed scalar analogue, must be proved.
2. Establish the **exact higher-rank height/archimedean reciprocity** comparing (3) to \(\Omega_E\,\operatorname{Reg}(E)\), with integrality/normalization that identifies the same rational determinant line.

These are not consequences of (3)–(8). The low-corank rank-zero/one BSD results do not cover the known rank-two curve (the Selmer corank is at least two).

### Sources

- [LMFDB: elliptic curve 389.a1 data (degree=40, Manin constant=1, rank=2)](https://www.lmfdb.org/EllipticCurve/Q/data/389.a1)
- [Burns–Kurihara–Sano, *On derivatives of Kato's Euler system for elliptic curves*, Journal of the Mathematical Society of Japan 76 (2024), abstract](https://www.jstage.jst.go.jp/article/jmath/76/3/76_855/_article/-char/en) — its generalized Perrin–Riou relation is conjectural in arbitrary rank while certain order-of-vanishing results are established.
- [Existing degree-40 projector and area note](bsd389_modular_degree40_global_projector_and_archimedean_measure_2026-12-02.md)
- [Existing global diagonal Fitting criterion](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md)

**Verification status:** All displayed identities are deduced from stated known inputs by exact mathematics. No local computation was run. No statement of BSD completion or global Sha bound is made.
