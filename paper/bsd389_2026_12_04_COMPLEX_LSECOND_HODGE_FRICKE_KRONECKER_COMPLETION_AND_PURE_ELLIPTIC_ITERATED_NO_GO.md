# BSD 389a1 — A Fricke-invariant Hodge/Kronecker potential, an exact length-three mixed period for L''/2, and a rigorous no-go for pure elliptic iterated heights

**Date 2026-12-04. ARCHIMEDEAN RESEARCH ONLY.**

**PROVED, independently of BSD and Sha:** (A) the zero-period elliptic path is null-homotopic and all its pure holomorphic elliptic Chen iterated integrals vanish; (B) the nonzero second complex Mellin moment is a *mixed* length-three period with two factors of d(log t); (C) a canonical explicit modular/Dedekind-eta potential descends to the **Fricke quotient**, satisfies a hyperbolic Poisson equation, and has two cusp orders 390; (D) the log² Mellin kernel is exactly the square of a Fricke Hodge-section automorphy cocycle; (E) an exact CM quasimodular E2 identity follows.

**NOT PROVED:** any comparison of this mixed period or this Hodge potential with the Néron biextension heights of the rational points P,Q; rationality/integrality of the BSD quotient; the rank-two complex leading coefficient equality. This note deliberately avoids another unsubstantiated "higher Gross–Zagier theorem" claim.


> **2026-12-04 independent audit / precise limit of this Hodge construction.**
> The factor \(c_F(t)=\frac1{24}\log|F(Wz_t)/F(z_t)|=\log t\)
> is a weight-24 **factor of automorphy**, not an independent arithmetic
> regulator: it is true for every newform of this level, regardless of
> its rank or the rational Mordell–Weil lattice.
> Moreover, the Fricke-invariant potential \(\mathcal K\) annihilates
> **every Fricke-antisymmetric degree-zero divisor** \(D\) with support
> away from the cusps: \(\mathcal K(W_*D)=\mathcal K(D)\) but
> \(W_*D=-D\), so \(\mathcal K(D)=0\).
> In particular it yields zero on all three skew Prym divisors \(A,B,C\).
> Replacing the automorphy factor by a genuine rational modular unit
> does not repair this elementary approach: the complete classification
> and norm calculation prove that all rational **norm-one cusp units**
> are \(\pm V^m\) with \(\operatorname{Nm}_{X/E}V=1\), so the obvious
> pushforward \(\operatorname{Cor}_{K_2}\{V,\phi^*g\}=0\).
> See [exact modular-unit/K2 obstruction theorem](bsd389_2026_12_04_COMPLETE_NORM_ONE_MODULAR_UNIT_CLASSIFICATION_AND_K2_TRANSFER_NO_GO_FOR_COMPLEX_BSD.md).
> These are no-go theorems for the naive linear-height and K₂-transfer
> candidates, **not** a proof or disproof of the rank-two complex BSD formula.

## 1. Fixed curve and analytic second derivative

Let
\[
 E/\mathbf Q:\quad y^2+y=x^3+x^2-2x,\quad N=389,\quad
 w(E)=+1,\quad \mathrm{ord}_{s=1}L(E,s)=2.
\]
Write \(f(z)=\sum_{n\ge1}a_n e^{2\pi inz}\), normalized a_1=1; put
\[
 z_t=\frac{it}{\sqrt N},\quad
 \kappa=\frac{2\pi}{\sqrt N},\quad
 \varpi(t)=\kappa f(z_t)\,dt,\quad \eta=\frac{dt}{t}.
\]
The independently proved Fricke–Mellin formula is
\[
 A_E:=\frac{L''(E,1)}2
      =\int_1^\infty (\log t)^2\varpi(t)
      =2\int_1^\infty Z(t)\frac{\log t}{t}\,dt,
 \qquad
 Z(t)=\int_t^\infty\varpi=\sum_{n\ge1}\frac{a_n}{n}e^{-\kappa nt}.
 \tag{1}
\]
The established central zero gives Z(1)=L(E,1)/2=0.

