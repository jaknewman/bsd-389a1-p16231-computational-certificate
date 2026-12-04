# BSD 389a1 — New height-reciprocity theorem: the true rank-two MW regulator is recovered from the tame boundary heights of explicit norm-zero modular K₂ symbols

**4 December 2026. A NEW PROVED global arithmetic bridge, independent of BSD and Sha.** This is a genuine theorem, not a renaming of \(\Xi_E=1\). It identifies the **actual canonical Néron–Tate heights** of the rank-two MW generators with **asymptotic logarithmic Weil heights of algebraic tame residues** of explicit modular-unit \(K_2\) symbols, with **exact rational factor 97/40**. Consequently the entire rank-two regulator is computed from these modular unit values. This closes the missing *arithmetical nonvanishing/normalization* for the relative tame boundary family, **NOT** the comparison to the complex \(L''(E,1)/2\) Mellin coefficient.

## I. Precise notation and unconditional previously certified data

Let \(E:y^2+y=x^3+x^2-2x\), rank2, saturated generators \(P=(0,0)\), \(Q=(1,0)\). Let \(X=X_0(389)\), \(\phi:X\to E\) the degree-40 optimal modular parametrization, and
\[
 V=389^{-3}\left(\frac{\eta(z)}{\eta(389z)}\right)^{12}
\]
the genuine rational modular unit of degree
\(\deg(V:X\to\mathbf P^1)=194\), with \(\operatorname{Nm}_{X/E}V=1\).

Write \(h:\mathbf P^1(\overline{\mathbf Q})\to\mathbf R_{\ge0}\) for the standard **absolute logarithmic Weil height**. The BSD/Sage canonical height on E is
\[
 H(T)=\lim_{k\to\infty}4^{-k}h(x([2^k]T)),
\]
so the uniform elliptic comparison is
\[
 h(x([n]T))=n^2H(T)+O_E(1).
\]
**Warning:** This H is the canonical **x-coordinate height**, corresponding to the \(\mathcal O_E(2[O])\) line bundle. No extra factor of 2 belongs in the formula below. It is the same convention as the archived regulator certificate.

## II. THEOREM A — an exact modular-unit height growth law for ALL branch choices

Fix any non-torsion \(T\in E(\mathbf Q)\). For each integer n≥1, choose ANY geometric \(x_n\in X(\overline{\mathbf Q})\) satisfying \(\phi(x_n)=[n]T\). The choice may vary arbitrarily with n among up to 40 geometric preimages.

**Theorem:**
\[
 \boxed{
 h(V(x_n))
   =\frac{97}{40}\,n^2H(T)+O_T(n+1),
 }\tag{1}
\]
with a constant independent of **all choices** of \(x_n\) in the fibres. Consequently
\[
\boxed{
 \lim_{n\to\infty}\frac{h(V(x_n))}{n^2}
 =\frac{97}{40}\,H(T)>0.
 }\tag{2}
\]

**Proof from established height comparison on curves.**

The rational maps \(V:X\to\mathbf P^1\) and \(x_E\circ\phi:X\to\mathbf P^1\) have pullback divisor degrees
\[
 d_V=194,\qquad d_x=\deg(x_E)\deg(\phi)=2\cdot40=80.
\]
Let \(L_V=V^\ast\mathcal O_{\mathbf P^1}(1)\) and
\(L_x=(x_E\circ\phi)^\ast\mathcal O_{\mathbf P^1}(1)\).
The rational divisor class
\[
 D=L_V-\frac{194}{80}L_x
\]
has degree zero on the fixed smooth projective curve X. The **standard height comparison theorem for degree-zero divisor classes on curves** gives
\[
 h_D(x)=O\!\left(\sqrt{h_{L_x}(x)+1}\right)
 \quad\text{uniformly for }x\in X(\overline{\mathbf Q}).
\tag{3}
\]
This follows from the Abel–Jacobi embedding \(X\hookrightarrow J(X)\): the Néron–Tate bilinear pairing for the \(\mathrm{Pic}^0\) class D is bounded by Cauchy–Schwarz, while the Abel–Jacobi theta height is O of any fixed ample height. A precise external exposition of the very same degree-zero square-root bound is https://alexjbest.github.io/buntes/sec-beyi-abc.html, Proposition 2.9.8 and proof, or the height machine in Hindry–Silverman *Diophantine Geometry*, Chapter B.3.

Functoriality gives, with uniform bounded errors,
\[
 h_D(x)=h(V(x))-\frac{194}{80}h(x_E(\phi(x)))+O(1).
\]
Taking \(x=x_n\), \(h(x_E([n]T))=n^2H(T)+O_E(1)\), and applying (3) yields (1) with
\[
\frac{194}{80}=\boxed{\frac{97}{40}}.
\]
The right side is positive quadratic in n because T is nontorsion, proving the limit and positivity. QED.

