# 389a1: rigorous -3 twist nonvanishing and scope (2026-12-01)

## Verified computational result

For E: y^2+y=x^3+x^2-2x (conductor 389), its quadratic twist by the primitive character of conductor 3 has conductor 3501, and its root number is +1. The proof script `verification/bsd389_twist_minus3_rank0_rational_certificate.py` derives a rational interval for pi from Machin's identity, counts E(F_l) for l<=100, builds a_n via Hecke recurrence, and uses the weight-two sign +1 central-value formula

[
L(E^{-3},1)=2sum_{n\ge1}\frac{a_n\chi_{-3}(n)}{n}e^{-2\pi n/\sqrt{3501}}.
]

For each exponential it bounds its Taylor truncation using a rational Lagrange remainder. For the tail it uses |a_n|<=2n and a geometric-series upper bound. Running the script returned:

```
CONDUCTOR 3501 K_RANGE 0.10618 0.10621
RIGOROUS_L_INTERVAL 4.551884297162562 4.55504336632838
TAIL_BOUND 0.0009170454817200092
CERTIFIED_NONVANISHING_PASS 9/2 < L(E^(-3),1) < 23/5
```

All decisive comparisons, including the final inequality, use `fractions.Fraction`; printed floats are display only.

Thus `L(E^{-3},1) != 0` is certified, conditional only on the standard modularity/functional-equation inputs for the specified twist (rather than BSD). Established analytic-rank-zero theorems then imply finite Sha for the **twist** E^{-3} and rank zero of its rational Mordell–Weil group.

## What this does not prove

The identity
[
L(E/\mathbb Q(\sqrt{-3}),s)=L(E,s)L(E^{-3},s)
]
combined with this nonvanishing and analytic rank two of E gives analytic rank two over K. It **does not** establish finite Sha(E/Q), triviality of Sha(E/Q), or the exact complex BSD leading-term formula for E. Nor does it establish integrality/nonvanishing of the necessary derived Heegner/Kato classes or the hypotheses of any higher-rank comparison theorem automatically.

The branch is a research audit, not a BSD proof. The main open work remains the global integral Selmer comparison and independent archimedean reciprocity.

## Reproduction

```bash
python3 verification/bsd389_twist_minus3_rank0_rational_certificate.py
```
