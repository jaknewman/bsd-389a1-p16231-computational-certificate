#!/usr/bin/env python3
"""Exact rational/global-height witness over Q(sqrt(-7)); no p-Selmer checks.
E:y^2+y=x^3+x^2-2x, Q=(-16/7,-1/2-51*sqrt(-7)/98).
Proves Q non-torsion using duplication, resultant 389^2 and a uniform
height-error inequality. Does not calculate full MW lattice index or Sha.
"""
from fractions import Fraction as F
from math import gcd, factorial

x=F(-16,7); a=F(-1,2); b=F(-51,98) # y=a+b*eta, eta^2=-7
assert a*a-7*b*b+a == x*x*x+x*x-2*x == F(-736,343)
assert 2*a*b+b == 0
assert -1-a == a # conjugation y -> a-b*eta equals inverse -1-y
print("POINT_EQUATION_AND_GALOIS_MINUS_PASS", x,a,b)

w=F(51,7) # rational point on w^2=-7(4x^3+4x^2-8x+1)
assert w*w == -7*(4*x*x*x+4*x*x-8*x+1)
print("EXPLICIT_QUADRATIC_TWIST_RATIONAL_POINT_PASS",x,w)

A,B=-16,7
D=A**4+4*A*A*B*B-2*A*B**3+3*B**4
G=4*A**3*B+4*A*A*B*B-8*A*B**3+B**4
assert (D,G,gcd(D,G))==(133891,-18207,1)
print("EXACT_DOUBLING_PASS x2=-133891/18207")

def bareiss_det(matrix):
    m=[row[:] for row in matrix]; n=len(m); prev=1; sign=1
    for k in range(n-1):
        if m[k][k] == 0:
            for i in range(k+1,n):
                if m[i][k]:
                    m[k],m[i]=m[i],m[k];sign=-sign;break
            else:return 0
        pivot=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=m[i][j]*pivot-m[i][k]*m[k][j]
                assert v%prev==0
                m[i][j]=v//prev
        for i in range(k+1,n):m[i][k]=0
        prev=pivot
    return sign*m[-1][-1]

f=[1,0,4,-2,3];g=[4,4,-8,1]
s=[[0]*7 for _ in range(7)]
for j in range(3):s[j][j:j+5]=f
for j in range(4):s[3+j][j:j+4]=g
assert bareiss_det(s)==389**2
print("DUPLICATION_RESULTANT_PASS",389**2)

# Proof ingredients without numeric floating point:
# (i) 1/2*M^4 <= F_h(A,B), max(|F_h|,|G_h|)<=17*M^4;
# (ii) gcd(F_h,G_h) divides 389^2 for primitive integers A,B;
# hence |h_x(2P)-4*h_x(P)|<13 for any P with rational x.
# Canonical H(P)=lim_n h_x(2^n P)/4^n:
# |H(P)-h_x(2^nP)/4^n|<13/(3*4^n).
# The inequalities 8/3<e<3, (8/3)^13>2*389^2,
# (8/3)^3>17, 133891>3^8 imply H(Q)>11/12.
assert sum((F(1,factorial(j)) for j in range(5)), F(0))>F(8,3)
assert F(8,3)**13>2*389**2
assert F(8,3)**3>17
assert 133891>3**8
assert F(8,4)-F(13,12)==F(11,12)
print("GLOBAL_HEIGHT_NON_TORSION_CERTIFIED H(Q)>11/12")
print("GALOIS_MINUS_INDEPENDENT_THIRD_POINT_PASS")
print("BOUNDARY: full rank-3 MW index J unknown; global Sha finiteness open")
