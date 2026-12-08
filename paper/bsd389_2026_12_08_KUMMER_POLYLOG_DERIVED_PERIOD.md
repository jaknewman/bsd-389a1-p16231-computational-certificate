# BSD 389a1 — 8 December 2026: exact Kummer-period model for the second derived Green term

## Purpose

This note isolates the archimedean term that actually occurs in Monroe's third-order kernel. The ordinary adjoint/weight-four Green height is only the first layer; the target \(g_2\) is a second-derived, length-three period. The distinction matters: identifying \(g_2\) with an ordinary weight-four Green function would be false.

The construction below is independent of \(L\)-values and of \(\Sha\). It gives an explicit algebraic unipotent connection whose real period is exactly \(g_2+\zeta(2)g_0\).

## 1. Exact conversion of Monroe's Green-coordinate integral

Recall
\[
G_0=\log(1+u^{-1}),\qquad w(G)=(e^G-1)^{-1},
\]
and
\[
\Gamma(1+s)\Gamma(1-s)g(u,s)
=
\int_0^{G_0}
\left(\frac{w(G)}{w(G_0-G)}\right)^s\,dG,
\]
with
\[
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4),\qquad
g_0(u)=G_0.
\]

Put
\[
a=e^{-G_0}=\frac{u}{u+1},\qquad x=e^{-G},\qquad
t=\frac{x-a}{1-a}.
\]
Then
\[
x=\frac{u+t}{u+1},\qquad
w(G)=\frac{u+t}{1-t},\qquad
w(G_0-G)=\frac{u}{t},\qquad
dG=-\frac{dt}{u+t}.
\]
The endpoints \(G=0,G_0\) correspond to \(t=1,0\). Hence the identity becomes
\[
\boxed{\quad
\Pi_u(s):=
\int_0^1
\left(\frac{t(u+t)}{u(1-t)}\right)^s
\frac{dt}{u+t}
=
\Gamma(1+s)\Gamma(1-s)g(u,s).
\quad}
\]
Define
\[
r_u(t)=\frac{t(u+t)}{u(1-t)},\qquad
\eta_u=\frac{dt}{u+t}.
\]
Then
\[
\Pi_u(s)=\int_0^1r_u(t)^s\eta_u.
\]