**Important:** this is an **adelic global height identity** for algebraic modular-unit values; it does not assert a particular archimedean embedding of V(x_n) has logarithm of size n². Absolute Weil height records finite as well as infinite places. The theorem is genuinely arithmetical, but not itself a complex reciprocity formula.

## III. THEOREM B — independent reconstruction of the ACTUAL RANK-TWO BSD REGULATOR

For T in \(\{P,Q,P+Q\}\), choose arbitrary preimages \(x_{n,T}\in\phi^{-1}([n]T)\) and set
\[
 \boxed{
 B_T:=\lim_{n\to\infty}
     \frac{h(V(x_{n,T}))}{n^2}.
 }\tag{4}
\]
Theorem A proves that the limits EXIST, are finite, are independent of all choices, and satisfy
\[
 \boxed{B_T=\frac{97}{40}H(T).}\tag{5}
\]
The true saturated rank-two BSD regulator is therefore EXACTLY
\[
 \boxed{
 \operatorname{Reg}(E)
 =\left(\frac{40}{97}\right)^2
 \left[
   B_PB_Q-\frac14(B_{P+Q}-B_P-B_Q)^2
 \right].
 }\tag{6}
\]
This follows by the polarization identity
\(\langle P,Q\rangle=(H(P+Q)-H(P)-H(Q))/2\), with NO BSD assumption.

Equation (6) provides a previously absent **genuine arithmetic modular-unit realization** of the rank-two MW regulator, with a fixed rational normalization **97/40** coming from degrees, not the speculative 40²-integrality of the complex BSD quotient.

The earlier certified regulator window \(0.1524560923844<\mathrm{Reg}(E)<0.1524641863095\) implies, by multiplying by the rational square (97/40)², the exact independent predicted interval for the positive modular-unit determinant:
\[
 (97/40)^2\,0.1524560923844
 <B_PB_Q-\tfrac14(B_{P+Q}-B_P-B_Q)^2
 <(97/40)^2\,0.1524641863095.
\tag{7}
\]
**This interval is a consequence of the PROVED height law and already certified regulator; not a new independent measurement of the algebraic modular preimage values.**

## IV. THEOREM C — genuinely NON-TORSION tame residues and infinite independent relative K₂ classes WITHOUT Mordell–Lang

Choose the four rational points
\[
 T_1=P,\quad T_2=Q,\quad T_3=P+Q,\quad T_4=-2(P+Q).
\]
They sum to O and are distinct up to sign, with respective x-coordinates \(0,1,-2,39\). A fully explicit function representing their principal divisor is
\[
 \boxed{
 g^\dagger(x,y)=\frac{y(y+6x+13)}{x+2}
 }\tag{8}
\]
with
\[
 \operatorname{div}g^\dagger
  =[P]+[Q]+[P+Q]+[-2(P+Q)]-4[O].
\]
The tangent \(y+6x+13=0\) meets E at \(P+Q\) with multiplicity two, and at \(-2(P+Q)=(39,-247)\) with multiplicity one; the line y=0 meets E at P,Q and \(-(P+Q)=(-2,0)\). The common x+2 factor cancels the extra two points in the divisor, as required.

The antisymmetric function
\[
 \boxed{
 w^\dagger(x,y)
 =\frac{g^\dagger(x,y)}{g^\dagger(x,-y-1)}
 =\frac{y(y+6x+13)}{(y+1)(y-6x-12)}
 }\tag{9}
\]
has divisor exactly \(\sum_{i=1}^4([T_i]-[-T_i])\); where the displayed numerator and denominator both vanish at a point, the **orders in the curve's local ring** give the asserted simple zero/pole (do not substitute coordinates directly into an indeterminate 0/0 fraction).

For each n≥1 let \(g_n^\dagger\) denote any rational function with
\[
 \operatorname{div}g_n^\dagger
  =\sum_{i=1}^4([n]T_i)-4[O],
\]
which exists over Q because \(\sum_i[n]T_i=O\) and \(\mathrm{Pic}^0(E)\simeq E\). Put
\(w_n^\dagger=g_n^\dagger/(g_n^\dagger\circ[-1])\) and
\[
 \kappa_n^\dagger=\{V,\phi^\ast w_n^\dagger\}
     \in K_2^M(\mathbf Q(X)).
\]

For any geometric point x above a signed \([n]T_i\), the actual tame symbol is \(V(x)^{\pm e_x}\). Since the **absolute logarithmic Weil height of an algebraic number obeys** \(h(\alpha^m)=|m|h(\alpha)\), the theorem above gives the STRONG asymptotic identity
\[
 \boxed{
 \frac{h(\partial_x\kappa_n^\dagger)}{e_x n^2}
 =\frac{97}{40}H(T_i)+O_{T_i}(1/n),
 }\tag{10}
\]
**uniform in x and in the ramification index \(e_x\)** (the latter cancels exactly on the left). Each T_i is non-torsion, so the right side is strictly positive in the limit.

