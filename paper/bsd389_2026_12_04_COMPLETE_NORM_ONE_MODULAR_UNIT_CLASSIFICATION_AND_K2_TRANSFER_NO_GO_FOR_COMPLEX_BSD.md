# BSD 389a1 — COMPLETE norm-one modular-unit classification and an exact K₂ transfer no-go for the naive archimedean reciprocity

**4 December 2026. Direct COMPLEX BSD only; PROVED universal algebraic structure on the fixed modular curve.** The proof is independent of \(\Sha\), Selmer, the analytic BSD ratio and any rationality conjecture. It gives a definitive verdict on one natural putative motivic regulator: its pushforward is **ZERO in Milnor K₂ of the elliptic function field**. It does NOT prove the missing complex rank-two BSD equality.

## 1. Two modular units, and the precise cuspidal group

Let \(N=389\), \(X=X_0(N)\), \(E:y^2+y=x^3+x^2-2x\), and \(\phi:X\to E\) the optimal modular parametrization of degree \(40\), with \(\phi(\infty)=\phi(0)=O\). Let \(W=W_N\) be Fricke. Since the elliptic Fricke eigenvalue is \(-1\) and E(Q)_tors=0,
\[
 \boxed{\phi(Wx)=-\phi(x).}\tag{1}
\]

The classical Ogg/Mazur theorem for prime level gives
\[
 \boxed{\operatorname{ord}_{J_0(389)(\mathbf Q)}
          ([0]-[\infty])
        =\operatorname{num}((389-1)/12)=97.}\tag{2}
\]
For source see e.g. https://wstein.org/Tables/cuspgroup/index.html or
https://www.sciencedirect.com/science/article/abs/pii/S0001870823002542 .

Write \(\eta_D(z)\) for Dedekind eta. The *primitive* rational modular unit
\[
 \boxed{H(z)=\left(\frac{\eta_D(z)}{\eta_D(389z)}\right)^6}\tag{3}
\]
is an honest modular **function** on \(\Gamma_0(389)\) and has a rational q-expansion \(q^{-97}\prod_{n\ge1}(1-q^n)^6/(1-q^{389n})^6\). Indeed the eta-quotient weight is zero, the two Newman congruences are
\[
 6(1-389)=-2328=-24\cdot97,\quad
 6(389-1)=2328=24\cdot97,
\]
and the quadratic eta-quotient character is trivial because the level factor \(389^{-6}\) is a square. Thus \(H\in\mathbf Q(X)^\times\).

Its only zeros and poles are the two cusps, with exact divisor
\[
 \boxed{\operatorname{div}_X(H)=97([0]-[\infty]).}\tag{4}
\]
The Dedekind S-transform \(\eta_D(-1/z)=\sqrt{-iz}\,\eta_D(z)\) gives the EXACT Fricke relation
\[
 \boxed{H(Wz)=389^3/H(z).}\tag{5}
\]

**Theorem A (ALL rational modular units classified).** Every \(\mathbf Q\)-rational modular unit on \(X_0(389)\) is uniquely
\[
 \boxed{u=cH^m,\quad c\in\mathbf Q^\times,\ m\in\mathbf Z.}\tag{6}
\]
Proof: \(\mathrm{div}(u)\) is a rational degree-zero divisor supported at the only two cusps, so equals \(n([0]-[\infty])\) for some integer n. As it is principal and the cuspidal class has exact order 97, \(97\mid n\). Dividing u by \(H^{n/97}\) produces a rational function with trivial divisor on a smooth complete geometrically connected curve, hence a nonzero constant in Q. Uniqueness follows from the pole orders. QED.

## 2. THEOREM B — compute the EXACT norm of H through the actual degree-40 modular parametrization

Let \(F=\mathbf Q(X)\), \(K=\mathbf Q(E)\), a finite separable extension of degree 40. Taking the divisor of the field norm:
\[
 \operatorname{div}_E(\operatorname{Nm}_{F/K}H)
 =\phi_*\operatorname{div}_X H
 =97(\phi_*[0]-\phi_*[\infty])=0,
\]
since both cusps map to O. Consequently \(\operatorname{Nm}_{F/K}H\in\mathbf Q^\times\) is a CONSTANT, independent of the elliptic point.

To determine this constant, choose any nontrivial geometric 2-torsion point \(T\in E[2]\setminus\{O\}\). Because \(\phi\circ W=-\phi\), its degree-40 fibre is invariant under W. None of its points is W-fixed: our earlier independent global fixed-orbit theorem proves all 22 W-fixed points map to O. Therefore the multiset of points of \(\phi^{-1}(T)\) breaks into **20 Fricke pairs**, counting ramification multiplicity.

In each pair, the product of values of H is exactly 389³ by (5); with multiplicities, each pair contributes \(389^{3e_x}\). The sum of pair multiplicities is 20. The value of the field norm at this fibre is hence exactly \(389^{3\cdot20}\). As the norm is already known constant,
\[
 \boxed{\operatorname{Nm}_{\mathbf Q(X)/\mathbf Q(E)}H=389^{60}.}\tag{7}
\]
This is an exact algebraic result for the **actual** non-CM rank-two optimal quotient, not an experiment or an assumption.

