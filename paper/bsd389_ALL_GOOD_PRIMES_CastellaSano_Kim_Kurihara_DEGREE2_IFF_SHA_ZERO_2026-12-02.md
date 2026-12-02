# BSD 389a1 — an all-good-reduction-primes Kurihara/Kim criterion: degree-2 mod-p nonvanishing iff Sha[p^\infty]=0


> **2026-12-02 CROSS-SYSTEM CHECK (important logical frontier).** Under the *joint* ordinary, split-K=-7, nonanomalous and residual hypotheses of BCGS Corollaries A/C and Kim 1.8, the minimal nonzero Heegner and Kato Kolyvagin orders are EQUAL and both are exactly ONE SMALLER than the minimal Kurihara degree:
> \[
> {\rm ord}(\kappa^{\rm Heeg})={\rm ord}(\kappa^{\rm Kato})
> ={\rm ord}(\widetilde\delta)-1
> =1+\operatorname{corank}_{\mathbb Z_p}\Sha(E/\mathbb Q)[p^\infty].
> \]
> The joint theorem requires ordinary split-p conditions for Heegner, though the Kurihara/Kim theorem in *this file* independently covers good supersingular p. An exact THREE-CASE model check shows the existing published **some-degree** mod-p unit theorem is consistent with: A Sha=0 (Kurihara degree2 unit), B finite Sha=(Z/p)^2 (degree2 coefficient with v_p=2, first mod-p unit at degree4), or C infinite divisible Sha=(Qp/Zp)^2 (degree2 coefficient absent, first unit degree4). Cases B and C have the SAME mod-p Selmer dimension 4 and require the SAME p^6 minimum division-field class-number divisor. Thus neither the local Kummer separation nor the p^6 class-number NECESSITY can, on their own, distinguish finite from infinite p-Sha. Full source audit and independently executed program: [triple Euler-system order bridge and three exact countermodels](bsd389_TRIPLE_EULER_ORDER_BRIDGE_AND_THREE_CASE_SHA_FORMAL_COUNTERMODELS_2026-12-02.md), [Python exact checker](../verification/bsd389_three_case_euler_formal_gate_2026_12_02.py). These are formal consistency models, **not elliptic curves with infinite Sha**. The true uniformly degree-TWO nonvanishing remains OPEN.



> **2026-12-02 independent global KUMMER–CHEBOTAREV theorem.** A new unconditional (assuming residual GL2 surjectivity) construction supplies, for EVERY admissible p including supersingular p, TWO genuine Kurihara primes q1,q2 for which the **known rank-two Mordell–Weil** reductions are an isomorphism onto the two rank-one finite-field local Kummer directions. Each prescribed localization profile has exact prime density 1/p³, and the full *actual Selmer* localization at this pair has kernel canonically isomorphic to \(\Sha(E/\mathbb Q)[p]\), of even dimension. Thus the existence of *MW-nondegenerate* low-degree auxiliary pairs is now PROVED uniformly; what is NOT proved is that their Sha[p] kernels vanish or that their genuine Kurihara scalars are nonzero. Moreover, for a full p-Selmer dimension d, Kummer–Chebotarev can always construct d such rank-one primes giving a semilocal Selmer isomorphism. This isolates the exact missing low-degree cohomological step without circular reasoning. See [the full Kummer–Chebotarev separation theorem and its exact density](bsd389_UNIFORM_KUMMER_CHEBOTAREV_TWO_KURIHARA_PRIMES_EXACT_SHA_KERNEL_2026-12-02.md).


**2 December 2026. Source-verified arithmetic theorem combining Castella–Sano (2026, Thms A/B) and Chan-Ho Kim (Thm 1.8).**
**Proof status:** the conditional equivalences and the *existence of a Kurihara witness at SOME finite degree* are valid, at every good ordinary or supersingular p with surjective mod-p representation. This is a genuine strengthening of the previously ordinary/split-p-only BCGS criteria. **NOT PROVED:** that the first witness has degree 2 (or that a degree-2 witness is mod-p nonzero), hence not proved Sha(E/Q)[p^\infty] is finite/zero uniformly. Global BSD and the exact complex leading-term equality remain open.

## 1. Scope and source-checked hypotheses

Let
\[
  E/\mathbb Q:\ y^2+y=x^3+x^2-2x,
  \quad N=389,\quad \mathrm{rank}\,E(\mathbb Q)=2,
  \quad E(\mathbb Q)_{\rm tors}=0.
\]
It has no CM, conductor N squarefree, **optimal modular degree 40**, Manin constant \(c_\phi=1\), multiplicative type I_1 at 389, and Tamagawa number \(c_{389}=1\).

