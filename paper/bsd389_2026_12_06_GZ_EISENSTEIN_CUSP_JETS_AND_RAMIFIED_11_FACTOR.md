# BSD 389a1 — Gross–Zagier Eisenstein normalization, two cusp jets, and the exact 11-factor

**Date:** 2026-12-06  
**Scope:** specialize the original Gross–Zagier Eisenstein series to \(D=-11\), \(N=389\); determine the exact normalized trace family and its two cusp expansions through order three; derive the ramified \(11\)-factor directly from the Fourier divisor sum. This closes the Eisenstein-definition, cusp-jet, and local-factor derivations used by the canonical Hecke/cusp-corrected analytic proof in paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md. The arithmetic BSD determinant formula remains open.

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
\frac{1}{2N}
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
\boxed{P_1(N_1;y)=\frac{A_0}{2N}\,q,}
\]
\[
\boxed{P_2(N_1;y)=\frac{A_0}{2N}\,(r-2d)\,q,}
\]
and
\[
\boxed{
P_3(N_1;y)=\frac{A_0}{2N}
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
A(N_1)=\frac{1}{2\cdot389},
\qquad
\frac{B(N_1)}{A(N_1)}
=
\log\frac{11N_1^2}{389\pi}
-\gamma+2\frac{L'}{L}(1,\chi),
\]
exactly Gross–Zagier Proposition (6.8).

## 3.1 Exact normalization against Monroe §11.2

The preceding cusp formula is for the unnormalized GZ trace with the factor \(N^{-t}\) included. The exact Rankin identity of GZ Proposition (1.2), specialized to \(k=1\), is
\[
(f,\Phi_t)=\frac{\Gamma(1+t)}{(4\pi)^{1+t}}
L^{(389)}(1+2t,\chi)L(E,1+t)L(E^{-11},1+t),
\]
where \(\Phi_t=N^{-t}\operatorname{Tr}_{N}^{11N}(\Theta_K E_t^{(1)}(Nz))\). This is precisely Monroe's §11.2 unfolding normalization.

Define the **BSD-normalized** family
\[
\boxed{
\mathscr F_t=
\frac{\sqrt{11}}{2\pi\,L^{(389)}(1+2t,\chi)}\,\Phi_t.
}
\tag{11}
\]
Then
\[
\boxed{
(f,\mathscr F_t)=
\frac{\sqrt{11}}{2\pi}
\frac{\Gamma(1+t)}{(4\pi)^{1+t}}
L(E,1+t)L(E^{-11},1+t).
}
\tag{12}
\]
Because the two elliptic factors have orders \(2\) and \(1\), their product has order \(3\) at \(t=0\). Therefore derivatives of the scalar prefactor do not contribute to the third derivative:
\[
\boxed{
(f,\mathscr F^{(3)}_0)
=\frac{\sqrt{11}}{8\pi^2}L'''(E/K,1).
}
\tag{13}
\]
Dividing by \((f,f)\) gives exactly the analytic coefficient in Monroe's Conjecture 17.4(a). This scalar is fixed by unfolding and the classical Gross–Zagier normalization; it is not fitted to the 37a1 numerical test.

The normalized cusp constant is obtained by multiplying the formula in §2 by \(\sqrt{11}/(2\pi L^{(389)}(1+2t,\chi))\). Since
\[
L^{(389)}(1+2t,\chi)=A(t)(1-389^{-1-2t}),
\]
it is
\[
\boxed{
\mathscr C_{N_1}(t;y)=
\frac{\sqrt{11}}{4\pi N(1-N^{-1-2t})}
\left[
e^{t(Y-d)}
-R(t)\frac{A(-t)}{A(t)}e^{-t(Y+d)}
\right].
}
\tag{14}
\]
Here \(N=389\), \(N_2=N/N_1\), \(Y=\log(N_1y/N_2)\), and \(d=\log N\). In particular \(\mathscr C_{N_1}(0;y)=0\).

For a compact exact expression for its first three jets, put
\[
\lambda_1=2\frac{L'}{L}(1,\chi),\qquad
\lambda_3=8(\log L)'''(1,\chi),\qquad
r=2\left(\log\frac{\pi}{11}+\gamma\right),
\]
\[
q=2Y+2\lambda_1-r,\qquad
S=r-2\lambda_1-2d,\qquad
K_0=\frac{\sqrt{11}}{4\pi N},
\]
and
\[
H_0=\frac{N}{N-1},\quad
H_1=-\frac{2dN}{(N-1)^2},\quad
H_2=\frac{4d^2N(N+1)}{(N-1)^3}.
\]
Direct differentiation of (14) gives
\[
\boxed{\mathscr C'_{N_1}(0;y)=K_0H_0q,}
\]
\[
\boxed{\mathscr C''_{N_1}(0;y)=K_0q(H_0S+2H_1),}
\]
\[
\boxed{
\mathscr C'''_{N_1}(0;y)=K_0\left\{
H_0\left[\frac{q(q^2+3S^2)}4+2\lambda_3-4\zeta(3)\right]
+3H_1qS+3H_2q
\right\}.
}
\tag{15}
\]
The absence of \(\lambda_2\) is a consequence of dividing by \(A(t)\): the second logarithmic derivative of \(A(-t)/A(t)\) vanishes at zero.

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
1. The defining weight-one Eisenstein series and the normalized Rankin family.
2. The two traced cusp constant terms and their jets through order three, with the prefactor checked against Gross–Zagier Proposition (6.8).
3. The invertibility of the relevant two-cusp correction system.
4. The finite and archimedean ramified \(11\)-factors directly from Gross–Zagier's Fourier divisor sum.
5. The exact central scalar \(\sqrt{11}/(8\pi^2)\) in the third-derivative Rankin pairing.

**Status after the canonical Hecke construction**
1. The canonical coefficientwise Hecke/cusp-corrected finite part and its exact f-isotypic third-derivative identity are proved in paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md.
2. The equivalence of Monroe's particular finite exponential cutoff with that canonical finite part remains unproved; it is unnecessary if the canonical regularization replaces the cutoff in the definition.
3. The geometric higher Gross–Zagier determinant comparison in Monroe Question 17.5 and arithmetic comparison Conjecture 17.4(b) remain open; the latter is the BSD leading-term obstruction over \(K\).

Thus the Eisenstein-definition and ramified-local-normalization gaps are closed; the global BSD conclusion is not yet established.

## References

- Gross–Zagier, *Heegner points and derivatives of L-series*, Proposition (1.2), equations (2.1), (3.1)–(3.3), Proposition (6.8), and equations (6.3)–(6.7).
- Monroe v15 supplied PDF, §§11.2, 17.3, 18.2, 18.5, 19.1, and Questions 21.18 and 21.19.
