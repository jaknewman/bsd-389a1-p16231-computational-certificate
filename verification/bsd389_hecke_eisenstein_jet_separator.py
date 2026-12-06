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

The all-m jet identity follows algebraically from the Hecke eigenfamily
relation T_2 A(u)=(2^u+2^(1-u))A(u); the finite checks are reproducibility
guards, not substitutes for that proof.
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
    for n in range(1, 101):
        u = n
        valuation = 0
        while u % 2 == 0:
            u //= 2
            valuation += 1
        rhs = Integer(2) ** (valuation + 1) * log2 * sigma1(u)
        assert expand(mixed_hecke(n, 1, 0, 1) - rhs) == 0, n

    print("E_F2_POINTS", point_count)
    print("A2_389A1", a2)
    print("T2_SIGMA1_EIGENVALUE", 3)
    print("EISENSTEIN_JETS_KILLED", "orders=0..3", "m=1..50")
    print("MIXED_JET_COUNTEREXAMPLE", "(T2-3)^4 B_1,0(1) = -22 log(2)")
    print("MIXED_2_ADIC_BOUNDARY_FORMULA", "m=2^r*u, u odd: (T2-3)B_1,0=2^(r+1)log(2)*sigma1(u)")
    print("HECKE_JET_SEPARATOR_FINITE_CHECK_PASS_WITH_MIXED_OBSTRUCTION")


if __name__ == "__main__":
    main()
