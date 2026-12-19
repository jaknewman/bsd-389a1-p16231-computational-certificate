#!/usr/bin/env sage
# Reproducibility record for the rank-zero twist B = E^77.
#
# Run from the repository root:
#     sage verification/bsd389_twist77_rankzero_sage.py
#
# This script reproduces the Sage inputs used in
# paper/bsd389_2026_12_19_twist77_rankzero_bsd.tex.
# The theorem applications (Stevens twisting, the X_1/X_0 comparison,
# Kolyvagin, restriction-corestriction) are explained in that appendix;
# this script records their computational hypotheses and outputs.

from sage.all import *

E = EllipticCurve(QQ, [0, 1, 1, -2, 0]).minimal_model()
A = EllipticCurve(QQ, [0, -11, 1, -242, -333]).minimal_model()
B = EllipticCurve(QQ, [0, -1, 1, -13834, 456917]).minimal_model()

print("=== TWIST IDENTIFICATIONS ===")
print("A = E^(-11):", A.is_isomorphic(E.quadratic_twist(-11).minimal_model()))
print("B = E^(77):", B.is_isomorphic(E.quadratic_twist(77).minimal_model()))
print("B = A^(-7):", B.is_isomorphic(A.quadratic_twist(-7).minimal_model()))

print("\n=== BASE CURVE E ===")
print("Conductor:", E.conductor())
print("Root number:", E.root_number())
print("Isogeny class size:", len(E.isogeny_class(algorithm="sage").curves))
print("Torsion order:", E.torsion_order())
print("CM:", E.has_cm())
assert E.conductor() == 389
assert E.root_number() == 1
assert E.torsion_order() == 1

print("\n=== RANK-ZERO TWIST B ===")
print("Conductor:", B.conductor())
print("Minimal model:", B.is_minimal())
print("Discriminant:", B.discriminant())
print("Rank (proof=True):", B.rank(proof=True))
print("Root number:", B.root_number())
print("Real components:", B.real_components())
print("Torsion order:", B.torsion_order())
print("Tamagawa numbers:", B.tamagawa_numbers())
print("Tamagawa product:", B.tamagawa_product())
print("CM:", B.has_cm())

iso = B.isogeny_class(algorithm="sage")
print("Isogeny class size:", len(iso.curves))
print("Isogeny class curves:", [C.ainvs() for C in iso.curves])
assert B.conductor() == 2306381
assert B.is_minimal()
assert B.rank(proof=True) == 0
assert B.root_number() == 1
assert B.real_components() == 2
assert B.torsion_order() == 1
assert B.tamagawa_product() == 4
assert not B.has_cm()
assert len(iso.curves) == 1

print("\nLocal data:")
for datum in B.local_data():
    print(datum)

print("\n=== MANIN CONSTANT / L-VALUE ===")
try:
    print("Sage Manin constant:", B.manin_constant())
except Exception as err:
    print("Sage Manin constant unavailable:", type(err).__name__, str(err))

Lratio = B.lseries().L_ratio()
print("L_ratio (exact rational):", Lratio)
print("L_ratio equals 4:", Lratio == 4)
assert Lratio == 4

print("\n=== SHA(B/Q): 2-SELmer INPUT ===")
two_rank_B = B.sha().two_selmer_bound()
print("dim_F2 Sha(B/Q)[2]:", two_rank_B)
assert two_rank_B == 0

print("\n=== RANK-ONE COMPANION A ===")
print("Conductor:", A.conductor())
print("Minimal model:", A.is_minimal())
print("Discriminant:", A.discriminant())
print("Rank (proof=True):", A.rank(proof=True))
print("Root number:", A.root_number())
print("Torsion order:", A.torsion_order())
print("Tamagawa numbers:", A.tamagawa_numbers())
print("Tamagawa product:", A.tamagawa_product())
print("Heegner hypothesis D=-7:", A.heegner_hypothesis(-7))
print("Kolyvagin bound D=-7:", A.sha().bound_kolyvagin(-7))
print("Heegner index interval D=-7:", A.heegner_index(-7))
print("2-rank Sha(A/Q):", A.sha().two_selmer_bound())
assert A.conductor() == 47069
assert A.rank(proof=True) == 1
assert A.root_number() == -1

try:
    print("Sage Manin constant for A:", A.manin_constant())
except Exception as err:
    print("Sage Manin constant for A unavailable:", type(err).__name__, str(err))

print("\nCertified derivative enclosure for A:")
L1, err = A.lseries().deriv_at1(6000, prec=200)
print("L'(A,1):", L1)
print("Error bound:", err)
print("Strictly positive lower bound:", L1 - err > 0)
assert L1 - err > 0
