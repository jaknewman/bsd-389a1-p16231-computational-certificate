# BSD 389a1: an unconditional (under residual surjectivity) uniform TWO-KURIHARA-PRIME Chebotarev construction and exact Sha[p] kernel


> **2026-12-02 independent class-field upper bound (genuinely new arithmetic route).** In addition to this two-prime localisation theorem, the FULL genuine Selmer group now admits, for every good p≥5 with residual surjectivity, a canonical injection into \(\operatorname{Hom}_{\mathbf F_p[\mathrm{GL}_2(\mathbf F_p)]}(\mathrm{Cl}_{\mathfrak m_p}(\mathbf Q(E[p]))/p,E[p])\), where the **finite ray class modulus** \(\mathfrak m_p\) is given explicitly using local ramification exponents. At 389 the curve is SPLIT multiplicative type I_1, and the p-local Kummer quotient is zero for all p≥5 except 97. The ray-class G-module multiplicity \(m_p\) therefore bounds \(\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\le m_p-2\). By Cassels–Tate parity, \(m_p\le3\) gives \(\Sha[p^\infty]=0\). **The multiplicity is not yet bounded or computed uniformly**; this is a non-circular independent class-field-theoretic upper-bound route, NOT a proof of BSD. Full theorem: [independent finite ray class Selmer bound](bsd389_INDEPENDENT_ray_class_bound_for_all_large_p_SHA2_Multiplicity3_Criterion_2026-12-02.md).


**2026-12-02. Rigorous new arithmetic theorem.** Unlike an additional Fitting criterion, this constructs nondegenerate TWO-PRIME LOCALIZATIONS of the **actual rational Mordell–Weil lattice** for *every* p>=5 with surjective mod-p Galois representation, WITHOUT assuming that any p-primary Sha component is finite. A stronger, same-method theorem constructs perfect semilocal localizations of the **ENTIRE mod-p Selmer group** using exactly its dimension in primes. The remaining Sha[p] is identified as an EXACT kernel. This is NOT a proof of Sha[p]=0, of global Sha finiteness, of degree-two Kurihara nonvanishing, or of strong BSD.

## 1. Setting and the full Kummer extension

Let
\[
E:y^2+y=x^3+x^2-2x,\qquad
P_1=(0,0),\quad P_2=(1,0).
\]
The two points form a saturated integral basis of E(Q)/tors, of rank 2; torsion E(Q)=0. (The traditional generator (-1,1) equals P2-P1, and (0,-1)=-P1, so the two displayed bases are related by a unimodular matrix.)

Fix an odd prime p>=5 with surjective residual Galois representation
\[
\rho_p:G_\mathbb Q\twoheadrightarrow
G=\operatorname{GL}_2(\mathbb F_p).
\]
Write V=E[p]~F_p^2, F=Q(E[p]). Choose R_i in E(Qbar) with [p]R_i=P_i, and put
\[
 L=F(R_1,R_2),\qquad
 H=\operatorname{Gal}(L/F)\hookrightarrow V\oplus V,
\quad \sigma\mapsto(\sigma R_1-R_1,\sigma R_2-R_2).
\]

**Theorem 1 (FULL Kummer image).**
\[
\boxed{H=V\oplus V,\qquad [L:F]=p^4.}\tag{1}
\]

**Proof.**
(i) The image H is G-stable, because the points P_i are rational and conjugation transports the p-torsion vector in the natural G-action.

(ii) The *Sah lemma* gives \(H^1(G,V)=0\): take the central scalar s=2I in GL2(Fp), which is defined since p>=5. For a 1-cocycle c, the equality c(sg)=c(gs) yields
\[
 (s-I)c(g)=(g-I)c(s).
\]
Since s-I=I is invertible, c(g)=(g-I)c(s), a coboundary.

(iii) The G-module \(V^2\) is a direct sum of two copies of the simple standard module V; by semisimplicity of this particular direct-sum module, any proper G-submodule H is annihilated by some nonzero G-equivariant linear map \(V^2\to V\). Since \(\operatorname{End}_G V=\mathbb F_p\), this map is \((v_1,v_2)\mapsto a v_1+b v_2\) with \((a,b)\ne(0,0)\).

