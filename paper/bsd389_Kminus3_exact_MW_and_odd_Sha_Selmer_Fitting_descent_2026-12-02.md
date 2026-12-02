# BSD 389a1 — exact MW non-growth over Q(sqrt(-3)) and all-odd-prime Sha/Fitting descent

**2026-12-02. STATUS: Unconditional given previously certified nonvanishing of the -3 twist, standard analytic-rank-zero theorem and known rank-two status of E; no BSD rank-two conclusion.** 
**This is a prime-uniform theorem, not a series of independent p-Sha tests.**

## The objects and already established input

Let
\[
E/\mathbf Q:\ y^2+y=x^3+x^2-2x,\quad N=389,\quad
K=\mathbf Q(\sqrt{-3}),\quad F=E^{(-3)}.
\]

The repository's independent exact-rational interval certificate
[twist nonvanishing](bsd389_twist_minus3_rational_nonvanishing_scope_2026-12-01.md)
establishes
\[
9/2<L(F,1)<23/5.
\]
By the standard rank-zero Gross–Zagier/Kolyvagin/Kato modular elliptic-curve results,
\[
\operatorname{rank}F(\mathbf Q)=0,\qquad\Sha(F/\mathbf Q)\text{ finite}.
\]
The curve E has rank 2 and its analytic order of vanishing at s=1 is exactly 2.

## Theorem A: full equality E(K)=E(Q), not just equality of ranks

The rational primes 7 and 19 split in K because both are 1 modulo 3.
They are good primes for E because its conductor is 389.

The exact finite-field counts (verified by brute-force integer arithmetic) are
\[
\#E(\mathbf F_7)=13,\qquad\#E(\mathbf F_{19})=15.
\]
An independently runnable 20-line proof checker is in
[verification/bsd389_Kminus3_split7_19_MW_torsion_gate.py](../verification/bsd389_Kminus3_split7_19_MW_torsion_gate.py).
The script prints the point-count vectors by x as a transparent independent witness.

**Lemma.** E(K) has no nonzero torsion. For a hypothetical point of prime order q, prime-to-residue-characteristic torsion injects into the group of reduction at a good prime of K. If q is different from 7 and 19, then q must divide both 13 and 15, contradiction. If q=7, reduction at 19 excludes it since 7 does not divide 15. If q=19, reduction at 7 excludes it since 19 does not divide 13. This covers all q.

**Theorem A.** \(\boxed{E(K)=E(\mathbf Q).}\)

**Proof.** Denote the nontrivial element of Gal(K/Q) by \(\sigma\).
For any P in E(K), set \(Q=\sigma P-P\). Then
\[
\sigma Q=P-\sigma P=-Q.
\]
The anti-invariant group \(E(K)^{-}:=\{Q:\sigma Q=-Q\}\) is identified with \(F(\mathbf Q)\) via the quadratic-twist isomorphism over K. Since \(\operatorname{rank}F(\mathbf Q)=0\), Q is torsion. The lemma gives Q=0. Thus \(\sigma P=P\), so P belongs to E(Q). The other inclusion is immediate. QED.

**Exact consequence:** because the Néron–Tate absolute canonical height on rational points does not change under extension of the base field,
\[
\boxed{\operatorname{Reg}(E/K)=\operatorname{Reg}(E/\mathbf Q)}
\]
for the same rank-two MW basis and *absolute* height convention. There is NO auxiliary MW index, not even a 2-power. The period product over K is a **different** invariant and is not declared equal to \(\Omega_E\).

This is a new exact consequence in the project's audit; it depends on an established rank-zero theorem and the previously recorded independent L-nonvanishing certificate, not on BSD for E.

## Theorem B: complete odd-p decomposition of Sha and Selmer

Let \(p\) be any odd rational prime, including \(p=3\) and \(p=389\).
Then there are (choice-dependent but canonical up to the conventional twist isomorphism) isomorphisms of abelian p-primary groups
\[
\boxed{
\Sha(E/K)[p^\infty]\simeq
\Sha(E/\mathbf Q)[p^\infty]\oplus
\Sha(F/\mathbf Q)[p^\infty].
}\tag{B1}
\]
And likewise for p-infinity Selmer groups,
\[
\boxed{
\operatorname{Sel}_{p^\infty}(E/K)\simeq
\operatorname{Sel}_{p^\infty}(E/\mathbf Q)\oplus
\operatorname{Sel}_{p^\infty}(F/\mathbf Q).
}\tag{B2}
\]

**Proof.** Let \(A=\operatorname{Res}_{K/\mathbf Q}(E_K)\), the Weil restriction of scalars, an abelian surface over Q. Galois descent and Shapiro identify global and local H¹ and the Kummer conditions, so
\[
\Sha(A/\mathbf Q)\simeq\Sha(E/K),\qquad
\operatorname{Sel}_{p^\infty}(A/\mathbf Q)\simeq\operatorname{Sel}_{p^\infty}(E/K).
\]
The natural Q-isogeny
\[
\Phi:E\times F\longrightarrow A
\]
is over K given on the two conjugate components by
\[
(P,Q)\longmapsto(P+\psi Q,\ P-\psi Q)
\]
where \(\psi:F_K\xrightarrow{\sim}E_K\) is the twisting isomorphism.
Its kernel is isomorphic to E[2], so \(\deg\Phi=4\).
Because p is odd, \(\Phi\) induces isomorphisms on p-power torsion modules and on their p-primary Selmer and Sha groups. Since the Selmer and Sha groups of a product split as products of the groups of the two elliptic curves, (B1)–(B2) follow. QED.

