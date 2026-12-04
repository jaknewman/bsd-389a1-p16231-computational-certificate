# BSD 389a1 — A direct archimedean target on X_0(389): exact Jacobian-height transfer and the geometric meaning of 1600

**2026-12-04. ARCHIMEDEAN-ONLY programme.** The new proved mathematical content is a genuine *algebraic-geometric* transfer of the rank-two Mordell–Weil regulator to the theta Néron–Tate height on the modular Jacobian, with the exact factor **40²=1600**, and an unconditional real Mellin comparison. This identifies two objects on the **SAME modular curve** and eliminates the idea that modular degree 40 supplies any denominator for the BSD ratio. The final analytic–height identity is explicitly labelled OPEN, not silently assumed. No p-primary Sha calculations enter.

## I. Curve, optimal parametrization and normalizations

Let
\[
E/\mathbf Q:\quad y^2+y=x^3+x^2-2x,\qquad
N=389,\quad \Delta_{\min}=+389.
\]
Let \(X=X_0(389)\), \(J=\operatorname{Jac}(X)\), and let
\[
\phi:X\longrightarrow E,\qquad \phi(\infty)=O,
\]
be the strong Weil modular parametrization, of exactly
\[
\boxed{\deg(\phi)=40,\qquad c_{\mathrm{Manin}}=1.}\tag{1}
\]
These data are independently recorded in LMFDB 389.a1, and are not conjectural.

Let
\[
P=(0,0),\quad Q=(1,0)
\]
be the certified saturated basis of \(E(\mathbf Q)\) modulo torsion. Let
\[
\hat h_E(R)=\lim_{n\to\infty}4^{-n}h_x([2^n]R)
\]
be the BSD/Sage canonical height on E, attached to the symmetric bundle \(\mathcal O_E(2[O])\). Its pairing is
\(\langle R,S\rangle_E=(\hat h_E(R+S)-\hat h_E(R)-\hat h_E(S))/2\), and \(\operatorname{Reg}(E)=\det(\langle P_i,P_j\rangle_E)\).

On the **principally polarised** Jacobian J take a symmetric theta divisor \(\Theta_J\) defining the canonical principal polarisation and use the symmetric line bundle \(2\Theta_J\) for the corresponding height \(\hat h_{J,2\Theta}\). This factor **2** is essential: it puts J's height into the *same degree-two normalization* as the usual elliptic x-height; omitting it would change the 2-by-2 determinant by a factor 4.

## II. EXPLICIT rational modular divisor classes

For any \(R\in E(\mathbf Q)\), define the degree-zero rational divisor on X
\[
\boxed{
  D_R=\phi^*([R]-[O])\in \operatorname{Div}^0(X)^{G_{\mathbf Q}}.
}\tag{2}
\]
Even though the individual fibre points in the inverse image of R may lie in high-degree fields, the full degree-40 fibre divisor is globally Galois-invariant and defined over \(\mathbf Q\). Thus the classes
\[
  U=[D_P],\qquad V=[D_Q]\qquad\in J(\mathbf Q)
\]
are **actual rational modular-Jacobian points**, not hypothetical motivic elements or formal Heegner projections.

Let
\[
\psi=\phi^*:E=\operatorname{Pic}^0(E)\longrightarrow
J=\operatorname{Pic}^0(X),\qquad \nu=\phi_*:J\longrightarrow E
\]
be the induced pullback and norm maps. Standard divisor functoriality gives
\[
\boxed{\nu\circ\psi=[40]\quad\text{on E}.}\tag{3}
\]
The two maps are dual to one another under the canonical principal polarisations, i.e. \(\psi^\vee=\nu\) after canonical identifications. Since the elliptic polarisation \(\lambda_E\) associated to [O] is principal,
\[
\psi^\vee\lambda_J\psi
 =\lambda_E\nu\psi
 =[40]\lambda_E.
\tag{4}
\]
This is an exact geometric equality in \(\operatorname{Hom}(E,E^\vee)\), independent of Sha.

## III. PROVED archimedean height transfer — 1600 is NOT an integrality denominator