(iv) If H were proper, the restriction of the global Kummer class of aP1+bP2 to \(G_F\) would vanish. By inflation–restriction and (ii), the global class would vanish. The Kummer injection \(E(\mathbb Q)/pE(\mathbb Q)\hookrightarrow H^1(\mathbb Q,V)\) would imply \(aP_1+bP_2\in pE(\mathbb Q)\), impossible for a nonzero (a,b) mod p because P1,P2 are an integral basis. QED.

Note that the argument is **uniform in p** given residual surjectivity; it does not depend on the analytic rank, the Kato Euler-system class, or the finiteness of Sha.

## 2. THEOREM: two genuinely Kurihara-admissible primes with prescribed local matrix

Let \(u=\begin{pmatrix}1&1\\0&1\end{pmatrix}\in G\). This is nontrivial unipotent, with
\[
\operatorname{tr}u=2,\quad\det u=1,\quad
\dim_{\mathbb F_p}V/(u-I)V=1.
\]
For a good prime q!=p,389 with Frobenius image in the conjugacy class of u we have
\[
\boxed{q\equiv1\bmod p,\quad a_q(E)\equiv2\bmod p,\quad
\dim_{\mathbb F_p}E(\mathbb F_q)/p=1.}\tag{2}
\]
Thus q is **precisely a Kurihara/Kato-admissible auxiliary prime** (with a rank-one local Kummer direction).

For such q, the unramified local Kummer map identifies the localization of P_i in
\[
 E(\mathbb F_q)/p\simeq H^1_{\rm unr}(\mathbb Q_q,E[p])
 \simeq V/(\mathrm{Frob}_q-I)V
\]
with the class of the Kummer-translation coordinate of P_i in the quotient.

Because \(H=V^2\), for each fixed lift of a given u, all choices of the two Kummer translations occur. We can therefore require for one q:
\[
  \operatorname{loc}_{q_1}(P_1)\ne0,\quad
  \operatorname{loc}_{q_1}(P_2)=0,
\]
and for another:
\[
  \operatorname{loc}_{q_2}(P_1)=0,\quad
  \operatorname{loc}_{q_2}(P_2)\ne0.
\]
These properties are invariant under conjugation in Gal(L/Q), because conjugation only changes the local quotient by an invertible linear automorphism and adds terms in (u-I)V. Chebotarev supplies infinitely many q_i for each prescribed profile.

**Exact Chebotarev DENSITY of each prescribed type.**
- The conjugacy class of a nonidentity unipotent u in GL2(Fp) has size \(p^2-1\) (centralizer has size \(p(p-1)\)).
- Over a fixed u, the Galois fiber is \(V^2\), size p^4.
- The fraction of translation pairs inducing the pattern (nonzero,zero), or (zero,nonzero), in the respective 1-dimensional quotients is \((p-1)/p^2\).

Therefore for EACH profile the Chebotarev density among rational primes is
\[
 \frac{p^2-1}{|\operatorname{GL}_2(\mathbb F_p)|}\,
 \frac{p-1}{p^2}
 =\frac{1}{p^3}.
\tag{3}
\]
Both profiles have positive density, are disjoint, and the primes q1,q2 can be chosen distinct and arbitrarily large.

**Theorem 2 (global two-prime Mordell–Weil separation).**
\[
\boxed{
  E(\mathbb Q)/pE(\mathbb Q)
  \xrightarrow{\sim}
  E(\mathbb F_{q_1})/p\oplus E(\mathbb F_{q_2})/p.
}\tag{4}
\]
Indeed, both sides have Fp-dimension 2 and the localization matrix in the displayed basis is diagonal with nonzero diagonal entries.

## 3. Exact arithmetic obstruction: two primes isolate Sha[p] as a KERNEL

