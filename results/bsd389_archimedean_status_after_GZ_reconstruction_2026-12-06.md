# BSD 389a1 — archimedean status after exact Gross–Zagier reconstruction (2026-12-06)

## Exact results established

1. **Eisenstein source identified.** The relevant weight-one family is Gross–Zagier's \(E_t^{(1)}\) of level \(11\), dilated by \(N=389\), multiplied by \(\Theta_K\), and traced from level \(4279\) to level \(389\). The factor \(389^{-t}\) cancels the \(389^t\) in GZ's Rankin unfolding.

2. **Correct projection level.** The newform \(389a1\) is paired on \(\Gamma_0(389)\), after trace. The relevant cusp set has two elements, \(N_1=1,389\), not the four cusps of the untraced level-\(4279\) product.

3. **Exact cusp jets.** The two constant-term polynomials of the normalized trace family through order three are explicit in \(L^{(j)}(1,\chi_{-11})\), \(\log389\), \(\gamma\), and \(\zeta(3)\). The relevant cusp matrix is
\[
C=\begin{pmatrix}1&389^{-2}\\1&1\end{pmatrix},
\qquad \det C=151320/151321.
\]
The corresponding order-three cusp-jet system is invertible.

4. **Ramified factor at 11.** Gross–Zagier's divisor formula gives exactly
\[
\sigma_0(n',t)(11^{vt}-\chi(n')11^{-vt})
\]
for the finite branch and
\[
\sigma_0(n',t)(11^{vt}+\chi(n')11^{-vt})
\]
for the archimedean branch, for \(n=11^vn'\). This closes Monroe Question 21.18.

5. **Archimedean special function.** The trilogarithmic expression for \(g_2\) is proved exactly from the integral and differential equation in Monroe Theorem 18.6 / Corollary 18.7.

6. **Canonical analytic projection.** Subtracting the unique two-cusp Eisenstein jets defines a canonical order-three holomorphic projection. Its \(389a1\)-component is
\[
\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1)
\]
by GZ unfolding and the rank-three vanishing. This proves the analytic identity for the canonical GZ analytic-continuation regularization.

## Qualification that remains

Monroe v15 §16.2 used a finite exponential cutoff and fitted nuisance columns. The canonical analytic-continuation regularization above is exact and replaces that numerical prescription. A separate coefficientwise compatibility proof is still required if one insists that the original fitted finite-\(X\) procedure, rather than the canonical GZ finite part, is the definition of \(\widehat h^{(3)}\).

## The global arithmetic obstruction remains

Monroe Question 17.5 asks for an arithmetic intersection pairing independent of \(L\)-functions whose value is the \(3\times3\) Néron–Tate determinant on \(E(K)\). Conjecture 17.4(b) is equivalent to BSD over \(K\), once the analytic identity is in place. No such higher Gross–Zagier determinant theorem over number fields is supplied by the PDF or by the calculations above. The function-field higher Gross–Zagier theorem of Yun–Zhang does not supply this number-field statement.

## Repository

Branch: research/bsd389-archimedean-mellin-2026-12-06

- Exact two-cusp Eisenstein jets and ramified factor: paper/bsd389_2026_12_06_GZ_EISENSTEIN_CUSP_JETS_AND_RAMIFIED_11_FACTOR.md
- Canonical order-three projection: paper/bsd389_2026_12_06_CANONICAL_ORDER3_HOLOMORPHIC_PROJECTION.md
- Exact trilogarithmic Green function: paper/bsd389_2026_12_06_EXACT_TRILOGARITHMIC_GREEN_FUNCTION.md
