# Exact 2-primary gate for the rank-one twist E^{-11}.
# Run: sage -python verification/bsd389_twist_minus11_sha2_simon.py
#
# The displayed model is the integral twist model used in the BSD project:
#   y^2 + y = x^3 - 11*x^2 - 242*x - 333.
# It is Q-isomorphic to LMFDB 47069h1 via x_LMFDB=x-4, y_LMFDB=y.
#
# Sage's two_selmer_bound() uses a certified 2-descent to bound
# dim_F2 Sha(E^{-11}/Q)[2]. A returned bound 0 forces Sha[2]=0 and, since
# rank-one Gross-Zagier–Kolyvagin gives finiteness, the whole 2-primary part
# is zero.
#
# This file is a gate specification only. No PASS is asserted until it is run.

from sage.all import EllipticCurve, QQ, ZZ, PolynomialRing

E = EllipticCurve(QQ, [0, -11, 1, -242, -333])
assert ZZ(E.conductor()) == 47069
assert E.ainvs() == (0, -11, 1, -242, -333)

Q_D = E(QQ(-11)/4, QQ(117)/8)
assert not Q_D.is_zero()
assert E.torsion_subgroup().order() == 1
assert E.rank(proof=True) == 1

R = PolynomialRing(QQ, 'x')
x = R.gen()
# The 2-division polynomial in this model is the cubic on the right after
# completing the square: 4*x^3 - 44*x^2 - 968*x - 1331.
f2 = 4*x**3 - 44*x**2 - 968*x - 1331
assert not f2.roots(ring=QQ), "Unexpected rational 2-torsion"

print("TWIST_MINUS11_CURVE_PASS", E.ainvs(), flush=True)
print("TWIST_MINUS11_QD_PASS", Q_D, flush=True)

b = int(E.sha().two_selmer_bound())
print("TWIST_MINUS11_SHA2_TORSION_DIMENSION_UPPER_BOUND", b, flush=True)
if b == 0:
    print("TWIST_MINUS11_SHA_2_PRIMARY_ZERO_PASS", flush=True)
else:
    print("TWIST_MINUS11_SHA_2_PRIMARY_NOT_CLOSED", b, flush=True)
    print("A higher 2-descent / Cassels pairing is required.", flush=True)
