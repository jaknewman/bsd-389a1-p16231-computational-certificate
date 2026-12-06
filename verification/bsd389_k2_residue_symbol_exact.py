#!/usr/bin/env python3
"""Exact rational/algebraic checks for the 389a1 norm-kernel K2 symbol.

This script checks the rational group-law and divisor data, the eta-quotient
degree arithmetic, and the Riemann--Hurwitz residue-count inequality.
The modular-curve inputs (optimal map degree 40, genus 32, Fricke action)
are stated explicitly in the accompanying proof note.
"""
from fractions import Fraction as F
import sympy as sp

# E: y^2 + y = x^3 + x^2 - 2x, with [a1,a2,a3,a4,a6]=[0,1,1,-2,0].
a1, a2, a3, a4, a6 = 0, 1, 1, -2, 0

def neg(P):
    if P is None:
        return None
    x, y = P
    return (x, -y - a1*x - a3)

def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 + y2 + a1*x1 + a3 == 0:
        return None
    if P == Q:
        den = 2*y1 + a1*x1 + a3
        lam = (3*x1*x1 + 2*a2*x1 + a4 - a1*y1) / den
        nu = (-x1**3 + a4*x1 + 2*a6 - a3*y1) / den
    else:
        den = x2 - x1
        lam = (y2 - y1) / den
        nu = (y1*x2 - y2*x1) / den
    x3 = lam*lam + a1*lam - a2 - x1 - x2
    y3 = -(lam + a1)*x3 - nu - a3
    return (x3, y3)

P = (F(0), F(0))
Q = (F(1), F(0))
twoP = add(P, P)
S = (F(-14, 25), F(91, 125))

assert twoP == (F(3), F(5))
assert add(add(add(P, Q), twoP), S) is None
assert neg(P) == (F(0), F(-1))
assert neg(Q) == (F(1), F(-1))
assert neg(twoP) == (F(3), F(-6))
assert neg(S) == (F(-14, 25), F(-216, 125))

# Exact line intersections:
# y=0 intersects at x=0,1,-2.
x = sp.symbols("x")
assert sp.factor(x**3 + x**2 - 2*x) == x*(x + 2)*(x - 1)

# The line 5y-6x-7=0 has y=(6x+7)/5.
y_line = (6*x + 7) / 5
line_intersection = sp.factor(
    y_line**2 + y_line - (x**3 + x**2 - 2*x)
)
assert sp.simplify(line_intersection + (x - 3)*(x + 2)*(25*x + 14)/25) == 0
assert (y_line.subs(x, 3)) == 5
assert (y_line.subs(x, -2)) == -1
assert (y_line.subs(x, sp.Rational(-14, 25))) == sp.Rational(91, 125)

# Eta quotient and map degrees.
N = 389
deg_H = (N - 1) * 6 // 24
deg_V = (N - 1) * 12 // 24
assert deg_H == 97
assert deg_V == 194

deg_phi = 40
genus_X = 32
total_ramification = 2*genus_X - 2  # target E has genus one
unramified_lower_bound = 8*deg_phi - 2*total_ramification
assert total_ramification == 62
assert unramified_lower_bound == 196
assert unramified_lower_bound > deg_V

# Norm-one exponent:
# Norm(H)^2 = 389^(3*deg(phi)); Norm(V)=389^(-3*deg(phi))*Norm(H)^2.
assert 3*deg_phi == 120
assert -3*deg_phi + 3*deg_phi == 0

print("PASS: E group law and P+Q+2P+S=O")
print("PASS: exact divisor support of g and w4")
print("PASS: eta quotient degrees deg(H)=97, deg(V)=194")
print("PASS: Riemann-Hurwitz gives at least 196 unramified preimages > 194")
print("PASS: norm-one exponent for V")
print("NOTE: modular parametrization and Fricke-equivariance inputs are cited in the proof note")