Let \(S_p=\operatorname{Sel}_p(E/\mathbb Q)\) be the actual finite p-Selmer group with the usual (Kummer) local conditions. At any good q!=p, localization lands in the local finite-field Kummer group, and hence we have
\[
 \lambda_{q_1,q_2}: S_p
 \longrightarrow
 E(\mathbb F_{q_1})/p\oplus E(\mathbb F_{q_2})/p
 \simeq\mathbb F_p^2.
\]

The classical Kummer exact sequence gives
\[
 0\to E(\mathbb Q)/pE(\mathbb Q)
 \to S_p\to \Sha(E/\mathbb Q)[p]\to0.
\tag{5}
\]
By Theorem 2, the restriction of lambda to the left-hand Mordell–Weil subspace is an ISOMORPHISM onto its two-dimensional target. It follows by elementary splitting of Fp-vector spaces that lambda is surjective and its kernel maps isomorphically to Sha[p]:
\[
\boxed{
  0\longrightarrow\Sha(E/\mathbb Q)[p]
  \xrightarrow[\sim]{\ \text{choice of the two primes}\ }
  \ker\lambda_{q_1,q_2}
  \longrightarrow0.
}\tag{6}
\]
More precisely, the quotient map \(S_p\twoheadrightarrow\Sha[p]\) restricts to a *canonical for the chosen q1,q2* isomorphism \(\ker\lambda\simeq\Sha[p]\): every Sha class has a lift, and one subtracts the **unique** MW Kummer class with the same two local coordinates.

This construction does NOT assume \(\Sha[p]\) finite as part of global Sha; note \(\Sha[p]\) is always an Fp-vector space of finite dimension because p-Selmer itself is finite.

**In particular, for these primes:**
\[
 \boxed{
 \lambda_{q_1,q_2}\ \text{is an isomorphism}
 \iff\Sha(E/\mathbb Q)[p]=0
 \iff\Sha(E/\mathbb Q)[p^\infty]=0.
 }\tag{7}
\]
The final equivalence uses that any nonzero p-primary torsion group has a nonzero element killed by p.

This is a genuine, **constructively justified** local Galois/Selmer criterion at every large p: the free Mordell–Weil directions are always correctly exhausted with TWO Kurihara primes. Any surviving kernel is EXACTLY Sha[p], not a vague "higher-rank obstruction".

## 4. Generalization: MINIMAL number of Kurihara primes to detect the full mod-p Selmer

The same proof works with ANY Fp-basis \(c_1,\ldots,c_d\) of the actual finite group \(S_p=\operatorname{Sel}_p(E/\mathbb Q)\) (not merely rational Kummer classes).

The restriction \(H^1(\mathbb Q,V)\to H^1(F,V)\) is injective by \(H^1(G,V)=0\). Therefore the joint homomorphism
\[
G_F\to V^d,\qquad\sigma\mapsto(c_1(\sigma),\ldots,c_d(\sigma))
\]
has full image \(V^d\), by exactly the same G-module argument as in Theorem 1. The finite Galois compositum of the corresponding H¹ splitting fields exists; no Sha finiteness is needed for this finite construction.

For each j=1..d, prescribe a nontrivial unipotent Frobenius u and local classes with profile (0,...,nonzero at j,...,0). Chebotarev supplies infinitely many admissible primes. The exact density of each row profile is
\[
 \frac{1}{p(p-1)}\cdot\frac{p-1}{p^d}
 =\boxed{\frac1{p^{d+1}}}.\tag{8}
\]
The localization map at one chosen prime of each profile is an isomorphism
\[
\boxed{
  \operatorname{Sel}_p(E/\mathbb Q)
  \xrightarrow{\sim}
  \bigoplus_{j=1}^d E(\mathbb F_{q_j})/p.
}\tag{9}
\]
No fewer than d of these rank-ONE unipotent local directions can detect an Fp-space of dimension d. Thus the minimal # of primes **for a semilocal isomorphism of this specified rank-one type** is exactly
\[
\boxed{
d= \dim_{\mathbb F_p}\operatorname{Sel}_p(E/\mathbb Q)
 =2+\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p].
}\tag{10}
\]

