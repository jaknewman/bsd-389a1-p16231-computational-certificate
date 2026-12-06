# BSD 389a1 — canonical Rankin normalization and Hecke-regularized third projection

**Date:** 2026-12-06  
**Scope:** construct a canonical cusp-corrected/Hecke holomorphic projection and compute its exact Rankin pairing. This is a new canonical regularization; it is not yet identified coefficient by coefficient with the specific per-pair pairing of Monroe v15 Definition 17.3 / Section 16 cutoff. It does **not** prove the arithmetic determinant comparison or global BSD.

## 1. Exact Rankin normalization

Set
\[
N=389,\qquad D=-11,\qquad K=\mathbb Q(\sqrt{-11}),\qquad
\chi=\chi_{-11},\qquad f=f_{389a1}.
\]
Write \(t=s-1\) and \(L(E/K,s)=L(E,s)L(E^{-11},s)\).

Gross–Zagier Proposition (1.2), with \(k=1\), gives the traced family
\[
\widetilde\Phi_t
=\operatorname{Tr}_{N}^{11N}
\bigl(\Theta_K(z)E_t^{(1)}(Nz)\bigr)
\]
and its newform pairing
\[
(f,\widetilde\Phi_t)
=\frac{N^t\Gamma(1+t)}{(4\pi)^{1+t}}\,
L^{(N)}(1+2t,\chi)L(E,1+t)L(E^{-11},1+t).
\tag{1.1}
\]
The factor \(N^t\) is the GZ normalization. Monroe §11.2 uses the normalization with that factor removed, so put
\[
\Phi_t=N^{-t}\widetilde\Phi_t.
\]
The exact unfolding is then
\[
(f,\Phi_t)
=\frac{\Gamma(1+t)}{(4\pi)^{1+t}}\,
L^{(N)}(1+2t,\chi)L(E,1+t)L(E^{-11},1+t).
\tag{1.2}
\]
Because \(\chi(N)=1\),
\[
L^{(N)}(1+2t,\chi)
=L(1+2t,\chi)(1-N^{-1-2t}).
\]

