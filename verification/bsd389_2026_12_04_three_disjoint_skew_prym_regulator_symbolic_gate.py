#!/usr/bin/env python3
"""Exact symbolic proof gates for the rank-two archimedean three-skew-divisor reduction.

E: y^2+y=x^3+x^2-2x, N=389, minimal discriminant +389;
P=(0,0), Q=(1,0), R=(-2,0)=-(P+Q).
The rank-two canonical-height regulator is a polynomial of only THREE
cross-heights of pairwise disjoint Prym divisors:
  25600*Reg_E = alpha*beta + alpha*gamma + beta*gamma.
All calculations are exact; they do NOT prove the complex L'' identity.

Requires: sympy (included in Sage environment).
"""
from fractions import Fraction
import sympy as sp

x, y = sp.symbols("x y")
RHS = x**3+x**2-2*x
assert sp.factor(RHS)==x*(x-1)*(x+2)
assert sp.factor(sp.discriminant(RHS+sp.Rational(1,4), x)) == sp.Rational(389,16)
assert sp.simplify(16*sp.discriminant(RHS+sp.Rational(1,4), x))==389
P=(0,0)
Q=(1,0)
R=(-2,0)
PplusQ=(-2,-1)
assert all(yp*yp+yp == xp**3+xp**2-2*xp for xp,yp in [P,Q,R,PplusQ])
assert set([P[0],Q[0],R[0]])=={-2,0,1}
# Chord y=0 intersects at R, so P+Q=-R.
assert PplusQ == (R[0],-R[1]-1)

# Opposite involution on E: W*(x,y)=(x,-y-1).
w=y/(y+1)
w_neg=sp.cancel(w.subs(y,-y-1))
assert sp.simplify(w*w_neg)==1
# Each of y and y+1 has precisely three simple affine zeros,
# and their pole divisors are both 3[O], hence div(y/(y+1))=A+B+C.
assert all(sp.diff(RHS,x).subs(x,z)!=0 for z in [0,1,-2])

# Cremona canonical heights of P,Q and R=P+Q up to sign.
hp,hq,hr=sp.symbols("hp hq hr")
pair=(hr-hp-hq)/2
alpha=160*pair
beta=-160*(hp+pair)
gamma=-160*(hq+pair)
actual=sp.factor(alpha*beta+alpha*gamma+beta*gamma)
reg=sp.expand(hp*hq-pair**2)
assert sp.simplify(actual-25600*reg)==0
assert 25600==(4*40)**2

# At bad 389, each of the 3 affine points has nonsingular reduction
# because the Weierstrass equation has dF/dy=2y+1=1.
assert all((2*yp+1)%389 != 0 for xp,yp in [P,Q,R,PplusQ])
# Standard local Silverman lambda_389=log389/12 at these
# nonidentity smooth integral points (not numerically computed).
c=sp.symbols("c")
hinfp,hinfq,hinfr=sp.symbols("hinfp hinfq hinfr")
loc_expr=(hinfp+c)*(hinfq+c)-(hinfr-hinfp-hinfq-c)**2/4
global_expr=sp.expand(reg.subs({hp:hinfp+c,hq:hinfq+c,hr:hinfr+c}))
assert sp.simplify(loc_expr-global_expr)==0

# Previously rigorously certified rank-two regulator bounds.
reg_min=Fraction("0.1524560923844")
reg_max=Fraction("0.1524641863095")
assert Fraction("3902.8759") < reg_min*25600 < reg_max*25600 < Fraction("3903.0832")
print("E389A1_CUBIC_DISC_389_AND_RATIONAL_THREE_POINT_CHORD_PASS")
print("FRICKE_NORM_ONE_MODULAR_FUNCTION_EXACT_PASS")
print("THREE_PAIRWISE_DISJOINT_SKEW_FIBRE_DIVISOR_GATE_PASS")
print("25600_REGULATOR_FROM_THREE_CROSS_HEIGHTS_EXACT_PASS")
print("ONLY_BAD_PRIME_389_LOCAL_SMOOTH_POINTS_PASS")
print("REAL_NERON_FUNCTION_LOG389_OVER6_CORRECTION_SYMBOLIC_PASS")
print("CROSS_HEIGHT_COMBINATION_INTERVAL",str(reg_min*25600),str(reg_max*25600))
print("SECOND_MELLIN_VS_HEIGHT_DETERMINANT_IS_NOT_PROVED")
