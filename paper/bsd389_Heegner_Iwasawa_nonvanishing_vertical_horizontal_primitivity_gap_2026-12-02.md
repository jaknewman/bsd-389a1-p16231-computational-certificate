# BSD 389a1 — Heegner-Iwasawa nonvanishing is available under explicit hypotheses; the missing primitivity lives at (p,T)


> **ADDITIONAL rank-index audit (same date):** In the classical Heegner-split setting for rank-two E=389a1, the **SECOND** Fitting ideal of the base-change Selmer is identically zero at every odd p, by the unconditional Dokchitser–Dokchitser p-Selmer parity theorem. Hence the appropriate first potentially nonzero Fitting index over a rank-three Heegner field (e.g. K=Q(sqrt(-7)), with independently certified rank-one twist) is **THREE**, not TWO. We have now proved the exact odd-prime Fitt_3(K)-to-Fitt_2(E/Q) descent and a concrete finite-level Heegner-Stark I_3 criterion: [corrected rank-three Stark descent, p-parity and K=-7](bsd389_split_Heegner_Kminus7_CORRECT_Fitt3_Stark_descent_p_parity_2026-12-02.md). This corrects the formerly ambiguous phrase "relevant rank-two Fitting coordinate" when working over Heegner-split K.


**2026-12-02. Source-audited exact logical advance; NOT a proof of strong BSD or of full Sha finiteness.**

## 1. Precise 2026 theorem: an integral determinant basis and nonzero Iwasawa Heegner class

Read directly from D. Macias Castillo and T. Sano, *On Selmer complexes, Stark systems and derived p-adic heights*, arXiv:2603.23978v1 (25 March 2026), §3.2, Theorems **3.9**, **3.12**, and Hypothesis **3.6**:
https://arxiv.org/html/2603.23978

Fix an imaginary quadratic field K such that 389 **splits** in K (classical Heegner hypothesis for E=389a1), and an odd p >= 5 of good ordinary reduction, unramified in K, for which Hypothesis 3.6 is satisfied:

(i) rho(G_K) on E[p] is surjective;
(ii) E(K_v)[p]=0 for every v|389;
(iii) N=389 is squarefree;
(iv) p is non-anomalous at every v|p.

These must be verified for the particular (K,p). **Do not** automatically claim they hold for every prime, nor apply this theorem to K=Q(sqrt(-3)), in which 389 is inert.

Write Lambda=Z_p[[Gamma]]~Z_p[[T]] for the anticyclotomic extension and let H=Sel(mathbb T), the Lambda-adic Heegner Selmer module. Theorem 3.9 **proves** the existence of a unique Lambda-BASIS

  z_Hg in det_Lambda^{-1}(C_Sel)

such that, under the canonical *fraction-field* isomorphism

  pi: Q(Lambda) tensor det_Lambda^{-1}(C_Sel)
            ~> Q(Lambda) tensor (H tensor_Lambda H),

  pi(z_Hg)=y_infty tensor y_infty,

where y_infty is the anticyclotomic Iwasawa Heegner-point system.

**Proposition 1 (nonvanishing, independent of BSD finiteness).**
Under these theorem hypotheses, y_infty is not annihilated upon tensoring with Q(Lambda), and hence is nonzero in H.

**Proof.** The basis z_Hg is nonzero. Since pi is an isomorphism after scalar extension, pi(z_Hg) !=0. If y_infty became zero in Q(Lambda) tensor H, its tensor square would vanish, contradiction. QED.

This is a nontrivial independent nonvanishing theorem *for the Lambda-adic Heegner system*, imported from the cited Iwasawa main-conjecture result. It does NOT prove that the *specialized first derivative* is nonzero or p-primitive, nor does it produce a rational global integer controlling all p.

**Correction to earlier program rhetoric:** the fact that the classical Heegner base-field trace P_K is torsion for all Heegner-admissible K in the rank-two curve E does **not** make this Iwasawa determinant construction fail. Theorem 3.9 is formulated precisely at the Lambda-adic level and constructs a primitive determinant generator even in a context where the base-field point has zero canonical height.

## 2. New algebraic diagnosis: nonzero generic leading derivative versus integral p-primitivity

Let R=Z_p[[T]], its height-one localization R_(T), and a finitely generated R-module H such that H_(T) is free of rank one. The local ring R_(T) is a discrete valuation ring with uniformizer T and residue field

  R_(T)/(T) = Q_p.

**Proposition 2 (finite nonzero T-leading class).**
If y in H has a nonzero image in H tensor_R Q(R), then in the R_(T)-basis e of H_(T) there are a UNIQUE integer k>=0 and a unit u in R_(T)^× with

  y = T^k u e    in H_(T).

In particular, the *generic* derived class

  lead_T(y) = (T^{-k} y mod T H_(T)) tensor (T^k mod T^{k+1})

is nonzero over Q_p (as an element of the corresponding graded line). This does **not** assert the existence of an integral quotient y/T^k in the original H without further T-saturation; only the localization at (T) is used.

