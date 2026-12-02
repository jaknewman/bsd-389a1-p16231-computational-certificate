#!/usr/bin/env python3
"""Global 2-saturation of the explicitly constructed rank-3 E(K) sublattice.
K=Q(sqrt(-7)); exact rational quadratic-field arithmetic and factorization
of seven 2-division quartics over K. Requires sympy. NO p-Selmer checks.
"""
from fractions import Fraction as F
import sympy as sp

class K:
    def __init__(self,a,b=0): self.a=F(a); self.b=F(b)
    def __add__(x,y):
        y=Kify(y); return K(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return K(-x.a,-x.b)
    def __sub__(x,y):return x+-Kify(y)
    def __rsub__(x,y):return Kify(y)+-x
    def __mul__(x,y):
        y=Kify(y); return K(x.a*y.a-7*x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def inv(x):
        d=x.a*x.a+7*x.b*x.b
        return K(x.a/d,-x.b/d)
    def __truediv__(x,y):return x*Kify(y).inv()
    def __rtruediv__(x,y):return Kify(y)*x.inv()
    def __eq__(x,y):
        y=Kify(y);return x.a==y.a and x.b==y.b
    def __repr__(x):return f'[{x.a},{x.b}]'

def Kify(x):return x if isinstance(x,K) else K(x)

def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x1,y1=P;x2,y2=Q
    if x1==x2:
        if y1==-y2-1:return None
        slope=(3*x1*x1+2*x1-2)/(2*y1+1)
    else:
        slope=(y2-y1)/(x2-x1)
    nu=y1-slope*x1
    x3=slope*slope-1-x1-x2
    y3=-slope*x3-nu-1
    assert y3*y3+y3==x3*x3*x3+x3*x3-2*x3
    return x3,y3


# E(K)[2]=0: every 2-torsion point has y=-1/2, so x is a root
# of 4x^3+4x^2-8x+1. Rational-root theorem shows this irreducible cubic
# has no root over Q and hence none in the quadratic field K.
for root in (F(1),F(-1),F(1,2),F(-1,2),F(1,4),F(-1,4)):
    assert 4*root**3+4*root**2-8*root+1 != 0
print("NO_EK_TWO_TORSION_PASS")

P1=(K(0),K(0));P2=(K(1),K(0))
Q=(K(F(-16,7)),K(F(-1,2),F(-51,98)))
eta=sp.sqrt(-7);X=sp.symbols('X')
Fdup=X**4+4*X**2-2*X+3
Gdup=4*X**3+4*X**2-8*X+1
for mask in range(1,8):
    S=None
    for i,P in enumerate((P1,P2,Q)):
        if mask&(1<<i):S=add(S,P)
    assert S is not None
    xs=S[0]
    xpoly=sp.Rational(xs.a.numerator,xs.a.denominator)+sp.Rational(xs.b.numerator,xs.b.denominator)*eta
    cont,factors=sp.factor_list(Fdup-xpoly*Gdup,extension=eta)
    assert len(factors)==1 and sp.degree(factors[0][0],X)==4 and factors[0][1]==1,(mask,factors)
    print("GLOBAL_QUARTIC_IRREDUCIBLE_PASS",mask,"x",xs)
print("RANK3_MW_SUBLATTICE_TWO_SATURATED_PASS")
print("LOGICAL_BOUNDARY: odd index, true Selmer Fitting control, and BSD remain open")
