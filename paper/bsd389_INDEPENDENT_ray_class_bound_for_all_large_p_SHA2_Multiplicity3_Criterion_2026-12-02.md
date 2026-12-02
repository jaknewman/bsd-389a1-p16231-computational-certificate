# BSD 389a1: an independently defined RAY CLASS certificate for Sha[p]=0 at every good surjective p


> **2026-12-02 SHARPER replacement and literature attribution.** Prasad–Shekhar's established unramified Selmer–division-field class-group comparison (arXiv:1912.12928, Theorem 3.1) yields a STRONGER statement for 389a1: for every good p with surjective mod-p representation, the kernel of restriction at p into \(H^1(\mathbb Q_p^{ur},E[p])\) injects into \(\mathrm{Hom}_{\mathbb F_p[G]}(\mathrm{Cl}(\mathbb Q(E[p]))/p,E[p])\), the **ordinary** class group (no ray conductor needed). Because c_389=1, **even at p=97 the Selmer classes are unramified over the maximal unramified extension of \(\mathbb Q_{389}\)**, although the Kummer local quotient over \(\mathbb Q_{389}\) itself may be nonzero. Thus the tame factor at 389 included below for p=97 is over-conservative, NOT necessary. Define \(c_p=\dim\mathrm{Hom}_G(\mathrm{Cl}(F_p)/p,V)\). Then \(\dim\Sha(E/\mathbb Q)[p]\le c_p\) always; under non-anomalous local p-torsion \(\dim\Sha[p]\le c_p-1\). With Cassels parity \(c_p\le2\) now suffices to force Sha[p]=0 at every good non-anomalous ordinary or supersingular p. The known published class-group connection is credited correctly in [the sharper ordinary-class-group certificate](bsd389_SHARP_unramified_division_field_classgroup_SHA_parity_vanishing_2026-12-02.md). The independently constructed ray-class bound below remains a VALID but weaker sufficient criterion. **No cofinite bound on c_p has been proved.**


**2 December 2026. A rigorous, non-circular class-field-theoretic arithmetic reduction.** This uses the genuine global p-Selmer classes, but bounds them by an **independently defined finite ray class group** of the p-division field. The ray group is defined without knowing Sha or any Kurihara symbol. The theorem covers ordinary AND supersingular p. **It does not prove** the requisite ray-class multiplicity bound uniformly in p, the finiteness of global Sha, or the complex BSD leading-term identity.

## 1. Curve-specific uniform treatment of the single bad prime

Let
\[
E/\mathbf Q:\quad y^2+y=x^3+x^2-2x,\quad N=389,\quad
E(\mathbf Q)\simeq\mathbf ZP_1\oplus\mathbf ZP_2
\]
with \(P_1=(0,0)\), \(P_2=(1,0)\), proven saturated and with trivial torsion.

For its minimal Weierstrass equation the exact invariants are:
\[
 b_2=4,\quad b_4=-4,\quad b_6=1,\quad
 c_4=112,\quad c_6=-856,\quad
 \boxed{\Delta=389}.
\]
Thus reduction at 389 is multiplicative of type I_1. It is **SPLIT** because
\[
-c_6\equiv856\equiv78\equiv95^2\pmod{389}.
\]
The Tamagawa number is 1. The smooth reduction group is the multiplicative group of order \(389-1=388=4\cdot97\).

For every prime \(p\ge5,\ p\ne389,\ p\ne97\), multiplication by p is surjective on \(E(\mathbf Q_{389})\): the formal/identity pro-389 group is p-divisible, the component group is of order 1, and the remaining finite residue torus has order 388, prime to p. Thus
\[
\boxed{ E(\mathbf Q_{389})/p=0 \quad (p\ge5,\ p\notin\{97,389\}). }\tag{1}
\]
At p=97 we do **NOT** assert this vanishing; its possible ramification at 389 will instead be accounted for by a tame ray modulus (see §3).

## 2. Injective restriction of the ACTUAL Selmer into a finite Galois character group

Fix p>=5, p!=389, with residual Galois representation **surjective**:
\[
 G:=\operatorname{Gal}(F/\mathbf Q)\cong
 \mathrm{GL}_2(\mathbf F_p),\quad F=\mathbf Q(E[p]),\quad
 V=E[p]\cong\mathbf F_p^2.
\]