The involution
\[
t\longmapsto t^\ast=\frac{u(1-t)}{u+t}
\]
reverses the interval, preserves the measure \(\eta_u\) with orientation reversal, and sends \(r_u\) to \(r_u^{-1}\). Consequently \(\Pi_u(s)\) is even and \(\Pi'_u(0)=0\).

Since
\[
\Gamma(1+s)\Gamma(1-s)
=\frac{\pi s}{\sin(\pi s)}
=1+\zeta(2)s^2+O(s^4),
\]
we obtain the exact formula
\[
\boxed{\quad
g_2(u)=\frac12\Pi_u''(0)-\zeta(2)\Pi_u(0)
=
\frac12\int_0^1\log^2(r_u(t))\,\frac{dt}{u+t}
-\zeta(2)\log(1+u^{-1}).
\quad}
\]
This is the desired archimedean period identity, not a numerical approximation.

## 2. The algebraic object behind the period

Let
\[
U_u=\mathbf P^1_{\mathbf Q}\setminus\{0,1,-u,\infty\}.
\]
The divisor of the rational function \(r_u\) is
\[
\operatorname{div}(r_u)=[0]+[-u]-[1]-[\infty],
\]
and
\[
\omega_u=d\log r_u
=\frac{dt}{t}+\frac{dt}{t+u}+\frac{dt}{1-t},
\qquad
\eta_u=d\log(t+u).
\]
Thus \(U_u\) is the four-punctured projective line with rational cross-ratio \(-u\), and both differential forms are defined over \(\mathbf Q\).

For formal \(s\), consider the rank-one Kummer connection
\[
\mathcal L_{u,s}
=
\bigl(\mathcal O_{U_u}[[s]],\ \nabla_s=d-s\,\omega_u\bigr).
\]
Its horizontal section is \(r_u^s\). Its second jet at \(s=0\) is the length-three unipotent connection
\[
\mathcal U_u^{(2)}
=
\left(\mathcal O_{U_u}^{\oplus3},
d-N\omega_u\right),
\qquad
N=
\begin{pmatrix}
0&1&0\\
0&0&1\\
0&0&0
\end{pmatrix}.
\]
Indeed,
\[
e^{N\log r_u}e_3
=
e_3+(\log r_u)e_2+\frac12(\log r_u)^2e_1.
\]
Pairing this horizontal section with \(e_1^\vee\) and integrating against \(\eta_u\) gives exactly \(\frac12\Pi_u''(0)\).

Therefore the non-gamma part of \(g_2\) is the period of a canonical length-three unipotent Kummer object on \(U_u\). The correction \(-\zeta(2)g_0\) is the quadratic term of the universal archimedean factor \((\Gamma(1+s)\Gamma(1-s))^{-1}\); it must be retained as the Gamma-class correction in the determinant metric.

The endpoints \(0,1\) are interpreted with the standard positive-real tangential basepoints. This makes the relative period and its unipotent regularization canonical.

### Adjoint representation and the integral factor \(2\)

The three-dimensional unipotent jet is the rational adjoint representation of a rank-two Kummer extension. If \(L\) is the underlying rank-two object, then
\[
\operatorname{Ad}(L)\simeq
\operatorname{Sym}^2(L)\otimes(\det L)^{-1}.
\]
In the ordinary symmetric-square basis \(e_0^2,e_0e_1,e_1^2\), the raising nilpotent has matrix
\[
N_{\rm Sym^2}=
\begin{pmatrix}
0&1&0\\
0&0&2\\
0&0&0
\end{pmatrix},
\]
whereas the second-jet period basis has
\[
N_{\rm jet}=
\begin{pmatrix}
0&1&0\\
0&0&1\\
0&0&0
\end{pmatrix}.
\]
They are conjugate over \(\mathbf Q\), but the diagonal conjugation uses a factor \(2\); it is not unimodular for the naive symmetric-square lattice. Thus the rational representation is exactly adjoint, while the integral identification requires the divided-power lattice and an explicit index-\(2\) audit. On determinant lines this changes the lattice covolume by a factor \(2\); the determinant of a bilinear form changes by \(2^2\).

This factor must be compared with the integral relative-trace defect and with the \(40^2=1600\) modular projection. It must not be silently absorbed into either normalization. The divided-power convention is the one compatible with the target \(\Gamma^2U\) and its form \(\delta_U\).

In the basis of \(\Gamma^2L\), the form \(\delta\) has determinant \(2\); in the index-\(2\) jet lattice \(J^2\), its Gram determinant is \(8\). But the relative-trace map determinant simultaneously changes from \(1/121\) to \(1/242\) (the Smith-form calculation is in §7 of bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md). Hence the pulled-back determinant is unchanged:
\[
2(1/121)^2=8(1/242)^2.
\]
The index \(2\) is essential for integral monodromy, but it does **not** automatically multiply the final rank-three determinant by \(4\). The modular projection denominator remains \(1600\) at this stage; what is still unproved is the integrality statement \(1600\,\Xi_E\in\mathbf Z\). The existing interval would then force \(1600\,\Xi_E=1600\), hence \(\Xi_E=1\).



### Picard–Fuchs equation and the derived inhomogeneous equation

The same period is the Euler integral for
\[
g(u,s)=\frac1u\,{}_2F_1(1+s,1-s;2;-u^{-1}).
\]
It satisfies the exact Fuchsian equation
\[
\boxed{\quad
\Delta g(u,s)=\frac{s^2}{u}g(u,s),
\qquad
\Delta=\frac{d}{du}\left(u(u+1)\frac{d}{du}\right).
\quad}
\]
Expanding \(g=g_0+s^2g_2+\cdots\) gives
\[
\Delta g_0=0,\qquad
\boxed{\Delta g_2=\frac{g_0}{u}.}
\]
Thus Monroe's inhomogeneous equation is not an independent coincidence: it is the second-jet equation of the algebraic hypergeometric/Kummer family. The singular points \(u=0,-1,\infty\) are exactly the collision divisors of the four-punctured line.

This gives the precise object to pull back along the pair groupoid: the relative de Rham/Betti cohomology of \((U_u,\mathcal L_{u,s})\), together with its second-jet unipotent extension. The period \(\Pi_u(s)\) is its specified relative matrix coefficient.


## 3. Why the ordinary adjoint Green height is not yet \(g_2\)

For \(u\to0^+\), \(G_0\to+\infty\), and the integral above gives
\[
g_2(u)=\frac{G_0^3}{6}+O(G_0^2).
\]
By contrast, the ordinary weight-four higher Green kernel is
\[
Q_1^{(\infty)}(1+2u)
=
\left(u+\frac12\right)G_0-1
=O(G_0).
\]
So an ordinary weight-four Green function, even after adding a multiple of \(g_0\), cannot equal \(g_2\). The cubic-log singularity proves that a second-derived extension is required.

This refines the role of the existing adjoint Green construction:

- Liu's \(m=3,\lambda=(1,0,-1)\) theorem gives a canonical **first-order** adjoint-valued Green height and its Whittaker realization.
- Brown–Fonseca construct a mixed modular biextension whose full \(3\times3\) matrix of single-valued periods is the weight-two coefficient-system Green object. They explicitly note that tensor-product \(L\)-values require the full matrix, not only its central scalar entry.
- The present \(g_2\) is the next, length-three Kummer jet. It must be obtained by a derived/iterated construction from the adjoint biextension, not by identifying it with the first-order height.

This is the precise correction to the direct local-seesaw proposal in the earlier adjoint-Green note.

## 4. Finite local realization and the existing Gross data

For a finite place \(q\), the natural local family is the normalized Kummer zeta integral
\[
\Pi_{u,q}(s;\Phi_{S,\gamma,q})
=
\int_{\mathbf Q_q}
\Phi_{S,\gamma,q}(t)\,
|r_u(t)|_q^s\,\eta_u(t),
\]
where the scalar test function \(\Phi_{S,\gamma,q}(t)\) must be the pullback of the adjoint lattice test function \(\varphi_{S,\gamma,q}\) under the relative-trace orbit coordinate \(t\mapsto x_{u,\gamma,q}(t)\). The adjoint lattice test function is defined below; constructing this orbit coordinate and verifying the Whittaker measure is part of the remaining comparison. The local integral is understood with the standard regularization and Haar normalization of the corresponding Whittaker model.

The first two logarithmic derivatives of its normalized version are required to recover Monroe's exact local moments:
\[
\ell_q=2m_q\log q,\qquad
\kappa_q=(4m_q^2-3)\log^2q
\quad(q\ \text{inert}),
\]
while at the ramified prime \(11\),
\[
\ell_{11}=v_{11}(n)\log 11,\qquad
\kappa_{11}=v_{11}(n)^2\log^2 11.
\]
The \(-3\) term at inert primes and its absence at \(11\) must come from the normalized local section/Gamma factor; it must not be inserted by hand.

There is a useful structural diagnostic:
\[
\kappa_q=\ell_q^2-3\log^2q
\quad(q\ \text{inert}),\qquad
\kappa_{11}=\ell_{11}^2.
\]
The inert correction is exactly \(-\dim\mathfrak{sl}_2\cdot\log^2q\). This points to the normalization of the rank-three adjoint local factor; the ramified \(11\)-factor has a different normalization. It is a testable explanation of the \(-3\), not yet a proof of the local moment identity.

In fact the two local moments are reproduced exactly by the candidate normalized scalar
\[
\mathcal N_q(s)=
\begin{cases}
q^{\,2m_qs-\frac32s^2},&q\ \text{inert},\\[2mm]
11^{\,v_{11}(n)s},&q=11.
\end{cases}
\]
Indeed,
\[
\mathcal N_q(s)
=1+\ell_qs+\frac{\kappa_q}{2}s^2+O(s^3)
\]
in both cases. The term \(-\frac32s^2\log^2q\) is exactly the rank-three adjoint correction; the ramified \(11\)-factor has no such term. This isolates the local normalization that the Whittaker/Weil section must produce. The identity of this candidate with the actual normalized local Whittaker factor is still to be proved.



The four punctures of \(U_u\) collide in the special fibre precisely at primes dividing the cross-ratio discriminant \(u(u+1)\). The nearby-cycle complex of the integral Kummer connection is therefore the natural place to retain the full centered Gross–Keating profile, rather than only its scalar Euler characteristic.

The exact finite comparison still required is:
\[
\det R\Psi_q(\mathcal U_u^{(2)},\iota_{u,\gamma,q}^{*}\varphi_{S,\gamma,q})
\stackrel{?}{\simeq}
\det\mathcal C_{S,\gamma}^{\bullet},
\]
with the already computed defect
\[
\mathfrak d_{S,\gamma}
=
\frac{(389d)^2I_\gamma}{\operatorname{nrd}(\gamma)}
\]
and with the special \(11\)-adic convention preserved. This is a determinant-level comparison to prove, not an established quasi-isomorphism.

### The zero-jet finite determinant comparison is already exact

There is one finite part that does not need to remain conjectural. Put
\[
\Lambda_K=\operatorname{Bil}_0(\mathcal O_K,\mathbf Z),\qquad
\Lambda_{S,\gamma}=\Theta^\flat_\gamma(R_S^0)\subset\Lambda_K.
\]
The already established relative-trace calculation gives
\[
[\Lambda_K:\Lambda_{S,\gamma}]
=\mathfrak d_{S,\gamma}
=\frac{(389d)^2I_\gamma}{\operatorname{nrd}(\gamma)}.
\]
For each prime \(q\), normalize Haar measure by
\(\operatorname{vol}(\Lambda_K\otimes\mathbf Z_q)=1\), and take the canonical local test function to be the characteristic function of the image lattice:
\[
\varphi_{S,\gamma,q}
=\mathbf 1_{\Lambda_{S,\gamma}\otimes\mathbf Z_q}.
\]
Then
\[
\operatorname{vol}(\varphi_{S,\gamma,q})
=q^{-v_q(\mathfrak d_{S,\gamma})},
\qquad
\operatorname{length}_{\mathbf Z_q}
H^1(\mathcal C_{S,\gamma}^{\bullet})=v_q(\mathfrak d_{S,\gamma}).
\]
Thus the **zero-jet lattice-volume normalization** agrees exactly with the determinant norm of the relative-trace complex. This closes the three-dimensional lattice/volume comparison, not yet the pushforward of this adjoint test function to the one-variable Kummer integral. The ramified prime \(11\) remains inside \(\mathcal O_K\) and is not discarded.

What remains at finite \(q\) is the relative-trace orbit map into the Kummer coordinate, followed by the higher-jet statement: prove that the first and second logarithmic derivatives of the normalized local Kummer zeta integral give \(\ell_q,\kappa_q\), and that its full nearby-cycle profile is the centered Gross–Keating profile. The determinant/volume term itself is closed.


A recent independent template is Bordignon–Hassan, *p-adic higher Green functions and heights on Shimura curves* (3 Dec 2026): their Theorem C computes local \(p\)-adic heights of weight-four Heegner cycles by \(p\)-adic higher Green functions. Their stated setup assumes two CM fields with coprime discriminants, whereas our pair uses two embeddings of the same \(K=\mathbf Q(\sqrt{-11})\); their theorem is therefore a template, not a direct application. The same-field derived extension is exactly what is needed here.

## 5. Gluing to the pair-dependent adjoint correspondence

For each decorated pair \((S,\gamma)\), the relative-trace construction supplies the rational adjoint correspondence
\[
\Phi_\gamma:B_S^0\xrightarrow{\sim}\mathfrak{sl}(K)
\]
and its exact integral defect. The pair determines the rational cross-ratio parameter \(u=u(S,\gamma)>0\), equivalently the hyperbolic separation of its two CM points.

The proposed derived class is the pullback of the universal length-three Kummer object \(\mathcal U^{(2)}\) on the four-punctured line along this pair parameter, coupled to the adjoint graph-cycle motive on
\[
\mathscr A=\mathscr E\times_{X_0(389)}\mathscr E.
\]
The Hecke sum is taken on the split modular source; the definite quaternionic pair groupoid supplies the integral pair labels and local test functions. No direct Jacquet–Langlands transfer of \(f\) to a division algebra is used.

The archimedean regulator of each coefficient is now exactly known: it is \(g_2(u)+\zeta(2)g_0(u)\), followed by the universal Gamma correction. The finite realizations are specified by the same Kummer connection and the relative-trace test functions.

### Representation-theoretic identification

For a rank-two object \(L\), the canonical identity
\[
\operatorname{End}^0(L)
\simeq \operatorname{Sym}^2(L)\otimes(\det L)^{-1}
\]
identifies the adjoint representation with the symmetric-square representation. The pair-dependent relative-trace map already constructed in the project,
\[
\Phi_\gamma:B_S^0\xrightarrow{\sim}\mathfrak{sl}(K)
=\operatorname{End}^0(K),
\]
is therefore the correct rational carrier for the adjoint Kummer jet.

### Cross-ratio and coherent-neighbour orbit model

For the two CM points \(z,w\) attached to the pair, the four points
\(z,\bar z,w,\bar w\) have cross-ratio
\[
C(z,w)=
\frac{(z-w)(\bar z-\bar w)}
     {(z-\bar z)(w-\bar w)}
=-\frac{|z-w|^2}{4\,\operatorname{Im}(z)\operatorname{Im}(w)}
=-\sinh^2\!\left(\frac{d(z,w)}2\right)
=-u.
\]
Thus the parameter of the four-punctured Kummer line is exactly the relative-position invariant of the CM pair, not an extra choice.

Over a splitting field, normalize the four eigenlines of the two CM embeddings to
\(0,1,-u,\infty\). The standard nilpotent conic in the split adjoint space is parametrized by
\[
n(t)=
\begin{pmatrix}t&-t^2\\1&-t\end{pmatrix},
\qquad \operatorname{tr}(n(t))=\det(n(t))=0.
\]
The Kummer function \(r_u(t)\) is the rational function with divisor
\([0]+[-u]-[1]-[\infty]\). Complex conjugation can be represented, with the corresponding ordering of the four eigenlines, by
\[
t\longmapsto\frac{u(1-t)}{u+t};
\]
this sends \(r_u\) to \(r_u^{-1}\) and reverses \(\eta_u\). It explains the evenness of \(\Pi_u(s)\) and gives the descent datum for the real period.

For the finite places, the intended local model uses the coherent neighbours of the incoherent adjoint ternary datum: the incoherent real member is split and supplies the archimedean conic; at a prime \(q_i\in S\), the coherent neighbour \(B_S(q_i)\) is split at \(q_i\) and supplies the local conic. The definite member \(B_S(\infty)\) remains the moduli carrier for the triple-pair count. This avoids asserting a global quaternion algebra or a direct Jacquet–Langlands transfer of \(f\).

The remaining local construction is now sharply specified: transport the isogeny-decorated pair lattice through the coherent-neighbour correspondence to the split conic, then pull it back along \(n(t)\). In symbols, one needs the local relative-trace map
\[
\Phi_{\gamma,q}^{\rm neigh}:B_S(q)^0\longrightarrow\mathfrak{sl}_2(\mathbf Q_q)
\]
compatible with the global \(\Phi_\gamma\) and the isogeny decoration. Its pullback of the characteristic function of \(\Lambda_{S,\gamma}\) is the scalar test function \(\Phi_{S,\gamma,q}(t)\) in the local Kummer integral. The cross-ratio coordinate and the target conic are explicit; the compatibility of this local map with the integral lattice and Haar measure is the remaining proof.
 The Kummer 2-jet is not an unrelated scalar gadget: it is the unipotent adjoint/symmetric-square representation of the rank-two Kummer extension, in a basis adapted to its filtration.

The integral comparison is subtler than the rational representation identity. In a filtration basis \(e_0,e_1\), the jet lattice can be written (up to reversing the filtration) as
\[
J^2=\mathbf Z e_0^2\oplus\mathbf Z(e_0e_1)\oplus
\mathbf Z(e_1^2/2),
\]
whereas
\[
\Gamma^2L
=\mathbf Z(e_0^2/2)\oplus\mathbf Z(e_0e_1)\oplus
\mathbf Z(e_1^2/2).
\]
Thus \(J^2\subset\Gamma^2L\) has index \(2\). Equivalently, the jet basis and the ordinary symmetric-square basis are conjugate by a diagonal matrix of determinant \(1/2\). The divided-power lattice must be used to compare with \(\Gamma^2U\), and the index \(2\) must be combined with the exact relative-trace defect \(\mathfrak d_{S,\gamma}\) before making any claim about the final modular denominator.

At finite \(q\), the lattice \(\Lambda_{S,\gamma}\) gives the canonical adjoint Schwartz function. Its zero-jet volume is already exactly the determinant norm of \(\mathcal C_{S,\gamma}^{\bullet}\). The remaining map is the pullback of this three-dimensional adjoint test function to the one-dimensional Kummer orbit coordinate; its higher logarithmic moments must then give the Gross coefficients. This is the precise local arithmetic Siegel–Weil comparison.


## 6. The corrected global theorem: derived adjoint–Kummer reciprocity

The Kummer connection is not the whole modular biextension. The type-correct target is the second-derived adjoint object
\[
\mathscr B^{[2]}_{\rm ad}
\]
together with a Hecke-equivariant comparison
\[
\boxed{\quad
\kappa^{[2]}:
\mathbb V_{\rm ad}\otimes c^*\mathcal U^{(2)}
\longrightarrow
\mathscr B^{[2]}_{\rm ad},
\quad}
\]
where
\[
\mathbb V_{\rm ad}
=\operatorname{End}_{\operatorname{tr}=0}(\mathbb H)
\simeq \operatorname{Sym}^2(\mathbb H)\otimes(\det\mathbb H)^{-1},
\qquad \mathbb H=R^1\pi_*\mathbf Q,
\]
and \(c:\mathscr P_{\rm CM}\to\mathcal M_{0,4}\) is the cross-ratio map \(c(S,\gamma)=-u(S,\gamma)\). The relative-trace map \(\Phi_\gamma\) identifies the adjoint coefficient fibre with \(\mathfrak{sl}(K)\); it is not the base pullback. The Tate twists and divided-power lattice are fixed by the Betti/de Rham comparison.

The morphism must have three compatible realizations:

1. **At infinity:** its contracted single-valued period is \(g_2(u)+\zeta(2)g_0(u)\), with the Gamma-class correction giving \(g_2(u)\).
2. **At finite \(q\):** its nearby-cycle determinant is \(\mathcal C_{S,\gamma}^{\bullet}\); the zero-jet lattice volume is already exact, while the first two normalized Whittaker/Kummer jets must give \(\ell_q,\kappa_q\).
3. **Globally:** the Hecke-equivariant sum over the isogeny-decorated pair groupoid, projected on the split modular source to \(f\otimes f\), has arithmetic height \(\lambda_{\rm NT,U}\circ\delta_U\).

This is a proposed morphism, not a constructed one. Its existence, integral descent, and height identity are precisely the remaining theorem. Section 8 explains why the adjoint coefficient cannot be omitted.

## 7. The global identity that would finish the BSD comparison

The single global theorem to establish is the Hecke-equivariant arithmetic comparison for the resulting derived class:
\[
\boxed{\quad
\widehat{\deg}\bigl(\widehat{\mathfrak Z}^{(2)}_{E,K}\bigr)
=
\operatorname{Reg}_{\mathbf Q}(E),
\quad}
\]
or, equivalently, after the \(f\otimes f\) projection,
\[
h_{\rm ad,\,f\otimes f}
=
\lambda_{\rm NT,U}\circ\delta_U
\quad\text{on }(\Gamma^2U)^{\otimes2}.
\]
This theorem must follow from the Kummer connection, the integral graph-cycle model, the finite nearby-cycle comparison, and the common Gamma normalization. It cannot be imposed as the definition of the height.

If this comparison and Monroe's analytic identity are proved, the rank-two determinant is the Néron–Tate regulator; the rank-one Gross–Zagier factor for \(E^{-11}\) supplies \(8\widehat h_{E^{-11}}(Q_D)\). Only then can the existing interval for \(\Xi_E\) be combined with a proved integral normalization. The modular denominator \(40^2=1600\) alone still does not establish \(1600\Xi_E\in\mathbf Z\).

## Status

**Proved exactly in this note:** the change of variables from Monroe's Green-coordinate formula to the four-punctured Kummer period; the rank-three unipotent connection whose second-jet period is \(\frac12\Pi_u''(0)\); and the Gamma correction giving \(g_2\).

**Geometric framework available:** the adjoint graph-cycle model, Liu's first-order adjoint Green height, and Brown–Fonseca's motivic biextension framework.

**Not yet proved:** the lift of the length-three Kummer jet to the global adjoint graph-cycle motive; the finite nearby-cycle/determinant comparison with \(\mathcal C_{S,\gamma}^{\bullet}\); and the global \(f\otimes f\) height identity with the Néron–Tate determinant.

This is the concrete derived class to pursue. It advances the construction independently of \(\Sha\), but it does not yet prove the global BSD equality.

## References

- S. Monroe, Version 15 (3 Dec 2026), §§16.5 and 18.6: Green-coordinate identity and the \(g_2\) moment.
- Y. Liu, *Archimedean arithmetic Siegel–Weil formula for general weights over Shimura curves*, arXiv:2605.01646v1, Theorem 6.6.
- F. Brown and T. J. Fonseca, *Single-valued periods of meromorphic modular forms and a motivic interpretation of the Gross–Zagier conjecture*, arXiv:2508.04844v2, Theorems 1.1–1.5 and Appendix C.
- P. Bordignon and H. Hassan, *p-adic higher Green functions and heights on Shimura curves*, arXiv:2612.06009 (3 Dec 2026), Theorems B and C.


## 8. Type audit: the Kummer jet is a coefficient period, not the whole modular biextension

A necessary correction to §6 follows from the actual motivic object in Brown–Fonseca.

For the rank-three coefficient \(k=2\), their relative modular object is
\[
M_{z,w}^{(2)}
=
H^1_{\rm cusp}\bigl(\mathcal Y_\Gamma\setminus\{w\},\{z\};
\operatorname{Sym}^2 R^1\pi_*\mathbf Q\bigr),
\]
and (for non-elliptic \(z,w\)) it has the exact sequence
\[
0\longrightarrow \operatorname{Sym}^2H^1(E_z)
\longrightarrow M_{z,w}^{(2)}
\longrightarrow \operatorname{Sym}^2H^1(E_w)(-1)
\longrightarrow0.
\]
It therefore has rank \(6\), with rank-three graded pieces. The Kummer jet
\(\mathcal U_u^{(2)}\) constructed above has rank \(3\) and lives on the four-punctured line \(U_u\). They cannot be identified as entire objects. Moreover, \(\Phi_\gamma\) is a linear map of coefficient fibres; it is not a morphism of base spaces and cannot itself be the pullback map for a connection.

The correct geometric pullback is along the cross-ratio map
\[
c:\mathscr P_{\rm CM}\longrightarrow\mathcal M_{0,4},
\qquad
c(S,\gamma)=-u(S,\gamma),
\]
where \(\mathscr P_{\rm CM}\) is the isogeny-decorated CM-pair groupoid. The relative-trace map \(\Phi_\gamma\) acts separately on the adjoint coefficient fibre.

Set
\[
\mathbb V_{\rm ad}
=\operatorname{End}_{\operatorname{tr}=0}(\mathbb H)
\simeq \operatorname{Sym}^2(\mathbb H)\otimes(\det\mathbb H)^{-1},
\qquad \mathbb H=R^1\pi_*\mathbf Q.
\]
The well-typed candidate for the second-derived coefficient is therefore
\[
\mathbb V_{\rm ad}\otimes c^*\mathcal U^{(2)}
\]
(with the Tate twists fixed by the chosen Betti/de Rham convention), not \(\mathcal U^{(2)}\) alone. The trace pairing on \(\mathbb V_{\rm ad}\) contracts the coefficient factor; \(\Phi_\gamma\) identifies its pairwise rational fibre with \(\mathfrak{sl}(K)\). The Kummer factor supplies the three-step unipotent filtration and the scalar second-jet period.

The corrected global assertion is a Hecke-equivariant morphism, or an isomorphism onto the relevant projected summand,
\[
\boxed{\quad
\kappa^{[2]}:
\mathbb V_{\rm ad}\otimes c^*\mathcal U^{(2)}
\longrightarrow
\mathscr B^{[2]}_{\rm ad}
\quad}
\]
in the appropriate category of integral derived realizations. Here \(\mathscr B^{[2]}_{\rm ad}\) must be constructed as the second-derived adjoint modular biextension; it is not defined by this displayed formula. The morphism must preserve the divided-power lattice, the relative-trace defect, the finite nearby cycles, and the archimedean single-valued period.

This correction also explains why the ordinary Brown–Fonseca matrix Green function is insufficient. Their \(k=2\) central entry is the ordinary weight-four Green kernel \(Q_1^{(\infty)}\), with only logarithmic growth. Monroe's \(g_2\) has cubic-log growth
\[
g_2(u)\sim \frac16\log^3(1+u^{-1})\qquad(u\to0^+).
\]
Thus the new object must be a genuine second-derived extension of the adjoint coefficient, not the existing first biextension or its ordinary weight-four Green entry.

**Status of this correction:** the rank, base, and coefficient types are now consistent. The Kummer period, the cross-ratio map, and the rational adjoint fibre map are explicit. The derived morphism \(\kappa^{[2]}\), its integral descent, and its global height identity remain to be constructed and proved. This replaces the over-strong direct-isomorphism wording in §6; it does not claim BSD is closed.



## 9. Integral monodromy audit: the divided-power lattice is mandatory

The de Rham jet connection is
\[
\nabla_{\rm jet}=d-N_{\rm jet}\omega_u,\qquad
N_{\rm jet}=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}.
\]
A small loop around a simple zero of \(r_u\) has de Rham monodromy
\[
\exp(2\pi iN_{\rm jet}).
\]
After the usual Tate normalization of the Betti basis, the corresponding rational unipotent matrix is
\[
\exp(N_{\rm jet})
=
\begin{pmatrix}
1&1&1/2\\
0&1&1\\
0&0&1
\end{pmatrix}.
\]
**This does not preserve the naive lattice \(\mathbf Z^3\).** Thus the length-three jet basis is a rational de Rham basis, not by itself the required integral Betti lattice.

