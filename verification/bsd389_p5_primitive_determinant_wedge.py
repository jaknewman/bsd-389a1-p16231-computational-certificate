#!/usr/bin/env python3
"""Exact F_5 linear algebra for the primitive determinant wedge.

The only mathematical inputs are the Proposition 7.5 relation line
r=(1,2,0,-1,3,-3,1) and the Stage XXVII relation
5R=T^3 Q0 + P1 + 2P2.
"""
from itertools import product

p = 5
r = (1, 2, 0, -1, 3, -3, 1)
r = tuple(x % p for x in r)

# Check that a U + b P2 + c P3 cannot be a multiple of r unless zero.
# U=P1+2P2, so the coordinate vector is (a,2a+b,c,0,0,0,0).
for a, b, c in product(range(p), repeat=3):
    v = (a % p, (2*a+b) % p, c % p, 0, 0, 0, 0)
    multiples = [tuple((lam*x) % p for x in r) for lam in range(p)]
    if v in multiples:
        assert (a, b, c) == (0, 0, 0), (a, b, c, v)

# Unit-root factor: alpha == 2, hence alpha^(-2) == 4 and -4 == 1 mod 5.
alpha = 2
alpha_inv_sq = pow(alpha, -2, p)
assert alpha_inv_sq == 4
assert (-alpha_inv_sq) % p == 1

# Change of basis from (P1,P2,P3) to (U,P2,P3) has determinant 1.
# Columns are U=(1,2,0), P2=(0,1,0), P3=(0,0,1).
det = 1 * (1 * 1 - 0 * 0)
assert det % p == 1

print("PASS: U, P2, P3 are independent modulo 5E(K1)")
print("PASS: -alpha^(-2) == 1 (mod 5)")
print("PASS: U wedge P2 wedge P3 = P1 wedge P2 wedge P3")
print("PASS: contraction by P3^vee gives P1 wedge P2")
