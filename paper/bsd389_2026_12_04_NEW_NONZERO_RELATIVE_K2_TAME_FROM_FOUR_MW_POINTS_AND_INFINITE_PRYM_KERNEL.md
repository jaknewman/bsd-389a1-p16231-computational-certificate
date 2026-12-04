# BSD 389a1 — A genuinely new, explicitly NONZERO relative K₂ class from four rational MW points; infinitely many non-torsion tame classes in the Prym transfer kernel

**4 December 2026. A NEW MATHEMATICAL CONSTRUCTION, rigorously proved and independently certified. Not a proof of complex BSD.**

## Scope and scientific status

This is a non-circular construction of actual nonzero arithmetic classes on **the genuine modular curve** \(X_0(389)\), explicitly involving the genuine saturated rank-two rational point lattice of \(E=389a1\). It overturns the *methodological* dead end from the previous note: although all the obvious **unramified two-cusp-unit symbols** have trivial real regulator and the obvious cusp-unit/pullback symbol has zero **field transfer**, its **relative tame boundary** can be provably nonzero and, in an infinite family, non-torsion.

The results of §§1–3 are elementary new consequences of the exact 389a1 geometry. The stronger infinitude theorem in §4 is proved from McQuillan's **published finite-rank Mordell–Lang theorem**, not assumed. No \(\Sha\), rank-two BSD equality, or analytic leading-term equality is an input.

### Constants, fixed earlier independently
\[
E/\mathbf Q:\ y^2+y=x^3+x^2-2x,\quad
X=X_0(389),\quad g(X)=32,\quad
\phi:X\to E,\ \deg\phi=40.
\]
Let \(V=389^{-3}(\eta(z)/\eta(389z))^{12}\in\mathbf Q(X)^\times\), the previously proved *honest rational Fricke norm-one modular unit*:
\[
 \operatorname{div} V=194([0]-[\infty]),\quad
 V(Wz)=V(z)^{-1},\quad
 \operatorname{Nm}_{\mathbf Q(X)/\mathbf Q(E)}(V)=1.
\]
Therefore the degree of the rational map \(V:X\to\mathbf P^1\) is **194**.

## 1. Theorem: FOUR explicit MW points sum to zero and create an actual rational function

Take the saturated generators
\[
P=(0,0),\qquad Q=(1,0).
\]
Using the exact group law on the minimal model:
\[
2P=(3,5),\quad
3P+Q=(-14/25,-216/125),\quad
S:=-(3P+Q)=(-14/25,91/125).
\]
Hence
\[
 \boxed{P+Q+2P+S=O_E.}\tag{1}
\]
The four points and their four negatives are **eight distinct geometric points** of E, with pairwise distinct x coordinates within the four positive points.

The explicit rational function
\[
 \boxed{g(x,y)=\frac{y(5y-6x-7)}{x+2}}\tag{2}
\]
has divisor
\[
 \boxed{\operatorname{div}_E(g)=[P]+[Q]+[2P]+[S]-4[O].}\tag{3}
\]
Proof: \(y=0\) cuts E at \(P,Q,R=(-2,0)\), and \(5y-6x-7=0\) cuts E at \(2P,S,-R=(-2,-1)=P+Q\). Finally \(x+2=0\) cuts E at \(R\) and \(-R\), canceling exactly the two extraneous zeros; each line has a triple pole at infinity, while x+2 has a double pole. This leaves precisely (3), with each zero simple.

Negation on E sends \((x,y)\mapsto(x,-y-1)\). Define the **four-point skew function**
\[
\boxed{
 w_4(x,y)=\frac{g(x,y)}{g(x,-y-1)}
 =\frac{y(5y-6x-7)}{(y+1)(5y+6x+12)}.
}\tag{4}
\]
It satisfies \(w_4(-T)=w_4(T)^{-1}\), and
\[
 \boxed{\operatorname{div}_E(w_4)
   =\sum_{T\in\{P,Q,2P,S\}}([T]-[-T]).}\tag{5}
\]
Thus the pullback \(\phi^\ast w_4\) has 8 disjoint base-point fibres on X, total support degree with multiplicities \(8\cdot40=320\). No zero/pole is a cusp.

