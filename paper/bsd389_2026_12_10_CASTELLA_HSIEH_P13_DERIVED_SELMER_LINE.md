# BSD 389a1 — a concrete rank-two derived Selmer line at p=13

Date: 2026-12-10

## Purpose

This note records an actual p-adic cohomology construction applicable to E=389a1. It is not yet the full integral morphism from the coherent quaternionic three-cube to the BSD determinant. It gives a nonzero geometric Selmer class at one coefficient prime and a primitive determinant generator of the free Selmer cohomology lattice.

The input is the theorem of Castella–Hsieh, *On the nonvanishing of generalised Kato classes for elliptic curves of rank 2*, Forum Math. Sigma 10 (2022), e12, DOI 10.1017/fms.2021.85.

## 1. The p=13 hypotheses for 389a1

For
  E: y^2+y=x^3+x^2-2x,
the verified/project data are:
- conductor N=389, analytic and algebraic rank 2, torsion zero;
- E is semistable with split multiplicative reduction of type I_1 at 389;
- v_389(Delta_min)=1 and c_389=1;
- a_13(E)=-3, so 13 is a good ordinary prime;
- the residual representation is irreducible at 13 (LMFDB reports maximal adelic Galois image and no rational isogenies);
- the project's previous p-primary certificate gives Sha(E/Q)[13^infinity]=0.

The ordinary condition is explicit: 13 does not divide a_13=-3. The residual representation is ramified at 389 because the reduction is multiplicative and v_389(Delta_min)=1 is not divisible by 13.

Choose an imaginary quadratic field K satisfying:
1. 13 splits in K;
2. 389 is inert in K;
3. D_K is prime to 13*389;
4. a ring-class character chi (equivalently a ray-class character psi with chi=psi/psi^tau) is chosen so that
   L(E^K,1) L(E/K,chi,1) != 0.

Castella–Hsieh, Remark 1.8, gives infinitely many such K and ring-class characters under the same p-splitting condition, because the residual representation is irreducible and ramified at q=389. No specific K or character is claimed in this note; the existence statement is what is used.

For this K, the minus part of the conductor is
  N_f^- = 389,
a squarefree product of one prime. Thus all three local hypotheses in Castella–Hsieh Theorem A hold:
- residual irreducibility;
- N_f^- squarefree with an odd number of prime factors;
- residual ramification at every q|N_f^-.

## 2. Selmer dimension and nonvanishing of the generalized Kato class

The rational p-adic Selmer exact sequence is
  0 -> E(Q) tensor Q_13
    -> Sel(Q,V_13 E)
    -> T_13 Sha(E/Q) tensor Q_13 -> 0.

Since Sha(E/Q)[13^infinity]=0 and rank E(Q)=2,
  dim_Q13 Sel(Q,V_13 E)=2.

Moreover Sel(Q,V_13 E) is not contained in ker(Loc_13): the Kummer image of any non-torsion rational point is nonzero in H^1(Q_13,V_13 E). For example P=(0,0) is non-torsion.

Castella–Hsieh Theorem A, implication (1.10), therefore gives
  kappa_{alpha,alpha^{-1}}(f,g,g*) != 0.

Their construction is geometric: kappa is obtained as a p-adic limit of the p-adic étale Abel–Jacobi images of generalized Gross–Kudla–Schoen diagonal cycles on a triple product of modular curves, followed by the test-vector projection. With h=g*, the Galois representation decomposes as
  V_{fgg*} ~= V_13 E
      direct_sum (V_13 E tensor ad^0 V_13(g)),
and the first summand gives the generalized Kato class for E.

By Castella–Hsieh Remark 1.6, the two nonzero generalized Kato classes span
  L_13 := ker(log_13) subset Sel(Q,V_13 E),
where log_13 is localization at 13 followed by the formal-group logarithm. Since the Selmer space has dimension two and log_13 is nonzero, L_13 is a one-dimensional line.

This is an actual nonzero rank-one derived Selmer direction for 389a1 at p=13, not a conjectural class.

## 3. Primitive determinant of the free Selmer lattice

Let
  U_13 = E(Q) tensor_Z Z_13.
By the integral Kummer sequence and Sha(E/Q)[13^infinity]=0, the free integral Bloch–Kato Selmer lattice in degree one is U_13.

The line L_13 is defined over Q_13. Its intersection
  L_13^int := L_13 intersect U_13
is a saturated rank-one Z_13-submodule. Choose a generator v_13 of L_13^int. Choose u_13 in U_13 whose image generates the rank-one quotient U_13/L_13^int. Then
  (u_13,v_13)
is a Z_13-basis of U_13, and
  u_13 wedge v_13
is a primitive generator of det_Z13(U_13).

The generalized Kato class supplies the rational line L_13; the primitive integral generator v_13 is obtained by intersecting that line with the integral Kummer lattice. This step does not require guessing a basis or a p-adic scalar. The remaining unit ambiguity is exactly the choice of generator of a free rank-one Z_13-module.

Equivalently, multiply the generalized Kato class by a scalar in Q_13^× so that it becomes the primitive generator v_13 of L_13^int. This normalized integral class represents a morphism in the derived category,
  Z_13[-1] -> C_f(Q,T_13 E).
The Kummer class of u_13 gives a second morphism Z_13[-1] -> C_f(Q,T_13 E). Their exterior product gives the displayed determinant generator on the free H^1_f factor. The scalar used to normalize the Kato class is determined only up to Z_13^×; no canonical unit is claimed.

## 4. What this proves and what it does not

Proved from the cited theorem and the existing p=13 arithmetic input:
1. There exists an auxiliary K and ring-class character satisfying the Castella–Hsieh hypotheses.
2. The generalized Kato class for 389a1 at p=13 is nonzero.
3. It spans the logarithmic kernel in the two-dimensional p-adic Selmer space.
4. Its line has a canonical saturated intersection with the integral Kummer lattice, giving a primitive generator of the free rank-two Selmer determinant.

Not proved here:
- an identification of the Castella–Hsieh diagonal-cycle realization with the coherent quaternionic three-cube and its Ribet spin bimodule;
- a compatible construction for every coefficient prime p;
- the exact integral unit in the Kato-class normalization;
- the archimedean comparison with L''(E,1)/(2 Omega_E^BSD);
- the full determinant comparison including every cohomological torsion factor.

In particular, this note does not claim BSD is proved. It does replace the abstract phrase “produce a nonzero rank-two Selmer direction” by a concrete theorem-backed construction for E=389a1 at p=13.

## References

- F. Castella and M.-L. Hsieh, *On the nonvanishing of generalised Kato classes for elliptic curves of rank 2*, Forum of Mathematics, Sigma 10 (2022), e12. DOI: 10.1017/fms.2021.85. Theorem A, Remark 1.6, Remark 1.8, Theorem 5.5.
- LMFDB, elliptic curve 389.a1: https://www.lmfdb.org/EllipticCurve/Q/389a1/
