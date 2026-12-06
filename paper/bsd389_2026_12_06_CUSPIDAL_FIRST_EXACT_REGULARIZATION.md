# BSD 389a1 — canonical cuspidal pairing and the exact cutoff obstruction

**Date:** 2026-12-06  
**Scope:** the archimedean third-order kernel for \(E=389a1\) and \(K=\mathbb Q(\sqrt{-11})\). This is an audit and correction of the earlier draft of this note. It does **not** claim that Monroe's coefficientwise regularization, or Conjecture 17.4(a), has been proved.

## 1. The source's actual status

Monroe v15, §16.2, applies the coefficientwise smoothing \(e^{-n/X_0}\) to the divergent archimedean \(n\)-sum, with \(X=200000\) and \(X_0=X/10,X/20\). It then fits and removes nuisance terms of Eisenstein type jointly with the modular-symbol projection. Section 16.4 reports a finite-cutoff numerical comparison. Section 19.5 states that the remaining proof of Conjecture 17.4(a) is the exact analytic regularization, not a limit checked numerically.

Therefore:
- the ratio \(0.999\pm0.007\) is numerical evidence, not an exact identity;
- the two finite values \(X_0=X/10,X/20\) are stability checks, not a proof of an \(X_0\to\infty\) limit;
- the fitted nuisance terms have not, in the manuscript, been proved to be the complete exact polar part of the cutoff;
- a cusp-first regularization is a valid canonical alternative, but its equality with the particular coefficientwise procedure is an additional theorem.

This distinction is essential. The earlier version of this note overstated the status by identifying a canonical cusp pairing with the coefficientwise regularization and by asserting an unfolded product formula without deriving it from the exact normalization in §11.2. Those claims are withdrawn here.

## 2. What is already canonical

Let \(F_\varepsilon(z)\) denote the full weight-two automorphic family built from the theta series \(\Theta_K\) and the weight-one Eisenstein family \(E_\chi(z,\varepsilon)\), with the exact normalizations of Monroe v15, §§11.2 and 16. For the normalized newform \(f=f_{389a1}\), define
\[
\mathcal R_f(\varepsilon)
=
\int_{\Gamma_0(4279)\backslash\mathbb H}
F_\varepsilon(z)\,\overline{f(z)}\,y^2\,\frac{dx\,dy}{y^2},
\]
with the Petersson measure and oldform embedding fixed as in the source.

This integral is well-defined wherever \(F_\varepsilon\) has moderate growth: \(f\) decays exponentially at every cusp. If \(\eta_R\) is a smooth automorphic cutoff equal to one on the compact core and zero sufficiently far out in each cusp, then
\[
\mathcal R_{f,R}(\varepsilon)
=
\langle \eta_R F_\varepsilon,f\rangle
\longrightarrow
\mathcal R_f(\varepsilon)
\]
locally uniformly in \(\varepsilon\), together with its first three derivatives. Indeed, the omitted cusp tails are bounded by a polynomial in the cusp height times the exponential decay of \(f\).

Thus there is a canonical, modularly invariant cusp-first value. It is independent of the smooth cusp-cutoff profile. This fact alone does **not** identify it with the coefficientwise \(e^{-n/X_0}\) procedure: the latter is imposed at one Fourier cusp and is not automorphic for finite \(X_0\).

## 3. Exact spectral separation available at level 389

The minimal model is
\[
E:\quad y^2+y=x^3+x^2-2x.
\]
Over \(\mathbb F_2\), both \(x=0\) and \(x=1\) give two affine points, and there is the point at infinity. Hence
\[
\#E(\mathbb F_2)=5,\qquad
a_2(E)=2+1-5=-2.
\]
The weight-two Eisenstein eigensystem at prime level \(389\) has
\[
T_2\text{-eigenvalue }1+2=3.
\]
There is therefore an exact spectral gap
\[
a_2(f)-3=-5.
\]

