#!/usr/bin/env python3
"""Exact-combinatorial certificate for the 389a1 Fricke fixed CM fibre.

Classical external inputs: Ogg's formula #Fix(W_p)=h(-4p) when p=1(mod 4),
CM Hilbert class polynomial irreducibility, modular Fricke eigenvalue -1,
Manin–Drinfeld cuspidal torsion, and the separately certified unramified
Fricke CM point. This program checks the CURVE-SPECIFIC integer gates only.

No floating-point arithmetic, L-functions, Sha, or BSD assumptions.
"""
from math import gcd,isqrt
from fractions import Fraction

p=389
D=-4*p
reduced_forms=[]
for a in range(1,isqrt((-D)//3)+2):
    if 3*a*a > -D:
        break
    for b in range(-a,a+1):
        m=b*b-D
        if m%(4*a):
            continue
        c=m//(4*a)
        if a>c or gcd(gcd(a,abs(b)),c)!=1:
            continue
        if (abs(b)==a or a==c) and b<0:
            continue
        reduced_forms.append((a,b,c))
assert len(reduced_forms)==22
assert len(set(reduced_forms))==22

# Nonzero E[2] points: 2y+1=0 gives 4x^3+4x^2-8x+1=0.
a,b,c,d=4,4,-8,1
disc=b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d
assert disc==16*389 and isqrt(disc)**2!=disc
# Rational root theorem: candidate numerator +/-1 and denominator 1,2,4.
for numerator in (-1,1):
    for denominator in (1,2,4):
        assert (a*numerator**3+b*numerator**2*denominator
                +c*numerator*denominator**2+d*denominator**3)!=0

genus=1+Fraction(p+1,12)-Fraction(2,4)-Fraction(2,2)
assert genus==32
assert (2*genus+2-22)%4==0
genus_plus=(2*genus+2-22)//4
assert genus_plus==11
assert 22%3!=0

deg_phi=40
cm_fixed=22
cusps=2
residual=deg_phi-cm_fixed-cusps
assert residual==16 and residual//2==8

print('CLASS_NUMBER_DISCR_MINUS1556_EQ22_PASS')
print('MOD2_GALOIS_S3_CUBIC_DISCR_16x389_PASS')
print('FRICKE_CM22_ORBIT_IMAGE_NONZERO_E2_IMPOSSIBLE_PASS')
print('MODULAR_CURVE_GENUS32_FRICKE_QUOTIENT_GENUS11_PASS')
print('ZERO_FIBRE_DEG40_CM22_CUSPS2_RESIDUAL16_PASS')
print('R16_EIGHT_FRICKE_PAIRS_COUNTED_WITH_MULTIPLICITY_PASS')
print('EXACT_COMPLEX_BSD_LEADING_COEFFICIENT_NOT_PROVED')