**In particular, for p odd,**
\[
\Sha(E/K)[p^\infty]\text{ finite}
\quad\Longleftrightarrow\quad
\Sha(E/\mathbf Q)[p^\infty]\text{ finite},
\]
because the F-factor is already finite. This holds **simultaneously for all odd primes**, no prime-by-prime computation.

**Full global corollary (away from 2):**
\[
\boxed{
\Sha(E/K)[\mathrm{odd}]\text{ finite}
\iff
\Sha(E/\mathbf Q)[\mathrm{odd}]\text{ finite}.
}\tag{B3}
\]
(The 2-primary part requires separate treatment because degree 4 is not invertible at 2.)

## Theorem C: exact all-odd-prime second Fitting ideals

Define the p-infinity dual Selmer modules
\[
X_{p,K}=\operatorname{Sel}_{p^\infty}(E/K)^\vee,\quad
X_{p,E}=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee,\quad
X_{p,F}=\operatorname{Sel}_{p^\infty}(F/\mathbf Q)^\vee.
\]
By (B2), \(X_{p,K}\simeq X_{p,E}\oplus X_{p,F}\).

Because E has rank 2, F has rank 0, and \(\Sha(F)\) is finite, Kummer duality gives
\[
X_{p,E}\simeq\mathbf Z_p^2\oplus \Sha(E/\mathbf Q)[p^\infty]^\vee,\qquad
X_{p,F}\simeq\Sha(F/\mathbf Q)[p^\infty]^\vee.
\]
Consequently the elementary direct-sum Fitting formula gives the **exact identity**
\[
\boxed{
\operatorname{Fitt}_{2,\mathbf Z_p}(X_{p,K})
=
\operatorname{Fitt}_{2,\mathbf Z_p}(X_{p,E})
\cdot
\bigl(\#\Sha(F/\mathbf Q)[p^\infty]\bigr)\mathbf Z_p.
}\tag{C1}
\]
This holds even if the E-side Sha p-primary part is infinite (both sides then have zero Fitting ideal).

For every odd p not dividing the already finite integer \(\#\Sha(F/\mathbf Q)\), equation (C1) simplifies to
\[
\boxed{\operatorname{Fitt}_2(X_{p,K})=\operatorname{Fitt}_2(X_{p,E}).}\tag{C2}
\]
Thus a new genuinely global integral Selmer comparison over K **would transport back to E with no unknown odd-prime index** and only a fixed finite twist-Sha contribution.

However (C1) cannot manufacture a nonzero diagonal rational scalar for either ideal: its existence is logically equivalent to the corresponding finiteness statement, as shown by the repository's existing global diagonal Fitting criterion. The rank-zero finiteness of the twist alone does not control the rank-two E factor.

## Theorem D: exact analytic second coefficient under the same base change

For all s,
\[
L(E/K,s)=L(E,s)L(F,s).
\]
Since E has analytic order 2, taking the coefficient of \((s-1)^2\) gives
\[
\boxed{
\frac{L''(E/K,1)}2
=L(F,1)\frac{L''(E,1)}2.
}\tag{D1}
\]
Together with Theorem A,
\[
\boxed{
\frac{L''(E/K,1)}{2\operatorname{Reg}(E/K)}
=
L(F,1)\frac{L''(E,1)}{2\operatorname{Reg}(E/\mathbf Q)}.
}\tag{D2}
\]

This is an exact analytic–height factorization for the specified K and E.
**It is NOT the BSD identity:** the complex Néron period of E/K, the Tamagawa factors, and Sha remain separate arithmetic inputs; they cannot be silently replaced by the corresponding factors over Q. No equality between the analytic quotient and the order of Sha is asserted.

## What this new theorem *does* close — and what it does not

1. **Closed, unconditionally given the twist certificate:** all auxiliary Mordell–Weil index/regulator descent issues for K=Q(sqrt(-3)): E(K)=E(Q) exactly.
2. **Closed without any p-local Sha computation:** a complete functorial decomposition of classical p-Selmer and p-Sha for **every odd prime**, and an exact Fitt₂ descent formula.
3. **Closed:** the second complex leading coefficient of E/K factors by the independently nonzero central value of F.
4. **Still missing:** a genuinely new integral construction/comparison theorem for the true rank-two factor \(\operatorname{Fitt}_2(X_{p,E})\) **uniformly** in p, and exact archimedean reciprocity identifying \(L''(E,1)/2\) with the appropriate normalized regulator/period/Sha quantity. Base change alone cannot solve either.

This significantly sharpens the precise point of attack: a rank-two anticyclotomic K-Selmer construction with an independently proved primitive global determinant **could** now descend without odd-prime denominator or MW-index ambiguity. But an abstract determinant basis or a p-adic first derivative is still not that result.

## References

- Previously certified twist: [389a1: rigorous -3 twist nonvanishing and scope](bsd389_twist_minus3_rational_nonvanishing_scope_2026-12-01.md).
- Prior exact Kummer/Fitting theorem: [rank-two Kummer Fitt₂](bsd389_unconditional_rank2_kummer_fitt2_identity_2026-10-30.md).
- Global scalar circularity guardrail: [global diagonal Fitting intersection criterion](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md).
- Analytic rank-zero/Kolyvagin theorem and quadratic twist/Shapiro descent are standard results for modular elliptic curves over Q. For the motivating higher-rank comparison framework see Burns–Kurihara–Sano, *On derivatives of Kato's Euler system for elliptic curves* (2024), https://doi.org/10.2969/jmsj/90699069 and Macias Castillo–Sano (2026), https://arxiv.org/html/2603.23978.
