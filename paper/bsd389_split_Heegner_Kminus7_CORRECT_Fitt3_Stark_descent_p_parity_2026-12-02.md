# BSD 389a1 — the *correct* Stark target over Heegner-split K is Fitt_3, not Fitt_2 (uniform odd-prime theorem)

**Date 2026-12-02. Rigorous theorem combining a previously certified rank-one twist, a classical p-parity theorem, and the published 2026 Selmer-determinant/Stark comparison.**
**Status: fixes the rank-index obstruction and gives an exact Stark-coordinate criterion under explicit hypotheses; it does NOT prove the required unit condition for all p, Sha finiteness, or the complex BSD identity.**

## 1. Concrete Heegner-split field with proved rank-one twist

Let \(E:y^2+y=x^3+x^2-2x\), conductor 389, rank \(E(\mathbb Q)=2\).
Take the imaginary quadratic field
\[
K=\mathbb Q(\sqrt{-7}),\qquad F=E^{(-7)}.
\]

Since \(389\bmod 7=4\) is a quadratic residue, 389 splits in K, so K is **Heegner-admissible** for the *classical* modular curve \(X_0(389)\).

The existing independently executed rational certificate
[verification/bsd389_twist_minus7_exact_rank1.py](../verification/bsd389_twist_minus7_exact_rank1.py)
proves, with exact finite-data bounds,
\[
4<L'(F,1)<5,\qquad w(F)=-1.
\]
By the classical analytic-rank-one Gross–Zagier–Kolyvagin theorem:
\[
\boxed{\operatorname{rank}F(\mathbb Q)=1,\quad \#\Sha(F/\mathbb Q)<\infty.}\tag{1}
\]
Therefore the standard quadratic-isogeny decomposition over Q (degree four, hence invertible on odd-primary cohomology) yields
\[
\boxed{\operatorname{rank}E(K)=3,}\tag{2}
\]
and, for every **odd prime** \(p\),
\[
\boxed{
\operatorname{Sel}_{p^\infty}(E/K)
\simeq\operatorname{Sel}_{p^\infty}(E/\mathbb Q)
\oplus\operatorname{Sel}_{p^\infty}(F/\mathbb Q)
}\tag{3}
\]
and the analogous decomposition of Sha, with no assumption that \(\Sha(E/\mathbb Q)\) be finite.

These are global, source-independent consequences of the rank-one certificate and standard arithmetic.

## 2. THEOREM: Fitt_2 over this K is *identically zero*, and Fitt_3 descends exactly

Write
\[
X_{p,K}=\operatorname{Sel}_{p^\infty}(E/K)^\vee,\quad
X_{p,E}=\operatorname{Sel}_{p^\infty}(E/\mathbb Q)^\vee,\quad
X_{p,F}=\operatorname{Sel}_{p^\infty}(F/\mathbb Q)^\vee .
\]
Let \(A_{p,E}=\Sha(E/\mathbb Q)[p^\infty]\) and
\(A_{p,F}=\Sha(F/\mathbb Q)[p^\infty]\).

By Kummer and split Pontryagin duality, (1)–(3) give exact *noncanonical* module decompositions
\[
X_{p,E}\simeq\mathbb Z_p^2\oplus A_{p,E}^\vee,\quad
X_{p,F}\simeq\mathbb Z_p\oplus A_{p,F}^\vee,
\]
hence
\[
\boxed{X_{p,K}\simeq\mathbb Z_p^3\oplus A_{p,E}^\vee\oplus A_{p,F}^\vee.}\tag{4}
\]

**Theorem 2.1 (correct Fitting INDEX and exact descent).** For every odd p:
\[
\boxed{\operatorname{Fitt}_{2,\mathbb Z_p}(X_{p,K})=(0),}\tag{5}
\]
and
\[
\boxed{
\operatorname{Fitt}_{3,\mathbb Z_p}(X_{p,K})
=
\operatorname{Fitt}_{2,\mathbb Z_p}(X_{p,E})
\cdot\bigl(\#A_{p,F}\bigr)\mathbb Z_p.
}\tag{6}
\]
**Proof:** a module with a free direct summand \(\mathbb Z_p^3\) has all Fitting ideals of index <3 equal to zero. The free-direct-summand identity gives
\[
\operatorname{Fitt}_3(X_{p,K})
=\operatorname{Fitt}_0(A_{p,E}^\vee\oplus A_{p,F}^\vee)
=\operatorname{Fitt}_0(A_{p,E}^\vee)\operatorname{Fitt}_0(A_{p,F}^\vee).
\]
Since \(A_{p,F}\) is finite by (1), its Fitt_0 ideal is \((\#A_{p,F})\). The other factor is \(\operatorname{Fitt}_2(X_{p,E})\). This remains valid if \(A_{p,E}\) has a divisible part (then both relevant Fitting ideals are zero). QED.

**Corollary 2.2.** For all odd p not dividing the already finite integer \(\#\Sha(F/\mathbb Q)\),
\[
\boxed{
\operatorname{Fitt}_3(X_{p,K})=
\operatorname{Fitt}_2(X_{p,E})
}
\tag{7}
\]
and the common ideal is the unit ideal if and only if \(\Sha(E/\mathbb Q)[p^\infty]=0\).

This **closes the odd-prime index/auxiliary-twist descent problem** for K=-7 without assuming \(\Sha(E)\) finite. It also proves any attempt to demand a *unit* Fitt_2 on a Heegner-split field with rank at least three is mathematically impossible.

## 3. Stronger UNIFORM reason: the p-parity theorem already forces corank >=3 for every Heegner-split K

Let \(K'=\mathbb Q(\sqrt D)\) be ANY imaginary quadratic field with fundamental discriminant \(D<0\), coprime to 389, where 389 splits. Then the twist \(F'=E^D\) has root number -1.

Tim and Vladimir Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), Theorem 1.4, proves for every elliptic curve over Q and EVERY prime p:
\[
(-1)^{\operatorname{corank}_{\mathbb Z_p}\operatorname{Sel}_{p^\infty}(F'/\mathbb Q)}
=w(F')=-1.
\]
Thus the twist Selmer corank is odd and \(\ge1\), *without assuming Sha finiteness or Mordell–Weil rank positivity of the twist*. Because \(E(\mathbb Q)\) already has rank 2 and for odd p quadratic Selmer decomposes,
\[
\boxed{\operatorname{corank}_{\mathbb Z_p}\operatorname{Sel}_{p^\infty}(E/K')\ge3,\quad
\operatorname{Fitt}_{2,\mathbb Z_p}(X_{p,K'})=0}
\tag{8}
\]
for ALL odd p and ALL Heegner-admissible K'.

This is a nonlocal, all-prime structural obstruction based on an unconditional published theorem. It does NOT rely on \(L'(E^D,1)\ne0\) for the general K'.

## 4. Correct *finite-level* Stark criterion for K=-7 (when Theorem 3.12 applies)

Macias Castillo–Sano (arXiv:2603.23978v1, March 2026), Theorems 3.9 and 3.12, constructs under their Hypothesis 3.6 a **canonical Heegner determinant basis and Stark system** \(\epsilon^{\rm Hg}_{n,m}\) and proves:
\[
\operatorname{Fitt}^{i}_{\mathbb Z/p^{n}[\Gamma_m]}(
\operatorname{Sel}_{p^{n}}(E/K_m)^\vee)=I_i(\epsilon^{\rm Hg}_{n,m}).
\]
For \(K=\mathbb Q(\sqrt{-7})\), take \(m=0\) and \(n=1\); the coefficient ring is just \(\mathbb F_p\).

Fix an odd **good ordinary** p>=5, unramified in K, and assume each part of Hypothesis 3.6 is verified (surjective \(G_K\)-representation, vanishing of local p-torsion above 389, squarefree conductor, and non-anomalous at p). Under these hypotheses E(K)[p]=0 follows from surjective residual action.

Then Kummer gives
\[
0\to E(K)/pE(K)\to\operatorname{Sel}_p(E/K)\to\Sha(E/K)[p]\to0.
\]
Since the MW rank over K is exactly 3 and E(K)[p]=0:
\[
\dim_{\mathbb F_p}\operatorname{Sel}_p(E/K)=3+\dim_{\mathbb F_p}\Sha(E/K)[p].
\]
For an \(\mathbb F_p\)-vector space V of dimension d>=3, \(\operatorname{Fitt}_3(V^\vee)=\mathbb F_p\) exactly when d=3, and is the zero ideal when d>3.

Therefore the published Theorem 3.12 yields the EXACT equivalence
\[
\boxed{
I_3(\epsilon^{\rm Hg}_{1,0})=\mathbb F_p
\iff \Sha(E/K)[p]=0.
}\tag{9}
\]
Odd quadratic Sha decomposition says
\[
\Sha(E/K)[p]\simeq\Sha(E/\mathbb Q)[p]\oplus\Sha(F/\mathbb Q)[p].
\]
For any odd p not dividing the **finite** number \(\#\Sha(F/\mathbb Q)\), equation (9) becomes
\[
\boxed{
I_3(\epsilon^{\rm Hg}_{1,0})=\mathbb F_p
\iff \Sha(E/\mathbb Q)[p^\infty]=0.
}\tag{10}
\]

This is an exact, *correctly ranked*, prime-local criterion involving an **existing true integral Heegner-Stark system**, NOT a speculative rank-two zeta element. The equivalence does not assume finiteness of Sha(E) and its proof does not misuse an ordinary Heegner trace point.

**Important boundary:** (10) still does NOT prove the left-hand unit ideal for all or almost all p. Theorem 3.12 is an equality between *actual* Stark-component and Selmer ideals; it does not assert those ideals are the unit ideal. For p dividing Sha(F), the twist component also has to be accounted for. The extension K=-7 cannot treat supersingular or anomalous p via this particular 2026 theorem without new hypotheses. No all-prime uniform rational descent and no complex archimedean leading-term comparison has been established.

## 5. Genuinely decisive next theorem obligation

The old strategy "make the rank-2 Fitting coordinate of a Heegner field a unit" has been **disproved** by (8), rather than merely left unproven.

The corrected, *source-grounded* arithmetic research target is:

- For K=-7, prove that the *third* Heegner-Stark coordinate \(\epsilon^{Hg}_{1,0}\) has \(I_3=\mathbb F_p\) for all but finitely many admissible p **by a single global argument**, and handle the finite remaining primes (or bypass p altogether with a rational integral determinant).
- For a global complex BSD proof, still prove the archimedean identity matching its arithmetic determinant with \(L''(E,1)/2\); the existing exact real period/regulator/Mellin numerical enclosures are not a substitute.

The independence of the *rank-index correction* from BSD is exact. The missing uniform-unit theorem is a genuinely new problem and should not be claimed from BKS/Castella–Sano/Macias Castillo–Sano.

### Sources
- Previously executed exact twist rank-one certificate: [bsd389_twist_minus7_exact_rank1.py](../verification/bsd389_twist_minus7_exact_rank1.py).
- [Dokchitser–Dokchitser, Annals 2010, Theorem 1.4, all-prime p-Selmer parity](https://annals.math.princeton.edu/2010/172-1/p11).
- [Macias Castillo–Sano, Theorems 3.9 and 3.12, Hypothesis 3.6 (2026)](https://arxiv.org/html/2603.23978).
- [2026 new Heegner-Iwasawa generic nonvanishing and (p,T) primitivity audit](bsd389_Heegner_Iwasawa_nonvanishing_vertical_horizontal_primitivity_gap_2026-12-02.md).
- [Prior rank-two Fitting identity over Q](bsd389_unconditional_rank2_kummer_fitt2_identity_2026-10-30.md).
- [Prior integral rational support criterion](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md).