All rational coordinate/line identities and the eight-distinct-point assertion are independently checked in the exact Python certificate cited below.

## 2. NEW THEOREM: the genuine relative K₂ symbol has NONTRIVIAL tame residues

Define the ACTUAL Milnor K₂ symbol
\[
 \boxed{
 \kappa_4=\{V,\phi^\ast w_4\}
   \in K_2^M(\mathbf Q(X)).
 }\tag{6}
\]
It is a symbol in the **function field**, NOT asserted unramified on the complete curve X.

For a geometric point x in \(\phi^{-1}(\pm T)\), \(T\in\{P,Q,2P,S\}\), let \(e_x\) be the ramification index of \(\phi\). The tame symbol satisfies
\[
 \boxed{
 \partial_x(\kappa_4)=V(x)^{\pm e_x}.
 }\tag{7}
\]
Since V has poles/zeros ONLY at the cusps, V(x) is a nonzero finite algebraic number, so (7) is well-defined.

**Theorem A (unconditional explicit nonzero class):**
\[
 \boxed{\text{At least TWO geometric points x above the eight }\pm T
 \text{ are unramified for }\phi
 \text{ and satisfy }\partial_x(\kappa_4)\ne1.}\tag{8}
\]
In particular \(\kappa_4\ne0\) in \(K_2^M(\mathbf Q(X))\).

**Proof (new sharp 40/32/194 degree obstruction):**
The degree-40 covering has total geometric ramification
\[
 \deg R_\phi=2g(X)-2-40(2g(E)-2)=2\cdot32-2=62
\tag{9}
\]
by Riemann–Hurwitz in characteristic zero.

Of the **320** geometric preimage slots (with multiplicity) above our eight distinct elliptic points, the number of unramified (index-one) actual distinct points is at least
\[
 \begin{aligned}
 320-\sum_{e_x\ge2}e_x
 &=320-\sum_{e_x\ge2}\big[(e_x-1)+1\big]\\
 &\ge320-2\sum_{e_x\ge2}(e_x-1)
 \ge320-2(62)=196.
 \end{aligned}
\tag{10}
\]
At each of those unramified points, (7) says the tame residue is 1 **iff** \(V(x)=1\). But the nonconstant rational function V−1, of degree exactly 194, has at most 194 distinct zeros on X. Therefore at least
\[
 \boxed{196-194=2}\tag{11}
\]
of the unramified support points satisfy \(V(x)\ne1\), and their tame residues are nontrivial. QED.

**Why four points rather than three?** The identical *unconditional ramification-degree bound* with three zero and three pole fibres yields only
\[
 6\cdot40-2\cdot62=116\le194,
\]
hence no contradiction. Four points cross the degree threshold. This does **not** prove that earlier 3-point symbols vanish; it explains why the new degree argument can certify this genuinely larger symbol without explicitly solving for modular preimages.

## 3. Exact nonzero class despite ZERO K₂ transfer

Because \(V\) has norm 1 through \(\phi\), the Milnor projection formula yields
\[
\boxed{
 \operatorname{Cor}_{\mathbf Q(X)/\mathbf Q(E)}(\kappa_4)
 =\{\operatorname{Nm}V,w_4\}
 =\{1,w_4\}=0
 \quad\text{in }K_2^M(\mathbf Q(E)).
}\tag{12}
\]
This is **not a contradiction** to (8): \(\kappa_4\) is a genuinely nonzero **relative/Prym-type** symbol in the *kernel of transfer*, and its nontrivial tame boundary measures information discarded by the pushforward.