**Proof.** R_(T) is a DVR because R is a two-dimensional regular local domain and (T) is a height-one prime. Its uniformizer is T, and its residue field is the field of fractions of R/(T)=Z_p, namely Q_p. A nonzero vector in the rank-one free module over a DVR has a finite T-valuation k>=0 and a unit leading coefficient. QED.

**Proposition 3 (why this is not p-integral primitivity).**
Localization at (T) inverts p because p is outside (T). Therefore nonzero lead_T(y) over Q_p gives **no bound whatsoever** on the p-adic valuation of an integral leading term.

The explicit universal family, valid for ANY p and ANY integers k,m>=0, is

  H=R e,    y=p^m T^k e.

Then y is nonzero, its T-order is precisely k, and its generic T-leading class is nonzero after localizing at (T). However its integral leading coefficient is p^m e, divisible by p^m. The integer m can be arbitrarily large, independently of k, even if a fraction-field determinant isomorphism sends an integral *basis* z to y⊗y:

  D=R z,  pi(z)=p^(2m) T^(2k) (e⊗e).

The last map is an **isomorphism after tensoring with Q(R)**, and z is an R-basis, for EVERY m. The family proves that neither a generic determinant comparison, nor a T-leading nonzero derivative, nor the existence of an integral zeta basis can imply p-primitivity of the Heegner leading term.

Geometrically, the calculation separates:
- the **horizontal** height-one divisor (T), controlling analytic/anticyclotomic *order*;
- the arithmetic **closed point** (p,T), where mod-p primitivity is tested.

The height-one localization necessarily forgets the p-direction.

## 3. What the Stark comparison ACTUALLY proves

Macias Castillo–Sano Theorem 3.4 and Corollary 3.5 construct a canonical determinant-to-Stark isomorphism, under Hypothesis 2.11 and a core vertex/euler-characteristic equality, and prove that the Stark component ideal I_i(epsilon) **equals** the corresponding Selmer Fitting ideal.

Under the stronger Heegner hypothesis 3.6, Theorems 3.9 and 3.12 give a genuine integral determinant basis and equality

  Fitt^i_{Z/p^n[Gamma_m]}(Sel_{p^n}(E/K_m)^*)=I_i(epsilon^{Hg}_{n,m})

for all n,m,i.

Thus the **morphism** from determinant to Stark module and the **existence of a canonical integral Heegner determinant basis** are genuine *published theorems under their explicit hypotheses*.

But no theorem there says that the *relevant rank-two Fitting coordinate* is a p-adic unit for every p, nor that the various p-dependent zeta elements descend from one rational element with universally bounded denominator. In the cyclotomic Remark 3.14, the determinant basis associated with the p-adic L-function is stated in the framework of the cyclotomic Iwasawa main conjecture; it cannot be claimed from its name alone.

## 4. Corrected exact rank-two objective (without merely rephrasing BSD)

For each admissible (K,p), Theorem 3.9 provides the nonzero global Lambda-adic y_infty and the integral determinant z_Hg. Where the T-specialization y_infty mod T vanishes (as one expects from the torsion of the classical Heegner trace, subject to the actual Iwasawa control map), Proposition 2 gives a *first nonzero generic T-derivative* at some finite k>=1.

The missing nonformal step is now NOT “construct a nonzero Iwasawa Heegner system from scratch” and NOT “construct determinant-to-Stark map”. It is:
- identify the exact k and prove the true derived Heegner class has integral, p-primitive image at the relevant Selmer/Stark coordinate, without assuming Sha finiteness;
- then prove a genuinely prime-uniform **rational descent** of a fixed arithmetic comparison, not merely unit conditions in unrelated localizations;
- independently establish the complex archimedean reciprocity identifying L''(E,1)/2 with the same rationally normalized height determinant.

For global finiteness, the already-proved diagonal-Fitting criterion shows why constructing a rational scalar with correct Selmer membership is an arithmetic breakthrough, not a formal corollary.

**Status:** nonvanishing of the Iwasawa Heegner system under source hypotheses is settled by an actual published theorem; nonvanishing of the GENERIC first nonzero T-leading term is a local algebra fact; **its p-integral primitivity, comparison to 389a1's rank-two Sha/Fitt2, uniform rationality and complex BSD equality remain unproved.**

### Source references

- Macias Castillo–Sano (2026) Theorem 3.4 and Corollary 3.5, HTML lines around 1023–1044: https://arxiv.org/html/2603.23978
- Hypothesis 3.6, lines around 1047–1072: https://arxiv.org/html/2603.23978
- Theorems 3.9 and 3.12, around 1119–1158: https://arxiv.org/html/2603.23978
- Burns–Kurihara–Sano (2024), first-order cyclotomic derived class framework: https://doi.org/10.2969/jmsj/90699069
- Previous project notes:
  [Heegner base-field trace torsion](bsd389_heegner_uniform_trace_torsion_cubic_leading_and_stark_basis_audit_2026-12-02.md);
  [global diagonal Fitting criterion](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md);
  [cyclotomic Kato first derivative](bsd389_rank_two_Iwasawa_Darmon_FIRST_derivative_two_stage_regulator_2026-12-02.md).

No new local prime computations. No claim that Hypothesis 3.6 is satisfied for every (K,p). No changes to the main branch.