## 2. THEOREM A — NO pure elliptic iterated integral can equal the nonzero complex second coefficient

The Abel–Jacobi/modular parametrization maps the geodesic t from infinity to 1 to a loop
\(\gamma_E:[0,1]\to E(\mathbf C)\) based at O, because
\(\phi(i\infty)=\phi(i/\sqrt N)=O\). The path has the **specific actual** lift
\(Z(t)\in\mathbf C\) to \(\mathbf C\to\mathbf C/\Lambda_E\), and Z(infinity)=Z(1)=0. Thus the loop is **null-homotopic** (contract the lift by multiplication by u in [0,1]). This is stronger than merely having a torsion endpoint or vanishing modulo periods.

Any holomorphic differential on E is a multiple of the translation-invariant Néron differential \(\omega_E\). For any n>=1, the corresponding Chen iterated integral along this path satisfies
\[
 \int_{\gamma_E}\underbrace{\omega_E\cdots\omega_E}_{n}
  =\frac1{n!}\left(\int_{\gamma_E}\omega_E\right)^n=0.
 \tag{2}
\]
This follows directly from shuffle/symmetrization of identical one-forms; no global Hodge conjecture is invoked. By the independently certified rational interval,
\[
 0.759278 < A_E < 0.759354,
\]
so A_E is **not** such a pure iterated integral. In particular, a "secondary Abel–Jacobi regulator" constructed by ordinary iterated holomorphic E-differentials alone is IMPOSSIBLE.

The missing differential \(\eta=d\log t\) is not the pullback of a globally smooth one-form on the compact E: the elliptic path approaches O exponentially (finite length), so the integral of the absolute value of any smooth E-form on it converges, whereas
\(\int_1^\infty |d\log t|=\infty\).
Therefore this is genuinely a *modular cusp logarithm* rather than an elliptic one-form.

## 3. THEOREM B — a genuine length-three mixed iterated period

The **exact**, absolutely convergent Chen-type ordered integral on the geodesic is
\[
\boxed{
 A_E=2\int_{1<t_1<t_2<t_3<\infty}
   \eta(t_1)\,\eta(t_2)\,\varpi(t_3).
 }\tag{3}
\]
Proof: integrating the first two variables yields
\(\tfrac12(\log t_3)^2\), so the right side is (1). All manipulations are justified by the exponential cusp decay of f as t→infinity.

This identity supplies a precise **type** for the necessary archimedean object: a *mixed* elliptic/cusp logarithmic period, not a pure height of an elliptic loop. It is not yet a Néron biextension height and does not imply A_E=Omega_E Reg(E).

## 4. THEOREM C — explicit \(\Gamma_0(N)\) and Fricke automorphic completion of the logarithmic differential

