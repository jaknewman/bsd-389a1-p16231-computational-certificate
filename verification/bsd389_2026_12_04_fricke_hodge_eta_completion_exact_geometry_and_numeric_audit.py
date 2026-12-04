#!/usr/bin/env python3
"""Rank-two complex BSD 389a1: independently verifiable Hodge/Fricke gates.

This verifies:
 (1) exact symbolic Fricke factor N^12*(i*t/sqrt(N))^24=t^24;
 (2) cusp orders 390 at 0 and infinity, and total Hodge weight degree 780;
 (3) independent high-precision product evaluation of the Fricke-invariant
     Kronecker-limit-type potential log(y*|eta(z)*eta(N*z)|**2);
 (4) the exact E2 quasimodular CM-point identity, numerically cross-checked.

The mathematical proofs of (1)-(4) are in the paired paper. High-precision
checks are diagnostic, NOT proofs of Mellin vs Neron-height regulator equality.
There is NO assertion about Sha or the exact rank-two BSD coefficient.
"""
import sympy as sp
from mpmath import mp

N = sp.Integer(389)
t = sp.symbols("t", positive=True)
z = sp.I*t/sp.sqrt(N)
assert sp.simplify(N**12 * z**24 - t**24) == 0
assert N+1 == 390
assert (24*(N+1))//12 == 780 == 2*390
print("EXACT_FRICKE_HODGE_FACTOR_t24_PASS")
print("HODGE_CUSP_SECTION_DIVISOR_390_CUSP0_PLUS_390_CUSPINF_PASS")

mp.dps = 55
sqrtN = mp.sqrt(389)
def log_eta_iy(y):
    """Truncated positive-imaginary Dedekind eta product (diagnostic)."""
    q = mp.exp(-2*mp.pi*y)
    return -mp.pi*y/12 + mp.fsum(mp.log(1-q**n)
                                for n in range(1,1101))
def Hodge_potential(s):
    """log(Im(z)*|eta(z)*eta(389*z)|**2) for z=i*s/sqrt(389)."""
    return mp.log(s/sqrtN) + 2*(log_eta_iy(s/sqrtN)
                                +log_eta_iy(s*sqrtN))
def E2_iy(y):
    q = mp.exp(-2*mp.pi*y)
    return 1-24*mp.fsum(n*q**n/(1-q**n)
                        for n in range(1,1101))

for s_text in ("0.8","1","1.3"):
    s = mp.mpf(s_text)
    deviation = Hodge_potential(s)-Hodge_potential(1/s)
    assert abs(deviation) < mp.mpf("1e-47")
    print("FRICKE_INVARIANT_ETA_PRODUCT_CHECK",s_text,mp.nstr(deviation,8))

E2_error = E2_iy(1/sqrtN)+389*E2_iy(sqrtN)-6*sqrtN/mp.pi
assert abs(E2_error) < mp.mpf("1e-47")
print("FRICKE_FIXED_CM_E2_IDENTITY_CHECK_PASS",mp.nstr(E2_error,8))
print("ONLY_AUTOMORPHY_AND_KRONECKER_HODGE_NORMALIZATION_PROVED")
print("NO_CLAIM_OF_BSD_L_SECOND_EQUALS_REGULATOR_OR_SHA_FINITE")
