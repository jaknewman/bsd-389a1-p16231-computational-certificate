# BSD 389a1 — exact cusp-correction system at level 4279

**Date:** 2026-12-06  
**Scope:** the archimedean third-order Gross–Zagier kernel for \(E=389a1\), \(K=\mathbf Q(\sqrt{-11})\). This note proves an exact linear-algebra reduction for cusp subtraction. It does **not** claim that the exact third-order regularization or BSD has been proved.

## 1. Four cusps and their widths

Put \(M=11\cdot389=4279\). Since \(M\) is squarefree, \(\Gamma_0(M)\) has exactly four cusps, represented by \(1/c\), \(c\mid M\). For a reduced cusp \(a/c\), its width is
\[
w(a/c)=\frac{M}{\gcd(c^2,M)}.
\]
The complete list is

| \(c\) | cusp \(1/c\) | \(N_1=\gcd(c,M)\) | width |
|---:|---:|---:|---:|
| \(1\) | \(1\sim0\) | \(1\) | \(4279\) |
| \(11\) | \(1/11\) | \(11\) | \(389\) |
| \(389\) | \(1/389\) | \(389\) | \(11\) |
| \(4279\) | \(1/4279\sim\infty\) | \(4279\) | \(1\) |

There is one cusp for each divisor \(N_1\mid M\). Thus the dependence-on-\(\gcd(c,M)\) hypothesis in Gross–Zagier's higher-level holomorphic-projection proposition is automatic at this squarefree level.

For each \(c\mid M\), one may use
\[
\alpha_c=\begin{pmatrix}1&0\\c&1\end{pmatrix}\in SL_2(\mathbf Z),
\qquad \alpha_c(\infty)=1/c.
\]
The cusp height \(y\) below is the imaginary part after applying this \(\alpha_c\), as in Gross–Zagier's convention.

## 2. Exact cusp-correction matrix

Let \(\widetilde\Phi\) be a weight-two automorphic function on \(\Gamma_0(M)\) with cusp expansions
\[
(\widetilde\Phi|_2\alpha_c)(z)
=A(N_1)\log y+B(N_1)+O(y^{-\epsilon}),
\qquad N_1=\gcd(c,M).
\]
Gross–Zagier construct weight-two nonholomorphic Eisenstein functions \(E(z)\) and \(F(z)\), orthogonal to holomorphic cusp forms, with
\[
E(z)=1+O(y^{-1}),\qquad
F(z)=\log y+O(y^{-1}\log y).
\]
For \(D\mid M\), the oldforms \(E(Dz)\), \(F(Dz)\) have cusp expansions
\[
E(Dz)|_2\alpha_c
=C(N_1,D)+O(y^{-1}),
\]
\[
F(Dz)|_2\alpha_c
=C(N_1,D)\{\log y+L(N_1,D)\}
+O(y^{-1}\log y),
\]
where
\[
C(N_1,D)=\frac{\gcd(D,N_1)^2}{D^2},
\qquad
L(N_1,D)=\log\frac{\gcd(D,N_1)^2}{D}.
\]
Consequently the coefficients \(\alpha(D),\beta(D)\) in
\[
\widetilde\Phi^*
=\widetilde\Phi-\sum_{D\mid M}
\{\alpha(D)F(Dz)+\beta(D)E(Dz)\}
\]
are determined by the exact linear systems
\[
\sum_{D\mid M}C(N_1,D)\alpha(D)=A(N_1),
\]
\[
\sum_{D\mid M}C(N_1,D)
\{\beta(D)+\alpha(D)L(N_1,D)\}=B(N_1).
\]
The resulting \(\widetilde\Phi^*\) is small at every cusp and has the same Petersson pairings with cusp forms as \(\widetilde\Phi\).

Order rows and columns as \(1,11,389,4279\). The matrix is exactly
\[
C=
\begin{pmatrix}
1&1/121&1/151321&1/18309841\\
1&1&1/151321&1/151321\\
1&1/121&1&1/121\\
1&1&1&1
\end{pmatrix}.
\]
Its determinant and inverse are
\[
\rho=\left(1-\frac1{11^2}\right)
      \left(1-\frac1{389^2}\right)
=\frac{18158400}{18309841},
\qquad \det C=\rho^2,
\]
\[
C^{-1}=\frac1{18158400}
\begin{pmatrix}
18309841&-151321&-121&1\\
-18309841&18309841&121&-121\\
-18309841&151321&18309841&-151321\\
18309841&-18309841&-18309841&18309841
\end{pmatrix}.
\]
In particular, the first correction coefficients are explicitly
\[
\alpha(1)=\rho^{-1}\left(
 A(1)-\frac{A(11)}{121}
-\frac{A(389)}{151321}
+\frac{A(4279)}{18309841}\right),
\]
and
\[
\begin{aligned}
\beta(1)={}&\rho^{-1}\left(
 B(1)-\frac{B(11)-2A(11)\log 11}{121}
-\frac{B(389)-2A(389)\log389}{151321}\right.\\
&\left.\hspace{22mm}
+\frac{B(4279)-2A(4279)\log4279}{18309841}
\right)\\
&-2\alpha(1)\left(\frac{\log11}{120}
+\frac{\log389}{151320}\right).
\end{aligned}
\]
These are exact identities, not fitted formulas.

