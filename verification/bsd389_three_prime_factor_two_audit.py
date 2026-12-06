#!/usr/bin/env python3
"""Exact arithmetic audit of Monroe v15's first |S|=3 coefficient."""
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
    bound_y = int((4*t // 11)**0.5) + 2
    for y in range(-bound_y, bound_y+1):
        rem = 4*t - 11*y*y
        if rem < 0:
            continue
        x0 = int(rem**0.5)
        for x in {x0, -x0}:
            if x*x == rem and (x-y) % 2 == 0:
                reps.add((x,y))
    return len({min((x,y),(-x,-y)) for x,y in reps})

r1 = representations_norm(1)
r11 = representations_norm(11)
delta = 2
count = delta * r11 * r1
assert (r1, r11, count) == (1,1,2)

ell2 = 2*log(2)
ell7 = 2*log(7)
ell11 = log(11)  # v_11(n)=1; no factor 2 at the ramified prime
L = ell2*ell7*ell11
per_pair = 6*L
total = count*per_pair
page36_per_pair = 3*(2*log(2))*(2*log(7))*(2*log(11))
assert abs(per_pair - page36_per_pair) < 1e-12
assert abs(total - 155.24574046645188) < 1e-10

print("PASS: M=11, n/d=1, delta=2")
print("PASS: r(1)=r(11)=1; Theorem 18.4 count = 2")
print("PASS: ell_11=log(11), not 2log(11)")
print("PASS: Proposition 17.2 per-pair weight equals §18.3 display")
print("PASS: total =", total)
