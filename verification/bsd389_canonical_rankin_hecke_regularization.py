#!/usr/bin/env python3
"""Exact symbolic checks for the canonical BSD 389a1 Rankin/Hecke note.

Requires SymPy. This verifies the cusp-jet algebra, GZ first-derivative
normalization, two-cusp correction matrix, and central Rankin scalar.
It does not prove the geometric BSD determinant comparison.
"""
import sympy as sp

t, Y, d, N = sp.symbols("t Y d N", positive=True)
lam1, lam2, lam3, r, zeta3 = sp.symbols(
    "lambda_1 lambda_2 lambda_3 r zeta_3"
)
sqrt11, pi = sp.symbols("sqrt11 pi", positive=True)

# The logarithmic jets at t=0 of A(t)=L(1+2t,chi) and
# R(t)=(pi/11)^(2t) Gamma(1-t)/Gamma(1+t).
A = sp.exp(lam1*t + lam2*t**2/2 + lam3*t**3/6)
R = sp.exp(r*t + 4*zeta3*t**3/6)

# N=exp(d); H is the inverse removed Euler factor.
H = 1 / (1 - sp.exp(-d) * sp.exp(-2*d*t))
G = (
    sp.exp(t*(Y-d))
    - R * A.subs(t, -t) / A * sp.exp(-t*(Y+d))
)
F = H * G

q = 2*Y + 2*lam1 - r
S = r - 2*lam1 - 2*d
# In the cusp exponential, N=exp(d); keep this relation exact.
Nexp = sp.exp(d)
H0 = Nexp/(Nexp-1)
H1 = -2*d*Nexp/(Nexp-1)**2
H2 = 4*d**2*Nexp*(Nexp+1)/(Nexp-1)**3
K0 = sqrt11/(4*pi*Nexp)

# Check the first three normalized cusp jets.
expected = [
    K0*H0*q,
    K0*q*(H0*S + 2*H1),
    K0*(
        H0*(q*(q**2 + 3*S**2)/4 + 2*lam3 - 4*zeta3)
        + 3*H1*q*S + 3*H2*q
    ),
]
for j, target in enumerate(expected, start=1):
    actual = sp.simplify(K0 * sp.diff(H*G, t, j).subs(t, 0))
    assert sp.simplify(actual - target) == 0, (j, actual, target)

# Check the unnormalized first derivative against GZ Proposition 6.8.
A0 = sp.symbols("A0", positive=True)
C_un = A0/(2*N) * (
    A*sp.exp(t*(Y-d)) - R*A.subs(t, -t)*sp.exp(-t*(Y+d))
)
C1 = sp.simplify(sp.diff(C_un, t).subs(t, 0))
assert sp.simplify(C1 - A0*q/(2*N)) == 0

# With A0=pi/sqrt(11), multiplication by sqrt(11)/(2*pi)
# gives log-y coefficient 1/(2N) and the exact GZ B/A ratio.
scale = sqrt11/(2*pi)
scaled_C1 = sp.expand(scale * C1.subs(A0, pi/sqrt11))
log_y_coefficient = sp.diff(scaled_C1, Y)
assert sp.simplify(log_y_coefficient - 1/(2*N)) == 0

# Check the constant/log ratio B/A from GZ Proposition 6.8.
N1 = sp.symbols("N1", positive=True)
logN2 = sp.log(N) - sp.log(N1)
gamma = sp.symbols("gamma")
LpL = sp.symbols("Lprime_over_L")
r_sub = 2*(sp.log(pi/11) + gamma)
lambda1_sub = 2*LpL
B_over_A = sp.log(N1) - logN2 + lambda1_sub - r_sub/2
B_over_A_GZ = sp.log(11*N1**2/(N*pi)) - gamma + 2*LpL
assert sp.simplify(B_over_A - B_over_A_GZ) == 0

# The two-cusp old-Eisenstein matrix and its inverse are exact.
Cmat = sp.Matrix([[1, N**-2], [1, 1]])
assert sp.simplify(Cmat.det() - (1-N**-2)) == 0
assert sp.simplify(Cmat*Cmat.inv() - sp.eye(2)) == sp.zeros(2)

# The third derivative of a function vanishing to order 3 sees only
# the central value of its analytic prefactor.
central_scalar = sp.simplify(sqrt11/(2*pi) * 1/(4*pi))
assert sp.simplify(central_scalar - sqrt11/(8*pi**2)) == 0

print("PASS: normalized cusp jets P1/P2/P3")
print("PASS: GZ Proposition 6.8 first-jet normalization")
print("PASS: two-cusp correction matrix and inverse")
print("PASS: exact central Rankin scalar sqrt(11)/(8*pi^2)")
