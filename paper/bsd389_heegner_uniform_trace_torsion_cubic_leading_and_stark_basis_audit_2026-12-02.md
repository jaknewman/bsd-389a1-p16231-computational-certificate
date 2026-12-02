# BSD 389a1 — uniform torsion of classical Heegner traces and the cubic analytic target


> **2026-12-02 sharpened scope (source-checked).** The torsion theorem here concerns ONLY the classical base-field trace point. It MUST NOT be used as a no-go for the entire Heegner-Iwasawa determinant strategy: Macias Castillo–Sano (2026), Theorems 3.9 and 3.12, actually construct, under their explicit Hypothesis 3.6, a genuine integral Lambda-adic Heegner determinant basis and show its Stark coordinates control Selmer Fitting ideals. Theorem 3.9 in particular forces the generic Lambda-adic Heegner system to be NONZERO, regardless of vanishing of the base trace. The real remaining issue is p-integral primitivity and rational descent of the relevant derived coordinate, not mere existence/nonvanishing of the Iwasawa family. See [the corrected Heegner-Iwasawa nonvanishing and (p,T) obstruction audit](bsd389_Heegner_Iwasawa_nonvanishing_vertical_horizontal_primitivity_gap_2026-12-02.md).


**2026-12-02. Rigorous global no-go plus a positive exact Taylor identity. Neither Sha finiteness nor strong BSD is proved.**

## Theorem 1: the ordinary Heegner trace is torsion for EVERY Heegner-admissible imaginary quadratic field

Let E/Q be the optimal elliptic curve y²+y=x³+x²−2x, with conductor N=389, root number +1 and established analytic rank 2. Let K=Q(sqrt(D)) for an arbitrary negative fundamental discriminant D prime to 389 such that 389 splits in K (i.e. chi_D(389)=1).

The twist root-number formula gives w(E^D)=w(E)chi_D(-389)=(-1), because D<0 means chi_D(-1)=-1. By parity of the functional equation, L(E^D,1)=0. Thus

  L(E/K,s)=L(E,s)L(E^D,s)
  and ord_{s=1}L(E/K,s)>=3.

In particular L'(E/K,1)=0. The Gross–Zagier theorem expresses the Neron–Tate canonical height of the classical Heegner trace point P_K in E(K) as a nonzero constant times L'(E/K,1). Hence hat h(P_K)=0, so P_K is torsion.

**This assertion is uniform in K and p.** The point must be the *ordinary base-field trace point*; this argument DOES NOT imply a nonzero anticyclotomic Iwasawa class or a higher Heegner derivative vanishes. It does show that a classical non-torsion Heegner base point cannot be used as the missing rank-two primitive zeta/height element. For K=Q(sqrt(-3)), 389 is inert, so the classical Heegner-splitting hypothesis itself fails.

As a convenient published crosscheck, the Sage elliptic-curve Heegner documentation exhibits:
  E=EllipticCurve('389a'); E.heegner_point_height(-7) = 0.
The present theorem, unlike that illustrative check, holds for ALL K satisfying the stated conditions.

## Theorem 2: the exact THIRD leading coefficient

Put t=s−1. Since E has analytic order 2, and the twist has odd functional-equation sign,

  L(E,1+t) = a_2 t² + O(t³),    a_2=L''(E,1)/2.
  L(E^D,1+t)=b_1 t + O(t²),    b_1=L'(E^D,1).

Multiplying the exact factorization shows

  L(E/K,1+t)=a_2 b_1 t³+O(t⁴),

hence the universally valid algebraic identity

  **L^(3)(E/K,1)/3! = [L''(E,1)/2] L'(E^D,1).**

If L'(E^D,1) is nonzero, the analytic order over K equals 3; if it vanishes, parity forces the twisted order to be at least 3 and the order over K to be at least 5.

Thus an attempted higher Gross–Zagier or derived-height reciprocity in a Heegner-split field must address the **cubic** leading term, not the identically vanishing *first* derivative. The displayed equality itself is not a higher Gross–Zagier theorem: it does not construct an integral arithmetic class or compare that class to heights.

## Theorem 3: a Selmer determinant BASIS, even paired with primitive MW classes, does NOT imply Sha=0

For any rational prime p set R=Z_p and consider the perfect two-term complex, in degrees 1 and 2,

    C_p: R^4 -> R^2,

whose differential is the 2-by-4 matrix [[0,0,p,0],[0,0,0,p]].
Then

    H^1(C_p) = R²,
    H^2(C_p) = (R/pR)².

The complex has a rank-one free determinant line, with a generator from the standard bases, and H^1 possesses a *primitive* ordered basis (e1,e2). Nonetheless, for the rank-two-Selmer-shaped module X_p=R² ⊕ H²(C_p),

    Fitt_{2,R}(X_p) = Fitt_{0,R}((R/p)²) = (p²) != R.

The model is deliberately abstract, not a claim about a true Selmer complex of 389a1. It respects the square-order parity of a finite self-dual Sha. The identical construction works for every p, so these pieces of formal data cannot establish uniform finite prime support.

**Precisely what Macias Castillo–Sano (2026) gives:** under the hypotheses in their Theorem 3.4/Corollary 3.5, a determinant basis determines Fitting ideals through its *Stark-system coordinates*. Their rank-zero-core Heegner application (Theorems 3.9/3.12) additionally assumes the Heegner hypothesis that every conductor prime splits in K and good ordinary/re\-sidual/local conditions. A basis of the determinant line DOES NOT itself assert its higher Fitting coordinates are p-units.

Theorem 1 explains why the base Heegner point itself cannot furnish a non-torsion witness for this rank-two curve, even though a derived anticyclotomic class may still be nonzero. Theorem 3 explains why naming a primitive determinant generator does not close Sha.

## The two actual outstanding arithmetic obligations

1. **Construct and verify** a derived Kato/Heegner-to-Selmer determinant morphism whose *relevant Fitting coordinates* are controlled uniformly by a fixed nonzero rationally descended integer, independently of Sha. A first-order cyclotomic Kato/Darmon derivative (rank r=2 gives I/I², not I²/I³ for the class itself) is an appropriate ingredient, not yet such a comparison.
2. **Prove** the archimedean equality between the same globally normalized determinant/height object and L''(E,1)/2. An identity involving cubic base-change derivatives would also need a separately established nonzero L'(E^D,1) and the precise scalar above.

Nothing in Theorems 1–3 resolves either obligation, but they precisely eliminate two routes that otherwise risk circular reasoning.

### References

- LMFDB 389a1: https://www.lmfdb.org/EllipticCurve/Q/data/389.a1
- Macias Castillo–Sano (2026), Theorems 3.4, 3.9, 3.12 and §3.2: https://arxiv.org/html/2603.23978
- Gross–Zagier height/derivative criterion: https://mathoverflow.net/questions/109152/axiomatizing-gross-zagier-formulae
- Sage rank-two worked example: https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/heegner.html
- Prior first-order Kato/Darmon and two-stage regulator note: bsd389_rank_two_Iwasawa_Darmon_FIRST_derivative_two_stage_regulator_2026-12-02.md
- Prior global diagonal Fitting criterion: bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md
