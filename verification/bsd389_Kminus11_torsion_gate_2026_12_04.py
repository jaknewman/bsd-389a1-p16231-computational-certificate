#!/usr/bin/env python3
"""Exact elementary certificate: E(Q(sqrt(-11))) has trivial torsion.

E: y^2+y=x^3+x^2-2x, discriminant 389. 5 and 23 split in
Q(sqrt(-11)) and E has good reduction at them. Their residue fields
are F_5 and F_23. As e=1<p-1, reduction is injective on the entire
torsion subgroup at both primes, so its order divides gcd of counts.
"""
from math import gcd


def count(p):
    return 1 + sum(
        1 for x in range(p) for y in range(p)
        if (y*y + y - (x*x*x + x*x - 2*x)) % p == 0
    )


def check(p, sqrt_d, want, residue_S):
    assert (sqrt_d*sqrt_d + 11) % p == 0, 'not split'
    assert 389 % p, 'bad reduction'
    n = count(p)
    assert n == want
    inv = lambda a: pow(a, -1, p)
    x, y = inv(4), (-inv(2) + sqrt_d*inv(8)) % p
    assert (x, y) == residue_S
    assert (y*y + y - x*x*x - x*x + 2*x) % p == 0
    print(f'E(F_{p})={n}, sqrt(-11)={sqrt_d}, Smodp={residue_S}')
    return n


n1 = check(5, 2, 9, (4, 1))
n2 = check(23, 9, 28, (6, 15))
assert gcd(n1,n2) == 1
print('TORSION_E_Qsqrtminus11_ZERO_PASS', gcd(n1,n2))
print('CLASSICAL_HEEGNER_TRACE_ZERO: mathematical consequence of Gross-Zagier plus analytic rank E/K=3; not a computational test')
