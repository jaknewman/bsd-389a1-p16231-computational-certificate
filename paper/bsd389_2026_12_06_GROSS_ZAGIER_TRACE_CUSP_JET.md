# BSD 389a1 — Gross–Zagier trace Eisenstein family and exact cusp jet

**Date:** 2026-12-06  
**Purpose:** reconstruct the canonical Eisenstein family behind Monroe v15 from Gross–Zagier, and compute its exact constant-term jet at the cusp at infinity. This is a canonical normalization reference; the scalar convention in Monroe §11.2 must still be matched explicitly.

## 1. Specialization of Gross–Zagier

Set
\[
D=-11,\quad N=389,\quad k=1,\quad \chi=\chi_{-11}.
\]
The Heegner condition gives
\[
\chi(389)=\left(\frac{-11}{389}\right)=1.
\]
Also \(h_K=1\), \(w_K=2\), and
\[
L(0,\chi)=1,\qquad L(1,\chi)=\frac{\pi}{\sqrt{11}}.
\]

Gross–Zagier's Eisenstein series \(E_u^{(D_1)}\) is the lattice sum in their equation (2.1). Their trace formula (Proposition 2.4) specializes to
\[
\mathcal E_u(z)
=E_u^{(1)}(11z)+\frac{1}{i\,11^{u+1/2}}E_u^{(-11)}(z)
=i\,11^{-u-1/2}E_u^{(-11)}(z).
\tag{1}
\]
The equality on the right is the prime-discriminant simplification in Gross–Zagier's Remark 2.4.

The corresponding traced theta–Eisenstein family is
\[
\widetilde\Phi_u(z)
=\bigl(\mathcal E_u(389z)\,\Theta_K(z)\bigr)\big|U_{11},
\tag{2}
\]
up to the explicit trace normalization in Gross–Zagier Proposition 1.2. The oldform term at level \(1\) in the \(N=389\) trace is orthogonal to the newform \(f\) of level \(389\). Thus the \(f\)-isotypic Rankin–Selberg pairing is governed by (2).

This is the exact structural reason that the four cusps of level \(4279\) can be treated after trace at level \(389\), where there are only two cusp classes. It is not legitimate to assign four independent fitted constants before applying this trace.

## 2. Exact constant term at infinity

Gross–Zagier's Fourier expansion formula (Proposition 3.2) gives, for \(k=1\), \(\delta=11\), and \(\chi(389)=1\),
\[
e_u(0,y)
=L(1+2u,\chi)(11y)^u
+\frac{1}{i\sqrt{11}}V_u(0)L(2u,\chi)(11y)^{-u},
\]
where
\[
V_u(0)=-\pi i\,2^{1-2u}u\Gamma(2u).
\]
Since \(\Gamma(1+2u)=2u\Gamma(2u)\), this becomes
\[
e_u(0,y)
=L(1+2u,\chi)(11y)^u
-\frac{\pi}{\sqrt{11}}\,2^{-2u}\Gamma(1+2u)
L(2u,\chi)(11y)^{-u}.
\tag{3}
\]

The constant term of \(\Theta_K\) is \(1/2\), and the \(U_{11}\) operator preserves the constant coefficient. Substituting \(y\mapsto389y/11\) in (3), the constant term of the traced family (2) at infinity is therefore
\[
C_\infty^{GZ}(u;y)
=\frac12\left[
L(1+2u,\chi)(389y)^u
-\frac{\pi}{\sqrt{11}}2^{-2u}\Gamma(1+2u)
L(2u,\chi)(389y)^{-u}
\right].
\tag{4}
\]
In particular,
\[
C_\infty^{GZ}(0;y)=0
\]
because \(L(1,\chi)=\pi/\sqrt{11}\) and \(L(0,\chi)=1\).

