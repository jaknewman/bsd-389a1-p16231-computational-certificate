# BSD 389a1 — SHARP unconditional class-group bound on Sha[p] from unramified E[p]-division-field characters, plus parity


> **2026-12-02 explicit global KUMMER CLASSFIELD and p^6 obstruction.** We now construct, at EVERY good non-anomalous surjective p, an actual E[p]-extension of the p-division field \(F_p=\mathbb Q(E[p])\) that is everywhere unramified and of degree p², **directly from the two fixed rational MW generators**: choose a nonzero combination \(P_p\) in the kernel of \(E(\mathbb Q)/p\to E(\mathbb Q_p)/p\), computable mod p² by formal group parameter, and adjoin a p-division \(R_p\) of \(P_p\) to \(F_p\). If the local kernel has dimension 2 the compositum has degree p⁴. Moreover any nonzero Sha[p] (necessarily of even dimension ≥2) forces the ordinary class group \(\mathrm{Cl}(F_p)/p\) to have a G-equivariant quotient \(E[p]^3\), hence \(p^6\mid h(F_p)\). Therefore the **independently specified numerical test** \(p^6\nmid h(F_p)\) suffices to kill Sha[p∞]. This is a genuine constructive description of the forced MW classfield and its possible extra Sha classfields, but NO uniform class-number bound is proved. Details and formal exact sequence: [explicit unramified Kummer classfield and residual Sha obstruction](bsd389_EXPLICIT_everywhere_unramified_p2_Kummer_classfield_and_SHA_excess_p6_obstruction_2026-12-02.md).


**2026-12-02. Source-grounded enhancement of the earlier ray-class criterion.**
This is an exact arithmetic implication valid at BOTH ordinary and supersingular good primes (with the stated residual hypotheses), based on Prasad–Shekhar (2019/2026 online rendition), Sah's lemma, Galois descent, and the Cassels–Tate pairing. The NEW useful specialization is a **threshold-two ordinary class-group multiplicity criterion** for the rank-two curve E=389a1, not a purported proof that the threshold holds for every large p. Global Sha finiteness and exact complex BSD are still open.

## 1. The curve has no Tamagawa prime at all

Let E/Q: y²+y=x³+x²−2x, conductor 389, rank E(Q)=2, rational torsion zero. Its minimal discriminant is +389 and Tamagawa c_389=1. Hence for **every** prime p>=5, p!=389, all Tamagawa factors away from p are p-adic units.

For every finite rational prime l != p, the local unramified p-divisibility lemma of Néron models gives:
\[
 \boxed{E(\mathbb Q_l^{\mathrm{ur}})/pE(\mathbb Q_l^{\mathrm{ur}})=0,}\tag{1}
\]
provided p∤c_l. The reason is that multiplication by p is surjective on the connected smooth special fiber over \(\overline{\mathbb F}_l\) (multiplicative \(\mathbb G_m\), additive \(\mathbb G_a\), or elliptic), p is prime to l and hence is an automorphism on the formal pro-l group, and the component group has order c_l prime to p. Thus local Selmer Kummer classes become zero after passing to \(\mathbb Q_l^{ur}\) at every l!=p.

**Consequently p=97 is NOT exceptional for UNRAMIFIED Galois characters over the division field**: E(Q_389)/97 can be nonzero, but its local Kummer classes are still unramified at 389. The previous explicit ray-class modulus with a tame 389-factor at p=97 was a **valid but unnecessary over-approximation**. One can omit all 389-factors at every good p. The earlier more elementary claim E(Q_389)/p=0 for p!=97,389 is still correct but not needed here.

## 2. Injective restriction of the genuine p-Selmer and the UNRAMIFIED subspace

Fix p>=5, p!=389, such that \(\bar\rho_{E,p}:G_\mathbb Q\to GL_2(\mathbb F_p)\) is surjective. Let \(F_p=\mathbb Q(E[p])\), \(G_p=GL_2(\mathbb F_p)\), \(V_p=E[p]\).