The integral adjoint/divided-power lattice has nilpotent
\[
N_{\rm ad}=
\begin{pmatrix}
0&2&0\\
0&0&1\\
0&0&0
\end{pmatrix},
\qquad
\exp(N_{\rm ad})=
\begin{pmatrix}
1&2&1\\
0&1&1\\
0&0&1
\end{pmatrix}\in\operatorname{GL}_3(\mathbf Z).
\]
If \(f_0,f_1,f_2\) is its basis, then the jet basis is
\[
e_0=2f_0,\qquad e_1=f_1,\qquad e_2=f_2.
\]
Indeed \(N_{\rm ad}e_1=e_0\) and \(N_{\rm ad}e_2=e_1\), so the connection matrix in the \(e\)-basis is \(N_{\rm jet}\). The jet lattice
\[
J^2=\mathbf Z(2f_0)\oplus\mathbf Zf_1\oplus\mathbf Zf_2
\]
is an index-\(2\) sublattice of the stable adjoint lattice
\[
\Gamma^2L=\mathbf Zf_0\oplus\mathbf Zf_1\oplus\mathbf Zf_2.
\]
The top-right period coefficient is still \(\frac12\log^2r_u\), because \(e_0=2f_0\). The factor \(2\) is therefore not optional: it is exactly the lattice correction needed to make the unipotent monodromy integral.

