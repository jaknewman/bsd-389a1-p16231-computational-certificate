#!/usr/bin/env python3
"""Independent exact-rational enclosure of the full real Neron period of 389a1.
E: y^2+y = x^3+x^2-2x. The minimal discriminant is +389, so
E(R) has two connected components. Hence Omega_E=2*pi/AGM(sqrt(e1-e3),sqrt(e1-e2))
for the ordered roots e3<e2<e1 of P=x^3+x^2-2x+1/4.
All decisive inequalities are exact Fraction comparisons, not floating point.
"""
from fractions import Fraction as Q
from math import isqrt

S=10**35

def poly(x):return x*x*x+x*x-2*x+Q(1,4)

def isolate(lo,hi,n=145):
    lo,hi=Q(lo),Q(hi)
    assert poly(lo)*poly(hi)<0
    for _ in range(n):
        mid=(lo+hi)/2
        if poly(lo)*poly(mid)<0:hi=mid
        else:lo=mid
    assert poly(lo)*poly(hi)<0
    return lo,hi

def sqrt_interval(q):
    assert q>0
    m=isqrt((q.numerator*S*S)//q.denominator)
    assert m*m*q.denominator<=q.numerator*S*S
    assert (m+1)*(m+1)*q.denominator>q.numerator*S*S
    return Q(m,S),Q(m+1,S)

def atan_recip(q,n):
    a=sum((Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),Q(0))
    e=Q(1,(2*n+1)*q**(2*n+1))
    return (a,a+e) if n%2==0 else (a-e,a)

lo5,hi5=atan_recip(5,35)
lo239,hi239=atan_recip(239,8)
pi_lo,pi_hi=16*lo5-4*hi239,16*hi5-4*lo239
assert Q(3141592653589793,10**15)<pi_hi
assert Q(3141592653589793,10**15)<pi_lo<pi_hi<Q(3141592653589794,10**15)

root3=isolate(-3,-2)
root2=isolate(0,Q(1,2))
root1=isolate(Q(3,4),1)
assert root3[1]<root2[0]<root2[1]<root1[0]

a_lo=sqrt_interval(root1[0]-root3[1])[0]
a_hi=sqrt_interval(root1[1]-root3[0])[1]
b_lo=sqrt_interval(root1[0]-root2[1])[0]
b_hi=sqrt_interval(root1[1]-root2[0])[1]
assert b_hi<a_lo

for i in range(10):
    a_lo,a_hi,b_lo,b_hi=(a_lo+b_lo)/2,(a_hi+b_hi)/2, sqrt_interval(a_lo*b_lo)[0],sqrt_interval(a_hi*b_hi)[1]
    assert b_lo<=a_hi

Omega_lo,Omega_hi=2*pi_lo/a_hi,2*pi_hi/b_lo
assert Q(49804,10000)<Omega_lo<Omega_hi<Q(49805,10000)
assert Q(498042512171011014,10**17)<Omega_lo
assert Omega_hi<Q(498042512171011016,10**17)

print('MINIMAL_DISCRIMINANT_PLUS_389_TWO_REAL_COMPONENTS_PASS')
for name,br in [('e3',root3),('e2',root2),('e1',root1)]:
    print('ROOT_BRACKET',name,float(br[0]),float(br[1]))
print('REAL_NERON_PERIOD_EXACT_INTERVAL',repr(float(Omega_lo)),repr(float(Omega_hi)))
print('REAL_PERIOD_PASS 4.9804 < Omega_E < 4.9805')
print('REAL_PERIOD_ULTRASHARP_PASS')
print('NOTE: does not certify canonical height regulator nor Xi_E rationality')