This result is independent of the BCGS/Kim theorems and holds for all good ordinary OR supersingular p with surjective residual representation. It gives the exact *Galois* reason that increasing the number of Kurihara directions can always capture a larger Selmer group, even when the initial two fail to kill Sha.

## 5. Relation to published Kurihara/Kim results — strict proof boundary

Kim, *The structure of Selmer groups and the Iwasawa main conjecture for elliptic curves*, Theorem 1.10 (p.8) gives, under good explicit hypotheses including surjectivity, p∤Manin, p-Tamagawa factors and E(Qp)[p]=0, a sufficient implication from a genuine *minimal-degree nonzero mod-p Kurihara number* to the semilocal Selmer localization map being an isomorphism.

Castella–Sano (Jan 2026), Theorem B, plus Kim's Theorem 1.8 together provide an all-good-reduction-primes criterion:
\[
 \Sha(E/\mathbb Q)[p^\infty]=0
 \iff \exists q_1q_2:\bar\delta_{q_1q_2}\ne0
\]
for the corresponding p. The present theorem proves **something DIFFERENT**: it constructs q1,q2 with independent Mordell–Weil localizations, and for those SAME q1,q2 the Selmer localization kernel equals Sha[p].

**DO NOT CLAIM** from (4) that \(\bar\delta_{q_1q_2}\ne0\): the actual Kurihara number is a modular-symbol/Galois special-element invariant and detecting the full Selmer group, not just its known Mordell–Weil sublattice, is necessary. Even if Sha[p] happened to vanish, the general equivalence of existence of *some* δ witness need not assert that the specific Kummer-designed pair realizes it.

**DO NOT CLAIM** (9) is a uniform bounded-degree theorem: d is precisely the unknown Selmer dimension and can be arbitrarily large a priori; its construction may depend on the **unknown Selmer classes themselves**. Only the TWO-PRIME MW separation in §§1–3 depends solely on the two known rational points.

**No full BSD conclusion:** the result shows that "failure to find two Kurihara primes with independent rational MW reductions" is NOT the source of the uniform gap. It identifies the remaining obstruction with the actual Sha[p] as an exact kernel, but does not prove that the kernel vanishes, much less prime-uniform global Sha finiteness or an exact complex BSD leading-term identity.

## Sources
- Serre open image; surjectivity for all sufficiently large p for non-CM E: https://arxiv.org/abs/2206.14959
- Kim 2025, Theorems 1.8 and 1.10, independently audited with PDF screenshot: https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf
- Castella–Sano 2026 Theorem B, ordinary and supersingular: https://arxiv.org/html/2601.14504
- Previous all-good Kurihara criterion: [all-good degree-two iff Sha-zero](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md)
- Previous exact rank-two MW and height data: [K=-7 rank-three point](bsd389_Kminus7_EXPLICIT_antiinvariant_point_positive_height_and_exact_regulator_factor_2026-12-02.md)


## 6. PARITY SHARPENING: two-prime obstruction jumps from dimension zero to at least TWO

For p odd, the Cassels–Tate perfect alternating pairing on the finite quotient of Sha[p∞], together with the unconditional p-parity theorem for this rank-two E, shows
\[
 \boxed{
 \dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p]\ \text{is even}.
 }\tag{11}
\]
Indeed, the maximal divisible part is \((\mathbb Q_p/\mathbb Z_p)^{2t}\), whose p-torsion contributes dimension 2t, and the finite nondivisible quotient is a direct sum of paired cyclic p-groups, whose p-torsion has even dimension. Taking p-torsion in the split classification gives the stated parity.

Combined with the ACTUAL two-prime Selmer kernel (6), this proves
\[
 \boxed{
 \dim_{\mathbb F_p}\ker\lambda_{q_1,q_2}\in\{0,2,4,6,\dots\}.
 }\tag{12}
\]
In particular there is NO possible "one-dimensional extra Selmer direction" after our two MW directions have been eliminated. If the two-prime semilocal map is not injective, at least TWO independent residual classes survive.

This is a nonlocal, uniform statement for every odd p with residual surjectivity, and remains correct even if Sha[p∞] contains a positive divisible part. It does NOT show that the kernel is zero.
