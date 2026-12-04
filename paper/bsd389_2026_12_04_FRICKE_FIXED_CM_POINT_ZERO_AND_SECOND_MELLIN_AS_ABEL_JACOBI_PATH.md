# BSD 389a1 — A new EXACT archimedean Abel–Jacobi identity, the Fricke-fixed CM point in \(\phi^{-1}(O)\), and a proved height-orthogonality no-go

**4 December 2026. Archimedean analysis ONLY.** Theorems A–C are exact consequences of modularity, the established analytic rank-two zero, canonical height functoriality, and the Fricke functional equation. They are proved WITHOUT \(\Sha\)-finiteness or BSD. Their final proposed rank-two analytic–height comparison remains **OPEN**. No local-prime computations or conjectural rationality assumptions enter.

## 1. Analytic setup, normalization fixed

Let
\[
E/\mathbf Q:\ y^2+y=x^3+x^2-2x,\qquad
N=389,\quad w(E)=+1,\quad L(E,1)=0,\quad\operatorname{ord}_{s=1}L(E,s)=2.
\]
Let \(f(z)=\sum_{n\ge1}a_n e^{2\pi inz}\) be the normalized weight-two newform of E, and let
\[
\phi:X_0(389)\to E,\quad \phi(\infty)=O,\quad
\phi^\ast\omega_E=2\pi i f(z)\,dz
\tag{1}
\]
be the strong Weil modular parametrization (Manin constant 1 and modular degree 40). Put
\[
\kappa=\frac{2\pi}{\sqrt{389}},\quad
z_y=\frac{iy}{\sqrt{389}},\quad z_\ast=z_1=\frac i{\sqrt{389}},
\quad W_{389}z=-\frac1{389z}.
\]
Thus \(W_{389}z_\ast=z_\ast\), and \(z_\ast\) is the explicit quadratic imaginary CM point of primitive quadratic form \([389,0,1]\), discriminant \(-4\cdot389=-1556\).

## 2. THEOREM A — an exact CM point in the zero fibre of the rank-two optimal quotient

Define the actual **complex elliptic-logarithm lift along the vertical modular geodesic**
\[
\boxed{
  Z(y)=\int_{i\infty}^{iy/\sqrt{389}}\phi^\ast\omega_E
      =\kappa\int_y^\infty f(iu/\sqrt{389})\,du
      =\sum_{n\ge1}\frac{a_n}{n}\,e^{-\kappa ny}.
}\tag{2}
\]
The q-series is absolutely and locally uniformly convergent for \(y\ge1\). This equality is exact, with the complex lift fixed by the condition \(Z(y)\to0\) as \(y\to\infty\).

**Claim:**
\[
\boxed{Z(1)=L(E,1)/2=0,\qquad \phi(z_\ast)=O_E.}\tag{3}
\]
In fact the first equality holds for any optimal E with root number +1 and appropriate normalizations, independent of rank.

**Proof.** By the Mellin transform of f,
\[
 L(E,1)=\kappa\int_0^\infty f(iu/\sqrt{389})\,du.
\]
Since f is a weight-two Fricke eigenform with root number +1,
\[
 f(i/(\sqrt{389}u))=u^2 f(iu/\sqrt{389}).
\]
Changing variables \(u\mapsto1/u\) on the interval (0,1) therefore gives
\[
 \int_0^\infty f(iu/\sqrt{389})\,du
 =2\int_1^\infty f(iu/\sqrt{389})\,du.
\]
The rightmost integral times \(\kappa\) is precisely \(2Z(1)\). Hence \(Z(1)=L(E,1)/2=0\). By definition of modular Abel–Jacobi parametrization, the image of \(z_\ast\) is the class of \(Z(1)\) modulo E's complex period lattice, hence \(\phi(z_\ast)=O_E\). Crucially, \(Z(1)=0\) as a **literal complex number**, not merely as a period class. QED.

**Global algebraic geometric consequence:** the noncuspidal CM point \(z_\ast\) lies on the actual algebraic fibre \(\phi^{-1}(O_E)\). Its Jacobian divisor class
\[
  C_\ast=[z_\ast]-[\infty]\in J_0(389)(\overline{\mathbf Q})
\]
is annihilated by the optimal quotient's norm map:
\[
 \boxed{\phi_\ast C_\ast=O_E.}\tag{4}
\]
This theorem is specific to the **central modular-symbol vanishing** of our analytic-rank-two quotient and does not rely on any BSD regulator equality.

## 3. THEOREM B — the rank-two complex leading coefficient is the LOGARITHMIC FIRST MOMENT of the actual elliptic Abel–Jacobi path