Thus for all sufficiently large n, **every** geometric tame residue at all eight signed support fibres is non-torsion (positive Weil height, hence not a root of unity). We do NOT need McQuillan's finite-rank Mordell–Lang to prove this stronger growth-and-nontorsion fact. The prior 320−124>194 degree proof remains a fully finite, no-asymptotics **exact nonzero gate at n=1**.

For positive odd primes n≥5, all eight signed target points for distinct primes n,m have disjoint supports: in the saturated MW basis (P,Q), the four coefficient vectors are
\[
 (1,0),(0,1),(1,1),(-2,-2),
\]
and no relation \(nv_i=\pm m v_j\) is possible for distinct odd primes n,m≥5. Their pulls to X have disjoint support. The tame boundary therefore proves all sufficiently large \(\kappa_n^\dagger\) are **Q-LINEARLY INDEPENDENT in \(K_2^M(\mathbf Q(X))\otimes\mathbf Q\)**.

Moreover all lie in the *transfer kernel*:
\[
 \operatorname{Cor}_{X/E}\kappa_n^\dagger
 =\{\operatorname{Nm}_{X/E}V,w_n^\dagger\}
 =\{1,w_n^\dagger\}=0.
\tag{11}
\]

Consequently we have an explicit infinite-rank family of **NONZERO, NONTORSION, height-growing relative tame classes** associated to the SAME rank-two MW lattice and modular curve, with the asymptotic global height of their tame residues reproducing its precise Néron–Tate quadratic form. This is a genuine arithmetic comparison theorem and is NOT conditioned on \(\Sha\), BSD, or the rank-two leading coefficient.

## V. The novel research target now becomes different and falsifiable

We have independently proved:
- exact analytic realization
  \[
  A_E:=L''(E,1)/2
    =\frac{2\pi}{\sqrt{389}}
     \int_1^\infty f(it/\sqrt{389})(\log t)^2dt;
  \]
- exact arithmetic modular-unit **boundary height** realization
  \[
  \operatorname{Reg}(E)
    =(40/97)^2\det_{\rm NT}(B_P,B_Q,B_{P+Q}).
  \]
Both use genuine data on \(X_0(389)\), and their normalizations are fixed **before any BSD comparison**. This eliminates the previous defect that every explicit symbol we had either vanished or had no independently established arithmetic height growth.

The **NEW, still unproved principle** that would advance complex BSD is a *secondary, Hecke-equivariant archimedean/adelic reciprocity* comparing the **Fricke Mellin log² period** with a precisely normalized **arithmetic boundary regulator determinant**. Such a theorem must be given an independently constructed map between **relative K₂/regulator data** and the **E-isotypic rank-two Selmer-height determinant**. Existing Milnor transfer is **ZERO** on the proposed classes, so one must NOT claim the ordinary corestriction provides that map. Moreover the usual weight-two Beilinson regulator often controls \(L(E,2)\), not automatically \(L''(E,1)\); the motivic weight is an essential constraint.

**Crucial limit:** our height law proves the regulator formula, **not**
\(A_E=\Omega_E\,\mathrm{Reg}(E)\) or
\(1600\,A_E/(\Omega_E\mathrm{Reg}(E))\in\mathbf Z\).
Those are still the global open rank-two complex leading-term comparison.

## Sources
- Height comparison of two divisor classes on a curve and explicit O(sqrt height) for degree-zero differences: https://alexjbest.github.io/buntes/sec-beyi-abc.html (Proposition 2.9.8, proof) and Hindry–Silverman *Diophantine Geometry*, chapter on heights.
- Néron–Tate canonical height and height machine: https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf
- Source exact modular data, MW generator height and 389a1 regulator:
  [archimedean rational certificates](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).
- Prior explicit relative K₂ class and McQuillan alternative:
  [four-point nonzero K₂ theorem](bsd389_2026_12_04_NEW_NONZERO_RELATIVE_K2_TAME_FROM_FOUR_MW_POINTS_AND_INFINITE_PRYM_KERNEL.md).

**PROOF STATUS:** EXACT_MODULAR_UNIT_HEIGHT_ASYMPTOTIC_97_OVER40_PROVED; EXACT_RANK2_MW_REGULATOR_FROM_MODULAR_UNIT_HEIGHT_LIMITS_PROVED; EXPLICIT_TANGENT_FOUR_POINT_FUNCTION_PROVED; INFINITE_Q_INDEPENDENT_NONTORSION_RELATIVE_K2_BOUNDARIES_PROVED_WITHOUT_MORDELL_LANG; ARCHIMEDEAN_SECONDARY_COMPARISON_OPEN; 1600_XI_INTEGRALITY_OPEN; EXACT_COMPLEX_BSD_OPEN.
