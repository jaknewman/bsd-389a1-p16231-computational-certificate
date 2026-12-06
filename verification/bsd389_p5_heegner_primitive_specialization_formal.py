#!/usr/bin/env python3
"""Formal finite-algebra audit for the p=5 first-layer Heegner argument.

This verifies only deductions from the external Stage-XXVII inputs in
Monroe v15, Theorem 7.4 and Proposition 7.5. It does NOT recompute Q0, R,
the field K1, or the 33 reduction spaces.
"""
P = 5

def modv(v):
    return tuple(int(x) % P for x in v)

# Coordinates: (P1,P2,P3,Q0,Q1,Q2,Q3).
q = modv((0, 0, 0, -1, 3, -3, 1))  # T^3 Q0
u = modv((1, 2, 0, 0, 0, 0, 0))   # P1 + 2 P2
r = modv(tuple(a + b for a, b in zip(q, u)))

assert q == (0, 0, 0, 4, 3, 2, 1)
assert u == (1, 2, 0, 0, 0, 0, 0)
assert r == (1, 2, 0, 4, 3, 2, 1)

line_r = {modv(tuple(c*x for x in r)) for c in range(P)}
assert q not in line_r
assert u not in line_r
assert r == modv(tuple(a+b for a, b in zip(q, u)))

# Ring-class degrees: h_K=1 and (D_K/5)=+1.
h5 = 5 * (5 - 1) // 5
h25 = 25 * (5 - 1) // 5
assert (h5, h25, h25 // h5) == (4, 20, 5)

# Unit root of X^2 + 3X + 5 modulo 5.
roots_mod5 = [a for a in range(P) if (a*a + 3*a + 5) % P == 0]
assert roots_mod5 == [0, 2]
alpha = 2
assert pow(alpha, -1, P) == 3
assert pow(alpha, -2, P) == 4

# Split-prime norm factor at conductor one.
a5 = -3
assert a5 - 2 == -5

# In Z_5[C_5], T^5 = -5T -10T^2 -10T^3 -5T^4.
coeffs = (-5, -10, -10, -5)
assert all(c % P == 0 for c in coeffs)

# F_5[C_5] = F_5[T]/(T^5).
def mul(a, b):
    out = [0] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < 5:
                out[i+j] = (out[i+j] + x*y) % P
    return out

T = [0, 1, 0, 0, 0]
T2 = mul(T, T)
T3 = mul(T2, T)
T4 = mul(T3, T)
T5 = mul(T4, T)
assert T5 == [0] * 5 and T4 != [0] * 5

print("P5_RELATION_VECTOR_PASS", q)
print("P5_UNIQUE_RELATION_LINE_EXCLUDES_Q_AND_U_PASS", r)
print("P5_T3Q0_EQ_MINUS_U_IN_QUOTIENT_BY_RELATION_LINE_PASS")
print("P5_RING_CLASS_DEGREES_PASS", h5, h25, h25 // h5)
print("P5_UNIT_ROOT_ALPHA_MOD5_PASS", alpha, 3, 4)
print("P5_LOWER_CONDUCTOR_TRACE_FACTOR_PASS", a5 - 2)
print("P5_GROUP_RING_T5_DIVISIBLE_BY_5_PASS", coeffs)
print("P5_MOD5_GROUP_RING_T5_ZERO_PASS")
print("LIMIT_STAGE_XXVII_Q0_R_AND_33_REDUCTION_SPACES_NOT_RECOMPUTED")
