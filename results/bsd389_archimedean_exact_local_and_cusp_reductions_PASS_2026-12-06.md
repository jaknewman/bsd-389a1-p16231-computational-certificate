# BSD 389a1 — archimedean exact sublemmas, 2026-12-06

## PASS 1 — four-cusp correction linear algebra

For \(M=4279=11\cdot389\), squarefree, the four cusps of \(\Gamma_0(M)\) have widths \(4279,389,11,1\), indexed by \(N_1=1,11,389,4279\). The Gross–Zagier cusp matrix
\[
C(N_1,D)=\gcd(N_1,D)^2/D^2
\]
has exact determinant
\[
\det C=\left((1-11^{-2})(1-389^{-2})\right)^2
=\left(\frac{18158400}{18309841}\right)^2\ne0.
\]
The explicit inverse and the exact first correction coefficients are recorded in
paper/bsd389_2026_12_06_EXACT_CUSP_CORRECTION_LEVEL_4279.md.

The same matrix is the diagonal block in each of the four logarithmic degrees \(0,1,2,3\) for the jets \(\partial_s^jE_{2,s}(Dz)|_{s=0}\). Thus the \(16\times16\) cusp-jet system is block triangular with determinant
\[
(\det C)^4=\left(\frac{18158400}{18309841}\right)^8\ne0.
\]
So arbitrary four cusp polynomials of degree at most three can be removed uniquely, provided the actual kernel satisfies the required weight-two automorphy and cusp-growth hypotheses.

## PASS 2 — exact trilogarithmic formula for \(g_2\)

Starting from Monroe v15, Theorem 18.6 and Corollary 18.7, the exact integral-defined \(g_2\) is the unique \(O(u^{-2})\) solution of
\[
\frac{d}{du}\left(u(u+1)g_2'(u)\right)
=\frac{\log(1+1/u)}u.
\]
Using the Spence identity and elementary polylogarithm differentiation, the solution is exactly
\[
\begin{aligned}
g_2(u)={}&\frac13\log^3(1+1/u)
+\operatorname{Li}_2(-1/u)\log(1+1/u)\\
&-2\operatorname{Li}_3(-1/u)
-2\operatorname{Li}_3(1/(1+u)).
\end{aligned}
\]
The complete proof is in
paper/bsd389_2026_12_06_EXACT_TRILOGARITHMIC_GREEN_FUNCTION.md.
This upgrades the “numerical” status of the closed form in Monroe v15 §18.5 to an exact special-function identity.

## NOT CLOSED — global analytic and arithmetic conclusion

The two PASS results do not prove Conjecture 17.4(a), the exact third-order Gross–Zagier identity, the determinant realization in Question 17.5, or BSD. The supplied v15 PDF still lacks the explicit normalized definition and four cusp expansions of \(E_\chi\); it lists the exact third-order regularization, derivation of the ramified factor at \(11\), and derivatives of the normalizing factor as open problems. The coefficientwise comparison with the full theta-weighted kernel, including indices divisible by \(11\), remains to be proved. The arithmetic comparison in Conjecture 17.4(b) remains equivalent to BSD over \(K\), given the analytic part.

## Repository

Branch: research/bsd389-archimedean-mellin-2026-12-06

- Cusp-correction note commit: fe2129794e29238a515710983413ecbf3ed69bab
- Trilogarithmic proof commit: 994965902b48455171deaea7b527757df17a7bec