## 3. Extension to the third logarithmic order

The same construction extends algebraically to a cusp polynomial of degree at most three. Let
\[
E_{2,s}(z)=\sum_{\gamma\in\Gamma_\infty\backslash SL_2(\mathbf Z)}
y^s|_2\gamma
\]
be the Gross–Zagier weight-two Eisenstein family, continued to \(s=0\). Its cusp asymptotic gives, for \(D\mid M\),
\[
E_{2,s}(Dz)|_2\alpha_c
=C(N_1,D)\exp\!\big(sL(N_1,D)\big)y^s
+O(y^{-1-\Re(s)}).
\]
Therefore
\[
\left.\partial_s^j E_{2,s}(Dz)\right|_{s=0}
\Big|_2\alpha_c
=C(N_1,D)\{\log y+L(N_1,D)\}^j
+O\!\left(y^{-1}(1+\log^j y)\right)
\]
for \(0\le j\le3\).

Write the third-order cusp growth as
\[
P_{N_1}(\log y)
=\sum_{j=0}^3p_{N_1,j}(\log y)^j.
\]
A linear combination of the four oldform jets for each \(j\) matches the four cusp polynomials. The coefficient system is triangular in the logarithmic degree, with diagonal block \(C\) at every degree. Since \(\det C=\rho^2\ne0\), the full \(16\times16\) system is invertible. Thus **any** prescribed four cusp polynomials of degree at most three can be removed uniquely by the sixteen functions
\[
\left.\partial_s^jE_{2,s}(Dz)\right|_{s=0},
\qquad D\mid4279,\quad 0\le j\le3.
\]
This is the exact order-three cusp-subtraction mechanism. It is a finite-dimensional consequence of the Gross–Zagier Eisenstein family and does not rely on least-squares fitting.

## 4. What this does and does not close

The preceding calculation closes the *linear-algebraic cusp-subtraction subproblem*: once the four cusp polynomials \(P_{1},P_{11},P_{389},P_{4279}\) of the actual kernel are known, there is a unique exact Eisenstein-jet correction. The four cusp widths and the complete correction matrix are now explicit.

It does **not** yet evaluate those four polynomials for Monroe's particular kernel. In the supplied v15 PDF, §11.2 introduces \(E_\chi(z,u)\) only as “the weight-one Eisenstein series of level \(M=11\cdot389\)”; the paper does not give its defining coset sum, nebentypus, Fourier normalization, or its four Atkin–Lehner-transformed constant terms. The Rankin–Selberg identity in that paragraph fixes a target integral but does not, by itself, specify those missing cusp expansions.

The manuscript itself lists as open:
- exact regularization of the third-order kernel (Question 21.15);
- derivation of the corrected ramified factor \(11^{vs}-\chi(n')11^{-vs}\) directly from the Eisenstein series (Question 21.18);
- determination of the order-two and order-three derivatives of the normalizing factor using the rank-one \(37a1\) test (Question 21.19).

These are not cosmetic omissions: they are exactly the data needed to identify the four \(P_{N_1}\) and the normalized third-order family. The numerical ratio \(0.999\pm0.007\) in §19.4 is not a substitute for them.

A further local qualification: Gross–Zagier's displayed coefficient formula (their (6.5)) is stated for Fourier indices \(m\) coprime to the full level. Monroe's target indices are only required to be coprime to \(389\), and may be divisible by \(11\). Extending the formula to those indices requires the exact \(U_{11}\)/oldform relation and the ramified local normalization; this is tied to Question 21.18.

## 5. Precise next input

To finish the analytic identity rather than merely the cusp linear algebra, one must supply or derive:
1. the exact definition of \(E_\chi(z,u)\), including its character, coset normalization, and \(s\)-dependent scalar;
2. its Fourier expansions after the four cusp changes \(\alpha_c\), through the third derivative at the central parameter;
3. the induced cusp polynomials \(P_{N_1}\) of the full theta–Eisenstein kernel, with the oldform embedding fixed;
4. the \(U_{11}\) relation for indices divisible by \(11\);
5. the derivatives through order three of the global normalizing factor.

Only after these are established can the above inverse matrix be applied to produce the exact coefficientwise finite part and prove the analytic identity in Conjecture 17.4(a). The arithmetic comparison in Conjecture 17.4(b), which the manuscript identifies with BSD over \(K\) given (a), remains separate.

## References

- B. H. Gross and D. B. Zagier, “Heegner points and derivatives of \(L\)-series,” *Invent. Math.* 84 (1986), §IV.6, especially Proposition (6.2), equations (6.3)–(6.6), and Proposition (6.7). The source gives the cusp asymptotics of \(E_{2,s}(Dz)\), the exact cusp-correction system, and the inverse formula.
- S. Monroe, supplied v15 PDF, §§11.2, 16.2–16.4, 17.3–17.5, 18.5, 19.1–19.5, and open problems 21.15, 21.18, 21.19.
