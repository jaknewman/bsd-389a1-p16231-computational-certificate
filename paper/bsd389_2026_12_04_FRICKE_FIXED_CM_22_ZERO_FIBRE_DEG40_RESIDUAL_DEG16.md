# BSD 389a1 — A strong exact geometric decomposition: all 22 Fricke-fixed CM points lie in the degree-40 zero fibre, leaving only degree 16 after the cusps

**2026-12-04. ARCHIMEDEAN/MODULAR GEOMETRY ONLY.** Theorems in this note are algebraic, based on Ogg's classical fixed-point formula, exact class-number and 2-division computations, Galois equivariance, canonical modular-parametrization geometry, and the separately established rational nonramification certificate. They do NOT prove the rank-two complex BSD leading coefficient identity or Sha finiteness.

Let \(E:y^2+y=x^3+x^2-2x\), of conductor \(389\), root number \(+1\), no rational torsion, full \(S_3\) Galois action on its nonzero 2-torsion. Write \(X=X_0(389)\), \(W=W_{389}\) for the full Atkin–Lehner (Fricke) involution, and let
\[
  \phi:X\longrightarrow E,\quad
  \deg\phi=40,\quad \phi(\infty)=O_E,\quad
  \phi^\ast\omega_E=2\pi i f(z)\,dz.
\]
The associated weight-two newform has Fricke eigenvalue \(-1\), because the global root number is \(+1\).

## Theorem A — EXACT count of W-fixed points and an independent 22-element Galois orbit

