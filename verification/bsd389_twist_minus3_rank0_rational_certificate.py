#!/usr/bin/env python3
"""Rigorous rational nonvanishing certificate for L(389a1 twisted by -3, 1).

Only Python's standard library is needed. The pi interval is derived from
Machin's formula and alternating arctan series, rather than asserted.
Proof inputs: modularity, weight-two functional equation with sign +1,
Hecke relations and |a_n| <= 2n.
"""
from fractions import Fraction as Q
from math import factorial, isqrt

LIMIT = 100
N_TWIST = 389 * 3 * 3


def arctan_reciprocal_bounds(q, terms):
    s = sum(((-1)**j * Q(1, (2*j+1)*q**(2*j+1))
             for j in range(terms)), Q(0))
    err = Q(1, (2*terms+1)*q**(2*terms+1))
    return (s, s+err) if terms % 2 == 0 else (s-err, s)


# Machin identity: pi = 16 atan(1/5) - 4 atan(1/239).
l5, h5 = arctan_reciprocal_bounds(5, 15)
l239, h239 = arctan_reciprocal_bounds(239, 5)
pi_lo, pi_hi = 16*l5-4*h239, 16*h5-4*l239
assert Q(314159, 100000) < pi_lo < pi_hi < Q(314160, 100000)

# Exact square-root comparison; k = 2*pi / sqrt(3501).
assert 59169**2 < N_TWIST*1000**2 < 59170**2
KLO, KHI = Q(10618, 100000), Q(10621, 100000)
assert 2*pi_lo / Q(59170, 1000) > KLO
assert 2*pi_hi / Q(59169, 1000) < KHI


def primes_up_to(n):
    flags = [True]*(n+1)
    flags[0] = flags[1] = False
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            for m in range(k*k, n+1, k):
                flags[m] = False
    return [k for k in range(2, n+1) if flags[k]]


def a_prime(p):
    affine = 0
    for x in range(p):
        rhs = (x*x*x + x*x - 2*x) % p
        for y in range(p):
            affine += (y*y + y - rhs) % p == 0
    return p - affine  # a_p = p+1-(affine+1)


PRIMES = primes_up_to(LIMIT)
AP = {p: a_prime(p) for p in PRIMES}


def a_n(n):
    if n == 1:
        return 1
    value, remaining = 1, n
    for p in PRIMES:
        if p*p > remaining:
            break
        if remaining % p == 0:
            power = 0
            while remaining % p == 0:
                remaining //= p
                power += 1
            u, v = 1, AP[p]
            for _ in range(2, power+1):
                u, v = v, AP[p]*v - p*u
            value *= v
    if remaining > 1:
        value *= AP[remaining]
    return value


def exp_neg_bounds(x):
    # Taylor polynomial of degree 60 for exp(-x), with Lagrange error.
    assert x >= 0
    term, total = Q(1), Q(1)
    for j in range(1, 61):
        term *= -x/j
        total += term
    err = x**61/factorial(61)
    return max(Q(0), total-err), total+err


lo = hi = Q(0)
for n in range(1, LIMIT+1):
    chi = 0 if n % 3 == 0 else (1 if n % 3 == 1 else -1)
    c = Q(2*a_n(n)*chi, n)
    if c == 0:
        continue
    exp_lo = exp_neg_bounds(KHI*n)[0]
    exp_hi = exp_neg_bounds(KLO*n)[1]
    if c > 0:
        lo += c*exp_lo
        hi += c*exp_hi
    else:
        lo += c*exp_hi
        hi += c*exp_lo

# |a_n| <= 2n; sum_{n>LIMIT} 2|a_n|exp(-k*n)/n <=
# 4 exp(-k*(LIMIT+1))/(1-exp(-k)) <= 4 exp(-k*(LIMIT+1))*(1+k)/k.
tail_exp = exp_neg_bounds(KLO*(LIMIT+1))[1]
tail = 4*tail_exp*(1+KLO)/KLO
lo -= tail
hi += tail

print('CONDUCTOR', N_TWIST, 'K_RANGE', float(KLO), float(KHI))
print('RIGOROUS_L_INTERVAL', float(lo), float(hi))
print('TAIL_BOUND', float(tail))
assert lo > Q(9, 2) and hi < Q(23, 5)
print('CERTIFIED_NONVANISHING_PASS 9/2 < L(E^(-3),1) < 23/5')
