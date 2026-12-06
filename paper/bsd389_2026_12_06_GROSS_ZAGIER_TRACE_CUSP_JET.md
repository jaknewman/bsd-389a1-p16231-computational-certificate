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

Monroe v15, §11.2, writes the unfolding factor as
\[
\frac{\Gamma(1+u)}{(4\pi)^{1+u}}\,
L^{(389)}(1+2u,\chi)\,
L(E,1+u)L(E^{-11},1+u).
\]
Gross–Zagier's equation (0.1), together with the genus-character factorization (0.4), identifies their canonical Rankin factor \(L_{\mathcal A}(f,1+u)\) with the **complete** product
\[
L(E,1+u)L(E^{-11},1+u)
\]
for class number one. Their Rankin unfolding (1.2) therefore fixes the relative scalar as follows:

- If Monroe's \(L(E,\cdot)\) and \(L(E^{-11},\cdot)\) denote the complete elliptic \(L\)-functions, then
\[
\boxed{c(u)=L^{(389)}(1+2u,\chi).}
\tag{8}
\]
- If those symbols denote imprimitive functions with a local factor already removed, the scalar must be adjusted accordingly. The preprint does not state that alternative convention.

Under the complete-\(L\) convention, since \(\chi(389)=1\),
\[
c(u)=L(1+2u,\chi)(1-389^{-1-2u}).
\]
Writing \(L_1=L(1,\chi)\), its first four derivatives are
\[
\begin{aligned}
c_0&=L_1(1-389^{-1}),\\
c_1&=2L'(1,\chi)(1-389^{-1})
+2(\log389)389^{-1}L_1,\\
c_2&=4L''(1,\chi)(1-389^{-1})
+8(\log389)389^{-1}L'(1,\chi)
-4(\log389)^2 389^{-1}L_1,\\
c_3&=8L^{(3)}(1,\chi)(1-389^{-1})
+24(\log389)389^{-1}L''(1,\chi)\\
&\qquad-24(\log389)^2 389^{-1}L'(1,\chi)
+8(\log389)^3 389^{-1}L_1.
\end{aligned}
\tag{9}
\]
For either traced cusp \(C=C_\infty^{GZ}\) or \(C=C_0^{GZ}\), the exact Monroe third jet is
\[
\boxed{
(cC)^{(3)}(0)
=c_0 C^{(3)}(0)+3c_1 C^{(2)}(0)
+3c_2 C^{(1)}(0)+c_3 C(0).
}
\tag{10}
\]
At infinity \(C_\infty^{GZ}(0;y)=0\), so the last term vanishes. At the zero cusp it does not: (17) gives
\[
C_0^{GZ}(0;y)=-\frac{11}{2\cdot389}L_1.
\]
The lower derivatives \(C^{(1)},C^{(2)}\) are obtained by differentiating the explicit expressions (4) and (17). Thus the scalar and all terms in both third-order cusp jets are exact; no numerical fitting is involved.

The second cusp is obtained by applying Gross–Zagier's explicit transformation formula (2.2) to the two terms in (1). This is a two-cusp calculation after trace, not four unrelated normalizations at level \(4279\).

## 5. The second cusp of the level-\(11\) factor