**Claim:**
\[
  \boxed{\#\operatorname{Fix}(W)=h(-1556)=22.}\tag{1}
\]
Every such fixed point is a CM point of quadratic discriminant
\(D=-4\cdot389=-1556\), and all 22 fixed points form **one orbit under** \(G_\mathbf Q\).

**Proof.** Ogg's classical fixed-point formula for a prime \(p\equiv1\bmod4\) identifies the W_p fixed-point count with the class number of primitive binary quadratic forms of discriminant \(-4p\). For p=389, \(-1556\) is a negative fundamental discriminant, and direct enumeration of primitive reduced positive forms
\([a,b,c]\), \(b^2-4ac=-1556\), \(|b|\le a\le c\), with the standard boundary convention, gives **exactly 22 forms**. The execution is recorded in the accompanying exact-integer certificate.

The specific Fricke-fixed point \(\tau_\ast=i/\sqrt{389}\) corresponds to the primitive form \([389,0,1]\), properly equivalent to the principal reduced form \([1,0,389]\). Its CM elliptic \(j\)-value is a root of the Hilbert class polynomial \(H_{-1556}\), irreducible of degree \(h(-1556)=22\) over Q by the classical theory of complex multiplication. The j-map \(X_0(389)\to X(1)\) is over Q; hence the Galois orbit of the modular point \(\tau_\ast\) has at least 22 elements.

Because W is defined over Q, this orbit is contained in the set of all W-fixed points, which has **only** 22 elements by (1). Thus its orbit has exactly 22 elements and exhausts the fixed-point set. QED.

**Source:** Ogg's fixed-point formula quoted in https://mathoverflow.net/questions/69141/atkin-lehner-involution-and-class-number/69294 and the class-polynomial statement in https://link.springer.com/article/10.1186/s40687-017-0115-z . We use the case p≡1 mod4; there is no \(-p\)-discriminant contribution here.

## Theorem B — a purely algebraic proof that ALL 22 fixed points map to the origin

**Claim:**
\[
 \boxed{
 \phi(\operatorname{Fix}(W))=\{O_E\}.
 }\tag{2}
\]

**Proof.**
1. Since \(W^\ast(\phi^\ast\omega_E)=-\phi^\ast\omega_E\), there is a constant \(C\in E(\mathbf Q)\) such that \(\phi\circ W=[-1]\circ\phi+C\). Evaluation at the rational cusp \(\infty\) gives \(C=\phi(0)\). The Manin–Drinfeld cuspidal torsion theorem makes \(C\) torsion in E(Q); since E(Q)_tors=0, it vanishes. Hence
\[
 \boxed{\phi(Wx)=-\phi(x)}\tag{3}
\]
for every geometric point x.
2. If \(Wx=x\), then \(\phi(x)=-\phi(x)\); therefore \(\phi(x)\in E[2]\).
3. The nontrivial 2-torsion x-coordinates solve
\[
 f_2(X)=4X^3+4X^2-8X+1.
\]
The rational-root test makes \(f_2\) irreducible, and its discriminant is **exactly \(16\cdot389=6224\)**, not a square. Thus its Galois group is \(S_3\), acting transitively on the three nonzero geometric 2-torsion points. The only Galois orbits in E[2] are the singleton \(\{O_E\}\) and the orbit of size 3.
4. The 22 Fricke-fixed points form a **single** Galois orbit by Theorem A, and the map \(\phi\) is Galois-equivariant. A Galois-equivariant map from an orbit of size **22** to an orbit of size **3** would force 3 to divide 22, impossible (equivalently, use the index of the stabilizers). Therefore their image must be the singleton \(\{O_E\}\). QED.

**This proof is algebraic and does not use \(L(E,1)=0\), analytic rank, the Gross–Zagier formula, or any BSD assertion.** It independently recovers \(\phi(\tau_\ast)=O_E\) from the earlier Fricke–Mellin Abel–Jacobi theorem.

## Theorem C — exact decomposition of the degree-40 zero fibre

Let
\[
 F_{22}:=\sum_{x\in\operatorname{Fix}(W)}[x].
\]
The Galois orbit theorem ensures \(F_{22}\) is a rational effective divisor of degree 22 on X.

By Theorem B, \(F_{22}\) is supported on \(\phi^{-1}(O)\). The cusp \(\infty\) is in this fibre by normalization. The other rational cusp \(0=W\infty\) also maps to O by the torsion-free cuspidal argument, so both cusp points lie in the fibre.

**Claim: each of the 22 CM fixed points and both cusps occurs with multiplicity exactly ONE.**

The invariant differential \(\omega_E\) is nowhere zero on E, so ramification of \(\phi\) at z occurs iff \(f(z)=0\) in the upper half plane. The independent exact-rational certificate
[CM point simple-fibre certificate](../verification/bsd389_2026_12_04_fricke_fixed_cm_simple_fibre_exact_rational_certificate.py)
proves
\[
 -0.917952789704940<f(i/\sqrt{389})<
 -0.917952789703426<0.
\]
So \(\tau_\ast\) is unramified. Since all 22 CM fixed points are Galois-conjugate and ramification is Galois-stable, **every** fixed point is unramified. At \(\infty\), \(f=q+O(q^2)\) implies \(\phi^\ast\omega_E=(1+O(q))\,dq\), which is nonzero at the cusp. At \(0\), use the automorphism W (which exchanges the cusps) to transfer the same conclusion.

Since the degree of the *entire* fibre \(\phi^\ast[O]\) is exactly 40, there is a uniquely defined effective rational residual divisor \(R_{16}\) of degree **16** such that
\[
\boxed{
 \phi^\ast[O]
 =F_{22}+[0]+[\infty]+R_{16},
 \qquad
 \deg R_{16}=40-22-2=16.
 }\tag{4}
\]
As W acts by negation on E, the fibre over O is W-stable. Both \(F_{22}\) and \([0]+[\infty]\) are W-stable, so **R16 is W-stable**. Its support contains no W-fixed point (all 22 were already included with their exact multiplicity one); hence it decomposes into W-free orbits of size two with integer multiplicities whose sum is 8:
\[
 \boxed{R_{16}=\sum_i m_i([x_i]+[Wx_i]),\qquad \sum_i m_i=8.}\tag{5}
\]
**Caution:** (5) gives eight pairs **counted with multiplicity**, not necessarily eight distinct pairs; no generic unramifiedness of R16 was proved.

**Further exact topological check.** The classical genus formula gives \(g(X_0(389))=32\); the Riemann–Hurwitz formula for W with 22 fixed points then gives \(g(X_0^+(389))=11\). These integers are checked in the exact-integer certificate.

## Concrete utility for the ARCHIMEDEAN leading-term goal

The previously constructed rational modular divisor classes
\[
 D_P=\phi^\ast([P]-[O]),\qquad D_Q=\phi^\ast([Q]-[O]),
\]
for the genuine saturated generators \(P=(0,0)\), \(Q=(1,0)\), can now be written with an explicitly structured common negative divisor:
\[
 \boxed{D_P=\phi^\ast[P]-F_{22}-[0]-[\infty]-R_{16},}
 \qquad
 \boxed{D_Q=\phi^\ast[Q]-F_{22}-[0]-[\infty]-R_{16}.}\tag{6}
\]
The cycle \(F_{22}\) is an actual, rational, 22-point CM divisor determined by the fundamental discriminant \(-1556\). The unknown common residual has degree only 16.

These decompositions are genuine divisor identities and can serve as concrete inputs to an Arakelov Green-function/intersection computation. They do **not** show the rank-two leading-term identity
\[
 L''(E,1)/2
 =\Omega_E\,\det\big(\langle P_i,P_j\rangle_E\big)
\]
or even rationality of the BSD quotient. The first equation is a Mellin/geodesic moment and the second is a global height determinant, and an independent rank-two archimedean reciprocity comparing them is still required.

The earlier exact Abel–Jacobi path theorem supplies
\[
 L''(E,1)/2
 = 2\int_1^\infty Z(y)\frac{\log y}{y}\,dy,
\]
with a geodesic whose endpoints are O; the new CM-orbit theorem provides a striking fully ALGEBRAIC description of all W-fixed points of its zero fibre, but it does not turn the iterated log moment into a global height determinant.

## Verification and cited inputs

- Exact integers for h(-1556)=22, \(\mathrm{Gal}(E[2])=S_3\), genus32/11 and residual16: [finite exact combinatorial certificate](../verification/bsd389_2026_12_04_fricke_CM22_Galois_S3_fibre16_certificate.py).
- Exact-rational nonvanishing of the modular differential at \(i/\sqrt{389}\): [simple-fibre differential certificate](../verification/bsd389_2026_12_04_fricke_fixed_cm_simple_fibre_exact_rational_certificate.py).
- Source for Atkin–Lehner fixed-point counting: https://mathoverflow.net/questions/69141/atkin-lehner-involution-and-class-number/69294
- Source for j-polynomial of Fricke-fixed points: https://link.springer.com/article/10.1186/s40687-017-0115-z
- Fixed \(\deg\phi=40\), no E(Q) torsion, root number+1: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Proven [exact path and CM-fricke theorem](bsd389_2026_12_04_FRICKE_FIXED_CM_POINT_ZERO_AND_SECOND_MELLIN_AS_ABEL_JACOBI_PATH.md).

**PROOF STATUS:** FRICKE_FIXED_CM_DEG22_SINGLE_GALOIS_ORBIT_PASS; ALL_CM22_MAP_TO_O_PURELY_ALGEBRAIC_PASS; ALL_CM22_AND_CUSPS_SIMPLE_IN_FIBRE_PASS; EXACT_RATIONAL_FIBRE_DIVISOR_RESIDUAL16_PASS; COMPLEX_L_SECOND_VS_RANK2_HEIGHT_DETERMINANT_OPEN; EXACT_COMPLEX_BSD_OPEN.
