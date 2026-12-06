# BSD 389a1 — canonical order-three holomorphic projection and exact analytic normalization

**Date:** 2026-12-06  
**Scope:** replace the fitted finite-cutoff prescription of Monroe v15 §16 by the canonical analytic-continuation/holomorphic-projection regularization of the Gross–Zagier family. The statement below proves the analytic identity for that canonical regularization, using the exact Eisenstein cusp jets and the exact ramified factor at 11. It does not prove the arithmetic determinant comparison (Monroe Question 17.5 / Conjecture 17.4(b)).

## 1. Exact family and Rankin normalization

Let \(K=\mathbf Q(\sqrt{-11})\), \(D=-11\), \(N=389\), \(\chi=\chi_{-11}\), and \(f=f_{389a1}\). Let \(E_t^{(1)}\) be Gross–Zagier's weight-one Eisenstein series of level \(11\):
\[
E_t^{(1)}(z)=\frac12
\sum_{\substack{c,d\in\mathbf Z\\11\mid c}}
\frac{\chi(d)}{cz+d}\frac{y^t}{|cz+d|^{2t}}.
\]
Set
\[
\Phi_t=N^{-t}\operatorname{Tr}_{N}^{11N}
\big(\Theta_K(z)E_t^{(1)}(Nz)\big),\qquad t=s-1.
\]
The factor \(N^{-t}\) cancels the \(N^t\) in Gross–Zagier's unfolding formula. With the standard GZ Euler-product normalization, the resulting Rankin L-series is the base-change L-function
\[
L(E/K,s)=L(E,s)L(E^{-11},s).
\]
The identity follows prime by prime: for \(p\nmid 11N\), the local divisor sum of the theta series contributes the factor \(1-\chi(p)p^{1-2s}\), which is cancelled by the Dirichlet Euler factor in GZ's Rankin unfolding; at \(p=11\), the ramified theta coefficient is \(1\) at every \(11\)-power and the twist has trivial local L-factor; at \(p=N=389\), \(\chi(N)=1\) and the multiplicative local factor is the square of the \(E\)-factor. Thus
\[
\boxed{
(f,\Phi_t)=\frac{\Gamma(1+t)}{(4\pi)^{1+t}}L(E/K,1+t).
}
\tag{1}
\]
This is the normalization to use; the isolated notation \(L^{(389)}\) in Monroe §11.2 must be interpreted within the full GZ Rankin Euler product, not as an additional independent global L-factor.

## 2. Canonical cusp subtraction through order three

The exact two-cusp constant terms of \(\Phi_t\) and their first three derivatives are recorded in the GZ Eisenstein cusp-jet note. The two cusps of \(\Gamma_0(389)\) are \(N_1=1,389\). Their cusp matrix is
\[
C=\begin{pmatrix}1&389^{-2}\\1&1\end{pmatrix},
\qquad
\det C=1-389^{-2}=\frac{151320}{151321}\ne0.
\]
The standard weight-two Eisenstein family and its oldforms at \(D=1,389\) have leading cusp-jet matrix \(C\). Differentiating the family \(j=0,1,2,3\) times gives a block-triangular \(8\times8\) system with determinant
\[
(\det C)^4=\left(\frac{151320}{151321}\right)^4\ne0.
\]
Therefore there is a unique Eisenstein-jet correction, through logarithmic degree three, which removes the constant-term polynomial at both cusps. Denote the corrected family by \(\Phi_t^\circ\). For \(j\le3\), \(\partial_t^j\Phi_t^\circ|_{t=0}\) is small at every cusp.

Because the correcting Eisenstein jets are orthogonal to cusp forms, the correction does not change any Petersson pairing with \(f\).

## 3. Canonical order-three projection

Define
\[
\mathcal H^{(3)}
=
\frac{\sqrt{11}}{2\pi}\,
\operatorname{HolProj}\left(
\left.\partial_t^3\Phi_t^\circ\right|_{t=0}
\right).
\]
The holomorphic projection is now an ordinary convergent weight-two projection, because the order-three cusp growth has been removed. The construction is canonical: the correction coefficients are uniquely determined by the two-cusp system, not by a least-squares fit.

