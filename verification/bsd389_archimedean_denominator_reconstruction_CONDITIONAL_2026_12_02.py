#!/usr/bin/env python3
"""Exact implication test, NOT a proof of rationality or of the input periods.

A := L''(E,1)/2 is enclosed by an independent rigorous certificate.
Omega/Reg coarse intervals below are currently based on published decimals,
NOT yet backed by an independent rigorous height/period calculation.
D*Xi in Z is a completely unproved arithmetic hypothesis.
"""
from fractions import Fraction as Q

Alo, Ahi = Q(759278, 10**6), Q(759354, 10**6)
Omega_lo, Omega_hi = Q(49804, 10**4), Q(49805, 10**4)
Reg_lo, Reg_hi = Q(15245, 10**5), Q(15247, 10**5)
xi_lo = Alo/(Omega_hi*Reg_hi)
xi_hi = Ahi/(Omega_lo*Reg_lo)
D = 1600
assert xi_lo > 1-Q(1,D)
assert xi_hi < 1+Q(1,D)
max_d = 0
for d in range(1,10000):
    if xi_lo > 1-Q(1,d) and xi_hi < 1+Q(1,d):
        max_d=d
    else:
        break
assert max_d == 7683
print("RATIONAL_RECONSTRUCTION_INTERVAL_PASS", float(xi_lo), float(xi_hi))
print("ALL_DENOMINATORS_D_UP_TO", max_d)
print("CONDITIONAL_ONLY: requires independently certified period/regulator intervals")
print("CONDITIONAL_ONLY: requires proof D * Xi is integer")
print("IF BOTH CONDITIONS HOLD THEN XI_EQUALS_ONE_EXACT")