Sah's lemma using central 2I gives \(H^1(G_p,V_p)=0\), hence inflation–restriction yields
\[
\mathrm{res}_{F_p}: H^1(\mathbb Q,V_p)\hookrightarrow
   \mathrm{Hom}_{\mathbb F_p[G_p]}(G_{F_p}^{ab}/p,V_p).
\]

Put \(S_p=\mathrm{Sel}_p(E/\mathbb Q)\), and let
\[
 U_p=\ker\!\left(S_p\to H^1(\mathbb Q_p^{ur},V_p)\right).
\]
For each l != p, (1) says that any c in S_p is trivial on inertia at l. For c in U_p it is also trivial on inertia at p. Therefore **its restricted homomorphism over F_p is UNRAMIFIED EVERYWHERE**, so global Artin reciprocity factors its image through the ORDINARY ideal class group:
\[
\boxed{
 U_p\hookrightarrow\mathrm{Hom}_{\mathbb F_p[G_p]}
 \left(\mathrm{Cl}(F_p)/p,\ V_p\right).
}\tag{2}
\]
This is the classical Prasad–Shekhar mechanism, with all hypotheses checked for the fixed 389a1. The ordinary class group is genuinely independent of Sha and of every p-adic L-function or Kurihara number.

Define
\[
 c_p:=\dim_{\mathbb F_p}\mathrm{Hom}_{\mathbb F_p[G_p]}
 \left(\mathrm{Cl}(F_p)/p,\ V_p\right).
\]

## 3. GENERAL all-good-p bound: c_p>= dim Sha[p]

The Kummer exact sequence gives
\[
 d_p:=\dim_{\mathbb F_p}S_p=2+\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p].
\]

The target of the local map \(S_p\to H^1(\mathbb Q_p^{ur},V_p)\) is not in general 2-dimensional; however the map FACTORS through the local Kummer group \(E(\mathbb Q_p)/p\). This group has Fp-dimension at most TWO for every p>=5 of good reduction: the p-adic Lie part contributes rank one, and E(Qp)[p] has dimension at most one (otherwise Weil pairing would force μ_p⊂Qp, impossible for p>=3).

Thus
\[
 \dim U_p\ge d_p-2=\dim_{\mathbb F_p}\Sha[p].
\]
By (2), we have the exact **unconditional numerical bound** for every good surjective p:
\[
 \boxed{
 \dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p]\le c_p.
 }\tag{3}
\]

By the unconditional p-parity theorem plus the alternating Cassels–Tate pairing, \(\dim_{\mathbb F_p}\Sha[p]\) is EVEN. Therefore
\[
\boxed{
c_p\le1\quad\Longrightarrow\quad\Sha(E/\mathbb Q)[p^\infty]=0
}\tag{4}
\]
for ALL good surjective p, including anomalous ordinary and supersingular primes.

## 4. SHARP improved bound c_p >= 1 + dim Sha[p] in the non-anomalous case

Assume in addition
\[
  p\nmid\#E(\mathbb F_p)
  \quad\text{(a sufficient non-anomalous condition).}
\]
Then \(E(\mathbb Q_p)[p]=0\), and the local Kummer group \(E(\mathbb Q_p)/p\) has Fp-dimension exactly ONE. Hence
\[
 \dim U_p\ge d_p-1
 =1+\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p].
\]
The injection (2) gives
\[
 \boxed{
  c_p\ge1+\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p].
 }\tag{5}
\]
Since Sha[p] has even dimension:
\[
\boxed{
 \begin{array}{c}
 p\ge5,\ p\ne389,\ \bar\rho_{E,p}\ \mathrm{surjective},\
 p\nmid\#E(\mathbb F_p),\ c_p\le2\\[1mm]
 \Downarrow\\[-1mm]
 \Sha(E/\mathbb Q)[p^\infty]=0.
 \end{array}
}\tag{6}
\]
This covers **ordinary and supersingular non-anomalous primes**, and is strictly stronger than (4) there.

