# BSD 389a1 — exact archimedean kernel and Mellin regularization candidate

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

## 5. Candidate canonical regularization

For
\[
c_m=\frac{N}{m|D|}=\frac{389}{11m},
\]
fix \(0<\sigma<1\) and restrict s to a neighbourhood of 0 with
\[
|\operatorname{Re}s|<\min(\sigma,1-\sigma).
\]
The poles of \(\mathcal D(z,s)\) at \(z=1\pm s\) then lie to the right of the contour \(\operatorname{Re}z=\sigma\). Define
\[
\boxed{
\mathcal A_m^{\mathrm{Mellin}}(s)
:=\frac1{2\pi i}
\int_{\operatorname{Re}z=\sigma}
\widehat W_\infty(z,s)c_m^{-z}\mathcal D(z,s)\,dz.
}
\tag{5.1}
\]
The gamma factors in (3.1) give exponential decay on vertical lines, while the Dirichlet factors have polynomial growth. Thus (5.1) is an absolutely convergent contour integral and defines a holomorphic germ at s=0. It is independent of the choice of \(\sigma\) as long as the contour is moved without crossing a pole.

In fact, (5.1) is not merely a formal prescription: it is the exact constant term of an Abel-damped sum after two explicit polar contributions are removed. Put
\[
S_{m,X}(s)=\sum_{n\ge1}\sigma(n,s)W_\infty(c_m n,s)e^{-n/X}.
\]
Choose \(a\) with \(|\Re s|<a<1-|\Re s|\), and choose \(b>1+|\Re s|-a\). Insert the Mellin inversions for \(W_\infty\) and \(e^{-x}\), and use the absolutely convergent Dirichlet series on the line \(\Re(z+w)=a+b\). This gives
\[
S_{m,X}(s)=\frac1{(2\pi i)^2}
\int_{(a)}\int_{(b)}
\widehat W_\infty(z,s)c_m^{-z}\Gamma(w)X^w
\mathcal D(z+w,s)\,dw\,dz.
\]
Shift the w-contour to \(\Re w=-\delta\), with \(0<\delta<a\); this keeps \(\Re(z+w)>0\) and avoids the artificial denominator poles at \(11^{-(z+w)}=1\). The crossed poles are w=0 and w=1\pm s-z. The residue at w=0 is exactly (5.1). The other two residues are explicit:
\[
r_+(s)=\operatorname{Res}_{z=1+s}\mathcal D(z,s)
=\frac{10}{11}
\frac{1-11^{-1-s}+11^{-1}}{1-11^{-1-s}}
L(1+2s,\chi),
\]
\[
r_-(s)=\operatorname{Res}_{z=1-s}\mathcal D(z,s)
=-\frac{10}{121}
\frac{L(1-2s,\chi)}{1-11^{-1+s}}.
\]
Consequently,
\[
\boxed{
S_{m,X}(s)=\mathcal A_m^{\mathrm{Mellin}}(s)
+\sum_{\varepsilon=\pm1}r_\varepsilon(s)
\frac1{2\pi i}\int_{(a)}
\widehat W_\infty(z,s)c_m^{-z}
\Gamma(1+\varepsilon s-z)X^{1+\varepsilon s-z}\,dz
+O(X^{-\delta}).
}
\tag{5.2}
\]
The error is uniform for s in a sufficiently small compact neighbourhood of 0. The two polar terms are interpreted together by analytic continuation at s=0, where their poles coalesce. Thus (5.1) is the exact Abel finite part after subtracting the two explicitly determined polar contributions; the resulting third derivative has no arbitrary cutoff parameter.

**Remaining comparison:** Monroe's numerical implementation uses a finite cutoff and fitted constant-term shapes. One must still prove that its particular subtraction agrees with the Abel finite part (5.2), or replace it by (5.2) throughout the pair-kernel definition. The latter is a mathematically canonical option, but the global modular-projection identity still has to be proved.

## 6. The global closure theorem still required

Let \(\mathcal K^{\mathrm{pair}}(s)\) denote the q-series whose m-th coefficient is the sum of the finite-prime terms and the regularized archimedean pair terms of §§17–18. Let \(\mathcal K^{\mathrm{RS}}(s)\) be the holomorphic projection of the Rankin–Selberg product
\[
f_E(z)\Theta_K(z)E_\chi(z,s-1).
\]
The decisive statement is the exact equality
\[
\boxed{
\mathcal K^{\mathrm{pair}}(s)
=\mathcal K^{\mathrm{RS}}(s)
}
\tag{6.1}
\]
as meromorphic modular-form-valued families near the central point, with the same cusp normalization. Unfolding then identifies the f-component with the explicit Rankin–Selberg product
\[
L(E,s)L(E^K,s)L^{(389)}(\chi,2s-1)
\]
times its gamma and elementary local factors. Taking the third derivative gives the exact analytic identity of Conjecture 17.4(a).

The proof of (6.1) splits into two tasks:

1. Prove the Mellin finite-part/cutoff comparison in §5, including the residues and cusp constants.
2. Prove that the resulting coefficient family is exactly the holomorphic projection of the Rankin–Selberg product, not merely numerically modular after truncation.

Only after (6.1) is proved is the archimedean part closed. Conjecture 17.4(b) remains a separate arithmetic statement equivalent to BSD for E/K; this note makes no claim about it.

## 7. Reproduction

The accompanying script numerically checks (3.1), (3.2), and (2.4)–(2.6) at several non-singular test points. These tests are consistency checks for the exact formulas; they are not a proof of (6.1).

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
