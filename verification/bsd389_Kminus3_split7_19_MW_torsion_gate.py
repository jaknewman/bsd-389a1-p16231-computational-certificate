#!/usr/bin/env python3
"""Exact finite-field certificate for the torsion-free E(Q(sqrt(-3))) lemma.

E: y^2+y = x^3+x^2-2*x, conductor 389.
7 and 19 split in Q(sqrt(-3)); both have good reduction.
The group-theoretic proof that E(K) has no torsion additionally uses the
standard injectivity of reduction on prime-to-residue-characteristic torsion.
This script does NOT independently prove rank zero of the -3 twist or BSD.
"""
from math import gcd


def counts_by_x(p):
    return [
        sum((y*y + y - x*x*x - x*x + 2*x) % p == 0
            for y in range(p))
        for x in range(p)
    ]


for ell, expected in ((7, 13), (19, 15)):
    assert ell % 3 == 1, "prime is not split in Q(sqrt(-3))"
    assert 389 % ell != 0, "prime is bad for E"
    vector = counts_by_x(ell)
    total = sum(vector) + 1  # unique point at infinity
    assert total == expected, (ell, total, expected)
    print("SPLIT_GOOD_POINT_COUNT_PASS", ell, vector, total)

assert gcd(13, 15) == 1
# If torsion order is 7 or 19, use the other prime's reduction.
assert 15 % 7 != 0
assert 13 % 19 != 0
print("REDUCTION_EXCLUDES_EK_TORSION_PASS")
print("BOUNDARY: E(K)=E(Q) also needs proved rank E^(-3)(Q)=0")
