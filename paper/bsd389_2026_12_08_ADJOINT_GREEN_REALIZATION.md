# BSD 389a1 — 8 December 2026: adjoint Green realization and the Kuga–Sato cycle model

## Scope

This note advances only the arithmetic comparison for
\[
E=389a1,\qquad X=X_0(389),\qquad K=\mathbf Q(\sqrt{-11}),
\qquad U=E(\mathbf Q)_{\rm free},\quad \operatorname{rank}U=2.
\]
It does not reopen any auxiliary-prime computation. The target remains
\[
\mathfrak H^{(2)}_{f\otimes f}
\stackrel{?}{=}
\lambda_{\rm NT,U}\circ\delta_U
\quad\text{on }(\Gamma^2U)^{\otimes2},
\]
where the matrix of \(\delta_U\) in the divided-power basis is
\[
\begin{pmatrix}0&1&0\\1&0&0\\0&0&-2\end{pmatrix}.
\]

The new point is that the archimedean metric can be placed in a genuine adjoint-valued Green theory. The remaining issue is no longer “invent an arbitrary metric”; it is an explicit comparison of two local kernels, followed by the global arithmetic height identity.

## 1. The correct real coefficient space is the adjoint local system

Let
\[
V=\mathfrak{sl}_2(\mathbf Q),\qquad q(X)=\det(X).
\]
For
\[
X=\begin{pmatrix}a&b\\c&-a\end{pmatrix},
\qquad q(X)=-a^2-bc,
\]
the signature is \((1,2)\). Conjugation gives
\[
\operatorname{SO}(V,q)^\circ\simeq\operatorname{PGL}_2.
\]
With the Eichler level-\(389\) structure, the corresponding orthogonal Shimura curve is the modular curve \(X_0(389)\) (under the usual stack/level convention).

Let \(\pi:\mathscr E\to X\) be the universal elliptic curve on the modular stack, and put
\[
\mathbb H=R^1\pi_*\mathbf Z.
\]
The integral adjoint local system is
\[
\mathbb V_{\mathbf Z}
=\operatorname{End}_{\operatorname{tr}=0}(\mathbb H)
\simeq \operatorname{Sym}^2(\mathbb H)\otimes
(\det\mathbb H)^{-1},
\]
of rank \(3\) and weight \(0\). Its rational fibre is \(V\), and its invariant pairing is the adjoint trace form.

This is exactly the representation occurring in Yifeng Liu's orthogonal construction for
\[
m=3,\qquad \lambda=(1,0,-1).
\]
Indeed, for \(b=1\), the representation \(\mathsf S_{[\lambda]}(V)\) is the standard three-dimensional representation \(V\) of \(\operatorname{SO}(V)\), hence the adjoint representation of \(\operatorname{PGL}_2\). In the moment-matrix convention \(T_{ij}=\frac12(x_i,x_j)_V\), its invariant polynomial is the degree-one off-diagonal coefficient \(Q_\lambda(T)=T_{12}\), up to the fixed normalization of the polarization.

## 2. An explicit algebraic cycle model for the weighted special divisors

Form the relative self-product
\[
\mathscr A=\mathscr E\times_X\mathscr E.
\]
It has relative dimension \(3\) over \(\operatorname{Spec}\mathbf Z\). Let \(\pi_1\) denote the relative Chow–Künneth projector onto \(h^1(\mathscr E/X)\), and let \(\sigma\) exchange the two elliptic factors. The adjoint projector on the relative \(h^1\otimes h^1\) summand is
\[
\Pi_{\rm ad}
=\frac{1+\sigma}{2}\circ(\pi_1\boxtimes\pi_1).
\]
The symmetric summand is
\[
\operatorname{Sym}^2\mathbb H\otimes(\det\mathbb H)^{-1}
\simeq\operatorname{End}_{\operatorname{tr}=0}(\mathbb H);
\]
the alternating summand is the scalar endomorphism. Thus a trace-zero endomorphism is retained by \(\Pi_{\rm ad}\).

Let \(z\) be a CM point of \(X\), let \(E_z\) be its elliptic curve, and let
\[
\alpha\in\operatorname{End}(E_z),\qquad \operatorname{trd}(\alpha)=0
\]
be a trace-zero special endomorphism. Its graph \(\Gamma_\alpha\subset E_z\times E_z=\mathscr A_z\) is algebraic. Rational special endomorphisms are handled after clearing denominators, with that denominator retained in the cycle lattice. If
\(i_z:\mathscr A_z\hookrightarrow\mathscr A\) is the fibre inclusion, define
\[
\boxed{\quad
Z(z,\alpha)=i_{z,*}\bigl(\Pi_{\rm ad}[\Gamma_\alpha]\bigr)
\in\operatorname{CH}^2(\mathscr A)_{\mathbf Q}.
\quad}
\]
This is the motivic realization of a divisor on \(X\) with coefficients in the adjoint local system: the graph supplies the \(h^1\otimes h^1\) coefficient, and the trace-zero condition removes the scalar summand.

