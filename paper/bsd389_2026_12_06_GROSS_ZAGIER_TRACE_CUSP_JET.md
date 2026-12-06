# Superseded: Gross–Zagier trace cusp-jet draft

**Audit date:** 2026-12-06.

This file is retained for history only. Its earlier cusp formulas and scalar discussion are superseded and must not be used in the BSD 389a1 argument. In particular:

1. The gamma factor in its equation (5) was written as \(\Gamma(1+u)\Gamma(1-u)\); the correct scattering factor for the primitive odd character \(\chi_{-11}\) is
   \[
   R(u)=\left(\frac{\pi}{11}\right)^{2u}
   \frac{\Gamma(1-u)}{\Gamma(1+u)}.
   \]
2. Its traced cusp constant omitted the correct \(1/N\) scaling and did not consistently remove the \(N^u\) factor from the Rankin unfolding.
3. It did not divide by the imprimitive Dirichlet factor \(L^{(389)}(1+2u,\chi)\) when passing to the BSD-normalized family.

The corrected and independently normalized formulas are in:

- paper/bsd389_2026_12_06_GZ_EISENSTEIN_CUSP_JETS_AND_RAMIFIED_11_FACTOR.md
- paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md

The corrected note checks the first cusp jet against Gross–Zagier Proposition (6.8), fixes the exact central scalar \(\sqrt{11}/(8\pi^2)\), and gives the two-cusp Hecke-jet correction. The canonical analytic identity is proved there for the cusp-corrected Hecke regularization. The original finite exponential cutoff is not claimed equivalent to that regularization.