By the central scalar \(2I\in G\), the Sah lemma gives
\[
 H^1(G,V)=0.
\]
Inflation–restriction therefore makes the restriction map
\[
 \operatorname{Sel}_p(E/\mathbf Q)
 \hookrightarrow H^1(F,V)^G
 =\operatorname{Hom}_{\mathbf F_p[G]}(G_F^{\rm ab}/p,V)
\tag{2}
\]
**injective**. Crucially, (2) is a genuine injection of the FULL mod-p Selmer, not only its two rational Kummer classes.

For any finite good prime \(\ell\ne p,389\), the usual Selmer local condition is unramified; the corresponding character restricted to \(G_F\) is unramified at every place of F above \(\ell\). At the bad prime 389, (1) shows that the Selmer local Kummer condition is ZERO for \(p\notin\{97,389\}\), so there is no ramification at places of F above 389 either. Thus for **all p>=5 except 97 and 389**, every character arising in (2) is UNRAMIFIED OUTSIDE THE PRIMES OF F ABOVE p.

For p=97, because 389 differs from p, all possible p-ramification at a place above 389 is TAME (wild inertia is pro-389), so a conductor exponent at most 1 suffices to encompass every p-torsion character. This preserves a finite-ray-class certificate even in this one exceptional case.

## 3. Explicit FINITE ray modulus at p — independent of Sha

For every place \(v\mid p\) of F, write \(e_v=v_F(p)\), normalized so that \(v_F(F_v^\times)=\mathbf Z\). Define the integer
\[
 n_v := \left\lfloor\frac{p\,e_v}{p-1}\right\rfloor+1.\tag{3}
\]
Let \(\mathfrak m_p\) be the G-stable integral modulus
\[
 \boxed{
 \mathfrak m_p=
 \left(\prod_{v\mid p}\mathfrak p_v^{n_v}\right)
 \begin{cases}
 1,&p\ne97,\\
 \prod_{w\mid389}\mathfrak p_w,&p=97.
 \end{cases}
 }\tag{4}
\]
F contains \(\mu_p\), and hence is totally imaginary, so no real-place component of the ray modulus is needed.

**Local conductor lemma.** Every continuous character
\(F_v^\times\to \mathbf F_p\) (viewed additively) is trivial on
\(U_v^{n_v}:=1+\mathfrak p_v^{n_v}\).

**Proof.** The character has exponent p and vanishes on p-th powers. Since
\(n_v>pe_v/(p-1)\), put \(m_v=n_v-e_v>e_v/(p-1)\). The p-adic logarithm and exponential are inverse on \(U_v^{m_v}\); the p-th power map sends \(U_v^{m_v}\) onto \(U_v^{m_v+e_v}=U_v^{n_v}\). Hence \(U_v^{n_v}\subset(F_v^\times)^p\), proving the claim. At \(w\mid389\), the pro-389 group \(U^1_w\) is p-divisible, hence the conductor of every p-torsion character is \(\le1\). QED.

By global Artin reciprocity the G-module of order-p abelian characters of F with these ramification bounds is dual to the FINITE ray class group
\[
 R_p:=\operatorname{Cl}_{\mathfrak m_p}(F)/p\operatorname{Cl}_{\mathfrak m_p}(F).
\tag{5}
\]
The restriction in (2) therefore factors through a canonical injection
\[
\boxed{
  \operatorname{Sel}_p(E/\mathbf Q)
  \hookrightarrow \operatorname{Hom}_{\mathbf F_p[G]}(R_p,V).
}\tag{6}
\]
The right-hand side is **constructed entirely from the p-division field and classical algebraic number theory**. Its definition does not use Sha finiteness, analytic rank, p-adic L-values, any Kurihara number, or Selmer complexes.

## 4. A genuinely non-circular, checkable, ALL-good-p annihilation criterion

Put
\[
m_p:=\dim_{\mathbf F_p}
\operatorname{Hom}_{\mathbf F_p[G]}(R_p,V).
\]
The standard exact Kummer sequence for the ACTUAL curve is
\[
0\to E(\mathbf Q)/pE(\mathbf Q)
\to \operatorname{Sel}_p(E/\mathbf Q)
\to\Sha(E/\mathbf Q)[p]\to0.
\]
Because the saturated E(Q) has rank exactly 2:
\[
 \dim_{\mathbf F_p}\operatorname{Sel}_p
 =2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
\]
The independent class-group injection (6) thus gives the **unconditional numerical bound**
\[
\boxed{
\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\le m_p-2.
}\tag{7}
\]

Now use the **two independent arithmetic theorems** established for E: (i) Dokchitser–Dokchitser's p-parity theorem forces the divisible corank of Sha[p∞] to be EVEN, since the rank of E(Q) is 2 and its root number is +1; (ii) the Cassels–Tate alternating perfect pairing on Sha modulo its divisible part forces its finite odd-p elementary divisors to appear in pairs. Consequently
\[
 \boxed{\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\in2\mathbf Z_{\ge0}.}\tag{8}
\]