The BSD-normalized family is
\[
\boxed{
\mathscr F_t=
\frac{\sqrt{11}}{2\pi\,L^{(N)}(1+2t,\chi)}\,\Phi_t.
}
\tag{1.3}
\]
Consequently
\[
\boxed{
(f,\mathscr F_t)
=\frac{\sqrt{11}}{2\pi}
\frac{\Gamma(1+t)}{(4\pi)^{1+t}}
L(E,1+t)L(E^{-11},1+t).
}
\tag{1.4}
\]
The analytic orders are \(2\) and \(1\), so the product has order \(3\) at \(t=0\). Derivatives of the scalar prefactor therefore do not contribute to the third derivative. Since \(\Gamma(1)/(4\pi)=1/(4\pi)\),
\[
\boxed{
(f,\mathscr F^{(3)}_0)
=\frac{\sqrt{11}}{8\pi^2}L'''(E/K,1).
}
\tag{1.5}
\]
Thus
\[
\boxed{
\frac{(f,\mathscr F^{(3)}_0)}{(f,f)}
=\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1),
}
\tag{1.6}
\]
which is precisely the analytic scalar in Monroe Conjecture 17.4(a). No numerical calibration is needed. The same normalization recovers the classical Gross–Zagier first-derivative scalar when the Rankin product has order one.

## 2. Correct two-cusp constant terms

The cusp formula must be normalized consistently with GZ Proposition (6.8). Let
\[
A(t)=L(1+2t,\chi),\quad
R(t)=\left(\frac{\pi}{11}\right)^{2t}
\frac{\Gamma(1-t)}{\Gamma(1+t)},
\quad d=\log N,
\]
and for a cusp indexed by \(N_1\mid N\), set \(N_2=N/N_1\) and
\[
Y=\log\frac{N_1y}{N_2}.
\]
The exact constant term of \(\Phi_t=N^{-t}\widetilde\Phi_t\) is
\[
\boxed{
C_{N_1}(t;y)
=\frac{1}{2N}\left[
A(t)e^{t(Y-d)}
-R(t)A(-t)e^{-t(Y+d)}
\right].
}
\tag{2.1}
\]
The prefactor is \(1/(2N)\), not \(1/(2N_2)\). This is fixed by the independent first-derivative check: multiplying \(\partial_t C_{N_1}(0;y)\) by \(\sqrt{11}/(2\pi)\) gives the GZ Proposition (6.8) cusp coefficient
\[
A_{\rm GZ}(N_1)=\frac{1}{2N}
\]
and
\[
\frac{B_{\rm GZ}(N_1)}{A_{\rm GZ}(N_1)}
=\log\frac{11N_1^2}{N\pi}
-\gamma+2\frac{L'}{L}(1,\chi).
\tag{2.2}
\]
This cross-check detects and corrects the missing factor \(N_1^{-1}\) in the earlier draft.

The two cusps are \(N_1=1,N\), with \(Y=\log(y/N)\) and \(Y=\log(Ny)\), respectively. The full normalized cusp constant of \(\mathscr F_t\) is
\[
\boxed{
\mathscr C_{N_1}(t;y)=
\frac{\sqrt{11}}{4\pi N(1-N^{-1-2t})}
\left[
e^{t(Y-d)}
-R(t)\frac{A(-t)}{A(t)}e^{-t(Y+d)}
\right].
}
\tag{2.3}
\]
It vanishes at \(t=0\). Its first three jets are exact cubic polynomials in \(\log y\).

For a compact formula put
\[
\lambda_1=2\frac{L'}{L}(1,\chi),\qquad
\lambda_3=8(\log L)'''(1,\chi),
\]
\[
r=2\left(\log\frac{\pi}{11}+\gamma\right),\quad
q=2Y+2\lambda_1-r,\quad
S=r-2\lambda_1-2d,
\]
\[
K_0=\frac{\sqrt{11}}{4\pi N},\quad
H_0=\frac{N}{N-1},\quad
H_1=-\frac{2dN}{(N-1)^2},\quad
H_2=\frac{4d^2N(N+1)}{(N-1)^3}.
\]
Then direct differentiation of (2.3) gives
\[
\mathscr C'_{N_1}(0;y)=K_0H_0q,
\tag{2.4}
\]
\[
\mathscr C''_{N_1}(0;y)=K_0q(H_0S+2H_1),
\tag{2.5}
\]
\[
\boxed{
\mathscr C'''_{N_1}(0;y)=K_0\left\{
H_0\left[\frac{q(q^2+3S^2)}4+2\lambda_3-4\zeta(3)\right]
+3H_1qS+3H_2q
\right\}.
}
\tag{2.6}
\]
The \(\lambda_2\) term cancels because the second logarithmic derivative of \(A(-t)/A(t)\) vanishes at zero.

## 3. Exact cusp-jet subtraction at level 389

For \(N=389\) the cusp invariant \(N_1=\gcd(c,N)\) has only the two values \(1,N\). Gross–Zagier's weight-two Eisenstein family \(E_{2,\rho}\) satisfies
\[
E_{2,\rho}(Dz)|_2\alpha_{N_1}
=
C(N_1,D)\,
\left(\frac{\gcd(D,N_1)^2}{D}\,y\right)^\rho
+O(y^{-1-\rho}),
\]
where
\[
C(N_1,D)=\frac{\gcd(D,N_1)^2}{D^2}.
\]
For \(D,N_1\in\{1,N\}\), the matrix and shifts are
\[
C=
\begin{pmatrix}
1&N^{-2}\\
1&1
\end{pmatrix},
\qquad
L(N_1,D)=\log\frac{\gcd(D,N_1)^2}{D},
\]
\[
(L(N_1,D))=
\begin{pmatrix}
0&-\log N\\
0&\log N
\end{pmatrix}.
\tag{3.1}
\]
The determinant is
\[
\det C=1-N^{-2}=\frac{151320}{151321}\ne0.
\]

For \(j=0,1,2,3\), the \(j\)-th \(\rho\)-jet of \(E_{2,\rho}(Dz)\) has cusp polynomial
\[
C(N_1,D)\bigl(\log y+L(N_1,D)\bigr)^j
\]
up to \(O(y^{-1}\log^j y)\). Therefore any pair of cusp polynomials of degree at most three is matched by a unique linear combination of the eight Eisenstein jets
\[
\left.\partial_\rho^j E_{2,\rho}(Dz)\right|_{\rho=0},
\qquad D\in\{1,N\},\quad 0\le j\le3.
\]
The \(8\times8\) system is block triangular with diagonal block \(C\), so its determinant is
\[
(1-N^{-2})^4\ne0.
\]
In particular, the two cubic cusp polynomials (2.6) determine a unique exact Eisenstein correction \(E_{\rm cusp}^{(3)}\). The corrected function
\[
\mathscr F^{(3),*}_0
=\mathscr F^{(3)}_0-E_{\rm cusp}^{(3)}
\]
satisfies
\[
\mathscr F^{(3),*}_0|_2\alpha_\xi
=O(y^{-1}\log^3y)
\]
at both cusps. Every subtracted Eisenstein jet is orthogonal to holomorphic cusp forms, so
\[
(f,\mathscr F^{(3),*}_0)=(f,\mathscr F^{(3)}_0).
\tag{3.2}
\]

## 4. Hecke's trick gives a canonical coefficientwise finite part

Gross–Zagier Proposition (6.2) proves the weight-two holomorphic-projection formula by replacing the divergent weight-two Poincaré series by
\[
P_{m,\rho}(z)
=\sum_{\Gamma_\infty\backslash\Gamma_0(N)}
y^\rho e^{2\pi imz}\big|_2\gamma,
\qquad \operatorname{Re}\rho>0,
\]
and analytically continuing to \(\rho=0\). The proof applies to \(\mathscr F^{(3),*}_0\), because its cusp growth is \(O(y^{-1}\log^3y)\), which is \(O(y^{-\epsilon})\) for any fixed \(0<\epsilon<1\).

Let \(a_m^*(y)\) be its \(m\)-th Fourier coefficient. The holomorphic projection \(H^{(3)}\in S_2(\Gamma_0(N))\) exists, has the same Petersson pairing as \(\mathscr F^{(3),*}_0\), and for \((m,N)=1\) has the exact coefficient
\[
\boxed{
a_m(H^{(3)})
=4\pi m\lim_{\rho\to0^+}
\int_0^\infty a_m^*(y)e^{-4\pi my}y^\rho\,dy.
}
\tag{4.1}
\]
This is a canonical, coefficientwise regularization. It is defined by the automorphic family and the exact cusp subtraction, not by a fitted nuisance term.

## 5. The complete theta factor is retained

Gross–Zagier Proposition (3.2) gives the Fourier expansion before holomorphic projection:
\[
\Phi_t(z)=389^{-t}
\sum_{\substack{n\in\mathbb Z,\ \ell\ge0\\389n+\ell\equiv0\pmod{11}}}
e_t\!\left(n,\frac{389y}{11}\right)
r(\ell)e^{-2\pi\ell y/11}
e\!\left(\frac{389n+\ell}{11}x\right),
\tag{5.1}
\]
where, because \(h_K=1\),
\[
r(\ell)=\sum_{d\mid\ell}\chi(d).
\]
At Hecke index \(m\), the congruence is \(389n+\ell=11m\). Thus:
- \(n>0\) gives the finite terms with \(\ell=11m-389n\);
- \(n<0\) gives the archimedean terms with \(\ell=11m+389|n|\).

Consequently the full theta coefficient \(r(11m\pm389n)\) is present in every coefficient. The divisor factors in \(e_t(n,y)\) give exactly the finite and archimedean local factors of Monroe §§16–19, including the distinct ramified-\(11\) signs. Integrating the Fourier terms against the Poincaré kernel gives the local \(W_{\rm fin}\) and \(W_\infty\) kernels. The divergent archimedean series is interpreted by (4.1), after the exact cusp-jet subtraction.

This is the crucial correction to the earlier local-only Mellin calculation: the Euler product
\[
\sum_{n\ge1}\sigma(n,t)n^{-z}
\]
does **not** contain \(r(11m+389n)\) and is not the full pair coefficient. It cannot be used to claim that the full two-pole residues have been computed. The canonical construction (4.1) retains the shifted theta coefficient and gets its continuation from the automorphic family.

## 6. Analytic identity for the canonical regularization

Define the canonical third-order pair coefficient to be the coefficient (4.1), with the exact finite/archimedean local decomposition of (5.1). Let \(\widehat h_{\rm can}^{(3)}(f)\) be its \(f\)-isotypic projection. Equations (3.2), (1.5), and the defining property of holomorphic projection give
\[
\boxed{
\widehat h_{\rm can}^{(3)}(f)
:=\frac{(f,H^{(3)})}{(f,f)}
=\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1).
}
\tag{6.1}
\]
Thus the Rankin identity is proved for the newly defined **canonical Hecke/cusp-corrected holomorphic projection**. This does **not** yet prove Monroe v15 Conjecture 17.4(a) as stated for the per-pair object \(\widehat h^{(3)}(c_f)\): the coefficientwise theorem identifying Definition 17.3 (including its finite local terms, ramified-11 signs, complete theta factor, three-prime terms and cusp constants) with the integral (4.1) has not been supplied. The finite-cutoff equivalence is one possible route, but an independent direct coefficientwise identification would also suffice.

There is one deliberate scope distinction. Monroe's published numerical procedure uses a one-cusp exponential cutoff \(e^{-n/X_0}\) and fitted nuisance terms. That finite-\(X_0\) procedure is not automorphic. This note does not claim that its limit equals (4.1). It replaces that procedure by the canonical automorphic finite part. If one insists on retaining the original cutoff as the definition, the coefficientwise limit theorem comparing it to (4.1) is still required.

## 7. The remaining global obstruction is arithmetic

The canonical analytic identity does not identify the derived Heegner determinant with the Néron–Tate determinant. The remaining statement is the higher Gross–Zagier/determinant comparison:
\[
\mathcal R_{\infty}\bigl(\mathcal Z^{(3)}_{\rm der}\bigr)
\stackrel{?}{=}
\det\bigl(\langle P_i,P_j\rangle_{\rm NT}\bigr)_{1\le i,j\le2},
\]
with \(\mathcal Z^{(3)}_{\rm der}\) an independently constructed primitive integral rank-two derived zeta class in the full Bloch–Kato determinant line and with compatible \(p\)-adic realizations at every prime.

The global primitive Mordell–Weil determinant \(\Theta_E=P_1\wedge P_2\) exists and its real norm is the Néron–Tate regulator. The \(p=5\) primitive Kummer wedge is one specialization test; neither it nor \(\Theta_E\) is the missing derived Euler-system determinant class with the required Selmer-Fitting comparison. The norm-kernel \(K_2\) symbol is nonzero with zero corestriction; it is not the required secondary regulator. The arithmetic comparison is the rank-two BSD leading-term statement in this setting. It remains open, so this note does not claim global finiteness of \(\Sha(E/\mathbb Q)\) or a complete BSD proof.

## 8. References and scope

- Gross–Zagier, *Heegner points and derivatives of \(L\)-series*, Proposition (1.2), Proposition (3.2), Proposition (6.2), Proposition (6.8), and equations (6.3)–(6.7).
- Monroe v15 supplied PDF, §§11.2, 16–19, Conjecture 17.4 and Question 17.5.
- The local hypergeometric Mellin transform and trilogarithm formula are exact local identities; they are not substituted for the full theta-weighted automorphic projection.


## 9. Exact proof of the local trilogarithmic Green function (2026-12-06 addendum)

The closed form for \(g_2\), previously described in Monroe v15 §18.5 as a numerical identification, now has an exact proof from the differential equation and the hypergeometric boundary condition. In \(x=1/u\), \(G=\log(1+x)\), the candidate
\[
F(x)=\frac{G^3}{3}+\operatorname{Li}_2(-x)G
-2\operatorname{Li}_3(-x)-2\operatorname{Li}_3(x/(1+x))
\]
satisfies
\[
F'(x)=-\frac{\operatorname{Li}_2(-x)}{1+x},\qquad
\frac{d}{dx}((1+x)F'(x))=\frac{\log(1+x)}x.
\]
The dilogarithm identity needed for the cancellation follows by differentiating both sides and checking at \(x=0\). Since \(\Delta g_2=g_0/u\), this proves the required inhomogeneous equation. Also \(F(x)=x^2/2+O(x^3)\), while the hypergeometric family selects \(g_2=O(u^{-2})\); this boundary condition makes the solution unique. Hence the trilogarithmic expression is exact, not numerical. Full proof: [EXACT_TRILOGARITHMIC_GREEN_PROOF](bsd389_2026_12_06_EXACT_TRILOGARITHMIC_GREEN_PROOF.md).

This closes the local special-function identity only. It does not close the coefficientwise identification with Monroe's original cutoff or the global arithmetic reciprocity of Question 17.5.