The second cusp of the level-\(11\) Eisenstein factor can also be computed directly. With the normalized Fricke matrix
\[
W_{11}=\begin{pmatrix}0&-1\\11&0\end{pmatrix},
\]
the lattice-sum definition (2.1), after the substitution \(c=11n,\ d=-m\), gives
\[
\boxed{\mathcal E_u|_1W_{11}=-i\,E_u^{(1)}.}
\tag{11}
\]
The theta transformation for the discriminant \(-11\) gives
\[
\Theta_K|_1W_{11}=-i\,\Theta_K.
\tag{12}
\]
Also, the constant term of \(E_u^{(1)}\) at infinity is
\[
\operatorname{CT}_\infty E_u^{(1)}(y)
=L(1+2u,\chi)y^u.
\]
Consequently the product \(F_u=\mathcal E_u\Theta_K\), before the \(N=389\) trace and \(U_{11}\) operation, has the exact second-cusp constant
\[
\boxed{
\operatorname{CT}_0 F_u(y)
=-\frac12L(1+2u,\chi)y^u.
}
\tag{13}
\]
Its third derivative is
\[
\boxed{
\left.\partial_u^3\operatorname{CT}_0F_u(y)\right|_{u=0}
=-\frac12\left[
8L^{(3)}(1,\chi)+12L^{(2)}(1,\chi)t
+6L^{(1)}(1,\chi)t^2+L(1,\chi)t^3
\right],
\quad t=\log y.
}
\tag{14}
\]
Equations (4), (7), and (13)–(14) give both cusp constants of the level-\(11\) factor in exact form. The trace formula (2.4) transports these through the \(U_{11}\) operator to the two cusp classes at level \(389\).

## 6. The second cusp after the \(N=389\) trace

The second cusp of the **traced level-\(389\) family** must be computed with the full trace over the \(12\) cosets of \(\Gamma_0(4279)\) in \(\Gamma_0(389)\). It is not just one transformed cusp term.

Let \(F_u(z)=\mathcal E_u(z)\Theta_K(z)\), of weight two and level \(11\), and \(G_u(z)=F_u(389z)\). Choose an exact-divisor Atkin–Lehner matrix at level \(M=389\cdot11\):
\[
W_N^{(M)}=
\begin{pmatrix}Na&b\\Mc&Nd\end{pmatrix},
\qquad Nad-11bc=1.
\]
For \(G_u(z)=F_u(Nz)\), the induced matrix on the argument of \(F_u\) is
\[
\begin{pmatrix}Na&b\\11c&d\end{pmatrix}\in\Gamma_0(11).
\]
The weight-two slash action therefore gives
\[
\boxed{G_u|_2W_N^{(M)}=N^{-1}F_u.}
\tag{15}
\]
The trace intertwines the source exact-divisor Atkin–Lehner operator with the target Fricke operator. Thus the constant term at the target cusp \(0\) is \(N^{-1}\) times the constant term at infinity of \(\operatorname{Tr}_{N}^{N\cdot11}(F_u)\).

The coset space is \(\mathbb P^1(\mathbf F_{11})\): one coset maps infinity to the infinity cusp of \(\Gamma_0(11)\), and the other \(11\) cosets map to its zero cusp. With the normalized cusp-zero scaling matrix, the latter differ by translations by \(j/11\). Summing these translations kills all nonconstant Fourier modes and contributes \(11\) times the cusp-zero constant. Therefore
\[
\operatorname{CT}_\infty\operatorname{Tr}_{N}^{N\cdot11}(F_u)
=C_\infty^{pre}(u;y)+11C_0^{pre}(u;y),
\]
where
\[
C_\infty^{pre}(u;y)=\frac12e_u(0,y),\qquad
C_0^{pre}(u;y)=-\frac12L(1+2u,\chi)y^u
\]
are (4) and (13) before the \(N\)-trace. Consequently
\[
\boxed{
C_0^{GZ}(u;y)
=\frac1{389}\left(C_\infty^{pre}(u;y)+11C_0^{pre}(u;y)\right).
}
\tag{16}
\]
Equivalently, using (3) and the Dirichlet \(L\)-functional equation,
\[
\boxed{
\begin{aligned}
C_0^{GZ}(u;y)=\frac1{2\cdot389}\bigg[&
\big(11^u-11\big)L(1+2u,\chi)y^u\\
&-\left(\frac{\pi}{11}\right)^{2u}
\Gamma(1+u)\Gamma(1-u)L(1-2u,\chi)(11y)^{-u}
\bigg].
\end{aligned}
}
\tag{17}
\]
This is the second cusp constant of the traced family. Its third derivative is obtained exactly from (16), namely
\[
\left(C_0^{GZ}\right)^{(3)}(0;y)
=\frac1{389}\left[
P(\log(11y))-\frac{11}{2}Q(\log y)
\right],
\tag{18}
\]
where
\[
\begin{aligned}
P(t)={}&4L^{(3)}(1,\chi)
-\frac{L(1,\chi)}2(g_3+3g_1g_2+g_1^3)\\
&+\left(6L^{(2)}(1,\chi)+\frac{3L(1,\chi)}2(g_2+g_1^2)\right)t\\
&+\left(3L^{(1)}(1,\chi)-\frac{3L(1,\chi)g_1}{2}\right)t^2
+L(1,\chi)t^3,
\\
Q(t)={}&8L^{(3)}(1,\chi)+12L^{(2)}(1,\chi)t
+6L^{(1)}(1,\chi)t^2+L(1,\chi)t^3,
\end{aligned}
\]
and \(g_1,g_2,g_3\) are defined in (6). This explicitly records the contribution of all \(12\) trace cosets.