Equations (7)–(8) yield the concrete class-field certificate
\[
\boxed{
\ m_p\le3\quad\Longrightarrow\quad
 \Sha(E/\mathbf Q)[p]=0
 \quad\Longrightarrow\quad
 \Sha(E/\mathbf Q)[p^\infty]=0.
}\tag{9}
\]
This covers **good ordinary, good supersingular, anomalous and p=97** alike (provided surjectivity holds). It does not depend on admissibility of Kurihara/Heegner prime sets or a p-adic height.

The estimate is genuinely *one-sided*: \(m_p\) may exceed the true Selmer dimension because the ray class group includes characters that fail the local crystalline/Kummer condition at p. It is **NOT** tautologically equivalent to vanishing of Sha. A proof that \(m_p\le3\) for every sufficiently large p would **independently imply cofinite vanishing of Sha[p∞]**, an enormous breakthrough, but **no such uniform multiplicity theorem is established here**. There is also no claim that the bound is computationally small: F is a large number field whose degree grows like p^4.

## 5. Stronger quantitative information without proving vanishing

The dimension bound and even parity also imply:
\[
 m_p\le 2k+1
 \Longrightarrow
 \dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\le2k-2.
\]
For example \(m_p=4\) or 5 permits at most two independent Sha[p] classes; \(m_p=2\) or 3 excludes them completely.

The p-divisible corank of Sha[p∞] is at most \(\dim_{\mathbf F_p}\Sha[p]\), and therefore at most \(m_p-2\). This yields an effective per-p *corank bound* derived from an independently specified finite class group even when Sha[p∞] is not known to be finite.

To prove full **global Sha finiteness**, it would suffice to show (9) holds for all sufficiently large surjective p and handle the finite remaining primes; however this class-field approach by itself does not establish that claim or control the exact complex BSD quotient.

## 6. Relationship to the last Kummer–Chebotarev theorem and to Kurihara/Kim

Our previous [full Kummer–Chebotarev theorem](bsd389_UNIFORM_KUMMER_CHEBOTAREV_TWO_KURIHARA_PRIMES_EXACT_SHA_KERNEL_2026-12-02.md) proved that two auxiliary Kurihara primes can separate the known MW generators, leaving a **kernel exactly Sha[p]**. That is a correct geometric localization statement, but it does not bound the kernel.

**The new input is different**: the finite ray class group \(R_p\) bounds the ENTIRE Selmer space from above, before any choice of auxiliary Kurihara primes. If the independent multiplicity \(m_p\le3\), then parity kills the kernel of the old two-prime map, and the all-good-prime Kurihara/Kim theorem then implies a degree-two nonzero Kurihara number EXISTS (although it need not occur at the particular Chebotarev-designed pair).

This gives a second, non-Euler-system route to a degree-two Kurihara witness. The essential unproved hypothesis has moved to an independently testable arithmetic representation-theoretic invariant \(m_p\), not to a variable explicitly DEFINED in terms of Sha.

**No full BSD theorem is asserted.** The actual class field multiplicities \(m_p\) remain uncomputed/unbounded as p varies; supersingularity creates no formal exception, but the genuinely uniform inequality remains open. The exact complex equality
\[
L''(E,1)/2=\Omega_E\,\operatorname{Reg}(E)\#\Sha(E/\mathbf Q)
\]
is an independent unresolved archimedean comparison.

## Sources
- Local split multiplicative reduction/Tate uniformization: Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, V.
- Sah lemma and Kummer restriction: Serre, *Cohomologie Galoisienne*, inflation–restriction and central scalar argument.
- Local p-adic log/exp conductor: Serre, *Local Fields*, Chapters II and V.
- Global class field theory: Neukirch, *Algebraic Number Theory*, ray class reciprocity.
- p-parity: Dokchitser–Dokchitser (2010), https://annals.math.princeton.edu/2010/172-1/p11
- Cassels–Tate pairing on Sha modulo maximal divisible, odd p: classical Cassels duality.
- Related genuine Kurihara-Selmer theorem: [Castella–Sano and Kim degree-two criterion](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md)

**VERDICT:** (6)–(9) are exact independent class-field-theoretic implications, valid for each surjective good p. The missing global theorem has been explicitly separated: prove \(m_p\le3\) cofinally (or derive a different uniform p-independent bound). That inequality is not established by the current work.