Using the functional equation of the primitive odd character \(\chi_{-11}\) and the duplication formula for \(\Gamma\), (4) is equivalently
\[
\boxed{
C_\infty^{GZ}(u;y)
=\frac12\left[
L(1+2u,\chi)(389y)^u
-\left(\frac{\pi}{11}\right)^{2u}
\Gamma(1+u)\Gamma(1-u)
L(1-2u,\chi)(389y)^{-u}
\right].
}
\tag{5}
\]
This displays the two scattering exponents and the exact sign. It is the canonical cusp datum against which the two Mellin poles at \(z=1\pm u\) must be compared.

## 3. Exact third-order cusp polynomial

Put \(t=\log(389y)\), \(L_1=L(1,\chi)=\pi/\sqrt{11}\), and write
\[
\lambda_j=\frac{L^{(j)}(1,\chi)}{L_1},
\qquad
\mu_j=L^{(j)}(0,\chi)
\quad(j=1,2,3).
\]
Define
\[
\begin{aligned}
g_1&=-2\gamma-2\log2+2\mu_1,\\
g_2&=4\zeta(2)+4(\mu_2-\mu_1^2),\\
g_3&=-16\zeta(3)+8(\mu_3-3\mu_2\mu_1+2\mu_1^3).
\end{aligned}
\tag{6}
\]
These are the first three derivatives at zero of
\[
\log\!\left(2^{-2u}\Gamma(1+2u)L(2u,\chi)\right),
\]
using \(L(0,\chi)=1\).

Differentiating (4) exactly gives
\[
\boxed{
\begin{aligned}
\left.\frac{d^3}{du^3}C_\infty^{GZ}(u;y)\right|_{u=0}
={}&4L^{(3)}(1,\chi)
-\frac{L_1}{2}(g_3+3g_1g_2+g_1^3)\\
&+\left(6L^{(2)}(1,\chi)
+\frac{3L_1}{2}(g_2+g_1^2)\right)t\\
&+\left(3L^{(1)}(1,\chi)-\frac{3L_1g_1}{2}\right)t^2
+L_1t^3.
\end{aligned}
}
\tag{7}
\]
This is an exact cubic logarithmic cusp polynomial. No numerical fitting is involved. Its cubic coefficient is \(L(1,\chi)=\pi/\sqrt{11}\).

## 4. Relation to Monroe's normalization

Monroe v15, §11.2, gives an unfolding identity for a weight-one family denoted \(E_\chi(z,s-1)\), but does not state its lattice-sum definition or its scalar relative to the Gross–Zagier family (1). The integral identity fixes that scalar once the convention for \(L^{(389)}(\chi,2s-1)\) and the elliptic \(L\)-functions is fixed.

Accordingly, if
\[
E_\chi^{\rm Monroe}(z,u)=c(u)\,E_u^{GZ}(z),
\]
then the exact cusp jet is obtained from (4) by multiplying by \(c(u)\), and its third derivative is
\[
(cC_\infty^{GZ})^{(3)}(0)
=c(0)C^{(3)}(0)+3c'(0)C^{(2)}(0)+3c''(0)C^{(1)}(0),
\]
since \(C_\infty^{GZ}(0;y)=0\). The scalar \(c(u)\) must be derived from the exact unfolding identity, not guessed from a numerical ratio.

The second cusp is obtained by applying Gross–Zagier's explicit transformation formula (2.2) to the two terms in (1). This is a two-cusp calculation after trace, not four unrelated normalizations at level \(4279\).

## 5. What this closes

- The canonical Gross–Zagier Eisenstein family at \(D=-11,N=389,k=1\) is explicit.
- The trace reduces the four level-\(4279\) cusp classes to the two cusp classes at level \(389\) for the newform pairing.
- The constant term at infinity, its two scattering exponents, its sign, and its complete third-order logarithmic polynomial are exact.

What remains is to compute the second cusp transform in the same normalization, fix the scalar \(c(u)\) from Monroe's §11.2 convention, and prove that the coefficientwise Mellin finite part is exactly the \(f\)-projection of this traced family. The higher Gross–Zagier arithmetic comparison with the Néron–Tate determinant remains a separate open theorem.
