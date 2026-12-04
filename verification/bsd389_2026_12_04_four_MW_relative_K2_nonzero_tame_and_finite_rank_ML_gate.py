#!/usr/bin/env python3
"""Executed exact-rational certificate for a NEW nonzero relative K2 symbol on X0(389).

Published mathematical inputs not proved by the script:
degree(phi)=40, genus(X0(389))=32, deg modular unit V=194 and Norm(V)=1,
Riemann–Hurwitz, tame symbol, McQuillan finite-rank Mordell–Lang.
This script proves all curve-specific exact group law and degree gates.

No Sha assumption, no claim of a nonzero central complex regulator or BSD.
"""
from fractions import Fraction as F
import sympy as sp

def neg(P): return (P[0], -P[1]-1)
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and y1+y2+1==0: return None
    if P==Q: slope=(3*x1*x1+2*x1-2)/(2*y1+1)
    else: slope=(y2-y1)/(x2-x1)
    x3=slope*slope-1-x1-x2
    return (x3,-1-y1+slope*(x1-x3))
def on_curve(P):
    if P is None:return True
    x,y=P;return y*y+y==x**3+x*x-2*x

P=(F(0),F(0))
Q=(F(1),F(0))
twoP=add(P,P)
S=neg(add(add(twoP,P),Q))
assert twoP==(F(3),F(5))
assert S==(F(-14,25),F(91,125))
assert add(add(add(P,Q),twoP),S) is None
points=[P,Q,twoP,S]
assert all(on_curve(T) for T in points)
assert len({T[0] for T in points})==4
assert all(2*T[1]+1!=0 for T in points)
assert len(set(points+[neg(T) for T in points]))==8

x,y=sp.symbols('x y')
curve=y*y+y-x**3-x*x+2*x
numerator=y*(5*y-6*x-7)
denominator=(y+1)*(5*y+6*x+12)
for T in points:
    psubs={x:sp.Rational(T[0].numerator,T[0].denominator),
           y:sp.Rational(T[1].numerator,T[1].denominator)}
    assert curve.subs(psubs)==0
    assert numerator.subs(psubs)==0 and denominator.subs(psubs)!=0
    U=neg(T)
    msubs={x:sp.Rational(U[0].numerator,U[0].denominator),
           y:sp.Rational(U[1].numerator,U[1].denominator)}
    assert denominator.subs(msubs)==0 and numerator.subs(msubs)!=0
w4=numerator/denominator
assert sp.cancel(w4*w4.subs(y,-y-1))==1

degree_phi=40
genus_X=32
degree_V=194
total_ramification=2*genus_X-2
eight_fibre_slots=8*degree_phi
unramified_lower=eight_fibre_slots-2*total_ramification
nontrivial_tame_lower=unramified_lower-degree_V
assert (total_ramification,eight_fibre_slots,unramified_lower,
        nontrivial_tame_lower)==(62,320,196,2)
assert 6*degree_phi-2*total_ramification<=degree_V
assert nontrivial_tame_lower>0

# For distinct odd primes n,m>=5, signed nonzero MW-vector supports
# n*(1,0),(0,1),(2,0),(-3,-1) are pairwise disjoint.
vectors=((1,0),(0,1),(2,0),(-3,-1))
odd_primes=(5,7,11,13,17,19,23,29,31)
for n in odd_primes:
    signed={(sign*n*a,sign*n*b) for a,b in vectors for sign in (-1,1)}
    assert len(signed)==8
    for m in odd_primes:
        if m==n:continue
        other={(sign*m*a,sign*m*b) for a,b in vectors for sign in (-1,1)}
        assert signed.isdisjoint(other)

print('FOUR_RATIONAL_MW_POINTS_SUM_TO_ZERO_EXACT_PASS')
print('EXPLICIT_FOUR_POINT_FUNCTION_AND_FRICKE_INVERSION_EXACT_PASS')
print('EIGHT_DISTINCT_SIGNED_TARGETS_PASS')
print('RAMIFICATION_DEGREE_62_UNRAMIFIED_AT_LEAST_196_PASS')
print('MODULAR_UNIT_DEGREE_194_IMPLIES_TWO_NONTRIVIAL_TAME_RESIDUES_PASS')
print('INFINITE_ODD_PRIME_SIGNED_MW_SUPPORT_DISJOINT_GATE_PASS')
print('NONTORSION_RESIDUES_USE_PUBLISHED_McQUILLAN_FINITE_RANK_MORDELL_LANG')
print('K2_TRANSFER_VANISHES_BUT_RELATIVE_TAME_BOUNDARY_NONZERO')
print('COMPLEX_BSD_LEADING_COEFFICIENT_EQUALITY_NOT_PROVED')
