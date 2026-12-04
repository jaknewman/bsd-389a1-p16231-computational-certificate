#!/usr/bin/env python3
"""Exact symbolic check of the rank-(2,1) geometric strict regulator sign.

For E=389a1 over Q(sqrt(-11)), the anticyclotomic height matrix has
Galois-parity pattern H. The *ordinary* 2x2 determinant is -Delta^2,
whereas the Iwasawa sesquilinear product flips the sign because
iota(T) = -T (mod T**2). This checks algebra, NOT height nonvanishing,
p-Sha finiteness, or an exact p-adic/complex BSD leading term.
"""
import sympy as sp

a, b, l1, l2, lS = sp.symbols("a b l1 l2 lS", nonzero=True)
H = sp.Matrix([[0, 0, a], [0, 0, b], [a, b, 0]])
B = sp.Matrix([[-l2/l1, -lS/l1, 1],
               [1,      0,      0],
               [0,      1,      0]])
G = (B.T * H * B)[:2, :2]
Delta = l1*b-l2*a
assert B.det() == 1
ordinary_normalized = sp.factor(l1**2 * G.det() / B.det()**2)
sesquilinear_normalized = -ordinary_normalized
assert sp.simplify(ordinary_normalized + Delta**2) == 0
assert sp.simplify(sesquilinear_normalized - Delta**2) == 0
T = sp.symbols("T")
iota_T = -T/(1+T)
assert sp.limit(iota_T/T, T, 0) == -1
print("RING_PRODUCT_NEGATIVE_DELTA_SQUARE_PASS")
print("SIGNED_SESQUILINEAR_DELTA_SQUARE_PASS")
print("NO_CLAIM_ON_DERIVED_HEEGNER_NONVANISHING_OR_SHA")
