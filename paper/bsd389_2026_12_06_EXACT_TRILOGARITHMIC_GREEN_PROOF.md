# BSD 389a1 — exact proof of the trilogarithmic archimedean Green kernel

**Date:** 2026-12-06  
**Scope:** prove, rather than numerically identify, the closed trilogarithmic formula for the coefficient \(g_2\) in the third-order archimedean Gross–Zagier kernel. This closes the local special-function identity in Monroe v15 §§16.5 and 18.2. It does not prove the global arithmetic higher Gross–Zagier reciprocity of Question 17.5.

## 1. The differential equation determining the second even coefficient

For \(u>0\), put
\[
g(u,s)=u^{-1}\,{}_2F_1(1+s,1-s;2;-1/u),
\qquad
W_\infty(u,s)=s\Gamma(1-s)g(u,s).
\]
The hypergeometric equation gives
\[
u(u+1)\partial_u^2g+(2u+1)\partial_ug
=\frac{s^2}{u}g.
\tag{1}
\]
The convolution symmetry \(g(u,s)=g(u,-s)\) gives an even expansion
\[
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4).
\]
At order \(s^0\) and \(s^2\), (1) becomes
\[
\Delta g_0=0,\qquad
\Delta g_2=\frac{g_0}{u},
\qquad
\Delta h:=\frac{d}{du}\left(u(u+1)\frac{dh}{du}\right).
\tag{2}
\]
The hypergeometric series at \(1/u=0\) gives
\[
g_0(u)=\log(1+u^{-1}),\qquad g_2(u)=O(u^{-2}).
\tag{3}
\]
The second condition is important: the coefficient of \(u^{-1}\) in \(g(u,s)\) is independent of \(s\), so it contributes nothing to \(g_2\).

## 2. Closed form and exact differentiation

Set
\[
x=u^{-1},\qquad G=\log(1+x),\qquad y=\frac{x}{1+x}.
\]
Define
\[
\boxed{
F(x)=\frac{G^3}{3}
+\operatorname{Li}_2(-x)G
-2\operatorname{Li}_3(-x)
-2\operatorname{Li}_3\!\left(\frac{x}{1+x}\right).
}
\tag{4}
\]
We prove \(F(x)=g_2(1/x)\) exactly.

The required dilogarithm identity is
\[
\operatorname{Li}_2\!\left(\frac{x}{1+x}\right)
=-\operatorname{Li}_2(-x)-\frac12\log^2(1+x).
\tag{5}
\]
For completeness, both sides vanish at \(x=0\), and their derivatives agree:
\[
\frac{d}{dx}\operatorname{Li}_2\!\left(\frac{x}{1+x}\right)
=\frac{\log(1+x)}{x(1+x)}
=\frac{d}{dx}\left[-\operatorname{Li}_2(-x)-\frac12G^2\right].
\]
Here we used
\[
\frac{d}{dx}\operatorname{Li}_2(-x)=-\frac{G}{x},\quad
\frac{d}{dx}\operatorname{Li}_3(-x)=\frac{\operatorname{Li}_2(-x)}{x},\quad
\frac{d}{dx}\operatorname{Li}_3(y)
=\frac{\operatorname{Li}_2(y)}{x(1+x)}.
\]
Differentiating (4) and applying (5), all logarithmic-square terms cancel and yield
\[
\boxed{F'(x)=-\frac{\operatorname{Li}_2(-x)}{1+x}.}
\tag{6}
\]
Consequently,
\[
\frac{d}{dx}\big((1+x)F'(x)\big)
=-\frac{d}{dx}\operatorname{Li}_2(-x)
=\frac{\log(1+x)}{x}.
\tag{7}
\]

Now \(d/du=-x^2d/dx\) and \(u(u+1)=(1+x)/x^2\). Thus
\[
\Delta F
=x^2\frac{d}{dx}\big((1+x)F'(x)\big)
=x\log(1+x)
=\frac{g_0(u)}{u}.
\tag{8}
\]
So \(F(1/u)\) satisfies exactly the inhomogeneous equation in (2).

## 3. Boundary condition and uniqueness

As \(x\to0^+\),
\[
\operatorname{Li}_2(-x)=-x+O(x^2),\qquad
G=x+O(x^2).
\]
Equation (6) therefore gives
\[
F'(x)=x+O(x^2),\qquad
F(x)=\frac{x^2}{2}+O(x^3).
\tag{9}
\]
In particular \(F(1/u)=O(u^{-2})\), the boundary condition (3).

If \(h\) is the difference of two solutions of (2), then
\[
\Delta h=0
\quad\Longrightarrow\quad
h(u)=A+B\log(1+u^{-1}).
\]
The condition \(h(u)=O(u^{-2})\) as \(u\to\infty\) forces \(A=B=0\). Therefore the solution selected by the hypergeometric family is unique, and
\[
\boxed{
g_2(u)=
\frac13\log^3\!\left(1+\frac1u\right)
+\operatorname{Li}_2\!\left(-\frac1u\right)
 \log\!\left(1+\frac1u\right)
-2\operatorname{Li}_3\!\left(-\frac1u\right)
-2\operatorname{Li}_3\!\left(\frac1{1+u}\right).
}
\tag{10}
\]
This is an exact identity, not a fit to numerical data.

## 4. Exact third derivative of the local kernel

Expanding \(\Gamma(1-s)\) at zero,
\[
\Gamma(1-s)
=\exp\left(\gamma_Es+\frac{\zeta(2)}2s^2+O(s^3)\right),
\]
and using \(g=g_0+s^2g_2+O(s^4)\), we obtain
\[
\boxed{
\begin{aligned}
\partial_sW_\infty(u,0)&=g_0(u),\\
\partial_s^2W_\infty(u,0)&=2\gamma_Eg_0(u),\\
\partial_s^3W_\infty(u,0)
&=6g_2(u)+3\bigl(\gamma_E^2+\zeta(2)\bigr)g_0(u).
\end{aligned}}
\tag{11}
\]
Thus the new local term at third order is precisely the trilogarithmic function (10), with no undetermined additive multiple of the first-order Green function.

## 5. What this closes—and what it does not

**Closed:** the special-function assertion in Monroe v15 that the closed trilogarithmic form of \(g_2\) was only numerically identified. Equations (5)–(10) give an exact proof from the differential equation and the boundary condition selected by the hypergeometric family.

**Not closed by this lemma:** the global arithmetic reciprocity of Question 17.5. The proof does not identify the sum of all finite, archimedean and three-prime pair contributions with the \(3\times3\) Néron–Tate determinant. Nor does it prove that Monroe's finite exponential cutoff is equal to the canonical Hecke finite part. Those are global comparison statements, not special-function identities.

The exact local kernel is therefore no longer an uncertainty in the BSD 389a1 program; the remaining archimedean obstruction is the arithmetic identification of the complete pair sum with the Néron–Tate determinant.
