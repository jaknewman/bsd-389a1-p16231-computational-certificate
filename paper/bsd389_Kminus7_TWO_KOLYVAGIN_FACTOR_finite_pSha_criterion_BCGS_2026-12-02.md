# BSD 389a1 — exact TWO-FACTOR derived Heegner criterion for p-primary Sha finiteness via Burungale–Castella–Grossi–Skinner

**Research date: 2026-12-02. Rigorous instantiation of an existing published theorem, with a new parity-optimized two-auxiliary-factor criterion. This DOES NOT prove the criterion is satisfied at all p or that full BSD holds.** No new local p-Sha calculations.

## 1. Established global data

Let \(E:y^2+y=x^3+x^2-2x\) (Cremona 389a1), and choose
\[
  K=\mathbb Q(\sqrt{-7}),\quad F=E^{(-7)}.
\]
We have \(389\) split in K since \((-7/389)=+1\), and the quadratic discriminant \(-7\) is odd and different from \(-3\).

Already rigorously certified in the repository:
- \(E(\mathbb Q)\) has exact rank 2;
- \(4<L'(F,1)<5\) by a reproducible rational interval computation, and Gross–Zagier–Kolyvagin therefore gives \(\operatorname{rank}F(\mathbb Q)=1\) and finite \(\Sha(F/\mathbb Q)\);
- \(\operatorname{rank}E(K)=3\);
- \(L'(E/K,1)=0\), since \(L(E/K,s)=L(E,s)L(F,s)\) has analytic order \(2+1=3\). The Gross–Zagier classical base-field trace point is torsion; thus the class \(\kappa_1^{\rm Heeg}=0\) (in any p-adic Kummer quotient).

Fix a rational prime p>=5 of good ORDINARY reduction, split in K, such that \(\bar\rho_{E,p}\) is irreducible (surjectivity is a stronger sufficient input). Under surjectivity \(E(K)[p]=0\), since the index-two subgroup \(G_K\) has nontrivial image containing SL2(Fp) and hence no fixed nonzero vector. These are precisely a convenient sufficient subset of the assumptions for the published result below. No assertion is made for p supersingular, inert, or bad.

## 2. Published theorem: order of first nonzero Kolyvagin class

Ashay Burungale, Francesc Castella, Giada Grossi, Christopher Skinner, *Non-vanishing of Kolyvagin systems and Iwasawa theory*, Cambridge Journal of Mathematics 14 (2026), 285–348; arXiv:2312.09301, Corollary A and Theorem A:
https://arxiv.org/abs/2312.09301
Author PDF (Jan 2, 2026): https://web.math.ucsb.edu/~castella/Kolyvagin.pdf

Under the stated Heegner, odd discriminant, torsion, split-at-p and rational anticyclotomic main conjecture assumptions, their Corollary A gives the **exact** identity
\[
\boxed{
\operatorname{ord}(\kappa^{\rm Heeg})
=
\max\{r_p^+,r_p^-\}-1,
}\tag{1}
\]
where \(r_p^\pm=\operatorname{corank}_{\mathbb Z_p}\operatorname{Sel}_{p^\infty}(E/K)^\pm\) and
\[
\operatorname{ord}(\kappa^{\rm Heeg})
=\min\{\omega(n): \kappa_n^{\rm Heeg}\ne0,\ n\text{ is a squarefree product of admissible inert Kolyvagin primes}\}.
\]
Theorem A gives the rational main-conjecture hypothesis in particular for p>3 with irreducible residual representation (its published 'In particular' case), so the theorem applies under the explicit assumptions above.

**Important:** this defines the order of the *full* geometric Heegner Kolyvagin system; it is NOT automatically the order of a Kurihara/Mazur–Tate modular-symbol scalar \(\delta_n\), nor the cyclotomic Kato Euler-system derivative. Do not substitute any earlier two-prime Kurihara calculation for these actual Kolyvagin classes.

## 3. New exact specialization for the rank-(2,1) curve

Because p is odd, the Galois projector \((1\pm\sigma)/2\) is integral and Shapiro/quadratic twisting gives
\[
 \operatorname{Sel}_{p^\infty}(E/K)^+
 \simeq \operatorname{Sel}_{p^\infty}(E/\mathbb Q),
\quad
 \operatorname{Sel}_{p^\infty}(E/K)^-
 \simeq \operatorname{Sel}_{p^\infty}(F/\mathbb Q).
\]

Let
\[
 t_p:=\operatorname{corank}_{\mathbb Z_p}
           \Sha(E/\mathbb Q)[p^\infty].
\]
The Kummer exact sequence and rank 2 imply \(r_p^+=2+t_p\). Since F has rank 1 and **finite** Sha, \(r_p^-=1\). Thus (1) becomes the exact equality
\[
\boxed{\operatorname{ord}(\kappa^{\rm Heeg})=1+t_p.}\tag{2}
\]

By the unconditional Dokchitser–Dokchitser p-parity theorem, \(\operatorname{corank}\Sel_{p^\infty}(E/\mathbb Q)\) is even (root number of E is +1), so \(t_p\) is an EVEN nonnegative integer. Hence
\[
\boxed{\operatorname{ord}(\kappa^{\rm Heeg})\in\{1,3,5,\dots\}.}\tag{3}
\]
This is a nontrivial *prime-by-prime arithmetic theorem*, not an unproved assertion about BSD, valid for every p to which published BCGS applies.

## 4. TWO-FACTOR finiteness equivalence

A cofinitely generated p-primary torsion group is finite exactly when its \(\mathbb Z_p\)-corank is zero; thus Sha(E/Q)[p∞] is finite iff \(t_p=0\). Equations (2)–(3) prove the exact equivalences:
\[
\boxed{
\Sha(E/\mathbb Q)[p^\infty]\text{ finite}
\ \Longleftrightarrow\
\operatorname{ord}(\kappa^{\rm Heeg})=1
\ \Longleftrightarrow\
\exists n:\omega(n)\le2,\ \kappa_n^{\rm Heeg}\ne0.
}\tag{4}
\]

**Proof:** The first equivalence is (2). For the second, if a class with at most two auxiliary factors is nonzero, ord <= 2; but by (3) the order is a positive ODD integer, so ord=1. Conversely ord=1 itself supplies a one-prime nonzero class. The zero-prime class is already zero by Gross–Zagier/analytic rank three. QED.

**This is more flexible than demanding a nonzero single-prime class from the outset.** A genuine two-prime Heegner Kolyvagin derivative nonvanishing certificate would itself force a nonzero single-prime derivative under this source-checked theorem, without computing the latter explicitly.

**What (4) DOES NOT say:** Finiteness of Sha[p∞] is weaker than its vanishing. A nonzero \(\kappa_n^{\rm Heeg}\) is a statement at a fixed p; a collection of separate proofs for arbitrarily many p does not imply Sha globally finite without cofinite/uniform coverage.

## 5. A genuine finite-prime HEegNER-to-FITTING NONZERO bridge

Let \(X_{p,E}:=\operatorname{Sel}_{p^\infty}(E/\mathbb Q)^\vee\). The rank-two Kummer sequence gives a noncanonical \(\mathbf Z_p\)-module splitting
\[
  X_{p,E}\simeq\mathbf Z_p^2\oplus\Sha(E/\mathbb Q)[p^\infty]^\vee.
\]
By the unconditional p-parity theorem, if the latter Sha group is infinite its divisible corank is positive and **even**, hence at least 2. Thus the relevant Fitting ideal satisfies
\[
\operatorname{Fitt}_{3,\mathbf Z_p}(X_{p,E})\ne(0)
\iff \Sha(E/\mathbb Q)[p^\infty]\text{ finite}.
\]
(This is a previously proven exact parity-amplified Fitting criterion; no extra assumptions.)

Combining it with the NEW specialization (4) of the published BCGS Corollary A gives the following **true arithmetic/cohomological bridge** under its explicit good-ordinary, split-at-p and residual hypotheses:
\[
\boxed{
  \exists n:\omega(n)\le2,\;\kappa_n^{\rm Heeg}\ne0
  \iff
  \operatorname{Fitt}_{3,\mathbf Z_p}(X_{p,E})\ne(0).
}\tag{4b}
\]

This is an exact equivalence between a **genuine Heegner/Kolyvagin Euler-system nonvanishing statement** and the **genuine classical Selmer Fitting ideal** of the original rank-two curve E/Q, without presupposing Sha finiteness. It DOES NOT identify the actual value/generator of that Fitting ideal and DOES NOT imply its unit status, nor uniform finite support in p. The main work still missing is proving the left-hand side uniformly (including non-ordinary and non-split p), not deriving (4b) formally.

## 6. Stronger published p-PRIMITIVITY (at potentially HIGHER order) does NOT prove (4)

BCGS Theorem B (same 2026 paper) states, under **ADDITIONAL** surjectivity, p-optimal modular parameterisation and an **INTEGRAL** anticyclotomic main-conjecture input,
\[
 \mathcal M_\infty(\kappa^{\rm Heeg})
 =\sum_{\ell\mid N} v_p(c_\ell).
\]
Our E has multiplicative reduction of type I_1 at N=389 (minimal discriminant +389), hence \(c_{389}=1\). Therefore whenever all those additional hypotheses are verified,
\[
\boxed{\mathcal M_\infty(\kappa^{\rm Heeg})=0.}\tag{5}
\]
By the definition of \(\mathcal M_\infty\), some derived Heegner Kolyvagin class at SOME squarefree conductor n is not p-divisible in its relevant finite cohomology module. That is a genuine **integral** primitivity result under a published theorem, not just nonvanishing over Qp.

However, and CRITICALLY:
\[
\mathcal M_\infty=0\ \not\Rightarrow\
\operatorname{ord}(\kappa^{\rm Heeg})\le2.
\]
The former controls divisibility of a class somewhere in the entire system; the latter controls how many Kolyvagin auxiliary factors are needed before ANY class appears. The published Theorem B assumes no upper bound on the Mordell–Weil/Selmer coranks, and is logically compatible with (2) having order 3, 5, ... when \(t_p>0\). Thus even a global theorem proving primitivity at every prime would still need an independent **LOW-DERIVATIVE-ORDER** argument to establish finite Sha.

The root-number, twist finiteness and parity already reduce this last missing low-order argument to degrees 1 or 2. Do not repackage Theorem B alone as a proof of finite Sha.

## 7. Exact bridge to the previous level-raising family and missing final step

For a fixed p with surjective mod-p representation, the preceding branch note
[coherent Chebotarev auxiliary families](bsd389_CORRECTED_definite_indefinite_chebotarev_auxiliary_family_Kminus3_and_Wang2026_audit_2026-12-02.md)
proved the existence of infinitely many q satisfying
\[
q\equiv-1\pmod p,\quad a_q(E)\equiv0\pmod p,
\]
with q inert in K=-3. The **same Chebotarev class construction** also works over K=-7: the unique possible quadratic subfield of Q(E[p]) is cyclotomic of discriminant ±p, not Q(sqrt(-7)) for p≠7. Thus for p≥5, p≠7 with residual surjectivity, there are infinitely many proper K=-7 Kolyvagin primes (and the same class density 1/(2(p−1)²)). This supplies **admissible indices n** of order 1 or 2, BUT NOT a proof that their actual derived Heegner cohomology classes are nonzero.

The decisive task now has a very clear form: prove, uniformly for all sufficiently large p (including the supersingular and inert-at-p families through a separate theorem), that at least one of the true K=-7 geometric Kolyvagin classes with one or two admissible prime factors is nonzero. Theorem (4) would then force every such p-primary Sha to be finite. It still would not yield a uniform finite prime SUPPORT bound unless an additional global p-independent annihilator/order argument is constructed.

**Caution:** A first-order *ordinary p-adic height* or a Kurihara modular symbol is not automatically a certificate that the Heegner \(\kappa_n\) class is nonzero. A genuine reciprocity/comparison theorem for the actual class is mandatory.

## 8. Exact density of the admissible ordinary prime family

By Serre's open-image theorem for the non-CM curve E, \(\bar\rho_{E,p}\) is surjective for all sufficiently large p. By Serre's supersingular density-zero theorem for E/Q, the set of good ordinary p has density 1. By Chebotarev/Dirichlet, the p splitting in the fixed field \(K=\mathbb Q(\sqrt{-7})\) have natural density 1/2. Their intersection therefore has exactly density 1/2 (up to finitely many ramified/bad exceptions):
\[
\boxed{
\operatorname{dens}\{p\ge5:\ p \text{ split in }K,\ E\text{ good ordinary},\ \bar\rho_{E,p}\text{ surjective}\}
=\tfrac12.
}
\]

Hence the precise two-factor criterion (4) is established from BCGS **on a density-one-half set of rational primes**. This does **not** show its condition holds on that set. It also **does not** cover the positive-density inert-at-p family or the infinite density-zero supersingular set. In particular there is NO inference of cofinite Sha support from this density statement.

## 9. Complex leading coefficient remains an independent nonformal gap

Even if (4) were established for every p, that alone would prove only that each p-primary Sha is finite. It would NOT bound its support across primes and would NOT prove
\[
L''(E,1)/2=\Omega_E\,\operatorname{Reg}(E)\#\Sha(E/\mathbb Q).
\]
The exact interval \(\Xi_E\sim1\) cannot upgrade a real equality to an arithmetic one.

## Primary sources

- Burungale–Castella–Grossi–Skinner, *Non-vanishing of Kolyvagin systems and Iwasawa theory*, Cambridge Journal of Mathematics 14 (2026), 285–348, Theorem A, Corollary A, Theorem B. https://arxiv.org/abs/2312.09301 ; https://web.math.ucsb.edu/~castella/Kolyvagin.pdf
- Dokchitser–Dokchitser, p-parity (2010), https://annals.math.princeton.edu/2010/172-1/p11
- Prior exact-rational L'(E^-7,1)>0: [verification/bsd389_twist_minus7_exact_rank1.py](../verification/bsd389_twist_minus7_exact_rank1.py)
- Prior Heegner Fitt_3 and Fitt_4: [bsd389_PARITY_AMPLIFIED_Fitt4_Kminus7_global_uniform_criterion_2026-12-02.md](bsd389_PARITY_AMPLIFIED_Fitt4_Kminus7_global_uniform_criterion_2026-12-02.md)
- Previous all-prime/supersingular obstruction: [bsd389_INFINITE_supersingular_coverage_obstruction_and_rationality_equivalence_2026-12-02.md](bsd389_INFINITE_supersingular_coverage_obstruction_and_rationality_equivalence_2026-12-02.md)

**Verdict:** an actual published rank-sensitive Kolyvagin theorem yields a precise and arithmetically meaningful two-factor finiteness criterion for 389a1 at each admissible p. Neither a low-order nonvanishing proof uniform across p nor the exact complex BSD equality has been achieved by this note.
