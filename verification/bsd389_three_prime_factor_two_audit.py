#!/usr/bin/env python3
"""Exact arithmetic audit of Monroe v15's first |S|=3 coefficient."""
from fractions import Fraction
from math import log

N = 389
Dabs = 11
m = 5447
n = 154
d = 154
assert m * Dabs - n * N == 11
assert n // d == 1 and n % d == 0
assert n % 11 == 0

def representations_norm(t):
    """Count O_K elements of norm t modulo simultaneous sign."""
    reps = set()
    # x^2 + 11*y^2 = 4t, x == y mod 2.
    bound_y = int((4*t // 11)**0.5) + 2
    for y in range(-bound_y, bound_y+1):
        rem = 4*t - 11*y*y
        if rem < 0:
            continue
        x0 = int(rem**0.5)
        for x in {x0, -x0}:
            if x*x == rem and (x-y) % 2 == 0:
                reps.add((x,y))
    # quotient by (x,y) ~ (-x,-y)
    return len({min((x,y),(-x,-y)) for x,y in reps})

r1 = representations_norm(1)
r11 = representations_norm(11)
delta = 2
count = delta * r11 * r1
assert (r1, r11, count) == (1,1,2)

L = (2*log(2))*(2*log(7))*log(11)
assert abs(3*L - 77.62287023322594) < 1e-10
assert abs(6*L - 155.24574046645188) < 1e-10
assert abs(12*L - 310.49148093290376) < 1e-10

print("PASS: M=11, n/d=1, delta=2")
print("PASS: r(1)=r(11)=1; Theorem 18.4 count = 2")
print("per-class 3L aggregate:", 3*count*L)
print("per-class 6L aggregate:", 6*count*L)
print("§18.3 stated aggregate:", 6*L)
print("FACTOR_TWO_CONFLICT: 2 classes x 6L = 12L, but §18.3 states 6L")