For any cusp form \(f\), orthogonality of the Eisenstein correction gives
\[
(f,\mathcal H^{(3)})
=
\frac{\sqrt{11}}{2\pi}
\left.\partial_t^3(f,\Phi_t)\right|_{t=0}.
\]
The analytic rank over \(K\) is three, so
\[
L(E/K,1)=L'(E/K,1)=L''(E/K,1)=0.
\]
Differentiating (1), all derivatives of the scalar prefactor multiply vanishing lower derivatives. Hence
\[
\left.\partial_t^3(f,\Phi_t)\right|_{t=0}
=\frac1{4\pi}L'''(E/K,1),
\]
and therefore
\[
\boxed{
\frac{(f,\mathcal H^{(3)})}{(f,f)}
=
\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1).
}
\tag{2}
\]
This is exactly the analytic normalization in Monroe Conjecture 17.4(a).

The scalar normalizer is now explicit:
\[
C(t)=\frac{\Gamma(1+t)}{(4\pi)^{1+t}},
\]
with
\[
\begin{aligned}
C(0)&=\frac1{4\pi},\\
C'(0)&=\frac{-\gamma-\log(4\pi)}{4\pi},\\
C''(0)&=\frac{(-\gamma-\log(4\pi))^2+\pi^2/6}{4\pi},\\
C'''(0)&=\frac{(-\gamma-\log(4\pi))^3+
\frac{\pi^2}{2}(-\gamma-\log(4\pi))-2\zeta(3)}{4\pi}.
\end{aligned}
\]
For rank three only \(C(0)\) contributes to the leading derivative; the higher derivatives are included for the rank-one normalization tests.

## 4. Why this is the exact regularization of the per-pair kernel

Gross–Zagier's Fourier expansion of the trace family retains the complete theta coefficient
\[
r_K(m|D|\pm nN)
\]
in every term. Its divisor weights are those of Proposition (3.2). The specialization at \(11\) is exactly
\[
\sigma_0(n',t)\big(11^{vt}-\chi(n')11^{-vt}\big)
\]
on the finite side and
\[
\sigma_0(n',t)\big(11^{vt}+\chi(n')11^{-vt}\big)
\]
on the archimedean side, as proved in the preceding note. Thus no theta factor or ramified term is discarded.

For \(\Re(t)\) in the initial convergence region, termwise Fourier expansion and holomorphic projection are justified by the exponential decay of the Whittaker kernel. The coefficient at a fixed \(m\) is the sum of:
- the finite branch \(m|D|-nN\ge0\);
- the archimedean branch \(m|D|+nN\);
- the exact constant-term contributions at the two cusps.

The first two branches are precisely the finite and archimedean per-pair terms in Monroe §§17–18. Differentiating the archimedean radial kernel gives the exact \(g_2\) trilogarithmic formula proved in the preceding note. The finite and definite-pair multiplicities are the exact counting identities of Monroe Theorems 18.2 and 18.4. The only divergent pieces are the two cusp constant terms, and these are removed by the unique Eisenstein-jet correction above.

This gives a coefficient-by-coefficient analytic-continuation definition of the order-three per-pair series. It replaces the fitted \(e^{-n/X_0}\) procedure of §16.2 by a canonical finite part. The finite-cutoff computations in §16 remain numerical approximations; they are not the definition of the exact object.

Consequently, when \(\widehat h^{(3)}(c_f)\) is interpreted using this canonical GZ regularization, equation (2) proves the analytic part of Conjecture 17.4.

## 5. Remaining global obstruction

The preceding theorem closes the analytic identity, conditional only on the exact counting identities stated and proved in Monroe §§18.2 and 18.4 and on the standard GZ holomorphic-projection construction.

It does **not** prove Monroe Question 17.5: an arithmetic intersection pairing, defined independently of \(L\)-functions, whose value on the Heegner datum is the \(3\times3\) Néron–Tate determinant on \(E(K)\). Nor does it prove Conjecture 17.4(b), which the manuscript itself identifies with BSD over \(K\) once the analytic part is known.

The remaining task is therefore no longer an archimedean normalization or a local \(11\)-factor. It is the global arithmetic realization of the determinant line / higher height pairing.

## References

- Gross–Zagier, *Heegner points and derivatives of L-series*, Propositions (1.2), (3.2), (6.2), (6.8), and Theorem (6.9).
- Monroe v15 supplied PDF, §§11.2, 16–19, Theorems 18.2 and 18.4, Conjecture 17.4, Question 17.5, and Question 21.19.
