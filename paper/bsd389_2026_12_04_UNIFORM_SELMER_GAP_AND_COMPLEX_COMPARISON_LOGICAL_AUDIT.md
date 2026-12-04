# BSD 389a1 — uniform Selmer size, Kurihara degree two, and analytic integrality: exact logical audit

**Date:** 2026-12-04. **Status:** elementary theorems below are proved; no global finiteness of Sha and no exact leading-coefficient identity is claimed. This note prevents a sufficient reformulation from being advertised as a new independent bound.

## 1. Curve and unconditional Kummer identity

Let E/Q be 389a1, y^2+y=x^3+x^2-2x, with E(Q) free of rank 2 and trivial torsion. For a rational prime p, write d_p = dim_{F_p} Sha(E/Q)[p]. Classical finiteness of Sel_p gives d_p finite. The Kummer exact sequence yields

    0 -> E(Q)/pE(Q) -> Sel_p(E/Q) -> Sha(E/Q)[p] -> 0,

and therefore the **exact identity**

    #Sel_p(E/Q) = p^(2+d_p).                                     (1)

No finiteness of the full Sha group is presumed.

## 2. A subcubic Selmer bound is *equivalent* to eventual p-Sha vanishing

The following two assertions are equivalent:

(A) There exist C>0, epsilon>0 and p0 such that #Sel_p <= C*p^(3-epsilon) for all primes p>p0.
(B) Sha(E/Q)[p]=0 for every sufficiently large prime p.

Proof: If d_p >= 1, (1) gives #Sel_p >= p^3. Assertion (A) would force p^epsilon <= C, impossible for p sufficiently large. Conversely (B) gives #Sel_p=p^2 eventually, establishing (A) with C=1 and epsilon=1.

Consequently, a claimed uniform subcubic estimate is not by itself a new analytic technique: its proof must exhibit independent arithmetic content.

## 3. Fixed-level and uniform-torsion implications

For n>=1,

    #Sel_n(E/Q) = n^2 * #Sha(E/Q)[n].                             (2)

The sequence n=k! has Sha[n] increasing and exhausting the (torsion) group Sha. Hence

    lim_{k->infinity} #Sel_(k!)/(k!)^2 = #Sha

as an equality in positive integers union {infinity}, with the convention that the right side is infinity for an infinite torsion group. In particular any uniform upper bound for these quotients proves full finiteness. If the bound is strictly below 4, then finite Sha has square order (Cassels–Tate theorem for elliptic curves and principal polarization), forcing #Sha=1.

Caution: the statement that dim_Fp Sha[p] is even for *every* p should not be used without explicitly accounting for the divisible part and the exact hypotheses on the Cassels–Tate pairing. The subcubic equivalence in Section 2 does not need this parity refinement.

## 4. Exact cofinite Kurihara obstruction already present in repository

Under the joint surjective residual and good reduction hypotheses of the repository's published-theorem audit (Castella–Sano and Kim), the documented comparison says

    Sha(E/Q)[p^infinity] = 0
       <=> there exists an admissible q1*q2 with delta_bar_(q1*q2) != 0.

A degree-two witness with delta nonzero in its finite p-adic quotient (but not mod p) detects p-primary *finiteness* rather than vanishing. The published existence of a nonzero witness at some degree does **not** imply a degree-two witness. An assertion that degree two occurs eventually for all p is itself a reformulation of the uniform Sha-support obstruction until it is proved from an independent nonvanishing mechanism.

Fixed auxiliary q1*q2 cannot work for infinitely many p, since p must divide both q_i-1. Thus the global step must be a uniform theorem with p-dependent auxiliary primes, *not* a finite computation at one conductor.

References within repository:
- paper/bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md
- paper/bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md
- paper/bsd389_2026_12_04_PRIMITIVE_GLOBAL_MW_DETERMINANT_STRICT_SELmer_LINE_and_GENERALIZED_KATO_SCALAR.md

## 5. The analytic comparison remains a separate theorem

Define Xi_E = (L''(E,1)/2)/(Omega_E*Reg(E)). The independent rigorous interval already archived in this repository is

    0.9999230069151 < Xi_E < 1.0000761857286.

This interval implies Xi_E=1 *if* Xi_E is independently proven to be an integer. It does NOT prove integrality: deriving Xi_E in Z via Xi_E=#Sha would invoke the very BSD equality being sought. The previously audited factor 1600 from modular degree 40 does not supply the missing denominator cancellation.

A successful full proof still requires BOTH:
(i) an independent theorem controlling Sha[p] uniformly with finite exceptional prime components handled; and
(ii) an independently established exact complex realization/leading-term identity, with rational/integral normalization.

These are two *distinct* proof obligations. Neither is solved by (1), (2), a primitive MW wedge, an arbitrary-degree Euler-system witness, or numerical proximity.

## 6. Next falsifiable theorem target (not asserted)

Provide a genuine, independently defined derived-Euler-system operation at each sufficiently large p, together with a degree-two nonvanishing argument that does not assume Selmer corank 2 or Sha finiteness. Separately exhibit an archimedean comparison whose normalization is fixed before reference to the conjectural arithmetic side. Both constructions need external theorem-level proof, not another equivalent criterion.

**Verdict:** corrected logical frontier; BSD global finite-Sha and exact complex equality remain OPEN.
