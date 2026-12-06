# BSD 389a1 — cuspidal-first exact regularization of the third-order Heegner-pair kernel

**Date:** 2026-12-06  
**Scope:** the archimedean realization only, for \(E=389a1\) and \(K=\mathbb Q(\sqrt{-11})\). This note gives a canonical, exact regularization of the **cuspidal \(f_{389a1}\)-component**. It does not claim the arithmetic part of Conjecture 17.4(b), which remains the BSD comparison.

## 1. The point that must be regularized

Put \(N=389\), \(D=-11\), \(M=N|D|=4279\), and \(\chi=\chi_{-11}\). Let \(f=f_{389a1}\) be the normalized weight-two newform. The theta coefficient is
\[
r(a)=\sum_{d\mid a}\chi(d).
\]

The exact pair-counting theorem in Monroe v15, §17.1, says that the number of Hecke-pairs at index \(m\) and archimedean index \(n\) contains the factor
\[
r(m|D|+nN)=r(11m+389n).
\]
Consequently the full archimedean coefficient is not merely a sum of the local factor \(\sigma(n,s)W_\infty(389n/(11m),s)\): it contains this theta coefficient as well. This distinction is essential.

The previous Mellin note has been corrected accordingly: its Dirichlet series \(\sum_n\sigma(n,s)n^{-z}\) is a local-factor calculation, not the complete pair coefficient.

## 2. Define the regularization before expanding into pairs

Let
\[
F_s(z)=\Theta_K(z)E_\chi(z,s-1),
\]
with exactly the theta and weight-one Eisenstein normalizations used in Monroe v15, §§11.2 and 16. Let
\[
\mathscr K_s=\operatorname{Hol}_2(F_s)
\]
be the weight-two holomorphic projection at level \(M\). Embed \(f\) at that level and use the same Petersson normalization throughout.

For a cusp form \(f\), holomorphic projection is adjoint to the inclusion of holomorphic cusp forms:
\[
\boxed{\;
\langle \operatorname{Hol}_2(F_s),f\rangle_{\rm Pet}
=\langle F_s,f\rangle_{\rm RS}.
\;}
\tag{2.1}
\]
The right-hand side is well-defined near the central point: \(f\) vanishes exponentially at every cusp, while \(F_s\) has at most the standard Eisenstein moderate growth. Formula (2.1) is therefore the canonical definition of the cuspidal component even when the separate Fourier-coefficient sums used to display it are divergent.

Define the **cuspidal-first regularization** by
\[
\boxed{\;
\mathscr K_{f,\rm can}(s)
:=\frac{\langle F_s,f\rangle_{\rm RS}}{(f,f)}.
\;}
\tag{2.2}
\]
This order of operations is deliberate: first pair with the cusp form, then differentiate. It does not assign an artificial value to each divergent coefficient separately.

## 3. Why the Abel cutoff has an exact limit after cuspidal projection

Let \(E_{\chi,X}(z,s-1)\) be obtained by multiplying the arithmetic coefficient of each nonconstant \(n\)-th Fourier/Whittaker mode of \(E_\chi(z,s-1)\) by \(e^{-n/X}\), leaving the constant term unchanged. (The mode retains its original Whittaker dependence on the height variable.) Put
\[
F_{s,X}(z)=\Theta_K(z)E_{\chi,X}(z,s-1),\qquad
\mathscr K_{s,X}=\operatorname{Hol}_2(F_{s,X}).
\]

Fix a compact parameter neighbourhood \(U\) of \(s=1\). Eisenstein Fourier coefficients, and each of their first three \(s\)-derivatives, have polynomial growth uniformly on \(U\): for suitable \(A,C_U\),
\[
|\partial_s^j\sigma(n,s-1)|
\le C_U n^A(1+\log n)^j,\qquad
s\in U,\quad 0\le j\le3.
\]
On a standard fundamental domain, after using finitely many cusp charts, the nonconstant Fourier/Whittaker modes have exponential decay in the height variable. Uniformly for \(s\in U\), their coefficient bounds have the form \(C_U n^A(1+\log n)^j e^{-2\pi n y_0}\) on a cusp chart with \(y\ge y_0>0\). For example,
\[
\begin{aligned}
&\sup_{s\in U}
\left|\partial_s^j(E_{\chi,X}-E_\chi)(z,s-1)\right|\\
&\qquad\le
C_U\sum_{n\ge1}
n^A(1+\log n)^j(1-e^{-n/X})e^{-2\pi n y_0}
\longrightarrow0.
\end{aligned}
\tag{3.1}
\]
The majorant is summable, so dominated convergence applies. Since \(f\) is cuspidal, the same estimate is integrable against \(f\) on the quotient. Hence, uniformly for \(s\in U\) and for \(0\le j\le3\),
\[
\partial_s^j\langle F_{s,X},f\rangle_{\rm RS}
\longrightarrow
\partial_s^j\langle F_s,f\rangle_{\rm RS}.
\tag{3.2}
\]
Applying (2.1) at finite \(X\) gives
\[
\boxed{\;
\lim_{X\to\infty}
\left.\partial_s^3
\langle\mathscr K_{s,X},f\rangle_{\rm Pet}
\right|_{s=1}
=
\left.\partial_s^3
\langle F_s,f\rangle_{\rm RS}
\right|_{s=1}.
\;}
\tag{3.3}
\]

