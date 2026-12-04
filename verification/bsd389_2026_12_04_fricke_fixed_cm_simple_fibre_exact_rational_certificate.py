#!/usr/bin/env python3
"""Exact rational interval: f(i/sqrt(389)) is negative, so the Fricke-fixed
CM point is a SIMPLE point of the degree-40 fibre of the optimal modular map
over O_E. No floating-point arithmetic, BSD assumption, or Sha data.

Independent proof that phi(i/sqrt(389))=O is in the paired math paper;
this executable checks ONLY nonramification via the nonzero differential.
"""
from fractions import Fraction as Q
from math import isqrt

S = 10**30
M = 120
def arctan_recip(q, m):
    sm = sum((Q((-1)**j, (2*j+1)*q**(2*j+1))
              for j in range(m)), Q(0))
    err = Q(1, (2*m+1)*q**(2*m+1))
    return (sm, sm+err) if m%2 == 0 else (sm-err, sm)

l5, h5 = arctan_recip(5, 35)
l239, h239 = arctan_recip(239, 8)
pi_lo, pi_hi = 16*l5-4*h239, 16*h5-4*l239
root = isqrt(389*10**60)
sqrt_lo, sqrt_hi = Q(root, 10**30), Q(root+1, 10**30)
klo, khi = 2*pi_lo/sqrt_hi, 2*pi_hi/sqrt_lo
assert Q(3,10) < klo < khi < Q(1,3)

def exp_negative_interval(x):
    assert 0 < x < 1
    t = Q(1)
    sm = t
    upper = None
    for j in range(1,26):
        t *= -x/j
        sm += t
        if j == 24:
            upper = sm
    return sm, upper

qlo = exp_negative_interval(khi)[0]
qhi = exp_negative_interval(klo)[1]
L = qlo.numerator*S//qlo.denominator
U = -(-qhi.numerator*S//qhi.denominator)
assert 0 < L < U < S

primes=[]
for n in range(2,M+1):
    if all(n%p for p in primes if p*p<=n):
        primes.append(n)
def trace(p):
    # Independent exhaustive solution count at each prime <=120
    count = 1+sum((y*y+y-x*x*x-x*x+2*x)%p == 0
                  for x in range(p) for y in range(p))
    return p+1-count

ap = {p:trace(p) for p in primes}
def an(n):
    rem=n
    ans=1
    for p in primes:
        if p*p > rem:
            break
        if rem%p:
            continue
        exponent=0
        while rem%p==0:
            rem//=p
            exponent+=1
        a0,a1=1,ap[p]
        for j in range(2,exponent+1):
            a0,a1=a1,ap[p]*a1-p*a0
        ans*=a1
    if rem>1:
        ans*=ap[rem]
    return ans

lo_power=hi_power=S
s_lo=s_hi=0
for n in range(1,M+1):
    lo_power=lo_power*L//S
    hi_power=-(-hi_power*U//S)
    a=an(n)
    if a>=0:
        s_lo+=a*lo_power
        s_hi+=a*hi_power
    else:
        s_lo+=a*hi_power
        s_hi+=a*lo_power

# Deligne/Hasse bound |a_n|<=2n for all good-prime n (n<=120<389).
q=Q(3,4)
tail=2*q**(M+1)*((M+1)-M*q)/(1-q)**2
lower=Q(s_lo,S)-tail
upper=Q(s_hi,S)+tail
assert Q('-0.917952789704940') < lower < upper < Q('-0.917952789703426')
assert Q(-23,25) < lower < upper < Q(-91,100)
print('FRICKE_CM_NEWFORM_VALUE_EXACT_RATIONAL_GATE_PASS')
print('RIGOROUS_OUTWARD_INTERVAL -0.917952789704940 < f(i/sqrt389) < -0.917952789703426')
print('CM_POINT_SIMPLE_IN_DEGREE40_FIBRE_O_PASS')
print('NO_CLAIM_ON_SECOND_MELLIN_VS_HEIGHT_DETERMINANT')