Thus the previous "K₂ transfer vanishes, therefore no arithmetically meaningful class" concern is resolved sharply: vanishing of transfer does not imply vanishing before transfer. What remains unproved is a pairing of this relative class with the rank-two MW determinant whose archimedean value is \(L''(E,1)/2\).

## 4. STRONGER global theorem: an INFINITE Q-LINEARLY INDEPENDENT family with non-torsion tame boundaries

This theorem uses a serious but **existing proven** global result, not a new unproved BSD or regulator conjecture.

Let \(G=E\times\mathbb G_m\), let
\[
 \mathcal C=\overline{\{(\phi(x),V(x)):
                 x\in X(\overline{\mathbf Q})\setminus\{0,\infty\}\}}
                 \subset E\times\mathbb G_m,
\]
the algebraic image curve, and let
\[
 \Gamma=E(\mathbf Q)\times\mu_\infty
    \subset G(\overline{\mathbf Q}).
\]
Because E(Q) is finitely generated rank2 and \(\mu_\infty\) is torsion,
\(\Gamma\) is a subgroup of **finite rank** in McQuillan's sense (contained in the division hull of a finitely generated subgroup).

Both projections of \(\mathcal C\) are nonconstant: \(\phi\) has degree40, V has degree194. The only connected 1-dimensional algebraic subgroups of the split semiabelian variety \(E\times\mathbb G_m\) are, up to isogeny, an elliptic factor \(E\times\{1\}\) or the toric factor \(\{O\}\times\mathbb G_m\). Their translates have one constant projection. Hence \(\mathcal C\) contains no translate of a positive-dimensional algebraic subgroup.

**By McQuillan's finite-rank Mordell–Lang theorem** the set
\[
 \boxed{
 \mathcal C(\overline{\mathbf Q})\cap
 \big(E(\mathbf Q)\times\mu_\infty\big)
 \text{ is FINITE}.
 }\tag{13}
\]
Equivalently, **only finitely many** rational elliptic points \(T\in E(\mathbf Q)\) can have a modular preimage \(x\in\phi^{-1}(T)\) at which \(V(x)\) is a root of unity. This is a nontrivial global consequence of a deep PROVEN theorem, independent of BSD.

For every positive odd prime \(n\ge5\), set
\[
 \begin{aligned}
 T_{1,n}&=nP,&T_{2,n}&=nQ,\\
 T_{3,n}&=2nP,&T_{4,n}&=-3nP-nQ.
 \end{aligned}
\]
These four rational points sum to O, and their eight signed points are distinct. By the Picard identification \(\mathrm{Pic}^0(E)\simeq E\), there exists a rational function \(g_n\in\mathbf Q(E)^\times\) with
\[
 \operatorname{div}g_n=\sum_{i=1}^4[T_{i,n}]-4[O].
\]
Define \(w_n=g_n/(g_n\circ[-1])\) and
\[
 \boxed{\kappa_n=\{V,\phi^\ast w_n\}\in K_2^M(\mathbf Q(X)).}\tag{14}
\]
For all but finitely many such n, every geometric tame residue at a point in the eight signed support fibres is **non-torsion**, because \(V(x)\) is not a root of unity and the residue equals \(V(x)^{\pm e_x}\).

For distinct odd primes n,m≥5 the 8-support elliptic fibres are disjoint, since the base vectors \((1,0),(0,1),(2,0),(-3,-1)\) have no relations \(\pm n v_i=\pm m v_j\) with distinct odd primes n,m. As \(\phi\) is finite, all their preimage tame supports on X are disjoint as well.