Fix a rational prime **p≥5, p≠389**, such that the residual Galois representation
\[
  \overline\rho_{E,p}:G_{\mathbb Q}\twoheadrightarrow
     \mathrm{GL}_2(\mathbb F_p)
\]
is surjective. No assumption of p-ordinarity, p-nonanomalous, or splitting p in an imaginary quadratic field is imposed.

Published theorem I, Castella–Sano, *On refined nonvanishing conjectures by Kurihara and Kolyvagin*, arXiv:2601.14504v1, **20 January 2026**, Theorem B and Theorem A / Corollary A:
https://web.math.ucsb.edu/~castella/Kurihara.pdf (printed page 3).
Under surjectivity and p∤c_phi, Theorem B establishes \(\mathcal M_\infty(\delta)=v_p(\mathrm{Tam}_E)\) when p is good ordinary, or good supersingular AND N squarefree. Both cases cover every good p for E (p≥5). Since \(\mathrm{Tam}_E=1\):
\[
\boxed{\partial^{(\infty)}(\widetilde\delta)=0,\qquad
\exists n\ \overline\delta_n\ne0\in\mathbb F_p.}\tag{1}
\]
In particular the Kurihara collection is nonzero at some finite degree.

Published theorem II, Chan-Ho Kim, *The structure of Selmer groups and the Iwasawa main conjecture for elliptic curves*, **Theorem 1.8** (source document dated 12 May 2025, available in the American Journal of Mathematics preprint collection),
https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf (printed page 7).
If p≥5, residual representation surjective, p∤c_phi, and the Kurihara collection is nonzero, then:
\[
\operatorname{corank}_{\mathbb Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbb Q)
 = \operatorname{ord}(\widetilde\delta),\tag{2}
\]
and, for i≥\(\operatorname{ord}(\widetilde\delta)\) with the same parity,
\[
\operatorname{Fitt}_{i,\mathbb Z_p}
     (\operatorname{Sel}_{p^\infty}(E/\mathbb Q)^\vee)
 =
 p^{\,\partial^{(i)}(\widetilde\delta)-\partial^{(\infty)}(\widetilde\delta)}
 \mathbb Z_p.\tag{3}
\]
Theorem 1.8 also determines the length of the finite quotient of the Selmer group:
\[
\operatorname{length}_{\mathbb Z_p}
 \bigl(\operatorname{Sel}_{p^\infty}/\operatorname{Sel}_{p^\infty,\mathrm{div}}\bigr)
 =\partial^{(\operatorname{ord}\widetilde\delta)}(\widetilde\delta)
  -\partial^{(\infty)}(\widetilde\delta).\tag{4}
\]
**Unlike Kim's parts (4)–(6), his parts (1)–(3) do NOT assume Sha-finiteness.** We only invoke (1)–(3) until finite Sha is independently implied by a low-degree witness.

Kurihara auxiliary primes are good \(\ell\nmid Np\) with
\[
\ell\equiv1\pmod p,\qquad a_\ell(E)\equiv\ell+1\equiv2\pmod p.
\]
Do NOT substitute the earlier Heegner level-raising set \((\ell\equiv-1,\ a_\ell\equiv0)\). For a squarefree product n of such primes, \(\omega(n)\) denotes the number of distinct factors and \(\widetilde\delta_n\in\mathbb Z_p/I_n\) is the true modular-symbol Kurihara quantity defined by the papers. \(\overline\delta_n\) is its mod-p image. \(\partial^{(i)}\) is the minimum p-divisibility index among all n with \(\omega(n)=i\).

## 2. THEOREM: guaranteed nonzero witness at some degree, and its exact meaning for Sha

Define
\[
  \rho_p:=\min\{\omega(n):\widetilde\delta_n\ne0\}.
\]
It is finite by Castella–Sano (1); **NO bound on the number of prime factors** is supplied by (1).

The Kummer exact sequence, without assuming Sha finite, is
\[
0\to E(\mathbb Q)\otimes\mathbb Q_p/\mathbb Z_p
\to\operatorname{Sel}_{p^\infty}(E/\mathbb Q)
\to\Sha(E/\mathbb Q)[p^\infty]\to0.
\]
Since E has proven rank 2, the divisible corank \(t_p\ge0\) of the p-primary Sha gives
\[
 \operatorname{corank}\Sel_{p^\infty}=2+t_p.
\]
Using Kim (2) we obtain an **unconditional equality for every p in scope**:
\[
\boxed{\rho_p=2+t_p.}\tag{5}
\]
The unconditional Dokchitser–Dokchitser p-parity theorem forces the Selmer corank to be even because w(E)=+1. Therefore \(t_p\) is even and
\[
\boxed{\rho_p\in\{2,4,6,8,\ldots\}.}\tag{6}
\]
This distinction is fundamental: the published nonvanishing at SOME \(\rho_p\) does not exclude \(\rho_p=4,6,\ldots\); in these cases Sha[p^\infty] is infinite.