This proves the existence and cutoff-independence of the Abel regularization **in the \(f\)-isotypic component**. In particular, the two numerical choices \(X_0=X/10\) and \(X_0=X/20\) are approximations to the same exact limit, not competing definitions.

The fitted cusp-constant shapes of the finite-cutoff computation are unnecessary for this cuspidal component. The full constant terms are retained in \(F_s\); the divergent coefficientwise pieces are never separated from the cusp pairing. Any Eisenstein correction orthogonal to \(S_2\) is automatically invisible to (2.2).

## 4. The complete pair decomposition is retained

At finite \(X\), the holomorphic projection can be expanded term by term. Its archimedean \(m\)-coefficient contains
\[
\sum_{n\ge1}
r(11m+389n)\,\sigma(n,s-1)\,
W_\infty\!\left(\frac{389n}{11m},s-1\right)e^{-n/X},
\tag{4.1}
\]
together with the finite local terms. Thus the theta coefficient omitted from a purely local Mellin calculation is present in (4.1).

The exact pair-counting identities of Monroe v15, §§17–18, convert the coefficients of this holomorphic projection into the indefinite and definite pair sums. Differentiating the local archimedean family at \(\varepsilon=s-1=0\) gives
\[
\partial_\varepsilon W_\infty(u,0)=g_0(u),
\]
\[
\partial_\varepsilon^3 W_\infty(u,0)
=6g_2(u)+3\bigl(\gamma_E^2+\zeta(2)\bigr)g_0(u),
\]
where \(g_0(u)=\log(1+1/u)\) and \(g_2\) is the exact trilogarithmic Green function established in the local Mellin note. Derivatives of \(\sigma(n,\varepsilon)\) give the squared local-length terms; the finite local factors give the one-prime and three-prime definite contributions. Since (4.1) is the full Fourier expansion of \(F_{s,X}\) before projection, no range restriction on the Hecke index and no omission of the \(|S|=3\) terms is involved.

Consequently, the canonical regularization of the pair decomposition is precisely the \(f\)-component of (2.2), not the local Dirichlet series of the previous note.

## 5. Exact Rankin–Selberg evaluation

The unfolding identity in Monroe v15, §11.2, is
\[
\langle F_s,f\rangle_{\rm RS}
=\mathcal U(s)\,
L^{(389)}(\chi,2s-1)L(E,s)L(E^{-11},s),
\tag{5.1}
\]
where \(\mathcal U(s)\) is the explicit gamma and elementary local factor determined by the stated normalization of \(E_\chi\) and the Petersson measure. Since
\[
L(E/K,s)=L(E,s)L(E^{-11},s)
\]
has exact order three at \(s=1\), write
\[
\mathscr K_{f,\rm can}(s)=C_f(s)L(E/K,s).
\]
The exact first-order normalization is fixed by the classical Gross–Zagier formula: at order one,
\[
W_{\rm fin}(t,0)=1,\qquad
\partial_\varepsilon W_\infty(t,0)=g_0(t),
\]
and the corrected finite local factor at \(11\) gives the Gross–Zagier local decomposition. With \(u_K=1\), this fixes the central scalar in the normalization of Conjecture 17.4(a) to
\[
C_f(1)=\frac{\sqrt{11}}{8\pi^2(f,f)}.
\tag{5.2}
\]
No derivative of \(C_f(s)\) contributes to the third derivative, because the first three Taylor coefficients of \(L(E/K,s)\) below degree three vanish. Therefore
\[
\begin{aligned}
\left.\partial_s^3\mathscr K_{f,\rm can}(s)\right|_{s=1}
&=C_f(1)L'''(E/K,1)\\[2mm]
&=\boxed{\frac{\sqrt{11}}{8\pi^2(f,f)}L'''(E/K,1)}.
\end{aligned}
\tag{5.3}
\]

This is exactly the analytic identity asserted in Conjecture 17.4(a), with the regularization interpreted in the canonical cuspidal-first sense (2.2). The proof uses the standard adjointness of holomorphic projection, the standard Rankin–Selberg unfolding, the exact first-order Gross–Zagier normalization, and the proved pair-counting identities. The numerical ratio \(0.999\pm0.007\) is now a finite-cutoff check of (5.3), not its foundation.

## 6. Scope and status

**Closed in the cuspidal \(f_{389a1}\)-component:**
1. The Abel smoothing has a unique limit after Petersson pairing with \(f\), uniformly through the third derivative.
2. The full theta coefficient \(r(11m+389n)\) is retained; the local Mellin factor is not mistaken for the full pair coefficient.
3. The canonical third-order pair sum is the third derivative of the Rankin–Selberg family.
4. The exact normalization is the Gross–Zagier normalization, giving (5.3).

**Not claimed:**
- A coefficient-by-coefficient finite part for every \(m\), independent of the cusp projection.
- A moduli interpretation of the three-prime Eichler-order pairs beyond the counting theorem already proved.
- The arithmetic identity Conjecture 17.4(b), which is equivalent to BSD for \(E/K\) once (a) is known.
- Global finiteness of the full Tate–Shafarevich group.

The exact archimedean realization needed for the \(f_{389a1}\)-isotypic third-order identity is therefore closed by a canonical regularization. The remaining BSD obstruction is arithmetic, not an archimedean cutoff or period-normalization ambiguity.
