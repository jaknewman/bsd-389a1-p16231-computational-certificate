#!/usr/bin/env python3
"""Exact local input to global ray-class Selmer bound for E=389a1.

This checks the bad-prime split multiplicative group and the arithmetic
inequality for principal-unit conductor exponents. It does NOT compute any
p-division ray class group and does NOT prove Sha[p]=0.
"""
from math import gcd
P=389
a1,a2,a3,a4,a6=0,1,1,-2,0
b2=a1*a1+4*a2
b4=a1*a3+2*a4
b6=a3*a3+4*a6
b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
c4=b2*b2-24*b4
c6=-b2*b2*b2+36*b2*b4-216*b6
Delta=-b2*b2*b8-8*b4*b4*b4-27*b6*b6+9*b2*b4*b6
assert (b2,b4,b6,b8,c4,c6,Delta)==(4,-4,1,-3,112,-856,389)
assert c4**3-c6**2==1728*Delta
split_witness=95
assert split_witness**2%389==(-c6)%389
assert P-1==4*97
assert gcd(97,P)==1
for p in (5,7,11,13,97,101,107,599,16231):
    if p==389: continue
    exceptional=(P-1)%p==0
    assert exceptional==(p==97)
    for e in (1,p-1,p*(p-1),p*p-1):
        # strictly n>p*e/(p-1) ensures U^n is pth powers
        n=p*e//(p-1)+1
        assert n*(p-1)>p*e
        assert (n-e)*(p-1)>e
    print("BAD_PRIME_LOCAL_KUMMER_VANISHES" if not exceptional
          else "BAD_PRIME_TAME_MODULUS_REQUIRED",p)
print("C4_C6_DISCRIMINANT_SPLIT_I1_PASS",c4,c6,Delta,split_witness)
print("PRINCIPAL_UNITS_RAY_CONDUCTOR_FORMULA_PASS")
print("BOUNDARY: M_p multiplicity NOT computed; global Sha NOT proved")