On formal weight-two coefficient sequences \(a=(a_m)_{m\ge1}\), use
\[
(T_2a)_m=a_{2m}+2\,\mathbf 1_{2\mid m}\,a_{m/2}.
\]
The first-order divergence stated in Monroe v15, §16.2,
\[
-\frac{11}{389}\,\sigma_1(m)\log X,
\]
is an exact Eisenstein eigenvector: \(T_2\sigma_1=3\sigma_1\). It is annihilated by \(T_2-3\), while \(T_2-3\) acts on \(f\) by \(-5\).

More generally, consider the formal Eisenstein coefficient family
\[
A_m(u)=\sum_{d\mid m}d^{\,1-u}(m/d)^u.
\]
For \(m=2^r m_0\) with \(m_0\) odd, the divisor sum is multiplicative in \(m\), and its local factor is
\[
A_{2^r}(u)=\sum_{a=0}^{r}2^{a(1-u)}2^{(r-a)u}.
\]
This geometric sum satisfies
\[
A_{2^{r+1}}(u)+2A_{2^{r-1}}(u)
=\bigl(2^u+2^{1-u}\bigr)A_{2^r}(u)
\quad(r\ge1),
\]
with the same relation at \(r=0\) interpreted by \(A_2(u)=2^u+2^{1-u}\). Multiplicativity then gives the formal Hecke relation
\[
T_2 A(u)=\bigl(2^u+2^{1-u}\bigr)A(u).
\]
Differentiating \(j\) times at \(u=0\) shows
\[
(T_2-3)^{j+1}A^{(j)}(0)=0.
\]
In particular, the fourth power kills all jets of this one-parameter Eisenstein family through order three. The \(j\)-th derivative has coefficients
\[
A_m^{(j)}(0)
=
\sum_{d\mid m}d\bigl(\log(m/d)-\log d\bigr)^j.
\]

Let \(e_f\) be the primitive idempotent of the exact Hecke algebra on the \(+\)-modular-symbol space of level \(389\), acting as identity on the \(f\)-eigensystem and zero on the other cuspidal eigensystems. Such an idempotent exists by semisimplicity and multiplicity one. The operator
\[
\boxed{\quad
P_{f,3}:=\frac1{625}\,e_f(T_2-3)^4
\quad}
\]
acts as identity on \(f\), since \((-5)^4=625\), and kills every other cuspidal eigensystem. It also kills every generalized Eisenstein vector known to lie in the \(T_2=3\) jet space of order at most three.

This gives an exact replacement for numerical least-squares removal **for the one-parameter jet subspace just described**. It does not automatically remove every mixed divisor-log nuisance term in Monroe's §16.2. In fact, for
\[
B_{1,0}(m)=\sum_{d\mid m}d\log d,
\]
a direct exact calculation gives
\[
\bigl((T_2-3)^4B_{1,0}\bigr)(1)=-22\log2\ne0.
\]
Thus the full mixed nuisance family is not automatically killed by this fourth-power operator. More precisely, for any prime \(\ell\nmid389\), write \(m=\ell^r u\) with \((u,\ell)=1\). Exact divisor splitting gives
\[
\begin{aligned}
(T_\ell-(1+\ell))B_{1,0}(m)
&=\ell^{r+1}\log\ell\,\sigma_1(u),\\
(T_\ell-(1+\ell))B_{0,1}(m)
&=\log\ell\,\sigma_1(u),
\end{aligned}
\]
where
\[
B_{1,0}(m)=\sum_{d\mid m}d\log d,\qquad
B_{0,1}(m)=\sum_{d\mid m}d\log(m/d).
\]
For the local factors \(S_r=\sum_{j=0}^r j\ell^j\) and \(C_r=\sum_{j=0}^r(r-j)\ell^j\), the two defects are exactly
\[
S_{r+1}+\ell S_{r-1}-(1+\ell)S_r=\ell^{r+1},\qquad
C_{r+1}+\ell C_{r-1}-(1+\ell)C_r=1.
\]
At \(r=0\), the same formulas hold with the absent lower-index term set to zero. The defect is therefore a prime-by-prime boundary term depending on \(v_\ell(m)\); repeated applications generate further boundary-supported sequences. This explains why the simple generalized-eigenvector argument does not close the mixed family. The Hecke-jet separator is a genuine partial reduction, not yet a complete cutoff projector.

## 4. The precise theorem now isolated

