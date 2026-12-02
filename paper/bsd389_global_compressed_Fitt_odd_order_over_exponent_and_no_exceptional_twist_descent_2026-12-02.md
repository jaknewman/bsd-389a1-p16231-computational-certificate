# BSD 389a1: exact global compressed Fitting ideal = odd Sha order / exponent; unconditional twist-free inclusion

**2026-12-02. Rigorous module-theoretic theorem + non-circularity audit. No proof of the global Sha-finiteness conjecture or the exact complex BSD equality.**

## Inputs

E/Q is the rank-2 non-CM elliptic curve 389a1. The twist F=E^{(-7)} has rank 1 and finite Sha by the previously certified L'(F,1)>0 and the classical Gross–Zagier–Kolyvagin theorem. Put K=Q(sqrt(-7)); then rank E(K)=3.

For each odd rational prime p, let
\[
  A_p=\Sha(E/\mathbf Q)[p^\infty],\quad B_p=\Sha(F/\mathbf Q)[p^\infty],
\]
and
\[
  X_{E,p}=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee,\quad
  X_{K,p}=\operatorname{Sel}_{p^\infty}(E/K)^\vee.
\]
At p odd, Shapiro and the degree-4 quadratic isogeny yield
\(X_{K,p}\cong X_{E,p}\oplus X_{F,p}\) and
\[
  X_{E,p}\cong\mathbf Z_p^2\oplus A_p^\vee,\qquad
  X_{K,p}\cong\mathbf Z_p^3\oplus A_p^\vee\oplus B_p^\vee.
\]
The p-parity theorem forces the divisible corank of each A_p to be even. The Cassels–Tate pairing on the finite quotient of each odd p-primary Sha is alternating and nondegenerate, forcing paired elementary divisors. (For K, this follows from odd quadratic descent plus the twist rank-one finiteness; it also follows from the appropriate parity statement.)

## Theorem A: an exact closed formula, not just a bound

For an odd prime p:
\[
  \boxed{\operatorname{Fitt}_{3,\mathbf Z_p}(X_{E,p})
     = \operatorname{Fitt}_1(A_p^\vee).}\tag{1}
\]
If A_p is infinite, its dual has a free summand of EVEN POSITIVE rank at least 2 by p-parity, hence this Fitting ideal is the ZERO ideal.