The formula is algebraic and independent of \(L\)-values. To obtain an integral arithmetic class one must still keep the denominator in \(\Pi_{\rm ad}\), the stack stabilizers, and the cusp/bad-fibre corrections; none is silently discarded here.

## 3. A canonical archimedean height is available

Liu constructs the relative Hodge structure \(\mathcal W_\lambda\), the weighted special divisors, and their non-harmonic Green functions \(g_\lambda(x)\). For \(m=3\), \(\lambda=(b,0,-b)\), these Green functions are genuine Green currents with logarithmic singularities along the special divisors and rapid decay at the boundary.

For \(b=1\), the coefficient system is \(\mathbb V\). Liu's Theorem 6.6 gives the exact archimedean identity
\[
\int_{\mathfrak D}g_\lambda(x_1)\ast g_\lambda(x_2)
=
4C_\infty^{-1}\,
W'_{T(x_1,x_2)}(0,1,\Phi_\lambda),
\qquad
C_\infty=8\sqrt2\,\pi^2 i
\quad(F=\mathbf Q).
\]
The right side is a derivative of the genus-two Whittaker coefficient attached to the adjoint polynomial Schwartz function \(\Phi_\lambda\). This is a canonical local height, not a freely chosen Hermitian norm. Liu's Theorem 6.13 supplies the corresponding averaging identity when the orthogonal Shimura curve is proper.

For the split modular curve, the same local Green construction applies on the symmetric domain. Passing to the noncompact modular curve requires the standard compactification and explicit cusp corrections. Importantly, Liu explicitly notes that he does not yet know how to define the orthogonal motivic generating series: his paper supplies its archimedean realization, not the global finite arithmetic class. That is precisely the part we must construct.

## 4. The exact comparison with Monroe's \(g_2\)

The third-order Rankin kernel has
\[
W_{\rm arc}(u,s)=s\Gamma(1-s)g(u,s),\qquad
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4),
\]
where
\[
g_0(u)=\log(1+u^{-1}),\qquad
\Delta g_2=\frac{g_0}{u},\qquad
\Delta=\frac{d}{du}\left(u(u+1)\frac{d}{du}\right).
\]
The Green-coordinate formula is
\[
g_2(u)=\frac12\int_0^{G_0}
\left(\log\frac{w(G)}{w(G_0-G)}\right)^2\,dG
-\zeta(2)G_0,
\quad
G_0=\log(1+u^{-1}),\quad
w(G)=(e^G-1)^{-1}.
\]
Moreover,
\[
W_{\rm arc}^{(3)}(u,0)
=6g_2(u)+3\bigl(\gamma^2+\zeta(2)\bigr)g_0(u).
\]

The canonical adjoint Green height from §3 is therefore the right kind of archimedean object: it is a height of two special divisors with coefficients in the rank-three adjoint local system, and its Whittaker coefficient is attached to the same negative-determinant moment matrix \(T(x_1,x_2)\) that records the relative position of the pair.

But the following local seesaw identity has **not** yet been proved:
\[
\boxed{\quad
W'_{T}(0,1,\Phi_{(1,0,-1)})
\stackrel{?}{=}
c_{\rm arch}\,
\left(g_2(u)+c_0g_0(u)\right),
\quad
u=\sinh^2(d/2),
\quad}
\]
with \(d\) the hyperbolic distance of the two CM points and with \(c_{\rm arch},c_0\) fixed by the exact Whittaker and Green normalizations. The constants must be derived, not fitted. This is a local comparison between Liu's genus-two Whittaker realization and Monroe's Rankin-kernel realization; neither theorem alone identifies the two.

## 5. Finite realization: derived graph intersections

For two weighted CM divisors \((z_1,\alpha_1)\) and \((z_2,\alpha_2)\), the finite contribution should be defined by the derived intersection of their graph cycles on an integral regular model of \(\mathscr A\):
\[
\mathcal G_i\subset\mathscr A_{\mathbf Z_p}
\quad (i=1,2)
\]
be the integral closures of the raw graph subschemes in the regular model, before applying the rational projector \(\Pi_{\rm ad}\). The raw derived intersection is
\[
\mathcal D_p^{\rm raw}
=
R\Gamma\!\left(
\mathscr A_{\mathbf Z_p},
\mathcal O_{\mathcal G_1}
\otimes^{\mathbf L}
\mathcal O_{\mathcal G_2}
\right),
\]
with proper-support and excess-intersection corrections. The adjoint projector must then be lifted to the derived correspondence (or applied to the determinant-valued intersection class); constructing that integral lift is part of the problem. Its determinant line has the finite norm prescribed by its determinant/Fitting ideal.

The local deformation problem is that of two special endomorphisms of a supersingular elliptic curve. Its Gram matrix is the local moment matrix of the adjoint ternary space. The full derived complex, rather than only its Euler characteristic, is the natural carrier for the centered Gross–Keating profile and the higher local moments.