A further positive consequence follows unconditionally: for every such p, (5) with \(\dim Sha[p]\ge0\) gives \(c_p\ge1\). Thus
\[
\boxed{p^2\mid h\bigl(\mathbb Q(E[p])\bigr)}\tag{7}
\]
for every good surjective non-anomalous p. Indeed \(c_p\ge1\) gives a NONZERO \(G_p\)-equivariant homomorphism from the class group modulo p to the irreducible two-dimensional module \(V_p\). Such a homomorphism is SURJECTIVE. Therefore the ordinary class group has p-rank at least two and its order is divisible by \(p^2\). This is an independently deduced concrete consequence of the rank-two curve (and agrees with the Prasad–Shekhar class-group mechanism). This is an actual unconditional class-number divisibility statement for the fixed rank-two E, but it does not supply an upper bound c_p<=2.

By non-CM Serre open image and Sato–Tate, the good surjective non-anomalous set has NATURAL DENSITY ONE. Density one is not cofinite; exceptional supersingular primes are nevertheless INCLUDED whenever non-anomalous, while ordinary anomalous primes may be infinite.

## 5. Optional strengthening at anomalous p under a wild ramification hypothesis

Prasad–Shekhar, Theorem 3.1, also controls the image of the local unramified p-restriction when E is ordinary with a_p≡1 mod p and the residual E[p]-representation is **wildly ramified** at p. In that case the image again has dimension at most ONE, even though E(Qp)/p may have dimension two. Therefore the improved inequality (5), and threshold c_p<=2, also hold under this additional verified wild-ramification input.

Do NOT infer wild ramification from merely being anomalous without checking it. In its absence (4) remains a valid class-group vanishing test.

## 6. True uniform proof target and strict scope

This reframes the all-prime arithmetic target into the independently formulated **nonabelian class-number representation problem**:

> Prove c_p<=2 for every sufficiently large surjective non-anomalous p, and deal with anomalous p via c_p<=1, wild inertia, or a further theorem.

Under the already proved implications (4)/(6), this would give \(\Sha(E/\mathbb Q)[p^\infty]=0\) at all sufficiently large p. Together with the previously certified finite exceptions, global Sha finiteness would follow.

**What is NOT proved:** no bound on c_p as p varies is obtained in this note. In particular known lower bounds on p-division-field class groups (which rank-two Mordell–Weil points already force) cannot be reversed without genuinely new arithmetic input. No realization of the complex leading coefficient is proved either.

**Noncircularity note:** the quantity c_p is defined solely by the ordinary class group of the p-division field, with no reference to Selmer/Sha. The implication is an upper bound from an independent arithmetic object, not an equivalence defining c_p from Sha. It may be a stronger requirement than mere Sha-triviality and is certainly not automatically satisfied.

## 7. Source ledger and relation to existing work

The key unramified class-group connection is **NOT novel**: it is grounded in the actual work of Dipendra Prasad and Sudhanshu Shekhar, *Relating Tate-Shafarevich group of an elliptic curve with class group*, arXiv:1912.12928, Theorem 3.1 and §§3–4:
https://arxiv.org/abs/1912.12928 (HTML text at https://arxiv.org/abs/1912.12928, accessed 2026-12-02).
Their theorem states \(\dim\ker(\mathrm{res}_p^{ur})\ge\dim \mathrm{Sel}_p-1\) under their explicit local hypotheses. The all-good p fallback (3), threshold-one (4), rank-two parity threshold-two (6), and application to E=389a1 are elementary additional consequences/variants, not a replacement for their published proof.

Other sources:
- Dokchitser–Dokchitser, p-parity (Annals 2010).
- Cassels–Tate alternating pairing on odd-primary Sha modulo divisible.
- Silverman, Tate's algorithm and reduction at 389, c389=1.
- The previous, looser but valid [explicit ray-class upper-bound theorem](bsd389_INDEPENDENT_ray_class_bound_for_all_large_p_SHA2_Multiplicity3_Criterion_2026-12-02.md).
- [All-good Kurihara-Kim criterion](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md).

**Final status: a strong independent rank-two class-field criterion now exists on the ordinary class group (not just a ray class group), but proving the required cofinite upper bound c_p<=2 is still an open new arithmetic task; global Sha finiteness and complex BSD remain unproved.**
