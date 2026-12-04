#!/usr/bin/env python3
"""Independent NUMERICAL cross-check of the EXACT archimedean Fricke/Abel-Jacobi theorems.

For 389a1, the theorems Z(1)=L(E,1)/2=0 and
L''(E,1)/2=2*integral_1^infty Z(y)*log(y)/y dy are proved analytically,
NOT by this numerical computation. This script uses no LMFDB coefficients,
Sha/BSD assumptions, or p-adic computations.

Dependencies: mpmath. Coefficients a_n come from independent finite-field
point counting and Hecke recurrences. The p=389 bad Euler factor is used
only at exponent 1 (M=400). The two integral computations are independent.
"""
import math
from mpmath import mp

mp.dps = 45
N = 389
M = 400

primes = []
for k in range(2, M + 1):
    if all(k % p != 0 for p in primes if p * p <= k):
        primes.append(k)

def trace(p):
    # Number of solutions y^2+y = x^3+x^2-2x is 1+Legendre(1+4 RHS)
    total = 0
    for x in range(p):
        disc = (1 + 4*(x*x*x + x*x - 2*x)) % p
        e = pow(disc, (p-1)//2, p)
        total += 0 if disc == 0 else (1 if e == 1 else -1)
    return -total

ap = {p: trace(p) for p in primes}
assert ap[389] == 1

coeff = [0] * (M + 1)
coeff[1] = 1
for n in range(2, M + 1):
    rem = n
    ans = 1
    for p in primes:
        if p*p > rem:
            break
        if rem % p != 0:
            continue
        exponent = 0
        while rem % p == 0:
            rem //= p
            exponent += 1
        # All prime powers <=400 are good except exponent=1 at p=389.
        if p == 389:
            assert exponent == 1
        a0, a1 = 1, ap[p]
        for j in range(2, exponent + 1):
            a0, a1 = a1, ap[p]*a1 - p*a0
        ans *= a1
    if rem > 1:
        ans *= ap[rem]
    coeff[n] = ans

kappa = 2*mp.pi/mp.sqrt(N)
def f_scaled(y):
    return mp.fsum(mp.mpf(coeff[n])*mp.exp(-kappa*n*y)
                   for n in range(1, M+1))
def elliptic_log(y):
    return mp.fsum(mp.mpf(coeff[n])*mp.exp(-kappa*n*y)/n
                   for n in range(1, M+1))

# Certified by independent modular-symbol/analytic-rank theorem, NOT numerics.
Z1 = elliptic_log(1)
tail_bound = 2*mp.exp(-kappa*(M+1))/(1-mp.exp(-kappa))
assert abs(Z1) < mp.mpf('1e-40')
assert tail_bound < mp.mpf('1e-50')

panels = [1,2,4,8,16,32,64,128,256]
mellin_second = kappa * mp.quad(
    lambda y:f_scaled(y)*mp.log(y)**2, panels)
geodesic_moment = 2 * mp.quad(
    lambda y:elliptic_log(y)*mp.log(y)/y, panels)
assert abs(mellin_second-geodesic_moment) < mp.mpf('1e-30')
assert abs(mellin_second-mp.mpf('0.7593165002884267702301926079')) < mp.mpf('1e-25')

print('FRICKE_CM_GEODESIC_Z1_NEAR_ZERO_NUMERIC_CHECK',mp.nstr(Z1,32))
print('FRICKE_CM_QSERIES_TAIL_BOUND',mp.nstr(tail_bound,12))
print('ARCHIMEDEAN_SECOND_MELLIN_MOMENT',mp.nstr(mellin_second,32))
print('ARCHIMEDEAN_ABEL_JACOBI_PATH_MOMENT',mp.nstr(geodesic_moment,32))
print('EXACT_THEOREMS_REQUIRE_ANALYTIC_PROOF_NOT_NUMERICAL_CHECK')
print('NO_RANK_TWO_ARCHIMEDEAN_HEIGHT_RECIPROCITY_CLAIM')
