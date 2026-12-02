# BSD 389a1 — exact triple Euler-system order bridge and the three-model obstruction to a claimed global Sha proof

**2026-12-02. Rigorous theorem combining published BCGS/Kim/Castella–Sano and a finite-checkable algebraic logical countermodel.** The **new useful theorem** equates the minimal orders of three separate arithmetic derived systems (under their joint hypotheses). The **countermodels** establish that the currently proved existence, integrality, Cassels–Tate parity, Fitting structure, Galois-local MW separation, and class-field lower bounds DO NOT logically force any prime-uniform vanishing of Sha without another input. They are FORMAL arithmetic-module models, **not** examples of elliptic curves with infinite Sha. Neither Sha finiteness nor strong BSD for 389a1 is proved by this work.

## 1. Source-verified simultaneous specialization of THREE Euler-system families

Let \(E:y^2+y=x^3+x^2-2x\) with conductor 389, rank 2, trivial rational torsion, and let \(K=\mathbb Q(\sqrt{-7})\), \(F=E^{(-7)}\). The exact-rational source certificate gives \(4<L'(F,1)<5\), and Gross–Zagier–Kolyvagin gives \(\mathrm{rank}\, F(\mathbb Q)=1\) with finite \(\Sha(F/\mathbb Q)\). Fix any p>=5 simultaneously satisfying:
- p good ordinary, p split in K, \(\bar\rho_{E,p}\) surjective, \(E(\mathbb Q_p)[p]=0\), and all other stated hypotheses of BCGS Theorems A, C;
- p∤Manin constant (which is 1 for the optimal parametrization) and the residual/Iwasawa hypotheses of Kim 1.8;
- these hypotheses are known to hold for a density-positive set; we do not claim all p or p supersingular for the simultaneous Heegner–Kato bridge.

Define
\[
 t_p:=\operatorname{corank}_{\mathbb Z_p}\Sha(E/\mathbb Q)[p^\infty].
\]
Since \(E(\mathbb Q)\) has rank 2, Kummer gives \(\operatorname{corank}\Sel_{p^\infty}(E/\mathbb Q)=2+t_p\).
For odd p, quadratic descent over K gives \(\operatorname{corank}\Sel_{p^\infty}(E/K)^+=2+t_p\), \(\operatorname{corank}\Sel_{p^\infty}(E/K)^-=1\).

BCGS, *Non-vanishing of Kolyvagin systems and Iwasawa theory*, arXiv:2312.09301v2, Corollary A:
\[
 {\rm ord}(\kappa^{\rm Heeg})=\max\{2+t_p,1\}-1=1+t_p.
\]
BCGS Corollary C:
\[
 {\rm ord}(\kappa^{\rm Kato})
 =\operatorname{corank}H^1_{\rm str}(\mathbb Q,E[p^\infty])
 = 1+t_p.
\]
The second equality uses rank 2 and the fact the p-local Kummer image of a NON-TORSION rational point has corank 1; the full local Kummer group has corank exactly 1 over Qp.

Castella–Sano (Jan 20 2026), Theorem B establishes \(\partial^\infty(\widetilde\delta)=0\) for p ordinary, and even for p supersingular if N is squarefree; Kim, Theorem 1.8(1), gives \({\rm ord}(\widetilde\delta)=\operatorname{corank}\Sel_{p^\infty}(E/\mathbb Q)=2+t_p\).

Hence the exact **TRIPLE-ORDER BRIDGE**
\[
\boxed{
 {\rm ord}(\kappa^{\rm Heeg})
 ={\rm ord}(\kappa^{\rm Kato})
 ={\rm ord}(\widetilde\delta)-1
 =1+t_p.
}\tag{1}
\]
This is an equality of *minimum conductor-degree indices*, **NOT** a map from Heegner classes to Kato classes. Its independence from a direct reciprocity map is useful: a low-order nonvanishing proof in any system, under joint hypotheses, would force the same p-Sha CORANK conclusion in all.

By p-parity, \(t_p\in2\mathbb Z_{\ge0}\). In particular \({\rm ord}(\kappa^{Heeg})={\rm ord}(\kappa^{Kato})\) is odd, and \({\rm ord}(\widetilde\delta)\) is even.

## 2. Three exact formal scenarios consistent with EVERY currently proven order and structure formula

Write \(X_p=\Sel_{p^\infty}(E/\mathbb Q)^\vee\) and use only the module identity \(X_p\simeq\mathbb Z_p^2\oplus\Sha[p^\infty]^\vee\). We distinguish:

**Scenario A: zero Sha.**
\[
 \Sha[p^\infty]=0,\quad X_p=\mathbb Z_p^2,\quad
 \dim\Sel_p=2,\quad {\rm corank}\Sel_{p^\infty}=2.
\]
Kurihara: \({\rm ord}\widetilde\delta=2\), \(\partial^{(2)}=0=\partial^{(4)}=\partial^\infty\), so Fitt2(X)=Fitt4(X)=Zp; Heegner and Kato orders both 1.
The local MW two-prime map is an isomorphism on the entire Sel_p.

**Scenario B: finite, NONZERO Sha.**
\[
 \Sha[p^\infty]=(\mathbb Z/p\mathbb Z)^2,\quad
 X_p=\mathbb Z_p^2\oplus(\mathbb Z/p)^2,\quad
 \dim\Sel_p=4,\quad {\rm corank}\Sel_{p^\infty}=2.
\]
The finite pair has the standard perfect alternating Cassels–Tate pairing. Kurihara:
\({\rm ord}\widetilde\delta=2\), \(\partial^{(2)}=2\), \(\partial^{(4)}=0=\partial^\infty\). Kim's formula gives \(\mathrm{Fitt}_2(X)=(p^2)\), \(\mathrm{Fitt}_3(X)=(p)\), \(\mathrm{Fitt}_4(X)=\mathbb Z_p\); Heegner and Kato orders both 1.
A degree-two Kurihara number can be NONZERO modulo p^3 while zero modulo p; the first mod-p *unit* Kurihara witness can occur at DEGREE FOUR, even though \(\Sha[p^\infty]\) is FINITE.
The two-prime localization is still an isomorphism on MW and has a 2-dimensional kernel on full Sel_p.

**Scenario C: infinite DIVISIBLE Sha.**
\[
 \Sha[p^\infty]=(\mathbb Q_p/\mathbb Z_p)^2,\quad
 X_p=\mathbb Z_p^4,\quad
 \dim\Sel_p=4,\quad {\rm corank}\Sel_{p^\infty}=4.
\]
The maximal-divisible subgroup is the whole Sha, so the Cassels–Tate pairing on the quotient modulo divisible is vacuously perfect, and p-parity is even. Kurihara:
\({\rm ord}\widetilde\delta=4\), \(\partial^{(2)}=\infty\), \(\partial^{(4)}=0=\partial^\infty\). Thus \(\mathrm{Fitt}_2(X)=\mathrm{Fitt}_3(X)=0\), \(\mathrm{Fitt}_4(X)=\mathbb Z_p\); Heegner and Kato orders both 3.
Here *no degree-two Kurihara derivative* exists, but an INTEGRAL MOD-p UNIT witness does appear at degree 4, precisely as Castella–Sano Theorem B guarantees at *some degree*. The two-prime MW localizations still exist and have kernel dimension 2.

These three scenarios are exact module-theoretic and Galois-pattern constructions; they DO NOT claim realizability as three different elliptic curves. The parameters for \(\partial^{(i)}\) are abstract choices consistent with Kim's Fitting/length formulas, not computed modular-symbol quantities for 389a1.

## 3. Formal class-group compatibility with both NONZERO models

Fix an abstract simple \(G=\mathrm{GL}_2(\mathbb F_p)\) standard module \(V=\mathbb F_p^2\), and let \(D:=V^3\) represent a possible unramified p-class-group semisimple quotient over \(F_p=\mathbb Q(E[p])\). Then
\[
 \dim_{\mathbb F_p}\operatorname{Hom}_{\mathbb F_p[G]}(D,V)=3.
\]
Choose a four-dimensional Sel_p space with basis \((P_1,P_2,S_1,S_2)\), let its p-local map to Fp send P1 to 1 and all other basis elements to 0; its p-strict kernel is 3-dimensional and embeds in \(\operatorname{Hom}_G(D,V)\). Choose two distinct unipotent-Frobenius auxiliary local maps sending \((P_1,P_2,S_1,S_2)\) to \((P_1,P_2)\) in Fp²: their kernel is the span of S1,S2.

This SAME finite-level local and class-group pattern is consistent with BOTH scenarios B and C:
\[
 \dim_{\mathbb F_p}\Sha[p]=2,\quad
 \dim\operatorname{Sel}_p=4,\quad
 \dim\ker\lambda_{q_1,q_2}=2,\quad
 \mathrm{Cl}(F_p)/p\twoheadrightarrow V^3,\quad p^6\mid h(F_p).
\]
Thus **neither two-prime MW separation nor the necessary class-number divisibility p^6 can distinguish finite Sha from a divisible corank-two Sha**. They require a genuinely new bound on the strict Selmer or a higher-order arithmetic class, not more rearrangements of the current rank-two Kummer data.

For A the analogous minimal class-group quotient is V, consistent with \(p^2\mid h(F_p)\). The explicit *real* p-division fields constructed in the preceding note supply this mandatory first V when applied to the true E; the extra two copies in B/C here are merely hypothetical formal class-group quotients.

## 4. A separate global-support countermodel even if EVERY p-primary Sha is finite

For infinitely many distinct good p let \(A_p=(\mathbb Z/p\mathbb Z)^2\) (scenario B), and for all remaining primes let \(A_p=0\) (scenario A). Then EACH \(A_p\) is finite, all p-parity and alternating-pairing properties hold, and the published formula at each p has Kurihara *order exactly two* and Heegner/Kato *order exactly one*; yet
\[
\boxed{\bigoplus_p A_p\text{ is INFINITE}.}
\]
Therefore even a **uniform proof that every p-primary Sha is FINITE** via the order-two (not mod-p unit) criterion would not by itself prove global Sha finiteness. One needs **cofinite VANISHING** (or a fixed global annihilator), not merely separate finite-component bounds.

This is a LOGICAL countermodel of the known theorem statements, not an actual elliptic curve whose Sha has this behavior.

## 5. The proof target with no hidden circularity

The formal distinctions now show EXACTLY what WOULD finish the odd-prime support problem:

**A.** Show for all sufficiently large surjective good p a **MOD-p UNIT** Kurihara symbol at *degree TWO*. Published Castella–Sano Theorem B provides a mod-p unit witness at SOME (possibly degree-four or higher) degree. Kim 1.8 then forces full \(\Sha[p^\infty]=0\) only in the degree-two case.

**B.** Equivalently a SHA-INDEPENDENT upper bound on the genuine p-Selmer dimension of 2 (or on its class-group realization). The preceding ordinary class-field necessary condition \(p^6\mid h(F_p)\) if Sha[p] nonzero gives a possible noncircular route, but an upper bound excluding p^6 for all sufficiently large p is not known and must be proved.

**C.** An exact archimedean motivic regulator/leading-term equality, which cannot be inferred merely from knowing the p-Sha vanishing at every p or from a numerical ratio \(\Xi_E\sim1\).

**None of A/B/C is proved by this note.** Equations (1) and the three-way complete logical audit are the proved new synthesis. No step assumes Sha finite in order to derive it.

## Primary sources and internal dependencies

- BCGS revised Jan 18 2026 arXiv:2312.09301v2, Theorem A/Corollary A, Theorem C/Corollary C: https://arxiv.org/html/2312.09301v2
- Castella–Sano 20 Jan 2026, Theorem B, good ordinary & squarefree supersingular cases: https://arxiv.org/html/2601.14504
- Chan-Ho Kim 12 May 2025, Theorem 1.8 (printed p7), available author preprint: https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf
- Previous [all-good-p Kurihara/Selmer degree-two criterion](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md).
- Previous [genuine K=-7 two-factor Heegner criterion](bsd389_Kminus7_TWO_KOLYVAGIN_FACTOR_finite_pSha_criterion_BCGS_2026-12-02.md).
- Previous [direct ordinary Kato one-prime criterion](bsd389_CYCLOTOMIC_KATO_fine_Selmer_corank_ONE_FACTOR_Fitt3_density_ONE_2026-12-02.md).
- Previous [p² unramified MW classfield and p⁶ necessary class-number](bsd389_EXPLICIT_everywhere_unramified_p2_Kummer_classfield_and_SHA_excess_p6_obstruction_2026-12-02.md).

**FINAL AUDIT STATUS:** TRUE mathematical bridge; SHARP formal non-implication; NO Sha finiteness or strong BSD proof.