Let \(\Delta_{\rm mod}(z)=\eta_D(z)^{24}\) denote the classical modular discriminant (to distinguish from E's minimal discriminant +389), and \(\eta_D(z)\) the Dedekind eta function. Form the **explicit holomorphic cusp form of weight 24** on \(\Gamma_0(N)\)
\[
 \boxed{
 F_N(z)=\Delta_{\rm mod}(z)\Delta_{\rm mod}(Nz).
 }\tag{4}
\]
For \(\gamma=\begin{psmallmatrix}a&b\\c&d\end{psmallmatrix}\in\Gamma_0(N)\), since c is divisible by N, the transformation law of each discriminant implies
\[
 F_N(\gamma z)=(cz+d)^{24}F_N(z).\tag{5}
\]
For the Fricke involution \(W_Nz=-1/(Nz)\), the discriminant S-transform gives
\[
\boxed{
 F_N(W_N z)=N^{12}z^{24}F_N(z).
 }\tag{6}
\]
The hyperbolic imaginary part transforms as
\(
 \Im(\gamma z)=\Im z/|cz+d|^2
\)
and
\(
 \Im(W_Nz)=\Im z/(N|z|^2).
\)
Consequently the entirely EXPLICIT positive real-analytic function
\[
 \boxed{
 \rho_N(z)
 =\Im z\,|F_N(z)|^{1/12}
 =\Im z\,|\eta_D(z)\eta_D(Nz)|^2
 }\tag{7}
\]
is **invariant under both \(\Gamma_0(N)\) and Fricke**. It therefore descends to a real-analytic positive function on the interior of
\(X_0^+(N)=X_0(N)/\langle W_N\rangle\).

Write \(\mathcal K_N(z)=\log\rho_N(z)\). Since the logarithm of the absolute value of a nowhere-zero holomorphic function is harmonic on \(\mathfrak H\), while \(-y^2(\partial_x^2+\partial_y^2)\log y=1\), we have the exact hyperbolic Poisson equation
\[
 \boxed{\Delta_{\rm hyp}\mathcal K_N(z)=1}
 \qquad(\text{away from cusps}),\tag{8}
\]
with \(\Delta_{\rm hyp}:=-y^2(\partial_x^2+\partial_y^2)\).
This is a **Hodge/Petersson Kronecker-limit-type potential**, not itself the Néron Green function associated to P,Q. Its cusp singularities must be included in any arithmetic comparison.

At level N=389, the q-series of the cusp form F_N at ∞ begins
\(q^{N+1}(1+O(q))=q^{390}(1+O(q))\).
Fricke symmetry implies the SAME order 390 at cusp 0. Since the index \([\mathrm{SL}_2(\mathbf Z):\Gamma_0(389)]=N+1=390\), the valence-degree of a weight-24 section is \(24\cdot390/12=780\), exhausted by the two cusps. Hence, **as a Hodge-bundle section**, not a rational function,
\[
 \boxed{\operatorname{div}(F_{389})=390[0]+390[\infty].}\tag{9}
\]
There are no interior zeros (Delta has none). This supplies an exact canonical cuspidal divisor and metric on our SAME modular curve whose Prym divisors carry the MW heights.

## 5. THEOREM D — Fricke Hodge automorphy anomaly SQUARE = Mellin log² kernel

Along the same Fricke geodesic z_t=it/sqrt(N), (6) simplifies to
\[
 \boxed{\frac{F_N(W_N z_t)}{F_N(z_t)}=t^{24}}\tag{10}
\]
because \(N^{12} (it/\sqrt N)^{24}=t^{24}\).
Therefore define the *real logarithmic Hodge automorphy cocycle*
\[
 c_F(t):=\frac1{24}\log\left|
 \frac{F_N(W_N z_t)}{F_N(z_t)}\right|=\log t.
 \tag{11}
\]
The exact rank-two **complex leading coefficient** takes the new fully automorphic presentation
\[
 \boxed{
  \frac{L''(E,1)}2
  =\kappa\int_1^\infty f(z_t)\,c_F(t)^2\,dt
  =\frac{\kappa}{576}\int_1^\infty
      f(z_t)\left[\log\left|\frac{F_N(W_Nz_t)}{F_N(z_t)}\right|\right]^2dt.
 }\tag{12}
\]
No BSD assumption is used; this is a nontrivial geometric characterization of precisely WHICH automorphy cocycle supplies the missing two logarithmic degrees. It is NOT a comparison to any Néron height.

More intrinsically, define
\[
 B_N(t):=\frac1{12}\log|F_N(z_t)|-\frac12\log N,\quad
 G_N(t):=\mathcal K_N(z_t)=\log t+B_N(t).
\]
Equation (7) gives \(G_N(1/t)=G_N(t)\), whereas (6) gives
\[
\boxed{
 B_N(1/t)-B_N(t)=2\log t,\quad
 \frac{dt}{t}=dG_N-dB_N.
 }\tag{13}
\]
Thus the formerly NON-MODULAR logarithmic form \(dt/t\) has been **completed** as the difference between the differential of an explicit Fricke-invariant Hodge potential and a fully explicit discriminant section term. That is a bona fide automorphic descent calculation, not a transcendental equality conjecture.

## 6. THEOREM E — a CM E2 relation exactly normalizes the completed connection

The quasimodular Eisenstein series \(E_2(z)\) satisfies
\[
 \frac{d}{dz}\log \Delta_{\rm mod}(z)=2\pi i E_2(z).
\]
Hence along z_t,
\[
 \boxed{
 G_N'(t)=\frac1t-\frac\pi6
   \left[
       \frac1{\sqrt N}E_2(it/\sqrt N)
       +\sqrt N E_2(i\sqrt N t)
   \right].
 }\tag{14}
\]
Since G_N(t)=G_N(1/t), G_N'(1)=0 and therefore for N=389
\[
\boxed{
 E_2(i/\sqrt{389})+389\,E_2(i\sqrt{389})
 =\frac{6\sqrt{389}}\pi.
 }\tag{15}
\]
This is also an exact special case of the standard anomalous E2 transformation law under S. It supplies a **fully fixed Fricke-point normalization** for the Hodge connection; no adjustable real additive term can be inserted into its differential. The source of a possible BSD proof must still explain how the rational MW basis and its canonical height biextension enter.

## 7. A sharp next proof target — and why it is genuinely non-circular

We now possess:
- an **actual, nonzero** Fricke-antisymmetric log-cocycle c_F and its length-three mixed period (12), which is exactly A_E;
- a **genuine, Fricke-invariant** Hodge/Kronecker potential \(\mathcal K_{389}\) with a completely explicit cusp divisor (9) and Laplacian (8);
- the actual two rational MW classes P,Q and the previously proven THREE disjoint Prym divisors whose global cross-heights reconstruct Reg(E), including explicit log2/log3 finite terms.

A NEW theorem, not present in the above algebra, would have to compare the **cusp Hodge height extension/automorphy cocycle** with the **arithmetic Néron biextension** of the two independent MW divisors, at exactly second order. The statement
\[
  \frac{L''(E,1)}{2\Omega_E}
  =\frac{\alpha\beta+\alpha\gamma+\beta\gamma}{25600}
\]
is precisely the missing comparison and CANNOT be deduced from our proved (1)–(15). In particular \(\mathcal K_{389}\) does not by itself encode the integral MW lattice or the global finite-place terms. Constructing a morphism between the two biextensions with its rational/integral normalization independently of BSD remains OPEN.

**PROOF STATUS:** PURE_ELLIPTIC_ITERATED_INTEGRAL_NO_GO_PROVED; EXACT_MIXED_LENGTH3_COMPLEX_PERIOD_PROVED; FRICKE_INVARIANT_KRONECKER_HODGE_POTENTIAL_PROVED; CUSP_DIVISOR_390_PLUS_390_PROVED; FRICKE_HODGE_AUTOMORPHY_COCYCLE_SQUARE_PASS; EXACT_CM_E2_FIXED_POINT_NORMALIZATION_PROVED; ARCHIMEDEAN_RANK2_BIEXTENSION_COMPARISON_OPEN; COMPLEX_BSD_EXACT_OPEN.

## Sources
- Dedekind eta transformation, modular discriminant weight 12: standard modular form formulas (e.g. https://en.wikipedia.org/wiki/Dedekind_eta_function).
- Elliptic iterated integrals, Chen: https://www.jstor.org/stable/1997148
- Rank two 389a1 canonical periods/regulator and modular degree: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Hodge biextension/archimedean height context: https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12747
- Previous [Mellin Abel–Jacobi path theorem](bsd389_2026_12_04_FRICKE_FIXED_CM_POINT_ZERO_AND_SECOND_MELLIN_AS_ABEL_JACOBI_PATH.md)
- Previous [disjoint Prym divisors with regulator](bsd389_2026_12_04_COMPLEX_BSD_THREE_DISJOINT_PRYM_DIVISORS_NORM_ONE_AND_ONLY_LOG389_FINITE_CORRECTION.md)
- Previous [three real Klein functions + log2/log3](bsd389_2026_12_04_COMPLEX_L_SECOND_EXPLICIT_REAL_KLEIN_THREE_GREEN_RATIOS_LOG2_LOG3_NO_UNKNOWN_FINITE_PRIMES.md)