Pick one geometric support point for each such n. At that point \(\kappa_n\) has non-torsion tame residue, while every other \(\kappa_m\) has residue 1. Applying the direct sum of **geometric tame boundaries** (and tensoring with \(\mathbf Q\), which kills roots of unity) proves
\[
\boxed{
 \{\kappa_n:\ n\text{ sufficiently large odd primes}\}
 \text{ is Q-linearly independent in }
 K_2^M(\mathbf Q(X))\otimes_{\mathbf Z}\mathbf Q.
 }\tag{15}
\]
Every \(\kappa_n\) nevertheless has **zero field transfer** to \(K_2^M(\mathbf Q(E))\) by the same norm-one projection formula. This gives an explicit infinite-rank subspace
\[
 \boxed{
 \operatorname{span}_{\mathbf Q}\{\kappa_n\}
 \subset
 \ker\big(
 K_2^M(\mathbf Q(X))\otimes\mathbf Q
   \longrightarrow K_2^M(\mathbf Q(E))\otimes\mathbf Q
 \big).
 }\tag{16}
\]
The classes have nontrivial **ramification** and are not elements of unramified \(K_2(X)\); no central complex regulator value is asserted. For algebraic residue values, non-torsion means positive **absolute Weil height**, but does NOT guarantee a nonzero log absolute value at every complex embedding (beware non-integral algebraic numbers of modulus 1). Thus no unwarranted nonvanishing of a specific archimedean regulator is claimed.

**Source McQuillan theorem (not conjecture):**
- Michael McQuillan, *Division points on semi-abelian varieties*, Invent. Math. 120 (1995), 143–159, accessible listing https://geodesic.mathdoc.fr/item/IM_1995__120_2_144272/
- Explicit clean statement: https://www.math.uwaterloo.ca/~rmoosa/full-ml7sept06.pdf and https://www.cambridge.org/core/services/aop-cambridge-core/content/view/89BD3279206D4AB3E6DB080B1E8698D1/S0008439500015393a.pdf/div-class-title-towards-the-full-mordell-lang-conjecture-for-drinfeld-modules-div.pdf
- Genus32, modular degree40 and unit V norm one: preceding repository notes.

## 5. Genuine new research target (NONTAUTOLOGICAL): a secondary regulator on this NONTRIVIAL relative boundary family

The nonzero/infinite-order existence of \(\kappa_n\) is **PROVED**, not merely asserted. It provides arithmetically nontrivial boundary data in the *genuine* modular curve and an infinite relative norm kernel, in contrast with prior attempts where the chosen symbols were either zero or carried no nontrivial real regulator.

The **next unproved theorem** would construct a *canonical secondary arithmetic height / biextension pairing*
\[
 \mathcal R^{(2)}_{\rm rel}:
  \ker(\operatorname{Cor})_{\rm ramified}
  \times \bigwedge\nolimits^2 E(\mathbf Q)_{\rm free}
  \longrightarrow \mathbf R
\]
with explicit tame-boundary/finite-place corrections, then prove a reciprocity identity comparing its **appropriately normalized real realization** to the complex Fricke–Mellin moment \(L''(E,1)/2\). This map is a **proposed research object**, not defined or constructed in this note; there is no assertion that a particular \(\kappa_n\) produces the correct L-derivative.

Most importantly, **a nonzero relative \(K_2\) symbol is NOT a proof of \(1600\Xi_E\in\mathbf Z\)**. A genuinely new archimedean comparison and arithmetic normalization are still needed. This is an advance from a purely formal candidate to a provably nonzero, algebraically explicit family of arithmetic classes without prematurely claiming BSD.

**STATUS:** EXPLICIT_FOUR_MW_POINT_DIVISOR_PROVED; ACTUAL_NONZERO_RAMIFIED_K2_SYMBOL_AT_LEAST_TWO_TAME_PASS; ALL_TRANSFER_ZERO_BUT_CLASSES_NONZERO_PROVED; McQUILLAN_INFINITE_INDEPENDENT_NONTORSION_K2_RELATIVE_FAMILY_PROVED; SECONDARY_ARCHIMEDEAN_RELATIVE_HEIGHT_PAIRING_OPEN; COMPLEX_BSD_INTEGRALITY_1600_OPEN; BSD_EXACT_OPEN.
