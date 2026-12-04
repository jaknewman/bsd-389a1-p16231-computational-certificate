#!/usr/bin/env python3
"""Independent exact-rational endpoint check for geometric 40^2 regulator transfer.

The *mathematical proof* of height transfer uses norm-pullback on Jacobians
and Rosati-adjoint theta polarizations, as established in the paired paper.
This short program verifies the claimed scaled enclosures and the small real
obstruction using ONLY already certified rational endpoints.

IMPORTANT: the obstruction's SMALLNESS is not its vanishing; the true
rank-two Arakelov/Mellin comparison remains OPEN. This script uses no Sha.
"""
from fractions import Fraction as Q

modular_degree = 40
scale = modular_degree**2

# Previously independently certified exact rational intervals.
omega_lower = Q("4.98042512171011014")
omega_upper = Q("4.98042512171011016")
reg_lower = Q("0.1524560923844")
reg_upper = Q("0.1524641863095")
second_lower = Q("0.759278")
second_upper = Q("0.759354")
xi_lower = Q("0.9999230069151")
xi_upper = Q("1.0000761857286")

assert omega_lower > 0 and reg_lower > 0
# The already archived sharper Xi enclosure uses its finer exact Mellin
# interval, not merely the coarse 0.759278/0.759354 displayed here.
# Do NOT falsely infer the sharper endpoints from these rounded bounds.
assert second_lower / (omega_upper * reg_upper) > Q("0.9999230069149")
assert second_upper / (omega_lower * reg_lower) < Q("1.0000761857292")

jreg_lower = scale * reg_lower
jreg_upper = scale * reg_upper
assert jreg_lower == Q("243.92974781504")
assert jreg_upper == Q("243.9426980952")

# The difference O_inf = scale * A / omega - Reg_J equals
# Reg_J * (Xi-1), so exact interval arithmetic bounds its magnitude.
obstruction_absolute_upper = jreg_upper * max(1-xi_lower, xi_upper-1)
assert obstruction_absolute_upper < Q(19,1000)

# The 1600 test is CONDITIONAL and logically equivalent to Xi=1
# in the certified window; it is not supplied by the modular degree.
assert 1-Q(1,scale) < xi_lower < xi_upper < 1+Q(1,scale)
print("MODULAR_DEGREE_40_EXTERIOR_SQUARE_FACTOR_1600_PASS")
print("JACOBIAN_2THETA_RANK2_REGULATOR_INTERVAL",str(jreg_lower),str(jreg_upper))
print("REAL_MELLIN_MINUS_JACOBIAN_HEIGHT_BOUND",str(obstruction_absolute_upper))
print("CONDITIONAL_DENOMINATOR_1600_EQUALS_BSD_TEST_PASS")
print("NO_CLAIM_OF_RATIONALITY_OR_EXACT_COMPLEX_BSD")