Write \(c_m(X,\varepsilon)\) for the complete coefficient obtained by applying the termwise holomorphic-projection integral to the full pair contribution, including
\[
r(11m+389n)\,
\sigma(n,\varepsilon)\,
W_\infty\!\left(\frac{389n}{11m},\varepsilon\right)
e^{-n/X}.
\]
The theta coefficient \(r(11m+389n)\) must remain present; the local Dirichlet series \(\sum_n\sigma(n,\varepsilon)n^{-z}\) alone is not the complete pair coefficient.

The exact cutoff comparison would follow from the following statement, through derivative order three:
\[
\tag{H}
c(X,\varepsilon)
=
c^{\mathrm{can}}(\varepsilon)
+
\sum_{\nu}b_\nu(X,\varepsilon)\,E_\nu
+
R_X(\varepsilon),
\]
where:
1. every \(E_\nu\) lies in the generalized Eisenstein \(T_2=3\) jet space of order at most three;
2. \(P_{f,3}R_X^{(j)}(0)\to0\) for \(0\le j\le3\);
3. the remainder estimate is uniform for the full Hecke-index projection, not merely for a fixed finite range \(m\le M\).

If (H) is proved, then
\[
\lim_{X\to\infty}P_{f,3}\,c^{(j)}(X,0)
=
P_{f,3}\,c_{\mathrm{can}}^{(j)}(0),
\qquad 0\le j\le3,
\]
and the limit is independent of the fitted nuisance coefficients. This is the exact, Hecke-equivariant version of the regularization comparison.

The first-order part of (H) is already verified by the explicit \(\sigma_1(m)\log X\) divergence. The one-parameter divisor-log jets displayed in §3 are also annihilated exactly. The mixed divisor-log family is a stricter obstruction: the explicit counterexample above shows that it is not contained in the simple \(T_2=3\) jet space killed by \((T_2-3)^4\). What has **not** yet been established is the correct larger Hecke-stable nuisance module containing every higher-order term in Monroe's §16.2, including the mixed divisor-log and \(X^rK(m)\log^i m\) terms, together with a remainder uniform in \(m\).

## 5. Why the old cusp-truncation argument does not prove (H)

The cusp-first pairing is an integral over the modular quotient and is controlled by exponential decay of \(f\). The coefficientwise cutoff is a non-automorphic Fourier truncation at one cusp. Standard adjointness of holomorphic projection applies to the full automorphic family, not automatically to the non-automorphic truncated family.

Consequently, dominated convergence for \(\langle F_\varepsilon,f\rangle\) does not by itself prove convergence of the modular-symbol projection of \(c_m(X,\varepsilon)\). The missing step is exactly the Hecke-jet/polar-part statement (H), or an equivalent exact comparison of the coefficient cutoff with the modular cusp truncation.

## 6. Status and next proof obligation

**Established here:**
- a canonical cusp-first pairing exists and is independent of modular cusp-cutoff profile;
- the first-order cutoff divergence is exactly Eisenstein and is annihilated by \(T_2-3\);
- the level-389 spectral gap is exactly \(a_2(f)=-2\) versus \(1+2=3\);
- the explicit operator \(P_{f,3}\) isolates \(f\) and kills third-order generalized Eisenstein jets.

**Still open:**
- prove (H) for the complete theta-weighted pair coefficient, including every higher-order nuisance term and a uniform Hecke-index remainder;
- derive the exact Rankin–Selberg unfolding and central scalar from the stated \(E_\chi\) normalization, rather than importing the numerical target;
- only then identify the third derivative with the exact \(L'''(E/K,1)\) expression.

The next calculation is therefore not another numerical cutoff run. It is the exact constant-term calculation at every cusp of the full theta–Eisenstein family, followed by the Hecke action on those constant-term jets. This is the one analytic task that can turn the empirical nuisance fit into an exact, canonical projection.

The arithmetic BSD comparison remains separate; no global BSD or global finiteness of \(\Sha\) is claimed by this note.

## References

- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, version 15, 3 December 2026, §§11.2, 16.1–16.4, 17–19.
- The local Mellin and trilogarithm identities are recorded in the accompanying archimedean Mellin note; they do not establish (H).
