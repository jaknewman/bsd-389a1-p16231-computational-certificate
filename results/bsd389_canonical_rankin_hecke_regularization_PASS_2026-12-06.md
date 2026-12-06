# BSD 389a1 — canonical Rankin/Hecke regularization audit

**Date:** 2026-12-06  
**Verification:** exact symbolic algebra (SymPy) plus source-level comparison with Gross–Zagier.

## Exact checks passed

1. **Normalized cusp jets.** Starting from
   \[
   \mathscr C_{N_1}(t;y)=
   \frac{\sqrt{11}}{4\pi N(1-N^{-1-2t})}
   \left[e^{t(Y-d)}-R(t)\frac{A(-t)}{A(t)}e^{-t(Y+d)}\right],
   \]
   with logarithmic Taylor data for \(A(t)=L(1+2t,\chi)\) and
   \(R(t)=(\pi/11)^{2t}\Gamma(1-t)/\Gamma(1+t)\), symbolic differentiation agrees identically with equations (2.4)–(2.6) of the proof note.

2. **Gross–Zagier Proposition (6.8) check.** The unnormalized first cusp jet has coefficient \(1/(2N)\) on \(\log y\) after multiplication by \(\sqrt{11}/(2\pi)\), and its constant-to-log ratio is
   \[
   \log\frac{11N_1^2}{N\pi}-\gamma+2\frac{L'}{L}(1,\chi),
   \]
   exactly as in GZ Proposition (6.8). This detects the missing \(N_1^{-1}\) in the earlier draft: the cusp prefactor is \(1/(2N)\), not \(1/(2N_2)\).

3. **Two-cusp correction.** The exact matrix
   \[
   C=\begin{pmatrix}1&N^{-2}\\1&1\end{pmatrix}
   \]
   has determinant \(1-N^{-2}=151320/151321\), and its symbolic inverse multiplies back to the identity. The degree-three correction system has determinant \((1-N^{-2})^4\ne0\).

4. **Rankin central scalar.** The central value of
   \[
   \frac{\sqrt{11}}{2\pi}\frac{\Gamma(1+t)}{(4\pi)^{1+t}}
   \]
   is exactly \(\sqrt{11}/(8\pi^2)\). Since \(L(E,1+t)L(E^{-11},1+t)\) vanishes to order three, only this central scalar contributes to its third derivative.

## Source-level theorem chain

- Gross–Zagier Proposition (1.2) supplies the exact Rankin pairing and the \(N^t\) factor.
- Multiplication by \(N^{-t}\) matches Monroe §11.2.
- Division by \(L^{(N)}(1+2t,\chi)\), followed by multiplication by \(\sqrt{11}/(2\pi)\), gives the BSD-normalized family.
- Gross–Zagier Proposition (3.2) retains the full coefficient \(r(11m\pm389n)\) in the Fourier expansion.
- The degree-three cusp jets are removed by the unique eight-dimensional old-Eisenstein correction.
- Gross–Zagier Proposition (6.2), via Hecke's Poincaré-series trick, gives the canonical coefficientwise holomorphic projection.

## Scope boundary

The analytic identity is proved for the canonical Hecke/cusp-corrected regularization. The original one-cusp exponential cutoff \(e^{-n/X_0}\) with fitted nuisance terms has not been proved equivalent to this canonical finite part. The higher Gross–Zagier arithmetic determinant comparison, and hence global BSD/Sha finiteness for \(389a1\), remain open.

See paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md.
