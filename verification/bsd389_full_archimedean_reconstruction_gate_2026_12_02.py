#!/usr/bin/env python3
"""Combine independently certified real L''/2, Omega and regulator intervals.
Produces a rigorous conditional rational-reconstruction criterion; does NOT
prove Xi is rational, denominator-bounded, or that Sha is finite.
Requires adjacent scripts bsd389_real_period_agm_cert_2026_12_02.py and
bsd389_real_regulator_resultant_cert_2026_12_02.py (all stdlib).
The L''/2 interval is imported as the *rational theorem statement* of
bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py; rerun that
separate exact-integral certificate when auditing its arithmetic.
"""
from fractions import Fraction as Q
from pathlib import Path
import runpy
here=Path(__file__).resolve().parent
P=runpy.run_path(str(here/'bsd389_real_period_agm_cert_2026_12_02.py'))
R=runpy.run_path(str(here/'bsd389_real_regulator_resultant_cert_2026_12_02.py'))
alo,ahi=Q(759278,10**6),Q(759354,10**6)
xlo=alo/(P['Omega_hi']*R['reghi'])
xhi=ahi/(P['Omega_lo']*R['reglo'])
assert xlo<1<xhi
D=0
for d in range(1,100000):
 if xlo>1-Q(1,d) and xhi<1+Q(1,d):D=d
 else:break
assert D==12988
assert not(xlo>1-Q(1,D+1) and xhi<1+Q(1,D+1))
print('BSD_QUOTIENT_EXACT_INTERVAL',repr(float(xlo)),repr(float(xhi)))
print('RATIONAL_RECONSTRUCTION_MAX_DENOMINATOR',D)
print('CONDITIONAL_THEOREM if 1 <= d <= 12988 and d*Xi in Z, then Xi=1')
print('NOT_PROVED: Xi rational, d*Xi integral, Sha finite, or exact complex BSD')