**Theorem (exact scalar transfer):** for all \(R,S\in E(\mathbf Q)\),
\[
\boxed{
  \langle\psi(R),\psi(S)\rangle_{J,2\Theta}
  =40\,\langle R,S\rangle_E.
}\tag{5}
\]
**Proof:** Equation (4) says the symmetric bundle \(\psi^*\Theta_J\) has polarisation class \(40[O]\) on E, so \(\psi^*(2\Theta_J)\) is algebraically equivalent to \(\mathcal O_E(80[O])\), namely 40 times the degree-two bundle \(\mathcal O_E(2[O])\). Functoriality of canonical Néron–Tate heights under a homomorphism of abelian varieties implies
\[
 \hat h_{J,2\Theta}(\psi(R))
 =\hat h_{E,\psi^*(2\Theta)}(R)
 =40\hat h_E(R).
\]
Polarisation gives the same identity for pairings. QED.

Taking the determinant on P,Q proves the actual **rank-two** theorem
\[
\boxed{
 \operatorname{Reg}_{J,2\Theta}(U,V)
 :=\det
 \begin{pmatrix}
  \langle U,U\rangle_{J,2\Theta}&\langle U,V\rangle_{J,2\Theta}\\
  \langle V,U\rangle_{J,2\Theta}&\langle V,V\rangle_{J,2\Theta}
 \end{pmatrix}
 =40^2\operatorname{Reg}(E)
 =1600\operatorname{Reg}(E).
}\tag{6}
\]
This is an **exact arithmetic intersection / canonical-height statement**, with no analytic \(L\)-function and no BSD assumption.

Our previously exact-rational-certified E-regulator interval therefore implies the new **Jacobian** regulator interval
\[
\boxed{
243.92974781504
<\operatorname{Reg}_{J,2\Theta}(U,V)
<243.9426980952.
}\tag{7}
\]
(These are outward decimal endpoints obtained by multiplying prior rigorous rational inequalities by exactly 1600; no new numerical assumptions enter.)

**Interpretation of 1600.** The number 1600 is the determinant scaling \(\det(40H_E)=40^2\det H_E\). It does not imply
\[
 1600\,\frac{L''(E,1)/2}{\Omega_E\operatorname{Reg}(E)}
 \in\mathbf Z
\]
or even rationality of the displayed quotient. The geometric transfer (5) holds for every modular quotient and every pair of rational points, independently of any analytic L-value. To infer an integral ratio from (5) would insert an as-yet-unproved comparison between the *complex Mellin period* and the canonical height determinant.

## IV. Exactly both sides on ONE modular curve — the single archimedean missing identity