For \(A_E=L''(E,1)/2\), the Fricke Mellin functional equation, together with the established double zero of L at 1, proves
\[
A_E=\kappa\int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy.
\]
On the other hand (2) gives \(Z'(y)=-\kappa f(iy/\sqrt{389})\), hence integration by parts proves the **exact analytic-to-geometric identity**
\[
\boxed{
 A_E=2\int_1^\infty Z(y)\,\frac{\log y}{y}\,dy.
}\tag{5}
\]
The boundary term at \(y=1\) vanishes because \(\log1=0\), and the boundary term at infinity vanishes exponentially. The proof does not use any arithmetic height, \(\Sha\), rational point, or BSD conjecture.

This is an actual integration of the elliptic logarithm of \(\phi(z_y)\), not a restatement of the analytic Mellin integral in f alone. It identifies \(A_E\) as a **secondary logarithmic period of a path that starts at O and returns to O at the Fricke fixed CM point**. The first unweighted Abel–Jacobi period is exactly zero by (3), but its logarithmically weighted moment (5) is nonzero.

**Independent numerical check only (not the proof):** at 45 decimal digits, an independent implementation using exact finite-field Hecke coefficients \(a_n\) through \(n=400\) and numerical quadrature gave:
\`\`\`
Z(1)    = -3.8857982840553366110667688324512e-47
Z(2)    = 0.17214238342797241522916870588366
Z(3)    = 0.20596596821044222637445646736502
A_Mellin= 0.75931650028842677023019260789472
A_path  = 0.75931650028842677023019260789472
difference = -1.17326952399827e-34
\`\`\`
The finite-series q-tail at \(y=1\), by \(|a_n|\le2n\), is at most \(2 e^{-\kappa(M+1)}/(1-e^{-\kappa})\approx2.43\times10^{-55}\). The exact identities (3) and (5) **do not depend on these numerical checks**. Certified interval enclosures for \(A_E\) are separately archived in the repository.

## 3bis. THEOREM A' — the Fricke-fixed CM point is a **SIMPLE** point of the degree-40 zero fibre

The equality \(\phi(z_\ast)=O\) from Theorem A might conceivably have been a high-multiplicity point of the modular fibre. We can rule this out with an independent, *fully rigorous rational* certificate.

By (1),
\[
 d\phi|_{z_\ast}=0
 \quad\Longleftrightarrow\quad
 f(i/\sqrt{389})=0.
\]
We have proved the following strict bounds by exact rational interval arithmetic, with no numerical input and no BSD assumption:
\[
 \boxed{
 -0.917952789704940
 < f(i/\sqrt{389})
 < -0.917952789703426
 <0.
 }\tag{A'}
\]
The reproducible source is [exact rational Fricke CM simple-fibre certificate](../verification/bsd389_2026_12_04_fricke_fixed_cm_simple_fibre_exact_rational_certificate.py). It counts E(F_p) exhaustively for all p<=120, constructs \(a_n\) by Hecke recurrences for n<=120, uses outward rational Machin and square-root enclosures for \(q_\ast=\exp(-2\pi/\sqrt{389})\), then evaluates \(\sum_{n\le120}a_nq_\ast^n\) with outward integer interval propagation. The omitted tail is rigorously bounded using \(|a_n|\le2n\) and \(q_\ast<3/4\) by
\[
 2(3/4)^{121}\big(121-120\cdot3/4\big)/(1-3/4)^2.
\]
All inequalities are checked exactly with \`fractions.Fraction\`, not floating-point comparisons. The same certificate was independently executed successfully in the working environment (subsecond runtime).

Since \(f(z_\ast)\ne0\), the map \(\phi\) is **unramified at \(z_\ast\)**. Hence:

\[
 \boxed{
  z_\ast\ \text{is a reduced, multiplicity-one point of } \phi^{-1}(O)
  \ \text{inside the degree-40 fibre}.
 }\tag{A''}
\]

This supplies a specific CM prime divisor in the exact fibre geometry of the rank-two modular parametrization. The other points in the fibre, and an arithmetic second-height reciprocity, remain to be constructed; no equality with L'' is inferred from simple-fibre geometry.

## 4. THEOREM C — a sharp vanishing theorem for naive rank-two height insertions

Let \(J=J_0(389)\), \(P=(0,0)\), \(Q=(1,0)\), and \(U_P=\phi^\ast([P]-[O])\), \(U_Q=\phi^\ast([Q]-[O])\in J(\mathbf Q)\). Let \(\langle\cdot,\cdot\rangle_{J,2\Theta}\) be the Néron–Tate bilinear pairing under the symmetric \(2\Theta\) polarization, so that
\(\langle\phi^\ast R,\phi^\ast S\rangle_{J,2\Theta}=40\langle R,S\rangle_E\).

**Claim:** for any \(R\in E(\mathbf Q)\),
\[
\boxed{
  \langle \phi^\ast R,\ C_\ast\rangle_{J,2\Theta}=0
}\tag{6}
\]
where the height is computed over any number field containing the CM point and R (with the standard absolute normalized global height). **Proof:** \(\phi_\ast\) is the Rosati adjoint of \(\phi^\ast\) under the canonical principal polarizations; hence their \(2\Theta\) Néron–Tate forms satisfy
\[
 \langle\phi^\ast R,C_\ast\rangle_J
   =\langle R,\phi_\ast C_\ast\rangle_E
   =\langle R,O_E\rangle_E=0.
\]
QED.

Thus **no ordinary Néron–Tate pairing** of \(C_\ast\) with the f-isotypic pullbacks of the rational MW generators can give the nonzero \(A_E\). The CM class lies in the *complementary* isogeny factor of J. Any genuine rank-two archimedean reciprocity must use a **secondary / derived geometric invariant**, not just the first-order height pairing with this CM class. This is a true mathematical no-go with an actual CM point and actual Jacobian, not an abstract formal model.

## 5. What the exact complex BSD equality reduces to in this new, completely geometric presentation

The previously proved independent 40² regulator transfer is
\[
 \operatorname{Reg}_{J,2\Theta}(U_P,U_Q)=1600\operatorname{Reg}(E).
\]
Combining it with the NEW exact formula (5), the desired \(\Xi_E=1\) is equivalent to the following **single explicit second-order archimedean path–intersection formula**:
\[
\boxed{
 \frac{3200}{\Omega_E}
  \int_1^\infty Z(y)\frac{\log y}{y}\,dy
 \quad\overset{?}{=}\quad
 \det\big(\langle U_{P_i},U_{P_j}\rangle_{J,2\Theta}\big)_{i,j=1}^2.
}\tag{7}
\]
The *analytic side* is an iterated Abel–Jacobi integral of the very same optimal modular map; the *geometric side* is the determinant of canonical heights of two **actual degree-40 rational divisor classes**. Equation (7) remains **UNPROVED**. It is mathematically equivalent to the exact complex rank-two BSD coefficient with \(\Sha\)-order 1 and cannot be inferred merely from (3), (5), (6), the modular degree, or numerical proximity.

### A rigorous saturation-sensitivity check: the factor 1600 cannot alone impose integrality

Replace the saturated pair \((P,Q)\) with the legitimate rational, but index-41 **unsaturated** pair \((41P,Q)\). Its Néron–Tate determinant is \(41^2\operatorname{Reg}(E)\), and the exact modular-Jacobian height transfer still gives factor 1600.

Define \(\Xi_{41}=A_E/(\Omega_E\operatorname{Reg}(41P,Q))=\Xi_E/1681\). Using the separately certified interval \(0.9999230069151<\Xi_E<1.0000761857286\), we have the exact rational inequality
\[
 \boxed{
 0<1600\Xi_{41}<1,
 \quad\text{hence}\quad
 1600\Xi_{41}\notin\mathbf Z.
 }\tag{8}
\]
This provides an ACTUAL-CURVE proof that the functorial geometric factor 1600 **by itself**, even with rational modular divisors, cannot force integrality of the complex quotient. Any proof for the SATURATED basis must use a new input that detects the arithmetic saturation of the MW lattice; (8) prevents a circular degree-only argument.

## 6. Next precise conjectural *bridge*, not a proved theorem

The truly new global task is to construct a **secondary archimedean regulator** on the null Abel–Jacobi path \(z_y\) and establish an independently normalised relation to the \(2\times2\) Arakelov height matrix of \(U_P,U_Q\). It must go beyond the ordinary height pairing killed in (6). A theorem identifying the log-weighted period in (7) with the actual height determinant would settle the exact complex coefficient for the fixed 389a1, but such a theorem is **not supplied** by the available Gross–Zagier rank-one results or current higher-weight variants.

No claim about uniform finiteness of Sha is made; even (7) would be a separate complex statement.

## References
- LMFDB 389.a1, analytic rank 2, real period, modular degree 40 and Manin constant 1: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Sage modular parametrization, normalized at infinity:
  https://doc-gitlab.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/modular_parametrization.html
- Stein–Ribet, *Lectures on Modular Forms and Hecke Operators*, Chapter 6, X_0(389):
  https://www.wstein.org/books/ribet-stein/marked_up/2011-10-06-ch6.pdf
- Source previous exact moment / regulator: [archimedean interval](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).
- Source previous exact Jacobian 1600 transfer: [theta height transfer](bsd389_2026_12_04_DIRECT_COMPLEX_RANK2_MODULAR_JACOBIAN_HEIGHT_BRIDGE_1600_GEOMETRIC_MEANING.md).

**PROOF STATUS:** FRICKE_FIXED_CM_POINT_IN_ZERO_FIBRE_PROVED; RIGOROUS_SIMPLE_FIBRE_CM_MULTIPLICITY_ONE_PROVED; EXACT_SECOND_ABEL_JACOBI_MOMENT_PROVED; F_ISOTYPIC_CM_HEIGHT_ORTHOGONALITY_PROVED; SATURATION_SENSITIVITY_1600_NONINTEGRAL_UNSATURATED_COUNTEREXAMPLE_PROVED; TRUE_RANK2_SECONDARY_ARCHIMEDEAN_RECIPROCITY_OPEN; EXACT_COMPLEX_BSD_OPEN.