Since the p-primary Sha is a cofinitely generated p-primary torsion group, it is finite iff \(t_p=0\). Thus (5) gives the **EXACT true criterion**
\[
\boxed{
\Sha(E/\mathbb Q)[p^\infty]\text{ finite}
\ \Longleftrightarrow\
\rho_p=2
\ \Longleftrightarrow\
\exists n:\omega(n)=2,\ \widetilde\delta_n\ne0.
}\tag{7}
\]
The witness in (7) may have positive p-valuation; nonzero in its finite quotient is not the same as nonzero modulo p.

## 3. STRONGER THEOREM: a DEGREE-TWO MOD-p unit is equivalent to Sha[p^\infty]=0

Let
\[
 X_p:=\operatorname{Sel}_{p^\infty}(E/\mathbb Q)^\vee.
\]
The Kummer sequence splits after duality as a \(\mathbb Z_p\)-module:
\[
 X_p\simeq\mathbb Z_p^2\oplus\Sha(E/\mathbb Q)[p^\infty]^\vee.
\]
In particular,
\[
\operatorname{Fitt}_{2,\mathbb Z_p}(X_p)
=\operatorname{Fitt}_{0,\mathbb Z_p}(\Sha[p^\infty]^\vee),
\]
and it is the unit ideal **iff** Sha[p^\infty]=0 (this includes the case of a potential divisible part: a positive-rank dual has Fitt0=0).

If \(\overline\delta_n\ne0\) with \(\omega(n)=2\), then \(\rho_p\le2\). By (5), \(\rho_p\ge2\), so \(\rho_p=2\). The mod-p unit implies \(\partial^{(2)}(\widetilde\delta)=0\), while Castella–Sano supplies \(\partial^\infty=0\). Kim (3) at i=2 yields
\[
  \operatorname{Fitt}_2(X_p)
  =p^{\,0-0}\mathbb Z_p=\mathbb Z_p,
\]
hence Sha[p^\infty]=0.

Conversely, if Sha[p^\infty]=0, then r_p=2 and \(\rho_p=2\). Kummer gives \(\operatorname{Fitt}_2(X_p)=\mathbb Z_p\). Kim (3) and \(\partial^\infty=0\) force \(\partial^{(2)}=0\). By definition of the integer-valued minimum, some degree-two \(\widetilde\delta_n\) has valuation zero, i.e. \(\overline\delta_n\ne0\).

Therefore for **EVERY good p≥5 with surjective residual representation**, ORDINARY OR SUPERSINGULAR, the following equivalence is rigorously proven:
\[
\boxed{
 \Sha(E/\mathbb Q)[p^\infty]=0
 \ \Longleftrightarrow\
 \exists n:\omega(n)=2,\quad \overline\delta_n\ne0\in\mathbb F_p.
}\tag{8}
\]

No pre-existing finiteness hypothesis on Sha was used. This is the strongest direct **local arithmetic certification gate** now available in the project.

## 4. A quantitative rank-two conclusion if a degree-two class is merely NONZERO

