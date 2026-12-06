# BSD 389a1 — exact archimedean kernel and Mellin identities

> **Audit correction (2026-12-06).** The local Dirichlet series in §4 uses the finite-term ramified factor \(11^{vs}-\chi(n')11^{-vs}\). The archimedean \(n<0\) terms use the opposite sign \(11^{vs}+\chi(n')11^{-vs}\), and every full coefficient also carries \(r(11m+389n)\). Therefore the contour in the old §5 and its two residues are **not** a regularization of the full archimedean pair coefficient. Those full-coefficient residue claims are withdrawn. The local Mellin transform (3.1) and the trilogarithm formula (2.6) remain valid local identities. The exact full-theta canonical regularization is now proved by the Hecke/cusp-corrected construction in paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md.

**Date:** 2026-12-06  
**Scope:** second property only: archimedean realization for E=389a1 and K=Q(sqrt(-11)). The p=5 first-layer primitivity proof is preserved on the parent branch. This note does not claim BSD or the global third-order Gross–Zagier identity has been proved.

## 1. Target and status boundary

Write
\[
L(E/K,s)=L(E,s)L(E^{K},s),\qquad K=\mathbb Q(\sqrt{-11}).
\]
Here the analytic orders are 2 and 1, respectively, so
\[
L'''(E/K,1)=3L''(E,1)L'(E^K,1).
\]
The target analytic statement is the exact f-isotypic identity for the third central derivative of the Gross–Zagier/Rankin–Selberg kernel. Monroe v15 reports numerical agreement at ratio 0.999 (standard error 0.007), but explicitly leaves the exact analytic regularization as the open part of Conjecture 17.4(a). Its arithmetic part 17.4(b), conditional on (a), is equivalent to BSD for E/K. The numerical agreement is not a proof.

The local archimedean function and its parameter family can, however, be made exact. This section records that result and a canonical Mellin prescription for the still-divergent global coefficient sum.

## 2. Exact local archimedean family

For \(t>0\), put
\[
W_\infty(t,s):=
\frac{s\Gamma(1-s)}{t}\,
{}_2F_1(1+s,1-s;2;-1/t).
\tag{2.1}
\]
Euler's integral for the hypergeometric function gives, for s near 0,
\[
W_\infty(t,s)=
\frac{s\,t^s}{\Gamma(1+s)}
\int_0^1
\frac{x^{-s}(1-x)^s}{(t+x)^{1+s}}\,dx.
\tag{2.2}
\]
In particular,
\[
\partial_sW_\infty(t,0)=\log(1+1/t).
\]

For \(u>0\), set
\[
g(u,s)=u^{-1}{}_2F_1(1+s,1-s;2;-1/u),
\qquad
W_\infty(u,s)=s\Gamma(1-s)g(u,s).
\]
Let
\[
G_0=\log(1+1/u),\qquad
w(G)=\frac1{e^G-1},\qquad
\ell(G)=\log\frac{w(G)}{w(G_0-G)}.
\]
The Green-coordinate identity (Monroe v15, Theorem 18.6) is
\[
\Gamma(1+s)\Gamma(1-s)g(u,s)
=\int_0^{G_0}e^{s\ell(G)}\,dG.
\tag{2.3}
\]
Since \(\ell(G_0-G)=-\ell(G)\), g is even in s. Expanding (2.3) yields the exact coefficient
\[
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4),
\]
\[
g_0(u)=G_0,\qquad
g_2(u)=\frac12\int_0^{G_0}\ell(G)^2\,dG-\zeta(2)G_0.
\tag{2.4}
\]

The differential equation for the hypergeometric family gives
\[
\Delta g_2=\frac{g_0}{u},
\qquad
\Delta h:=\frac{d}{du}\left(u(u+1)\frac{dh}{du}\right).
\tag{2.5}
\]
This determines g2 uniquely with the decaying boundary condition at \(u=\infty\). To evaluate it, put \(c=1/u\) and \(H(c)=g_2(1/c)\). Equation (2.5) becomes
\[
\frac{d}{dc}\big((1+c)H'(c)\big)=\frac{\log(1+c)}c.
\]
Using \(H(0)=0\), integration gives
\[
H'(c)=-\frac{\operatorname{Li}_2(-c)}{1+c}.
\]
A second integration, using the standard dilogarithm identity
\[
\operatorname{Li}_2\!\left(\frac c{1+c}\right)
=-\operatorname{Li}_2(-c)-\frac12\log^2(1+c),
\]
gives the exact trilogarithmic expression
\[
\boxed{
g_2(u)=
\frac13\log^3(1+1/u)
+\operatorname{Li}_2(-1/u)\log(1+1/u)
-2\operatorname{Li}_3(-1/u)
-2\operatorname{Li}_3(1/(1+u)).
}
\tag{2.6}
\]
Thus the local trilogarithmic term is not merely a numerical fit: it is the unique solution of (2.5) with the stated boundary condition.

## 3. Exact Mellin transform

Define
\[
\widehat W_\infty(z,s)
:=\int_0^\infty W_\infty(t,s)t^{z-1}\,dt.
\]
Substitute (2.2), interchange the integrals in the domain
\[
|\operatorname{Re}s|<\operatorname{Re}z<1,
\]
and evaluate the t-integral and x-integral as beta integrals:
\[
\begin{aligned}
\widehat W_\infty(z,s)
&=\frac{s}{\Gamma(1+s)}
B(z+s,1-z)B(z-s,1+s)\\
&=\boxed{
\frac{s\,\Gamma(z+s)\Gamma(z-s)\Gamma(1-z)}
{\Gamma(1+s)\Gamma(z+1)}.
}
\end{aligned}
\tag{3.1}
\]
At s=0 this gives
\[
\lim_{s\to0}\frac{\widehat W_\infty(z,s)}s
=\frac{\pi}{z\sin(\pi z)},
\tag{3.2}
\]
which is exactly the Mellin transform of \(\log(1+1/t)\).

Equation (3.1) is an exact identity, not an asymptotic approximation.

## 4. Dirichlet factor for the corrected finite arithmetic weights

Let \(\chi=\chi_{-11}\), and for \((n',11)=1\) put
\[
\sigma_0(n',s)=\sum_{d\mid n'}\chi(d)(n'/d^2)^s.
\]
Use the corrected local factor at 11 from Monroe v15, Proposition 19.1:
\[
\sigma(11^v n',s)=
\begin{cases}
\sigma_0(n',s),&v=0,\\
\sigma_0(n',s)\big(11^{vs}-\chi(n')11^{-vs}\big),&v\ge1.
\end{cases}
\tag{4.1}
\]
Write \(\zeta^{(11)}(w)=(1-11^{-w})\zeta(w)\), and define
\[
D_0(z,s)=L(z+s,\chi)\zeta^{(11)}(z-s),\qquad
D_1(z,s)=\zeta^{(11)}(z+s)L(z-s,\chi).
\]
Then the Dirichlet series of the corrected weights, initially in its half-plane of absolute convergence, factors exactly as
\[
\boxed{
\mathcal D(z,s):=\sum_{n\ge1}\frac{\sigma(n,s)}{n^z}
=D_0(z,s)
+\frac{11^{s-z}}{1-11^{-z}}D_0(z,s)
-\frac{11^{-s-z}}{1-11^{-z}}D_1(z,s).
}
\tag{4.2}
\]
This follows by writing \(n=11^v n'\), summing the geometric series in v, and using the divisor definition of \(\sigma_0\). Formula (4.2) supplies a meromorphic continuation in z and s, including the corrected 11-factor; it avoids reverting to the superseded uncorrected factor. As a local check, for n=22 one has \(\chi(2)=-1\), hence
\[
\sigma(22,s)=(2^s-2^{-s})(11^s+11^{-s}),
\qquad
\sigma(22,0)=0,quad
\sigma'(22,0)=4\log 2,
\]
which is exactly the corrected n=22 contribution reported in §19.

## 5. Superseded local-only contour candidate (not the full pair coefficient)

The contour written in the earlier draft,
\[
\frac1{2\pi i}\int_{(\sigma)}
\widehat W_\infty(z,s)c_m^{-z}\mathcal D(z,s)\,dz,
\]
uses the Dirichlet series \(\mathcal D(z,s)\) of the finite local divisor weights from §4. It does not contain the archimedean ramified-\(11\) plus-sign factor and it does not contain the shifted theta coefficient \(r(11m+389n)\). It is therefore **not** the Mellin finite part of Monroe's full archimedean coefficient. The old formulas for its residues \(r_\pm(s)\), and any identification of those residues with the four cusp/scattering terms, are withdrawn for the full BSD problem.

The local transform (3.1) remains correct. What fails is the attempted substitution of the finite local Dirichlet series for the complete shifted theta-weighted series. The complete series is a shifted convolution and its continuation must be taken from the automorphic family, not from the Euler product of \(\sigma(n,s)\) alone.

## 6. Exact full-theta regularization now available

The missing automorphic continuation is supplied by the canonical Rankin/Hecke construction in
paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md.

That construction:
1. fixes the exact scalar from Monroe §11.2 and Gross–Zagier Proposition (1.2);
2. computes both traced cusp polynomials through order three and checks the first jet against Gross–Zagier Proposition (6.8);
3. subtracts the unique degree-three Eisenstein cusp-jet correction using the invertible \(2\times2\) level-389 cusp matrix;
4. applies Gross–Zagier's Hecke-trick holomorphic projection coefficient by coefficient to the complete Fourier expansion, retaining \(r(11m\pm389n)\);
5. gives the exact f-isotypic identity for the resulting **canonical cusp-corrected regularization**.

The original one-cusp exponential cutoff \(e^{-n/X_0}\) with fitted nuisance terms is not proved equal to this canonical finite part. If the original cutoff itself is retained as the definition, that equivalence remains an additional coefficientwise theorem. The canonical regularization is a mathematically exact replacement.

The arithmetic higher Gross–Zagier determinant comparison remains open and is not supplied by this analytic result.

## 7. Reproduction

The accompanying script numerically checks the local identities (3.1), (3.2), and (2.4)–(2.6). These are local consistency checks only; the full automorphic projection theorem is proved separately in the canonical Rankin/Hecke note.

## References

- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, version 15, 3 December 2026, §§16–19, Theorem 18.6, Corollary 18.7, Proposition 19.1, Conjecture 17.4.
- F. Castella and T. Sano, *On the equivariant Heegner point main conjecture and refined conjectures of Birch–Swinnerton-Dyer type*, arXiv:2611.34704, §§3.1–3.2 for the Selmer-complex and regularized Heegner conventions.


## 8. Scope correction: the local Mellin series is not the full pair coefficient

There is an important distinction between the local divisor-weight sum in §5 and the full Heegner-pair coefficient. The exact counting identity of §17.1 contains the additional theta coefficient
\[
r(11m+389n)=\sum_{d\mid 11m+389n}\chi_{-11}(d).
\]
Thus the full archimedean contribution at Hecke index \(m\) has the shape
\[
\sum_{n\ge1}r(11m+389n)\,\sigma(n,s)\,
W_\infty\!\left(\frac{389n}{11m},s\right),
\]
with the appropriate finite/definite terms added separately. The local Dirichlet series \(\mathcal D(z,s)=\sum_n\sigma(n,s)n^{-z}\) in §4 and its Mellin finite part in §5 do **not** contain this factor \(r(11m+389n)\). They are exact local-factor identities, but they are not by themselves a regularization of the complete pair coefficient and must not be identified with \(\mathcal K^{\rm pair}\).

The full theta coefficient is retained automatically by working with the complete Rankin–Selberg input \(\Theta_K E_\chi\) and taking its cuspidal Petersson projection before removing the smoothing. The next note proves the corresponding cuspidal-first regularization statement. This corrects the scope of §§5–6; it does not invalidate the local Mellin transform or the local Abel-contour calculation.
