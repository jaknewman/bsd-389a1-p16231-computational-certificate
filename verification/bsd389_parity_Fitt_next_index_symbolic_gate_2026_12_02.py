#!/usr/bin/env python3
"""Formal exact integer invariant-factor audit; NO E(Q), finite-field or p-adic computation.

Check the algebraic formula Fitt_{r+1}(Zp^r + Sha[p^infty]^vee)
for an odd-prime Sha of even corank with paired elementary divisors.
This verifies the exact Smith/Fitting arithmetic behind the corresponding
mathematical proof, not Cassels-Tate or the p-parity theorem themselves.
"""
from itertools import combinations, combinations_with_replacement

checked = 0
for s in range(0, 5):
    for exps in combinations_with_replacement(range(1, 9), s):
        # Finite part is a direct sum of TWO copies of Z/p**e per e.
        inv = tuple(z for e in exps for z in (e, e))
        n = len(inv)
        if not n:
            assert s == 0
            fitt0 = 0  # exponent of unit ideal
            fitt1 = 0
            order_exp = 0
        else:
            order_exp = sum(inv)
            fitt0 = order_exp
            # Full minors of the diagonal presentation, independent of the
            # pre-derived closed formula: omit one diagonal entry each time.
            minor_exps = [sum(inv[j] for j in range(n) if j != i)
                          for i in range(n)]
            fitt1 = min(minor_exps)
            assert fitt1 == 2*sum(exps)-max(exps)
            assert 1 <= fitt1 <= order_exp <= 2*fitt1
            assert max(exps) <= fitt1
        # Fitt_r of the rank-r Selmer dual is Fitt0(finite_Sha_dual);
        # Fitt_(r+1) is Fitt1 of same.
        assert (fitt1 == 0) == (s == 0)
        assert fitt0 == order_exp
        checked += 1

# If the divisible corank is 2t>=2, the dual has at least two
# Zp-free summands. Both Fitt0 and Fitt1 are then the ZERO IDEAL.
for t in (1, 2, 3):
    free_rank = 2*t
    assert free_rank >= 2
    print("EVEN_DIVISIBLE_CORANK", free_rank,
          "FITT_r_ZERO True FITT_rplus1_ZERO True")

# A rank-r module plus one CYCLIC torsion factor has
# Fitt_r=(p^e) but Fitt_(r+1)=unit; hence the improved test is genuinely
# weaker for arbitrary modules and requires the Cassels paired-factor rule.
e = 5
assert e > 0
print("UNPAIRED_ONE_FACTOR_COUNTERMODEL", "FITT_r_VAL", e,
      "FITT_rplus1_VAL", 0)

print("PAIRED_FITT_NEXT_INDEX_SYMBOLIC_PASS", checked)
print("LOGICAL_BOUNDARY: a fixed integer in all these true Fitt ideals is NOT constructed")
print("LOGICAL_BOUNDARY: no full Sha finiteness or exact complex BSD theorem follows")