The correctly constructed integral coefficient connection is consequently
\[
\boxed{\quad
\nabla_{\rm ad-K}
=
\nabla_{\rm ad}\otimes I_3-I_3\otimes N_{\rm ad}\,\omega_u
\quad}
\]
on the rank-nine lattice
\[
\mathbb L_{{\rm ad},\mathbf Z}\otimes\Gamma^2L.
\]
It is flat, since \(\nabla_{\rm ad}\) is flat, \(d\omega_u=0\), and the tensor factors commute. Its monodromy around the four punctures is given by \(\exp(\pm N_{\rm ad})\), hence is integral. In the rational jet basis this same connection is \(d-N_{\rm jet}\omega_u\), and its period is precisely the Kummer second-jet period already computed.

This closes the **local integral monodromy/lattice issue**: the stable lattice is the adjoint divided-power lattice, and the naive jet lattice has index \(2\). It does not yet construct the global Hecke-equivariant morphism from the modular relative-cohomology object to this rank-nine connection, nor prove the arithmetic height identity.



## 10. Closed polylogarithmic form of the archimedean coefficient

The inhomogeneous equation from §1 can be solved completely. Set
\[
x=\frac1{1+u}\in(0,1),\qquad
G_0=-\log(1-x)=\log(1+u^{-1}).
\]
Since \(d/du=-x^2d/dx\), the differential operator becomes
\[
\Delta=x^2\frac d{dx}\left((1-x)\frac d{dx}\right).
\]
The equation \(\Delta g_2=g_0/u\), with \(g_0=-\log(1-x)\), is therefore
\[
\frac d{dx}\bigl((1-x)g_2'(x)\bigr)
=
-\frac{\log(1-x)}{x(1-x)}.
\]
The period integral in §1 gives \(g_2(x)=O(x^2)\) as \(x\to0\), so both integration constants are fixed by \(g_2(0)=g_2'(0)=0\). Integrating once,
\[
(1-x)g_2'(x)
=
\operatorname{Li}_2(x)+\frac12\log^2(1-x).
\]
Integrating again and using integration by parts,
\[
\begin{aligned}
g_2(x)
&=\int_0^x
\frac{\operatorname{Li}_2(t)+\frac12\log^2(1-t)}{1-t}\,dt\\
&=-\operatorname{Li}_2(x)\log(1-x)
-\int_0^x\frac{\log^2(1-t)}t\,dt
-\frac16\log^3(1-x).
\end{aligned}
\]
With the standard multiple-polylogarithm convention
\[
\operatorname{Li}_{2,1}(x)
=\frac12\int_0^x\frac{\log^2(1-t)}t\,dt,
\]
this gives the closed identity
\[
\boxed{\quad
g_2(u)
=
\frac16G_0^3+G_0\operatorname{Li}_2(x)
-2\operatorname{Li}_{2,1}(x),
\qquad x=(1+u)^{-1}.
\quad}
\]
Equivalently,
\[
\operatorname{Li}_{2,1}(x)
=
\int_{0<t_1<t_2<t_3<x}
\frac{dt_1}{1-t_1}\,
\frac{dt_2}{1-t_2}\,
\frac{dt_3}{t_3}.
\]
Thus the archimedean coefficient is an explicit weight-three iterated-integral period on \(\mathbf P^1\setminus\{0,1,\infty\}\). Its motivic lift is the corresponding iterated-integral word, together with the displayed products of lower-weight logarithmic and dilogarithmic periods. This identifies the local mixed-Tate period independently of the global \(L\)-function.

The endpoint asymptotic follows immediately from
\(\operatorname{Li}_2(1)=\zeta(2)\) and
\(\operatorname{Li}_{2,1}(1)=\zeta(2,1)=\zeta(3)\):
\[
g_2(u)
=
\frac16G_0^3+\zeta(2)G_0-2\zeta(3)+o(1)
\qquad(u\to0^+).
\]
At the opposite endpoint \(x\to0\), the formula gives \(g_2(u)=O(x^2)\), confirming the boundary condition used above.

Using the standard identities
\[
\operatorname{Li}_{2,1}(x)
=
\zeta(3)+\frac12\log^2(1-x)\log x
+\log(1-x)\operatorname{Li}_2(1-x)
-\operatorname{Li}_3(1-x)
\]
and
\[
\operatorname{Li}_2(x)+\operatorname{Li}_2(1-x)
=
\zeta(2)-\log x\log(1-x),
\]
the same expression reduces to classical polylogarithms only. With
\[
y=1-x=\frac{u}{1+u},\qquad G_0=-\log y,
\]
we get the particularly useful formula
\[
\boxed{\quad
g_2(u)
=
\frac16G_0^3+\zeta(2)G_0
+G_0\operatorname{Li}_2(y)
+2\operatorname{Li}_3(y)-2\zeta(3).
\quad}
\]
For rational \(u>0\), \(y\in\mathbf Q\cap(0,1)\). Hence the archimedean term is the real period of an explicit weight-three motivic-polylogarithm expression over \(\mathbf Q\), with no unevaluated integral and no appeal to an \(L\)-value. The corresponding motivic expression is obtained by replacing \(\log,\operatorname{Li}_2,\operatorname{Li}_3,\zeta(2),\zeta(3)\) by their motivic versions.



**What this closes:** the archimedean scalar coefficient has an explicit weight-three multiple-polylogarithm expression and an explicit motivic iterated-integral representative. **What it does not close:** the map from this mixed-Tate coefficient into the adjoint modular biextension, its finite integral realizations, and the global Néron–Tate determinant identity.



## 11. Rationality of the cross-ratio for the fixed CM field \(K=\mathbf Q(\sqrt{-11})\)

For two distinct CM representatives attached to the same order of discriminant \(-11\), write
\[
z=\frac{-b+\sqrt{-11}}{2a},\qquad
w=\frac{-b'+\sqrt{-11}}{2a'},
\]
where \(b^2-4ac=b'^2-4a'c'=-11\). Then
\[
\operatorname{Im}(z)=\frac{\sqrt{11}}{2a},\qquad
\operatorname{Im}(w)=\frac{\sqrt{11}}{2a'},
\]
and a direct calculation gives
\[
|z-w|^2
=
\frac{(ab'-a'b)^2+11(a-a')^2}{4a^2a'^2}.
\]
Consequently the pair parameter is
\[
\boxed{\quad
u(z,w)
=\frac{|z-w|^2}{4\operatorname{Im}(z)\operatorname{Im}(w)}
=
\frac{(ab'-a'b)^2+11(a-a')^2}{44aa'}
\in\mathbf Q_{>0}.
\quad}
\]
It is positive precisely when the two representatives are distinct. Therefore
\[
x=(1+u)^{-1}\in\mathbf Q\cap(0,1),
\qquad
y=u/(1+u)\in\mathbf Q\cap(0,1).
\]
The classical trilogarithm formula in §10 is thus evaluated at a rational argument for every pair in the same-\(K\) groupoid. The archimedean coefficient is genuinely a motivic-polylogarithm period over \(\mathbf Q\), not merely a real-analytic function of an arbitrary transcendental distance.



## 12. Exact pairwise arithmetic argument of the trilogarithm

The same-field pair parametrization in Monroe, Theorem 18.2, gives a stronger formula than rationality alone. For an indefinite pair \(\gamma\), Monroe constructs
\[
\xi_\gamma,\eta_\gamma\in\mathcal O_K,\qquad
N(\xi_\gamma)=389\,n,\qquad
N(\eta_\gamma)-N(\xi_\gamma)=11m,
\]
and proves
\[
u_\gamma=\sinh^2\!\left(\frac{d(\tau,\gamma\tau)}2\right)
=\frac{N(\xi_\gamma)}{11m}
=\frac{389n}{11m}.
\]
It follows that
\[
1+u_\gamma=\frac{N(\eta_\gamma)}{11m},
\qquad
\boxed{\quad
y_\gamma:=\frac{u_\gamma}{1+u_\gamma}
=\frac{N(\xi_\gamma)}{N(\eta_\gamma)}
=\frac{389n}{11m+389n}\in\mathbf Q\cap(0,1).
\quad}
\]
The exact classical formula from §10 is therefore
\[
g_2(u_\gamma)
=
\frac16\log^3\!\frac{N(\eta_\gamma)}{N(\xi_\gamma)}
+\zeta(2)\log\!\frac{N(\eta_\gamma)}{N(\xi_\gamma)}
+\log\!\frac{N(\eta_\gamma)}{N(\xi_\gamma)}
 \operatorname{Li}_2\!\left(\frac{N(\xi_\gamma)}{N(\eta_\gamma)}\right)
+2\operatorname{Li}_3\!\left(\frac{N(\xi_\gamma)}{N(\eta_\gamma)}\right)
-2\zeta(3).
\]

Moreover, Monroe's ideal
\[
\mathfrak a_\gamma=\xi_\gamma\mathfrak n^{-1},
\qquad N(\mathfrak n)=389,\qquad N(\mathfrak a_\gamma)=n,
\]
is the exact source of the finite local data \(\lambda(\gamma)\): Theorem 18.2 proves that the split-prime differences and inert-prime Gross lengths in \(\lambda(\gamma)\) are the even second moments of the local factors attached to \(\mathfrak a_\gamma\). Explicitly,
\[
\lambda(\gamma)=
\sum_{p\ {\rm split}}
\bigl(v_{\mathfrak p}(\mathfrak a_\gamma)-v_{\bar{\mathfrak p}}(\mathfrak a_\gamma)\bigr)^2\log^2p
+
\sum_{p\ {\rm inert}}(4m_p^2-1)\log^2p
+
v_{11}(n)^2\log^2 11,
\qquad
m_p=\frac{v_p(n)+1}{2}.
\]
 Thus the same decorated pair carries both:
- the archimedean rational argument \(y_\gamma=N(\xi_\gamma)/N(\eta_\gamma)\);
- the finite ideal \(\mathfrak a_\gamma\) and its exact local second-moment profile.

Combining the classical trilogarithm formula with Monroe's exact per-pair third-order coefficient
\[
6g_2(u_\gamma)
+3\bigl(\gamma_E^2+\zeta(2)+\lambda(\gamma)\bigr)g_0(u_\gamma),
\]
and writing \(G_\gamma=\log(N(\eta_\gamma)/N(\xi_\gamma))=-\log y_\gamma\), gives the completely explicit expression
\[
\boxed{\quad
G_\gamma^3
+6G_\gamma\operatorname{Li}_2(y_\gamma)
+12\operatorname{Li}_3(y_\gamma)-12\zeta(3)
+3\bigl(\gamma_E^2+3\zeta(2)+\lambda(\gamma)\bigr)G_\gamma.
\quad}
\]
Every quantity is now expressed through the rational norm ratio \(y_\gamma\), classical polylogarithms, and the exact ideal-theoretic quadratic profile \(\lambda(\gamma)\). No unevaluated archimedean integral remains.

The ordinary product formula for the rational number \(y_\gamma\) gives the exact first-order reciprocity
\[
g_0(u_\gamma)
=\log\frac{N(\eta_\gamma)}{N(\xi_\gamma)}
=-\log y_\gamma
=-\sum_p v_p(y_\gamma)\log p.
\]
This is a genuine pairwise archimedean/finite compatibility, with no conjectural metric inserted. The remaining higher reciprocity is the second-jet statement: show that the full local quadratic profile \(\lambda(\gamma)\), together with the definite three-prime terms, is the finite realization of the same motivic trilogarithm and that the Hecke sum of these pairwise classes induces the Néron–Tate determinant.



## 13. Exact local rank defect: indefinite versus definite neighbours

The local second moments in Monroe's two pair geometries satisfy an exact comparison. At an inert prime \(q\), put
\[
\ell_q=2m_q\log q.
\]
For the indefinite-pair ideal profile,
\[
\lambda_q=(4m_q^2-1)\log^2q
=\ell_q^2-\log^2q.
\]
For a vanishing prime in a definite triple,
\[
\kappa_q=(4m_q^2-3)\log^2q
=\ell_q^2-3\log^2q.
\]
Hence
\[
\boxed{\quad \kappa_q=\lambda_q-2\log^2q\quad(q\ {\rm inert}).\quad}
\]
At the ramified prime \(11\), the two formulas agree:
\[
\ell_{11}=v_{11}(n)\log11,\qquad
\lambda_{11}=\kappa_{11}=\ell_{11}^2.
\]

Equivalently, the normalized scalar factors
\[
\mathcal N_q^{\rm ind}(s)
=q^{\,2m_qs-\frac12s^2},
\qquad
\mathcal N_q^{\rm def}(s)
=q^{\,2m_qs-\frac32s^2}
\]
have expansions
\[
\mathcal N_q^{\rm ind}(s)
=1+\ell_qs+\frac{\lambda_q}{2}s^2+O(s^3),
\qquad
\mathcal N_q^{\rm def}(s)
=1+\ell_qs+\frac{\kappa_q}{2}s^2+O(s^3).
\]
Their ratio is exactly \(q^{-s^2}\). At \(11\), both reduce to
\(11^{v_{11}(n)s}\), with no quadratic correction.

Thus the passage from the indefinite pair to a definite three-prime neighbour changes the inert local quadratic second-moment coefficient by precisely two logarithmic directions, while the ramified factor at \(11\) is unchanged. This is an exact arithmetic identity in the existing formulas. Its interpretation as the two extra directions in the adjoint rank-three derived coefficient is structurally compelling, but identifying these scalar factors with the actual normalized local Whittaker integrals remains part of the global comparison theorem.



## 14. Two index-two defects: trace splitting and divided powers

There is a second, independent-looking occurrence of the factor \(2\) in the relative-trace construction. Let
\[
A_K=\operatorname{End}_{\mathbf Z}(\mathcal O_K),\qquad
A_K^0=\ker(\operatorname{tr}:A_K\to\mathbf Z).
\]
The trace map is surjective, but the canonical scalar line \(\mathbf Z I\) maps to \(2\mathbf Z\), since \(\operatorname{tr}(I)=2\). Hence
\[
\mathbf ZI+A_K^0\subset A_K
\]
has index \(2\). In a basis \(E_{11},E_{12},E_{21},E_{22}\), the basis
\[
I,\quad E_{11}-E_{22},\quad E_{12},\quad E_{21}
\]
has determinant of absolute value \(2\). The rational splitting
\[
T=\frac{\operatorname{tr}(T)}2I+
\left(T-\frac{\operatorname{tr}(T)}2I\right)
\]
is therefore not an integral direct-sum decomposition.

This is exactly the denominator appearing in the pair-dependent relative-trace map
\[
\Phi_\gamma(x)=T_{\gamma,x}
-\frac12\operatorname{tr}(T_{\gamma,x})I.
\]
The Kummer jet has the matching index-two defect: its rational Jordan basis is an index-two sublattice of the stable adjoint divided-power lattice (§9). They are structurally linked by the adjoint identification of the symmetric-square and trace-zero endomorphism representations, but they are two distinct lattice maps; their determinant contributions must not be identified without the comparison morphism.

The link is visible integrally. For \(L=\mathbf Z e_1\oplus\mathbf Z e_2\), write
\[
f_0=\gamma_2(e_1),\quad f_1=e_1e_2,\quad f_2=\gamma_2(e_2),
\qquad
\delta=e_1\wedge e_2.
\]
The adjoint identification can be normalized by
\[
f_0\longmapsto -E_{12}\otimes\delta,\qquad
f_1\longmapsto
\begin{pmatrix}1&0\\0&-1\end{pmatrix}\otimes\delta,\qquad
f_2\longmapsto E_{21}\otimes\delta.
\]
The raising operator acts on the divided-power basis by
\(f_1\mapsto2f_0,\ f_2\mapsto f_1\), exactly as
\(\operatorname{ad}(E_{12})\) acts on the displayed trace-zero basis. Hence this is an integral adjoint-lattice identification. The jet lattice
\[
J^2=\mathbf Z(2f_0)\oplus\mathbf Zf_1\oplus\mathbf Zf_2
\]
maps to \(\mathbf Z(2E_{12},H,E_{21})\), an index-two sublattice of the adjoint lattice. The scalar/trace splitting index and the Kummer jet index are therefore two manifestations of the same root/coroot factor \(2\), although the induced determinant maps still have to be composed explicitly.



The integral construction must therefore retain the **full endomorphism lattice \(A_K\)** until after the derived Kummer filtration and the relative-trace map have been combined. Splitting \(A_K=\mathbf ZI\oplus A_K^0\) first, or using the naive Kummer jet lattice first, loses the same parity information. For the actual rank-three map on \(\operatorname{Bil}_0\), the half-trace contribution has now been computed explicitly: in the basis \((1,\omega)\), the map \(\operatorname{Bil}_0\to\mathfrak{sl}_2\) has determinant \(-1/121\), with no extra factor \(2\); see §7 of bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md. Thus the scalar/trace index-two defect does not add another factor to \(\det\Phi_\gamma\) on this three-dimensional subspace. The Kummer divided-power index-two defect remains and must be combined with the exact \(\det\Phi_\gamma\) and Hecke projection.

This explains why the factor \(4\) on the bilinear-form determinant cannot simply be declared to be the final BSD denominator. The correct determinant line is built from the unsplit integral endomorphism lattice and the stable divided-power Kummer lattice; its comparison with \((\det U)^{\otimes2}\) is the remaining integral normalization calculation.