If \(\rho_p=2\) but \(\partial^{(2)}>0\), then Sha[p^\infty] is **finite and possibly nontrivial**. From Kim (4), since its p-divisible corank is zero, the finite quotient of Selmer is exactly Sha[p^\infty] (up to canonical finite-group identification):
\[
\boxed{
v_p(\#\Sha(E/\mathbb Q)[p^\infty])
=\partial^{(2)}(\widetilde\delta)-\partial^\infty(\widetilde\delta)
=\partial^{(2)}(\widetilde\delta).
}\tag{9}
\]
The remaining \(\partial^{(4)},\partial^{(6)},\ldots\) determine the individual paired invariant factors through Kim's formula. This is an exact refinement: the arithmetic size of a finite p-primary Sha is encoded by actual modular symbols, without assuming strong BSD.

Equation (9) is conditional on \(\rho_p=2\), not a globally proved upper bound for Sha.

## 5. True *cofinite* theorem applicability, including infinitely many supersingular primes

E is non-CM because \(j(E)=112^3/389\notin\mathbb Z\). Serre's open-image theorem says \(\overline\rho_{E,p}\) is surjective for all sufficiently large rational primes p. Also N=389 is fixed, so good reduction excludes only p=389 (p≥5).

For all but finitely many p, BOTH Castella–Sano Theorem B and Kim Theorem 1.8 apply. **This includes the infinitely many supersingular p established by Elkies, and any anomalous ordinary p (no non-anomalous condition is imposed by these two theorems).**

Hence the previous *infinite exceptional FAMILY* for ordinary-only Heegner/Kato criteria is CLOSED at the level of applicability of a **nonzero Kurihara package / full Kurihara-Selmer structure theorem**. It is NOT closed at the level of showing a LOW-DEGREE witness:
\[
 \exists n:\overline\delta_n\ne0\quad\text{(THEOREM)}
 \qquad\not\Rightarrow\qquad
 \exists n:\omega(n)=2,\ \overline\delta_n\ne0\quad\text{(OPEN)}.
\]

For each such p, the identity conjugacy class in GL2(Fp) and Chebotarev guarantee infinitely many eligible Kato/Kurihara auxiliary primes \(\ell\) (density \(1/[(p^2-1)(p^2-p)]\)); this gives **admissible squarefree conductors**, not mod-p nonzero classes at low degree.

**Critical uniformity obstruction:** one FIXED integer n=q1q2 cannot serve as a degree-2 Kurihara witness for all sufficiently large p, because admissibility \(\ell_i\equiv1\bmod p\) implies p divides both fixed integers \(q_i-1\). Consequently any successful global proof must permit auxiliary conductors to **vary with p** while proving a genuinely p-independent low-degree primitivity result. The old idea that a single nonzero integer made from a fixed Kurihara modulus solves all p fails even at the indexing level.

## 6. EXACT global BSD proof obligation, not yet achieved

A sufficient theorem to prove **cofinite vanishing of the p-primary Sha** would be:

> For E=389a1, for every sufficiently large rational prime p, there exist TWO p-Kurihara-admissible auxiliary primes q1,q2 such that the genuine modular-symbol quantity \(\overline\delta_{q_1q_2}\ne0\in\mathbb F_p\).

By the **already proved** equivalence (8) this would give \(\Sha(E/\mathbb Q)[p^\infty]=0\) for all sufficiently large p. If the remaining finite exceptional p-primary groups are independently controlled, **global Sha finiteness would follow**. But neither Castella–Sano nor Kim proves the quoted uniformly degree-two hypothesis, and we must not smuggle it into Theorem B.

Even if this arithmetic goal were proved, the **exact archimedean BSD coefficient equality**
\[
\frac{L''(E,1)}2
=\Omega_E\,\operatorname{Reg}(E)\cdot\#\Sha(E/\mathbb Q)
\]
would remain a separate transcendental/motivic comparison. Our existing exact interval showing the ratio \(\Xi_E\) very near 1 is not an exact identity.

**Conclusion:** A major theoretical scope obstacle (supersingular primes excluded from older ordinary-only criteria) is removed using ACTUAL published theorems; an all-good-prime exact modular-symbol/Selmer equivalence is established without Sha assumptions. The low-degree nonvanishing and exact complex BSD equality remain UNSOLVED.

## Original sources
- Castella–Sano, 20 Jan 2026, printed page 3 (Theorem A, Corollary A, Theorem B): https://web.math.ucsb.edu/~castella/Kurihara.pdf ; arXiv:2601.14504.
- Chan-Ho Kim, 12 May 2025 paper, printed page 7 (Theorem 1.8): https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf .
- Earlier prime-split Heegner and ordinary direct Kato reductions:
  [Heegner K=-7 two-factor criterion](bsd389_Kminus7_TWO_KOLYVAGIN_FACTOR_finite_pSha_criterion_BCGS_2026-12-02.md);
  [ordinary direct Kato one-factor criterion](bsd389_CYCLOTOMIC_KATO_fine_Selmer_corank_ONE_FACTOR_Fitt3_density_ONE_2026-12-02.md).
- Previous exact rank-two Kummer Fitting identity:
  [bsd389_unconditional_rank2_kummer_fitt2_identity_2026-10-30.md](bsd389_unconditional_rank2_kummer_fitt2_identity_2026-10-30.md).
- Earlier global diagonal Fitting obstruction:
  [bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md).

**Final audit label:** C2_KURIHARA_MODP_ITEQ_SHA_ZERO_ALL_GOOD_SURJECTIVE_PASS (logical theorem only; no claim that its left-hand side is satisfied for every p).
