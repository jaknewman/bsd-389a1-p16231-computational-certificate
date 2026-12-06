# BSD 389a1 — Gross–Zagier Eisenstein normalization, two cusp jets, and the exact 11-factor

**Date:** 2026-12-06  
**Scope:** specialize the original Gross–Zagier Eisenstein series to \(D=-11\), \(N=389\); determine the exact normalized trace family and its two cusp expansions through order three; derive the ramified \(11\)-factor directly from the Fourier divisor sum. This closes the missing Eisenstein-definition and local-factor derivations. It does not by itself prove the global third-order holomorphic-projection identity or the BSD determinant formula.

## 1. The Eisenstein series is explicit in Gross–Zagier

Let \(\chi=\chi_{-11}\), \(N=389\), \(D=-11\), and \(t=s-1\). Gross–Zagier, Proposition (1.2), with \(k=1\), defines
\[
E_t^{(1)}(z)=\frac12
\sum_{\substack{c,d\in\mathbb Z\\11\mid c}}
\frac{\chi(d)}{cz+d}\frac{y^t}{|cz+d|^{2t}}.
\]
It is a weight-one nonholomorphic Eisenstein series of level \(11\) and character \(\chi\). The product
\[
\Theta_K(z)E_t^{(1)}(389z)
\]
has level \(4279=11\cdot389\), and its trace to \(\Gamma_0(389)\) is the Rankin–Selberg family used in Gross–Zagier.

Gross–Zagier's unfolding formula has a factor \(389^t\). Monroe's §11.2 normalization has no such factor. Therefore the family matching Monroe's displayed Rankin integral is
\[
\boxed{
\Phi_t=
\operatorname{Tr}_{389}^{4279}
\left(\Theta_K(z)\,389^{-t}E_t^{(1)}(389z)\right).
}
\]
This is the precise normalized meaning of the previously unnamed \(E_\chi(z,t)\):
\[
E_\chi(z,t)=389^{-t}E_t^{(1)}(389z).
\]
The parameter is centered at \(t=0\), i.e. at \(s=1\) in Monroe's notation.

The trace is essential: the pairing against the newform of level \(389\) is a pairing on \(\Gamma_0(389)\), not a newform projection on \(\Gamma_0(4279)\).

## 2. Only two cusps enter the newform projection

The four cusps of \(\Gamma_0(4279)\) belong to the untraced product. After trace to \(\Gamma_0(389)\), the relevant modular curve has exactly two cusps, indexed by
\[
N_1=1,\ 389,\qquad N_2=389/N_1.
\]
Thus the four-cusp \(4\times4\) matrix at level \(4279\) is not the matrix governing the \(389a1\)-isotypic projection. The relevant Gross–Zagier cusp matrix is \(2\times2\).

Set
\[
Y=\log\frac{N_1y}{N_2},\qquad d=\log389,\qquad
A(t)=L(1+2t,\chi).
\]
For \(D=-11\), \(h=u=1\), \(\chi(389)=1\), and
\[
L(1,\chi)=\frac{\pi}{\sqrt{11}},\qquad L(0,\chi)=1.
\]
The weight-one Fourier constant term uses
\[
V_t(0)=-i\sqrt{\pi}\frac{\Gamma(t+\tfrac12)}{\Gamma(t+1)}.
\]
The functional equation of the primitive odd quadratic character \(\chi_{-11}\) gives
\[
\frac{\sqrt{\pi}}{\sqrt{11}}
\frac{\Gamma(t+\tfrac12)}{\Gamma(t+1)}L(2t,\chi)
=
R(t)L(1-2t,\chi),
\]
where
\[
R(t)=\left(\frac{\pi}{11}\right)^{2t}
\frac{\Gamma(1-t)}{\Gamma(1+t)}.
\]
Consequently the exact constant term at either cusp is
\[
\boxed{
(\Phi_t|_2\alpha_{N_1})(z)
=
\frac{1}{2N_2}
\left[
A(t)e^{t(Y-d)}
-
R(t)A(-t)e^{-t(Y+d)}
\right]
+O(e^{-c y}).
}
\]
The error and its first three \(t\)-derivatives remain exponentially small as \(y\to\infty\).

This formula is the full two-cusp scattering data needed for the third-order family; it is not a numerical fit.

## 3. Exact cusp polynomials through order three

