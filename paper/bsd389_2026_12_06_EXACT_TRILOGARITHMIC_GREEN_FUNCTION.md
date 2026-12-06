# BSD 389a1 — exact proof of the archimedean trilogarithmic Green function

**Date:** 2026-12-06  
**Scope:** prove the closed form for the local third-order archimedean function \(g_2\) in Monroe v15, §§16.5 and 18.2. This closes the special-function identification only; it does not prove the global regularization, Conjecture 17.4(a), the higher Gross–Zagier determinant identity, or BSD.

## 1. Input identity from the source

Put
\[
G_0(u)=\log(1+1/u),\qquad
w(G)=\frac1{e^G-1},\qquad
\ell_{G_0}(G)=\log\frac{w(G)}{w(G_0-G)}.
\]
Theorem 18.6 and Corollary 18.7(ii) give the exact integral
\[
g_2(u)=\frac12\int_0^{G_0(u)}\ell_{G_0(u)}(G)^2\,dG
-\zeta(2)G_0(u).
\]
The differential equation obtained by taking the \(s^2\)-coefficient in the radial equation of Corollary 18.7(iii) is
\[
\Delta g_2=\frac{g_0}{u},\qquad
\Delta=\frac{d}{du}\left(u(u+1)\frac{d}{du}\right),
\qquad g_0=G_0(u).
\]

The source labels the trilogarithmic closed form as numerical. We now prove it exactly from this integral characterization.

## 2. Boundary condition at infinity

As \(G\to0^+\),
\[
w(G)=G^{-1}-\frac12+O(G),
\qquad
\log w(G)=-\log G-\frac G2+O(G^2).
\]
Set \(G=G_0t\), \(0<t<1\). Uniformly in \(t\),
\[
\ell_{G_0}(G_0t)
=\log\frac{1-t}{t}+O(G_0).
\]
Consequently
\[
\begin{aligned}
\frac12\int_0^{G_0}\ell_{G_0}(G)^2\,dG
&=\frac{G_0}{2}\int_0^1
\log^2\frac{1-t}{t}\,dt+O(G_0^2)\\
&=\frac{\pi^2}{6}G_0+O(G_0^2)\\
&=\zeta(2)G_0+O(G_0^2).
\end{aligned}
\]
Here
\[
\int_0^1\log^2\frac{1-t}{t}\,dt=\frac{\pi^2}{3},
\]
which follows by expanding the square and using
\(\int_0^1\log^2t\,dt=2\) and
\(\int_0^1\log t\log(1-t)\,dt=2-\pi^2/6\).
The linear term cancels the explicit \(-\zeta(2)G_0\), so
\[
g_2(u)=O(G_0(u)^2)=O(u^{-2})\qquad(u\to\infty).
\]

## 3. Exact solution of the differential equation

Set \(x=1/u\), \(G=\log(1+x)\), and define
\[
H(x)=\frac13G^3+\operatorname{Li}_2(-x)G
-2\operatorname{Li}_3(-x)
-2\operatorname{Li}_3\!\left(\frac{x}{1+x}\right).
\]
We prove that \(H\) satisfies the transformed differential equation and the same boundary condition.

First, the dilogarithm identity
\[
\operatorname{Li}_2\!\left(\frac{x}{1+x}\right)
+\operatorname{Li}_2(-x)
=-\frac12\log^2(1+x)
\tag{1}
\]
holds for \(x\ge0\). To verify it, differentiate the left side plus
\(\frac12\log^2(1+x)\), using
\[
\frac{d}{dx}\operatorname{Li}_2(-x)
=-\frac{\log(1+x)}x,\qquad
\frac{d}{dx}\operatorname{Li}_2\!\left(\frac{x}{1+x}\right)
=\frac{\log(1+x)}{x(1+x)};
\]
the derivative is zero and the value at \(x=0\) is zero.

Write \(A=\operatorname{Li}_2(-x)\) and
\(D=\operatorname{Li}_2(x/(1+x))\). The polylogarithm derivative rules and (1) give
\[
A'=-G/x,\qquad
\frac{d}{dx}\operatorname{Li}_3(-x)=A/x,\qquad
\frac{d}{dx}\operatorname{Li}_3(x/(1+x))
=\frac{D}{x(1+x)},
\]
with \(D=-A-G^2/2\). Differentiating \(H\) and collecting the \(G^2\)- and \(A\)-terms yields the exact simplification
\[
\boxed{H'(x)=-\frac{\operatorname{Li}_2(-x)}{1+x}.}
\]
Differentiating once more,
\[
H''(x)=\frac{G}{x(1+x)}
+\frac{\operatorname{Li}_2(-x)}{(1+x)^2}.
\]
It follows immediately that
\[
\boxed{(1+x)H''(x)+H'(x)=\frac{\log(1+x)}x.}
\tag{2}
\]

On the other hand, if \(h(x)=g_2(1/x)\), then
\[
\Delta g_2=x^2\big((1+x)h''+h'\big),
\qquad
g_0/u=x\log(1+x).
\]
Thus the equation \(\Delta g_2=g_0/u\) is exactly (2).

Finally, \(H(0)=0\), and \(H'(x)=-\operatorname{Li}_2(-x)/(1+x)=x+O(x^2)\). Hence
\[
H(x)=O(x^2)\quad(x\to0^+),
\]
the same boundary condition as the integral-defined \(g_2\).

The difference of two solutions of (2) satisfies
\[
(1+x)h''+h'=0
\quad\Longleftrightarrow\quad
((1+x)h')'=0,
\]
so it is \(C_1\log(1+x)+C_2\). The \(O(x^2)\) boundary condition forces \(C_1=C_2=0\). Therefore the integral-defined function and \(H\) agree identically.

## 4. Exact conclusion

We have proved, not numerically fitted,
\[
\boxed{
\begin{aligned}
g_2(u)={}&\frac13\log^3(1+1/u)
+\operatorname{Li}_2(-1/u)\log(1+1/u)\\
&-2\operatorname{Li}_3(-1/u)
-2\operatorname{Li}_3(1/(1+u)).
\end{aligned}}
\]
This upgrades the “numerical (\(10^{-14}\))” status assigned to the closed trilogarithmic form in Monroe v15, §18.5, to an exact theorem, assuming the integral identity and radial differential equation stated in §§18.2 and Corollary 18.7.

## 5. What remains global

This proof identifies the archimedean local summand exactly. It does not show that the full coefficientwise regularized kernel is the modular holomorphic projection, nor that its \(f_{389a1}\)-component equals \(L'''(E/K,1)\). Those require the exact four-cusp constant terms, the ramified \(11\)-factor from the Eisenstein family, and the third-order normalizing factor. The arithmetic realization as a determinant of Néron–Tate heights remains a further theorem, not a consequence of this special-function identity.

## References

- S. Monroe, supplied v15 PDF, §§16.5, 18.2, Corollary 18.7, and status table §18.5.