Let \(f(z)=\sum_{n\ge1}a_n e^{2\pi i n z}\) be the normalized newform associated to the modular optimal quotient. Since \(c_{\rm Manin}=1\), the pullback of the Néron differential is
\[
\phi^*\omega_E=2\pi i f(z)\,dz.
\tag{8}
\]
The functional equation has sign \(+1\) and the independently certified central order is exactly 2. Fricke symmetry of the completed Mellin transform gives the **unconditional exact real integral identity**
\[
\boxed{
 A_E:=\frac{L''(E,1)}2
 =\frac{2\pi}{\sqrt{389}}
   \int_1^\infty
      f\!\left(\frac{iy}{\sqrt{389}}\right)(\log y)^2\,dy.
}\tag{9}
\]
This identity is already independently rigorously interval-certified in
\`verification/bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py\`;
it is repeated here only to put the analytic and arithmetic objects *on the same X_0(389)*.

Substituting the proved factor 1600, the conjectural **exact complex** BSD leading-coefficient equality *with Sha order one* is now the one **explicit arithmetic-intersection/automorphic-integral** identity
\[
\boxed{
\frac{1600}{\Omega_E}\frac{2\pi}{\sqrt{389}}
 \int_1^\infty f(iy/\sqrt{389})\,(\log y)^2\,dy
 \ \overset{?}{=}\ 
 \det\left(\langle D_{P_i},D_{P_j}\rangle_{J,2\Theta}\right)_{1\le i,j\le2}.
}\tag{10}
\]
Both sides are independently defined without Sha, and the right-hand side consists of the canonically normalized Arakelov/Néron–Tate heights of ACTUAL degree-40 rational cycles on the modular curve.

**Equation (10) is the ONLY unproved bridge in this note.** Neither the existence of \(D_P,D_Q\), nor (5)–(9), proves it.

It is not permissible to declare (10) from a modular-symbol idempotent, the modular degree, a Gross–Zagier formula for *first* derivatives, or numerically close values. A genuine **rank-two arithmetic inner-product / higher Gross–Zagier comparison** is required, at a normalization set BEFORE looking at the BSD ratio.

Define the explicit real archimedean obstruction
\[
 \mathcal O_\infty :=
 \frac{1600 A_E}{\Omega_E}
 -\operatorname{Reg}_{J,2\Theta}(U,V).
 \tag{11}
\]
Using only the previously rigorous \(\Xi_E\) interval and the E-regulator interval, one has
\[
\boxed{|\mathcal O_\infty|<0.019.}\tag{12}
\]
This certified smallness is **NOT** a proof of vanishing. In particular \(\mathcal O_\infty\) has no known reason to lie in \(\mathbf Z\) or any discrete lattice. Forcing it to be an integer would be an even stronger unproved statement than generic rationality of \(\Xi_E\).

## V. Precisely why rank-one source theorems do not discharge (10)

- Gross–Zagier gives a first derivative of \(L(E/K,s)\) as the height of a *single* Heegner point; for E=389a1 this first derivative vanishes, and all untwisted Heegner traces vanish. It gives no formula for the determinant of TWO independent rational-point heights compared with \(L''(E,1)\).
- The 2026 preprint *Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank* by OpenAI covers only curves with \(\mathbf Z_q\)-Selmer corank 0 or 1. Our E has Mordell–Weil rank 2, hence \(\operatorname{corank}_{\mathbf Z_q}{\rm Sel}_{q^\infty}(E/\mathbf Q)\ge2\) for EVERY q by Kummer. Its theorem therefore cannot apply to E (regardless of the paper's independent review status).
- The November 2026 Calonge Fabregat results address rank-two **CM** elliptic curves and p-adic quotients; E=389a1 is non-CM. The author's paper also explicitly distinguishes the p-adic quotient from the still conjectural rationality of the complex quotient. No rank-two complex equality follows from its p-adic identities.
- A quadratic base change containing E(Q) cannot lower its algebraic rank; Artin factorization for \(E/K\) of rank 3 (e.g. K=-11) contains the SAME unknown \(L''(E,1)/2\) as a factor. Thus rank-one twist results cannot remove (10) by division.

**Mathematical target:** prove (10) by an **independent archimedean height formula** on the modular Jacobian, explicitly comparing the logarithmic-square Fricke/Mellin kernel with the Arakelov/Néron–Tate intersection of the rational degree-40 pullback divisors D_P,D_Q. It would produce \(\Xi_E=1\) without presuming Sha finiteness. Finiteness of Sha itself would then still need a separate proof.

## VI. Status and references

- LMFDB 389.a1, modular degree 40, Manin constant 1, rank 2 and real regulator:
  https://www.lmfdb.org/EllipticCurve/Q/389a1/
- William Stein, *The Birch and Swinnerton-Dyer Conjecture*, Open Problem 2.18: directly asks for the **rationality** of the analytic BSD quotient of 389a1:
  https://wstein.org/books/bsd/bsd.pdf
- Standard norm/pullback on Jacobians and polarisation: e.g. Angus Best, *Abelian varieties and Jacobians*, "Maps between Jacobians":
  https://alexjbest.github.io/buntes/sec-buntes-av-jac.html
- Existing independently certified period/regulator intervals:
  [archimedean period and regulator certificates](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).
- Existing rigorous exact Mellin moment:
  [second Mellin moment certificate](bsd389_global_rank2_archimedean_exact_interval_and_denominator_reconstruction_2026-12-02.md).

**PROOF STATUS:** EXPLICIT_RATIONAL_MODULAR_JACOBIAN_DIVISORS_PROVED; EXACT_THETA_HEIGHT_SCALING_40_AND_RANK2_REGULATOR_FACTOR_1600_PROVED; UNCONDITIONAL_ARCHIMEDEAN_MELLIN_MOMENT_KNOWN; TRUE_ARITHMETIC_INTERSECTION_VS_MELLIN_IDENTITY_(10)_OPEN; COMPLEX_RATIO_RATIONALITY_OPEN; EXACT_COMPLEX_BSD_OPEN.
