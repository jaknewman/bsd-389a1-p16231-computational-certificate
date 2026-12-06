#!/usr/bin/env python3
"""Numerical audit of exact local archimedean identities for BSD 389a1.

This script checks local formulas only. It does NOT prove the global
Mellin-finite-part/cusp comparison or the f-isotypic Rankin--Selberg identity.
"""
import mpmath as mp

mp.mp.dps = 35

def W_arc(t, s):
    return s * mp.gamma(1-s) / t * mp.hyp2f1(1+s, 1-s, 2, -1/t)

def mellin_formula(z, s):
    return (s * mp.gamma(z+s) * mp.gamma(z-s) * mp.gamma(1-z)
            / (mp.gamma(1+s) * mp.gamma(z+1)))

def mellin_quad(z, s):
    return mp.quad(lambda t: W_arc(t, s) * t**(z-1),
                   [0, 1, mp.inf])

def g2_integral(u):
    G0 = mp.log(1 + 1/u)
    w = lambda G: 1 / mp.expm1(G)
    ell = lambda G: mp.log(w(G) / w(G0-G))
    return (mp.quad(lambda G: ell(G)**2 / 2, [0, G0/2, G0])
            - mp.zeta(2) * G0)

def g2_polylog(u):
    G0 = mp.log(1 + 1/u)
    return (G0**3 / 3
            + mp.polylog(2, -1/u) * G0
            - 2 * mp.polylog(3, -1/u)
            - 2 * mp.polylog(3, 1/(1+u)))

# Mellin transform: |Re(s)| < Re(z) < 1.
for z, s in [(mp.mpf("0.4"), mp.mpf("0.1")),
             (mp.mpf("0.6"), mp.mpf("-0.15")),
             (mp.mpf("0.35"), mp.mpf("0.05"))]:
    lhs, rhs = mellin_quad(z, s), mellin_formula(z, s)
    assert abs(lhs-rhs) < mp.mpf("1e-10")
    print("MELLIN_TRANSFORM_PASS", z, s, mp.nstr(abs(lhs-rhs), 8))

# The s=0 derivative has Mellin transform pi/(z sin(pi z)).
for z in [mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf("0.75")]:
    rhs = mp.pi / (z * mp.sin(mp.pi*z))
    lhs = mp.quad(lambda t: mp.log(1+1/t) * t**(z-1),
                  [0, 1, mp.inf])
    assert abs(lhs-rhs) < mp.mpf("1e-6")
    print("G0_MELLIN_PASS", z, mp.nstr(abs(lhs-rhs), 8))

# Corrected 11-factor at n=22: chi_{-11}(2)=-1.
sigma22 = lambda s: (mp.power(2, s)-mp.power(2, -s)) * (mp.power(11, s)+mp.power(11, -s))
assert abs(sigma22(0)) < mp.mpf("1e-30")
assert abs(mp.diff(sigma22, 0)-4*mp.log(2)) < mp.mpf("1e-25")
print("CORRECTED_11_LOCAL_22_PASS", mp.nstr(mp.diff(sigma22, 0), 15))

# Green-coordinate integral and exact trilogarithmic expression.
for u in [mp.mpf("0.2"), mp.mpf("1"), mp.mpf("3"), mp.mpf("10")]:
    a, b = g2_integral(u), g2_polylog(u)
    assert abs(a-b) < mp.mpf("1e-25")
    print("G2_TRILOG_IDENTITY_PASS", u, mp.nstr(abs(a-b), 8))

# Differential equation Delta g2 = g0/u.
for u in [mp.mpf("0.4"), mp.mpf("1.3"), mp.mpf("7")]:
    h = g2_polylog
    residual = mp.diff(lambda x: x*(x+1)*mp.diff(h, x), u) \
               - mp.log(1+1/u)/u
    assert abs(residual) < mp.mpf("1e-25")
    print("G2_GREEN_ODE_PASS", u, mp.nstr(abs(residual), 8))

print("LIMIT_GLOBAL_MELLIN_CUTOFF_CUSP_COMPARISON_OPEN")
print("LIMIT_RANKIN_SELBGER_F_ISOTYPIC_IDENTITY_OPEN")