Define
\[
\lambda_1=2\frac{L'}{L}(1,\chi),\quad
\lambda_2=4(\log L)''(1,\chi),\quad
\lambda_3=8(\log L)'''(1,\chi),
\]
\[
r=2\left(\log\frac{\pi}{11}+\gamma\right),\qquad
q=2(Y+\lambda_1)-r,\qquad A_0=\frac{\pi}{\sqrt{11}}.
\]
Let \(P_j(N_1;y)=\partial_t^j(\Phi_t|_2\alpha_{N_1})(z)|_{t=0}\) denote the constant-term polynomial. Direct differentiation gives
\[
P_0=0,
\]
\[
\boxed{P_1(N_1;y)=\frac{A_0}{2N_2}\,q,}
\]
\[
\boxed{P_2(N_1;y)=\frac{A_0}{2N_2}\,(r-2d)\,q,}
\]
and
\[
\boxed{
P_3(N_1;y)=\frac{A_0}{2N_2}
\left[
\frac{q^3}{4}
+3q\left(d^2-dr+\lambda_2+\frac{r^2}{4}\right)
+2\lambda_3-4\zeta(3)
\right].
}
\]
Here the two substitutions are
\[
(N_1,N_2,Y)=
\begin{cases}
(1,389,\log(y/389)),\\
(389,1,\log(389y)).
\end{cases}
\]
These are exact polynomial expressions in \(\log y\), with coefficients expressed in Dirichlet \(L\)-derivatives and standard constants.

As a normalization check, the first derivative, after multiplying by the Gross–Zagier factor \(\sqrt{11}/(2\pi)\), has cusp coefficients
\[
A(N_1)=\frac{N_1}{2\cdot389},
\qquad
\frac{B(N_1)}{A(N_1)}
=
\log\frac{11N_1^2}{389\pi}
-\gamma+2\frac{L'}{L}(1,\chi),
\]
exactly Gross–Zagier Proposition (6.8).

## 4. Exact two-cusp correction matrix

For \(N=389\), the Gross–Zagier matrix
\[
C(N_1,D)=\frac{\gcd(D,N_1)^2}{D^2},
\qquad N_1,D\in\{1,389\},
\]
is
\[
C=
\begin{pmatrix}
1&389^{-2}\\
1&1
\end{pmatrix},
\qquad
\det C=1-389^{-2}=\frac{151320}{151321}\ne0.
\]
Its inverse is
\[
C^{-1}=\frac1{151320}
\begin{pmatrix}
151321&-1\\
-151321&151321
\end{pmatrix}.
\]
For the standard weight-two Eisenstein family, its jets of orders \(0,1,2,3\) give a block-triangular cusp system with this \(C\) on each diagonal block. Hence the \(8\times8\) system has determinant
\[
(\det C)^4=\left(\frac{151320}{151321}\right)^4\ne0.
\]
So the cusp subtraction for the traced third-order family is uniquely solvable. This is the relevant cusp correction system for the \(389a1\)-projection.

## 5. The ramified factor at 11 is now derived from the Eisenstein series

This closes Monroe's Question 21.18.

Gross–Zagier Proposition (3.2) gives, for a Fourier index \(n\ne0\), a divisor sum
\[
\sum_{d\mid n}\epsilon(n,d)\left(\frac{|n|}{d^2}\right)^t,
\]
where \(\epsilon(n,d)=0\) unless \((d,n/d,11)=1\). When it is nonzero, \(D=D_1D_2=-11\), \((d,11)=|D_2|\), and
\[
\epsilon(n,d)=\chi_{D_1}(d)\chi_{D_2}\!\left(-389\frac nd\right)
\]
(the genus character is trivial because \(h_K=1\)).

Write \(n=11^v n'\), \(11\nmid n'\). The coprimality condition forces the \(11\)-adic valuation of \(d\) to be either \(0\) or \(v\); intermediate valuations are impossible.

- If \(11\nmid d\), then \(D_1=-11,D_2=1\), so the coefficient is \(\chi(d)\).
- If \(11^v\mid d\), write \(d=11^v d'\). Then \(D_1=1,D_2=-11\), and the coefficient is
  \[
  \chi\!\left(-389\,\frac{n'}{d'}\right)
  =-\chi(n'/d'),
  \]
  since \(\chi(389)=1\) and \(\chi(-1)=-1\).

Therefore, for \(n>0\),
\[
\begin{aligned}
\sum_{d\mid n}\epsilon(n,d)\left(\frac n{d^2}\right)^t
={}&11^{vt}\sum_{d'\mid n'}\chi(d')\left(\frac{n'}{d'^2}\right)^t\\
&-11^{-vt}\sum_{d'\mid n'}\chi(n'/d')
\left(\frac{n'}{d'^2}\right)^t\\
={}&\boxed{
\sigma_0(n',t)\left(11^{vt}-\chi(n')11^{-vt}\right),
}
\end{aligned}
\]
where
\[
\sigma_0(n',t)=\sum_{d'\mid n'}\chi(d')\left(\frac{n'}{d'^2}\right)^t.
\]
For \(n<0\), the argument of the ramified character changes sign, so \(\chi(-1)=-1\) reverses the sign:
\[
\boxed{
\sigma_0(n',t)\left(11^{vt}+\chi(n')11^{-vt}\right).
}
\]
These are exactly the finite and archimedean factors stated in Monroe §§18–19. The sign difference is now a direct consequence of the two fundamental-discriminant cases in the original Eisenstein divisor sum, not an empirical convention.

## 6. What this closes and what remains

**Closed exactly here**
1. The defining weight-one Eisenstein series and its scalar normalization matching Monroe's Rankin integral.
2. The two cusp constant terms of the traced family through the third derivative.
3. The invertibility of the relevant two-cusp correction system.
4. The finite and archimedean ramified \(11\)-factors directly from Gross–Zagier's Fourier divisor sum.

**Still not proved**
1. The coefficient-by-coefficient identity between the exact Mellin/Abel finite part of the full theta-weighted kernel and its holomorphic projection after the cusp-jet subtraction.
2. The geometric higher Gross–Zagier determinant comparison in Monroe Question 17.5.
3. The arithmetic comparison Conjecture 17.4(b), which the manuscript itself identifies with BSD over \(K\), once the analytic part is established.

Thus the Eisenstein-definition and ramified-local-normalization gaps are closed; the global BSD conclusion is not yet established.

## References

- Gross–Zagier, *Heegner points and derivatives of L-series*, Proposition (1.2), equations (2.1), (3.1)–(3.3), Proposition (6.8), and equations (6.3)–(6.7).
- Monroe v15 supplied PDF, §§11.2, 17.3, 18.2, 18.5, 19.1, and Questions 21.18 and 21.19.