## 3. THEOREM C — ALL rational norm-one modular units

Set
\[
 \boxed{V(z)=389^{-3}H(z)^2
   =389^{-3}\left(\frac{\eta_D(z)}{\eta_D(389z)}\right)^{12}.}\tag{8}
\]
Then
\[
 \boxed{
 \operatorname{div}(V)=194([0]-[\infty]),\quad
 V(Wz)=V(z)^{-1},\quad
 \operatorname{Nm}_{F/K}V=1.
 }\tag{9}
\]
The last equality uses the norm of a rational constant in a degree-40 extension:
\[
 \operatorname{Nm}(V)
 =(389^{-3})^{40}\operatorname{Nm}(H)^2
 =389^{-120}389^{120}=1.
\]

**Stronger full classification:**
\[
 \boxed{
 \{u\in\mathcal O(X\setminus\{0,\infty\})^\times:
           u\in\mathbf Q(X),\ \operatorname{Nm}_{F/K}u=1\}
   =\{\pm V^m:m\in\mathbf Z\}.
 }\tag{10}
\]
Proof: by (6) and (7), the norm-one condition for \(u=cH^m\) is
\[
 c^{40}389^{60m}=1.
\]
At rational primes \(\ell\ne389\), \(v_\ell(c)=0\), while at \(\ell=389\), \(40v_{389}(c)+60m=0\) implies \(m\) is even and \(c=\pm389^{-3m/2}\). Thus u is precisely \(\pm V^{m/2}\). Conversely these units have norm one because 40 is even. QED.

**Important correction to our prior Hodge note:** The unit
\[
 U(z)=389^{-6}\Delta_{\rm mod}(z)/\Delta_{\rm mod}(389z)
\]
suggested there is exactly \(U=V^2\), not the primitive rational norm-one unit. The more economical V already suffices and its divisor has order 194 rather than 388.

## 4. THEOREM D — true Eisenstein logarithmic differential, but ZERO transfer in K₂

The differential
\[
 \boxed{
 \theta=d\log V
  =\pi i\bigl(E_2(z)-389 E_2(389z)\bigr)\,dz
 }\tag{11}
\]
is invariant under \(\Gamma_0(389)\) and anti-invariant under Fricke. It is a genuinely **meromorphic logarithmic differential on X**, with poles only at cusps and residues \(+194\) at 0 and \(-194\) at infinity. In particular it is a better-defined automorphic regulator input than the previous weight-24 Hodge **factor of automorphy** \((1/24)\log|F(Wz)/F(z)|=\log t\), which is a trivialization-dependent quantity along the geodesic, not itself a global rational modular function.

Nevertheless, **the most natural naive K₂ transfer vanishes IDENTICALLY.**

Let \(g\in\mathbf Q(E)^\times\) be ANY elliptic rational function. The field \(K_2^M\) projection formula for the finite extension \(F/K\) gives
\[
 \operatorname{Cor}_{F/K}\{V,\phi^\ast g\}
   =\{\operatorname{Nm}_{F/K}(V),g\}
   =\{1,g\}
   =0
 \quad\text{in }K_2^M(\mathbf Q(E)).
 \tag{12}
\]
In particular for the previously used norm-one Fricke rational function on E,
\[
 g=y_E/(y_E+1),\qquad \phi^\ast g=w,
\]
we have the exact ZERO identity
\[
 \boxed{
 \operatorname{Cor}_{F/K}\{V,w\}=0
 \quad\text{in }K_2^M(\mathbf Q(E)).
 }\tag{13}
\]
For any norm-one modular unit \(\pm V^m\) and any g pulled back from E, the same statement holds. More generally, for EVERY modular unit \(u=cH^m\),
\[
 \boxed{
 \operatorname{Cor}_{F/K}\{u,\phi^\ast g\}
   =\{c^{40}389^{60m},g\},
 }\tag{14}
\]
so the projection is at most a **constant symbol**.

Equivalently, on the function field,
\[
 \boxed{
 \operatorname{Tr}_{F/K}(d\log V)
  =d\log\operatorname{Nm}_{F/K}(V)
  =0.
 }\tag{15}
\]
These identities are a REAL mathematical no-go for claiming that the rank-two complex coefficient \(A_E>0\) is the pushforward regulator of the obvious **single modular unit + pulled-back elliptic function** symbol. The proposed symbol's transfer vanishes before any analytic calculation.

**Exact limits:** (12)–(14) are field \(K_2^M\) results. A symbol \(\{V,w\}\) can have nontrivial tame residues at points of X and is NOT automatically an unramified element of \(K_2(X)\). We do not falsely claim that every possible higher Chow, K-theory, iterated or biextension regulator vanishes; only the indicated pushforward construction is algebraically dead.

