# Reproduction log — exact local archimedean identities

**Date:** 2026-12-06  
**Branch:** research/bsd389-archimedean-mellin-2026-12-06

The accompanying verifier was run with mpmath at 35 decimal digits.

Results:
- `MELLIN_TRANSFORM_PASS`: 3 test pairs in the strip \(|\Re s|<\Re z<1\); absolute errors \(2.7\cdot10^{-12}\), \(6.3\cdot10^{-17}\), \(2.6\cdot10^{-12}\).
- `G0_MELLIN_PASS`: 3 test values; absolute errors below \(6\cdot10^{-8}\) (the looser threshold accounts for endpoint-singular quadrature).
- `G2_TRILOG_IDENTITY_PASS`: 4 test values; errors below \(10^{-35}\).
- `G2_GREEN_ODE_PASS`: 3 test values; residuals below \(10^{-37}\).

These checks validate the local formulas and the Mellin transform numerically. They do **not** establish the global cutoff/cusp comparison, modularity of the Mellin-regularized coefficient family, or the exact f-isotypic Rankin–Selberg identity. Those remain the actual second-property obstruction.