## 7. The exact two-pole Mellin comparison still to prove

The local Mellin calculation already gives an explicit Dirichlet series. Put
\[
\zeta^{(11)}(w)=(1-11^{-w})\zeta(w),
\quad
D_0(z,u)=L(z+u,\chi)\zeta^{(11)}(z-u),
\]
\[
D_\chi(z,u)=\zeta^{(11)}(z+u)L(z-u,\chi).
\]
Then
\[
\mathcal D(z,u)
=D_0(z,u)
+\frac{11^{u-z}}{1-11^{-z}}D_0(z,u)
-\frac{11^{-u-z}}{1-11^{-z}}D_\chi(z,u).
\tag{19}
\]
Its only two polar lines in the relevant strip are \(z=1+u\) and \(z=1-u\). Since
\[
\operatorname{Res}_{w=1}\zeta^{(11)}(w)=\frac{10}{11},
\]
their residues are exactly
\[
\boxed{
r_+(u)=
\frac{10}{11}
\frac{1-11^{-1-u}+11^{-1}}{1-11^{-1-u}}
L(1+2u,\chi),
}
\tag{20}
\]
\[
\boxed{
r_-(u)=
-\frac{10}{121}
\frac{L(1-2u,\chi)}{1-11^{-1+u}}.
}
\tag{21}
\]
These are exact algebraic residues, not fitted constants. Under the complete-\(L\) normalization of Monroe §11.2, the corresponding full-family residues are multiplied by the scalar \(c(u)\) from (8).

The remaining analytic statement is now a **two-pole identity**: after applying the exact Mellin transform
\[
\widehat W_\infty(z,u)=
\frac{u\,\Gamma(z+u)\Gamma(z-u)\Gamma(1-z)}
{\Gamma(1+u)\Gamma(z+1)}
\]
and retaining the full theta coefficient \(r(11m+389n)\), the two polar contributions (20)–(21) must equal the Mellin transforms of the two traced cusp constants (4) and (17), with the same scalar \(c(u)\). This is the exact replacement for the four independent fitted cusp constants. It has not yet been proved coefficient by coefficient; the full theta-weighted remainder and its uniformity in \(m\) remain part of the proof.

## 8. What this closes

- The canonical Gross–Zagier Eisenstein family at \(D=-11,N=389,k=1\) is explicit.
- The trace reduces the four level-\(4279\) cusp classes to the two cusp classes at level \(389\) for the newform pairing.
- Both cusp constants of the traced level-\(389\) family, their signs, and their third-order logarithmic jets are exact: (4), (7), and (17).
- Under the complete-(L) convention in §4, the scalar multiplying the canonical family is explicitly (c(u)=L^{(389)}(1+2u,\chi)); the third jet is then (10).

What remains is the coefficientwise equality between the Mellin finite part and the \(f\)-projection of the traced family, with this scalar and both cusp terms included, and then the higher Gross–Zagier arithmetic comparison with the Néron–Tate determinant.