## 4bis. A second exact no-go: the Fricke-invariant Hodge potential kills anti-Prym classes linearly

The earlier \(\Gamma_0(389)\)- and Fricke-invariant potential
\[
 \mathcal K(z)=\log\bigl(\Im(z)\,|\eta_D(z)\eta_D(389z)|^2\bigr)
\]
defines a real-valued scalar on the noncuspidal modular curve. Let \(D\) be any degree-zero Fricke-anti divisor, \(W_*D=-D\), disjoint from the cusps. Then linear evaluation of the Hodge potential on the divisor satisfies
\[
 \mathcal K(D)=\mathcal K(W_*D)=-\mathcal K(D),
 \qquad\boxed{\mathcal K(D)=0.}\tag{16}
\]
In particular this vanishes for each of the THREE actual rational skew divisors
\(A=\phi^*([P]-[-P])\), \(B=\phi^*([Q]-[-Q])\), \(C=\phi^*([R]-[-R])\), whose true Néron–Tate crossed pairings determine a **positive** rank-two regulator.

Thus **(i)** linear coupling of the Fricke-even Hodge potential with anti-Prym MW divisors and **(ii)** function-field transfer of an ordinary one-unit/one-pulled-back-function \(K_2\) symbol both fail as routes to the nonzero complex coefficient, for different exact reasons. This does **not** annihilate bilinear Arakelov Green pairings or genuinely higher motivic cycles. The K₂ regulator usually targets noncritical values such as \(L(E,2)\), not automatically the central BSD \(L''(E,1)\); the motivic weight and height biextension must be matched before proposing a new reciprocity.

## 5. Separate source of nontrivial mixed iterated periods

Our earlier exact rank-two complex moment is
\[
 A_E=\kappa\int_1^\infty f(it/\sqrt{389})(\log t)^2\,dt>0.
\]
The new genuine modular unit is NOT a substitute for \(\log t\):
\(\log|V(it/\sqrt{389})|\) grows linearly with t as t→∞, whereas \(\log t\) grows only logarithmically. The formal substitution
\(\log t=(1/24)\log|F(Wz_t)/F(z_t)|\)
holds because of the weight-24 automorphy law **regardless of E**. It does not construct an independent map from the fixed cusp Hodge extension to the MW height determinant.

The concrete conclusion is that an honest archimedean rank-two reciprocity, if it exists, must go BEYOND:
- a pure elliptic loop integral of the single Néron differential;
- a Fricke-invariant Hodge potential paired *linearly* with Fricke-anti Prym divisors;
- a transferred \(K_2\) symbol formed from a rational cusp modular unit and an E-pullback rational function.

It must use a genuinely nontrivial biextension/higher cycle (or a new comparison of a second-order mixed period) that sees the two independent MW generators AND their global height determinant, including the actual finite-place normalization.

## 6. Scope and source control

**PROVED:** primitive cuspidal modular unit H with divisor order97; its exact norm \(389^{60}\) along the degree40 optimal map; *complete classification* of rational norm-one modular units as \(\pm V^m\); exact logarithmic Eisenstein differential \(\theta\); exact vanishing of the most obvious \(K_2^M\) transfers; distinction between honest modular unit and previous Hodge automorphy cocycle.

**OPEN:** construction of an independent rank-two archimedean L''/Néron determinant reciprocity; rationality/integrality of \(L''/(2\Omega\operatorname{Reg})\); exact complex BSD equality.

### Sources
- Ogg/Mazur prime-level rational cuspidal torsion order: https://wstein.org/Tables/cuspgroup/index.html
- Dedekind eta modular transformation and eta quotients: https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/modular-forms-as-etaquotients/98C6C9D632B543083E652208D87114FCA
- Milnor K₂ projection/corestriction formula and tame symbol caveat: https://web.math.ku.dk/~larsh/teaching/F2005_917/norm.pdf
- Source on Milnor K-theory and tame symbols: https://stacks.math.columbia.edu/tag/0EAY
- Previous [22 Fricke fixed CM points mapped to O](bsd389_2026_12_04_FRICKE_FIXED_CM_22_ZERO_FIBRE_DEG40_RESIDUAL_DEG16.md).
- Previous [Hodge Fricke completion](bsd389_2026_12_04_COMPLEX_LSECOND_HODGE_FRICKE_KRONECKER_COMPLETION_AND_PURE_ELLIPTIC_ITERATED_NO_GO.md).

**FINAL PROOF STATUS:** EXACT_PRIMITIVE_CUSP_UNIT_H_DIV97_PASS; DEG40_MODULAR_UNIT_NORM_389_POWER60_PASS; ALL_RATIONAL_NORM_ONE_MODULAR_UNITS_CLASSIFIED_PASS; K2_TRANSFER_ZERO_FOR_ALL_NORM_ONE_CUSP_UNITS_PASS; FALSE_COCYCLE_INTEGRAL_BRIDGE_EXCLUDED; COMPLEX_BSD_COMPARISON_STILL_OPEN.
