#!/usr/bin/env python3
"""Exact finite checks for the level-389 Eisenstein-jet separator.

This script verifies:
  * #E(F_2)=5 and a_2(389a1)=-2 for y^2+y=x^3+x^2-2x;
  * T_2 sigma_1 = 3 sigma_1;
  * (T_2-3)^4 annihilates the first four jets (orders 0..3) of
      A_m(u) = sum_{d|m} d^(1-u) (m/d)^u
    on a finite range of m;
  * the same operator does not annihilate the full mixed divisor-log
    family: (T_2-3)^4 B_{1,0}(1) = -22 log(2).

The all-m one-parameter jet identity follows algebraically from the Hecke
eigenfamily relation T_2 A(u)=(2^u+2^(1-u))A(u). The mixed-log formulas are
explained by the two-parameter family
A_m(k,s)=sum_{d|m} d^(k-1-s)(m/d)^s and its weight-dependent Hecke operator.
The finite checks are reproducibility guards, not substitutes for those
algebraic identities.
"""

from functools import lru_cache
from sympy import Symbol, divisors, expand, factorint, Integer

LOGS = {}


def log_form(n: int):
    """Represent log(n) in the independent prime-log basis."""
    out = 0
    for p, exponent in factorint(n).items():
        LOGS.setdefault(p, Symbol(f"L{p}"))
        out += exponent * LOGS[p]
    return out


@lru_cache(None)
def eisenstein_jet(n: int, order: int):
    """d^order/du^order A_n(u) at u=0, exactly."""
    return expand(
        sum(
            Integer(d) * (log_form(n) - 2 * log_form(d)) ** order
            for d in divisors(n)
        )
    )


@lru_cache(None)
def hecke_jet(n: int, order: int, power: int):
    """Apply (T_2-3)^power to a one-parameter Eisenstein jet."""
    if power == 0:
        return eisenstein_jet(n, order)
    return expand(
        hecke_jet(2 * n, order, power - 1)
        + (
            2 * hecke_jet(n // 2, order, power - 1)
            if n % 2 == 0
            else 0
        )
        - 3 * hecke_jet(n, order, power - 1)
    )


@lru_cache(None)
def mixed_divisor_log(n: int, a: int, b: int):
    """Sum_{d|n} d (log d)^a (log(n/d))^b, exactly."""
    return expand(
        sum(
            Integer(d) * log_form(d) ** a * log_form(n // d) ** b
            for d in divisors(n)
        )
    )


@lru_cache(None)
def mixed_hecke(n: int, a: int, b: int, power: int):
    """Apply (T_2-3)^power to a mixed divisor-log sequence."""
    if power == 0:
        return mixed_divisor_log(n, a, b)
    return expand(
        mixed_hecke(2 * n, a, b, power - 1)
        + (
            2 * mixed_hecke(n // 2, a, b, power - 1)
            if n % 2 == 0
            else 0
        )
        - 3 * mixed_hecke(n, a, b, power - 1)
    )


def hecke_ell(sequence, n: int, ell: int):
    """Weight-two T_ell action on a coefficient sequence."""
    return sequence(ell*n) + (
        ell * sequence(n//ell) if n % ell == 0 else 0
    )


def local_eisenstein_factor(r: int, alpha, beta):
    """Local p^r factor sum_{j=0}^r beta^j alpha^(r-j)."""
    return sum(beta**j * alpha**(r-j) for j in range(r+1))


def verify_two_parameter_hecke_recurrence():
    alpha, beta = Symbol("alpha"), Symbol("beta")
    for r in range(1, 8):
        lhs = (
            local_eisenstein_factor(r+1, alpha, beta)
            + alpha*beta*local_eisenstein_factor(r-1, alpha, beta)
            - (alpha+beta)*local_eisenstein_factor(r, alpha, beta)
        )
        assert expand(lhs) == 0, r
    assert expand(
        local_eisenstein_factor(1, alpha, beta)
        - (alpha+beta)*local_eisenstein_factor(0, alpha, beta)
    ) == 0


def sigma1(n: int) -> int:
    return sum(divisors(n))


def verify_curve_a2() -> tuple[int, int]:
    # The equation is y^2+y=x^3+x^2-2x over F_2.
    count = 1  # point at infinity
    for x in (0, 1):
        rhs = (x**3 + x**2 - 2*x) % 2
        count += sum(
            1 for y in (0, 1)
            if (y*y + y - rhs) % 2 == 0
        )
    return count, 2 + 1 - count


def main():
    verify_two_parameter_hecke_recurrence()

    point_count, a2 = verify_curve_a2()
    assert point_count == 5
    assert a2 == -2

    for n in range(1, 201):
        t2_sigma1 = sigma1(2*n) + (2*sigma1(n//2) if n % 2 == 0 else 0)
        assert t2_sigma1 == 3*sigma1(n)

    for order in range(4):
        for n in range(1, 51):
            assert hecke_jet(n, order, 4) == 0, (order, n)

    # The full mixed divisor-log family is not killed by the same operator.
    log2 = log_form(2)
    mixed_obstruction = expand(mixed_hecke(1, 1, 0, 4))
    assert expand(mixed_obstruction + 22 * log2) == 0

    # Exact local boundary formula for B_{1,0}(m)=sum_{d|m} d log(d).
    for ell in (2, 3, 5):
        for n in range(1, 101):
            u = n
            valuation = 0
            while u % ell == 0:
                u //= ell
                valuation += 1
            logell = log_form(ell)
            b10 = lambda k: mixed_divisor_log(k, 1, 0)
            b01 = lambda k: mixed_divisor_log(k, 0, 1)
            rhs10 = Integer(ell) ** (valuation + 1) * logell * sigma1(u)
            rhs01 = logell * sigma1(u)
            assert expand(
                hecke_ell(b10, n, ell) - (1+ell)*b10(n) - rhs10
            ) == 0, ("B10", ell, n)
            assert expand(
                hecke_ell(b01, n, ell) - (1+ell)*b01(n) - rhs01
            ) == 0, ("B01", ell, n)

    print("E_F2_POINTS", point_count)
    print("A2_389A1", a2)
    print("T2_SIGMA1_EIGENVALUE", 3)
    print("TWO_PARAMETER_EISENSTEIN_HECKE_RELATION_PASS", "local exponents r=0..8")
    print("EISENSTEIN_JETS_KILLED", "orders=0..3", "m=1..50")
    print("MIXED_JET_COUNTEREXAMPLE", "(T2-3)^4 B_1,0(1) = -22 log(2)")
    print("MIXED_LOCAL_BOUNDARY_FORMULAS", "ell=2,3,5; m=ell^r*u: defects ell^(r+1)log(ell)*sigma1(u) and log(ell)*sigma1(u)")
    print("HECKE_JET_SEPARATOR_FINITE_CHECK_PASS_WITH_MIXED_OBSTRUCTION")


if __name__ == "__main__":
    main()