If A_p is finite (including zero), let \(\exp A_p\) denote its group exponent, with \(\exp0=1\). The Cassels–Tate pairing gives
\[
 A_p\simeq\bigoplus_{j=1}^s(\mathbf Z/p^{e_j}\mathbf Z)^2.
\]
The diagonal presentation of its Pontryagin dual has 2s invariant factors and the Fitt_1 generator is the product of all but the largest factor:
\[
  \boxed{\operatorname{Fitt}_{3,\mathbf Z_p}(X_{E,p})
    =\Big(\frac{\#A_p}{\exp A_p}\Big)\mathbf Z_p.}\tag{2}
\]
Indeed \(\#A_p=p^{2\sum_j e_j}\) and \(\exp A_p=p^{\max_j e_j}\); when A_p=0 both numerator and denominator are 1.

The same assertions hold for K with rank 3, Fitt_4, and the p-primary group \(\Sha(E/K)[p^\infty]\).

## Theorem B: complete diagonal intersection and optimal compression

Define the truly diagonal ideal of integers
\[
  \mathcal J_E^{\rm odd}
  =\{n\in\mathbf Z:\ n\in\operatorname{Fitt}_{3,\mathbf Z_p}(X_{E,p})
     \text{ for EVERY odd prime }p\}.
\]
Then the following is an EXACT unconditional equivalence for this rank-2 E:
\[
 \boxed{
 \mathcal J_E^{\rm odd}\ne(0)
 \quad\Longleftrightarrow\quad
 \Sha(E/\mathbf Q)[\mathrm{odd}]\text{ finite}.
 }\tag{3}
\]
When the odd Sha is finite, define its order \(N_{\rm odd}\) and exponent \(e_{\rm odd}\). Formula (2), and the Chinese-prime decomposition of a finite group, give
\[
 \boxed{
 \mathcal J_E^{\rm odd}
 =\Big(\frac{N_{\rm odd}}{e_{\rm odd}}\Big)\mathbf Z.
 }\tag{4}
\]

**Proof without assuming finiteness.** If some A_p is infinite, its Fitt_1 ideal is 0, so no nonzero integer belongs to it. Otherwise every A_p is finite. If infinitely many A_p are nonzero, by (2) their \(\#A_p/\exp A_p\) is divisible by p (indeed a paired p-group has at least two cyclic factors); no nonzero integer is divisible by infinitely many distinct primes. Conversely, if only finitely many nonzero finite A_p exist, their direct sum is finite and its order/exponent product is a nonzero integer in each of the local Fitting ideals. The exact generator follows from the valuations. QED.

**Critical interpretation.** Replacing Fitt_2 by the larger Fitt_3 *compresses* the required integer from \(\#\Sha_{\rm odd}\) down to \(\#\Sha_{\rm odd}/\exp\Sha_{\rm odd}\) (assuming finiteness), but the GLOBAL EXISTENCE of ANY nonzero diagonal element is STILL LOGICALLY EQUIVALENT to Sha finiteness. It is not a new proof of that finiteness. The scalar must be independently constructed and compared to genuine Selmer complexes, not merely postulated.

For an arbitrary fixed finite excluded set S of odd primes, the same statement applies after omitting S from both sides; a nonzero diagonal ideal then characterizes finiteness of the prime-to-S odd part.

## Theorem C: NO twist-exception primes are needed to descend a global Fitt_4 bound

For every odd p, without excluding primes dividing \(\#B_p\),
\[
 \boxed{
 \operatorname{Fitt}_{4,\mathbf Z_p}(X_{K,p})
   \subseteq
 \operatorname{Fitt}_{3,\mathbf Z_p}(X_{E,p}).
 }\tag{5}
\]
**Proof:** By the rank decompositions,
\[
 \operatorname{Fitt}_4(X_{K,p})
 =\operatorname{Fitt}_1(A_p^\vee\oplus B_p^\vee)
 =\operatorname{Fitt}_1(A_p^\vee)\operatorname{Fitt}_0(B_p^\vee)
  +\operatorname{Fitt}_0(A_p^\vee)\operatorname{Fitt}_1(B_p^\vee).
\]
Since \(\operatorname{Fitt}_0(A_p^\vee)\subseteq\operatorname{Fitt}_1(A_p^\vee)\) and any Fitting ideal of \(B_p^\vee\) lies in \(\mathbf Z_p\), both summands are contained in \(\operatorname{Fitt}_1(A_p^\vee)\). Equation (5) follows. This works EVEN IF A_p has a divisible part, hence zero ideals.

**Quantitative corollary (exact conditional implication, no exceptions from F).**
If an **independently constructed fixed nonzero integer** C satisfies
\(C\in\operatorname{Fitt}_4(X_{K,p})\) for every odd p, then
\(C\in\operatorname{Fitt}_3(X_{E,p})\) for every odd p; therefore E's odd Sha is finite by Theorem B, and
\[
 \boxed{
  \exp\Sha(E/\mathbf Q)[\mathrm{odd}]\mid |C|,\qquad
  \#\Sha(E/\mathbf Q)[\mathrm{odd}]\mid C^2.
 }\tag{6}
\]
For each p, if \(A_p=\bigoplus_j(\mathbf Z/p^{e_j})^2\), the containment gives \(h_p=2\sum_j e_j-\max e_j\le v_p(C)\). In particular \(\max e_j\le h_p\) and \(2\sum_j e_j\le2h_p\); multiplying over p yields (6). No assumption is made that C is the order of Sha, or that its prime divisors are known before constructing it.

If E's 2-primary Sha is trivial as established by the project's independent classical descent, the same C gives an actual full order/exponent bound for Sha(E/Q). But no such C has been constructed in the present research.

## Optional exact relation between the two diagonal generators if Sha(E/Q) happens to be finite

When Sha(E/Q) is finite, write \(N_E,N_F\) for the orders of the odd parts of Sha(E/Q),Sha(F/Q) and \(e_E,e_F\) for their exponents. By odd-prime quadratic decomposition, the odd part of Sha(E/K) is the direct sum; its exponent is \(\operatorname{lcm}(e_E,e_F)\). Hence
\[
  \boxed{
  \frac{N_K}{e_K}
  =\frac{N_E}{e_E}\cdot
  \frac{N_F\,\gcd(e_E,e_F)}{e_F}.
  }\tag{7}
\]
The second factor is a positive integer because \(e_F\mid N_F\), and gives the exact remaining discrepancy between compressed global Fitting ideals for K and Q when both Sha groups are finite.

Equation (7) is purely CONDITIONAL on finite Sha(E/Q); it must NOT be used as evidence for finiteness.

## No artificial shortcut from the 2026 Heegner/Stark results

Macias Castillo–Sano (2026), Theorems 3.9/3.12, constructs a genuine integral Heegner-Stark system for p under the detailed Hypothesis 3.6 and identifies all its component ideals \(I_i(\epsilon)\) with finite-level Selmer Fitting ideals. This establishes the *comparison* but does NOT prove \(I_4\) is a unit uniformly in p and does NOT produce a fixed diagonal integer C. Its ordinary, Heegner-split, residual and local hypotheses are also prime-dependent.

Theorem B shows *precisely why*: claiming a fixed nonzero C in the global intersection without constructing it independently is no simpler logically than claiming Sha finite. Thus the real remaining theorem is an independent arithmetic construction of a global rational/integral comparison scalar, not another formal manipulation of Fitting ideals.

As of 28 November 2026, recent work on the separate CM rank-two example y²=x³+39x explicitly notes that verification of every p<30000 does not establish global Sha finiteness or exact rank-two BSD: https://arxiv.org/abs/2611.38422 . This is only context, not a result about 389a1.

## External and project sources

- Dokchitser–Dokchitser, p-parity theorem, Annals of Mathematics 172 (2010): https://annals.math.princeton.edu/2010/172-1/p11
- Macias Castillo–Sano (2026), Theorems 3.9 and 3.12 with Hypothesis 3.6: https://arxiv.org/html/2603.23978
- Previous parity-amplified Fitt_4 note: [bsd389_PARITY_AMPLIFIED_Fitt4_Kminus7_global_uniform_criterion_2026-12-02.md](bsd389_PARITY_AMPLIFIED_Fitt4_Kminus7_global_uniform_criterion_2026-12-02.md)
- Previous diagonal Fitt_2 exact criterion: [bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md)

**Final proof boundary:** Theorems A–C are exact consequences of established elliptic-curve arithmetic and module theory, but are not BSD. Neither global Sha finiteness nor the exact complex leading coefficient identity has been deduced.