The existing pair-dependent complex
\[
\mathcal C_{S,\gamma}^{\bullet}
=
[R_S^0\longrightarrow\operatorname{Bil}_0(\mathcal O_K,\mathbf Z)]
\]
has determinant defect
\[
\mathfrak d_{S,\gamma}
=\frac{(389d)^2I_\gamma}{\operatorname{nrd}(\gamma)}.
\]
The required finite comparison is a determinant-level comparison between the local derived graph-intersection complex and this relative-trace complex, with the exact profile and the ramified-prime-\(11\) convention retained. This comparison has not yet been established.

## 6. The one global theorem still required

The proposed arithmetic object is now concrete in its two realizations:

- generic fibre: adjoint-valued CM graph cycles on the relative self-product of the universal elliptic curve;
- archimedean place: Liu's canonical adjoint Green currents;
- finite places: derived intersections of the graph cycles, with the local relative-trace/Fitting defects.

The remaining construction is the Hecke-equivariant arithmetic generating series of these classes, projected on the split modular source to the \(f\otimes f\) component. No Jacquet–Langlands transfer of \(f\) to a division algebra is being asserted.

The single target identity is
\[
\boxed{\quad
h_{\rm ad,\,f\otimes f}
=
\lambda_{\rm NT,U}\circ\delta_U
\quad\text{on }(\Gamma^2U)^{\otimes2}.
\quad}
\]
It must follow from the algebraic cycle construction, the finite determinant comparison, and the local archimedean seesaw identity—not from defining the height to be the regulator.

If this identity and Monroe's exact analytic identity are proved, the rank-two determinant block is the Néron–Tate regulator, and the rank-one Gross–Zagier factor for \(E^{-11}\) supplies the remaining factor \(8\widehat h_{E^{-11}}(Q_D)\). The already established interval for \(\Xi_E\) then becomes useful only after the independent integral normalization has been proved; \(40^2=1600\) alone still does not imply \(1600\Xi_E\in\mathbf Z\).

## 7. Status — no overclaim

**Now supplied by an existing theorem:** a canonical archimedean height theory for rank-three adjoint-valued special divisors on orthogonal Shimura curves, including its exact Whittaker formula.

**Explicitly constructed as an algebraic candidate:** the codimension-two graph cycle \(Z(z,\alpha)\) on the relative self-product \(\mathscr E\times_X\mathscr E\).

**Still to prove:** (i) the exact local seesaw equality with Monroe's \(g_2\); (ii) the finite determinant comparison with \(\mathcal C_{S,\gamma}^{\bullet}\); (iii) the global \(f\otimes f\) height identity with the Néron–Tate determinant.

This is a more concrete arithmetic-geometric construction than the earlier abstract “spectral metric” proposal. It does **not** yet close BSD. It leaves one coherent global comparison theorem, not a new list of local-prime tasks.

## References

- Y. Liu, *Archimedean arithmetic Siegel–Weil formula for general weights over Shimura curves*, arXiv:2605.01646v1 (3 May 2026), especially §§2, 5–7, Theorems 6.6 and 6.13: https://arxiv.org/abs/2605.01646
- S. Monroe, Version 15 (3 Dec 2026), §§16.5, 17.2–17.5, 18.2 and Theorem 18.6.
- Existing project notes:
  - bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md
  - bsd389_2026_12_08_FINAL_ARITHMETIC_COMPARISON_AUDIT.md


## 8. Correction and refinement — second-derived, not first-order, Green term

The boxed local-seesaw identity proposed in §4 is a target to test, **not an established identity**, and should not be used as if Liu's first Whittaker derivative were already Monroe's \(g_2\).

The distinction is now explicit. The ordinary weight-four higher Green kernel is
\[
Q_1^{(\infty)}(1+2u)
=\left(u+\frac12\right)g_0(u)-1,
\]
which has only logarithmic growth as \(u\to0^+\). Monroe's Green-coordinate formula instead gives
\[
g_2(u)\sim\frac16\log^3(1+u^{-1}).
\]
Thus the ordinary \(b=1\) adjoint height is only the first layer; it cannot by itself be the required second-derived archimedean term.

The exact replacement is the length-three Kummer period on
\(\mathbf P^1\setminus\{0,1,-u,\infty\}\), constructed in
bsd389_2026_12_08_KUMMER_POLYLOG_DERIVED_PERIOD.md:
\[
g_2(u)
=\frac12\left.\frac{d^2}{ds^2}
\int_0^1
\left(\frac{t(u+t)}{u(1-t)}\right)^s
\frac{dt}{u+t}\right|_{s=0}
-\zeta(2)g_0(u).
\]
The remaining comparison is the lift of this second jet to the adjoint graph-cycle motive and its finite determinant complexes. Liu's theorem supplies the canonical first-order adjoint Green height; Brown–Fonseca's biextension framework supplies the motivic first layer; neither alone supplies this second-derived extension.
