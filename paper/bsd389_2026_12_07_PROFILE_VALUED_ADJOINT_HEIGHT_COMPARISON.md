# Profile-valued adjoint pairing: exact local data and the single global comparison

Date: 2026-12-07  
Curve: E = 389a1, conductor N = 389  
Heegner field: K = Q(sqrt(-11))

## 1. Scope

This note isolates the remaining archimedean/arithmetic comparison. It does not claim BSD is proved. The point is to separate what is already exact locally from the genuinely global statement still missing.

The split modular source carrying the newform f_E remains X_0(389). Quaternionic coherent neighbors are used only for the local CM-pair realizations; there is no transfer of f_E by a direct Jacquet–Langlands argument to a division algebra at a prime where E has good reduction.

## 2. Exact first-order calibration on X_0(389)

Sankaran–Shi–Yang, *A genus two arithmetic Siegel–Weil formula on X_0(N)*, arXiv:2206.05823, proves an arithmetic Siegel–Weil formula for every odd squarefree N > 3. Thus it applies to N = 389.

Their quadratic space is
\[
V=M_2(\mathbb Q)^{\mathrm{tr}=0},\qquad Q(x)=N\det(x),
\]
of signature (1,2). At a finite prime p they use the trace-zero subspace of the division quaternion algebra B_p as the local coherent replacement. Their local formula (Proposition 3.3) identifies the local intersection degree with a derivative of a local Whittaker function:
\[
\deg Z(y)\,\log p
=
2c_p\left(\frac{\gamma_p(V_p^{\mathrm{ra}})}{\gamma_p(V)}\right)^2
\frac{W'_{T,p}(e,0,\Phi^L_p)}
     {W_{NT,p}(e,0,\Phi_p^{\mathrm{ra}})}.
\]
Here c_p = 1/(p-1) if p does not divide N, and c_p = (p+1)/(p-1) if p divides N.

This is an exact local arithmetic Siegel–Weil comparison for the first derivative. It calibrates the Gross-length/Whittaker dictionary on the very modular curve in question. It is not a third-order height formula.

Reference: https://arxiv.org/abs/2206.05823 (published in Transactions of the AMS, DOI 10.1090/tran/8843).

## 3. Why scalar local densities cannot be the whole local input

The v15 analysis of Monroe shows that the ternary Siegel series of two CM divisors does not retain all their relative-position data. For two unramified CM fields, its Gross–Keating invariants have the form
\[
(0,2m,2M+2k+1),
\]
so the scalar series sees m and M+k, but not the separate split between the two conductors and their relative Bruhat–Tits position k.

The missing datum is the centered two-parameter intersection profile. In a deformation ring R = W[[x]], for a divisor Z(gamma) with equation g_gamma, retain the whole function
\[
\mathcal H_\gamma(n,d)
=
\operatorname{length}_R R/(g_\gamma,p^n,x^d),
\]
or its residual profile after subtracting the sum of the individual branch contributions. This profile is a function on the sector lattice, not a single Gross–Keating length. Centering the coordinate at a CM point makes the relative position of the second CM field visible as a Newton slope.

Consequently, the local object to glue globally must be profile-valued. The scalar Whittaker/Siegel-series coefficient is a pushforward or moment of this richer datum, not a substitute for it.

Reference: Monroe v15, §§13.2–14.3, https://doi.org/10.5281/ZENODO.24812054.

## 4. Exact finite-prime derivative identities

For an inert prime q with v_q(n) = 2m_q - 1, the odd local factor is
\[
\sigma_q(s)=\sum_{j=0}^{2m_q-1}(-1)^j
q^{(2m_q-1-2j)s}.
\]
Direct differentiation gives
\[
\sigma'_q(0)=2m_q\log q=\ell_q,
\qquad
\sigma'''_q(0)
=2m_q(4m_q^2-3)(\log q)^3
=\ell_q\kappa_q,
\]
where \(\kappa_q=(4m_q^2-3)\log^2q\).

If three distinct local factors vanish simply, then the Leibniz rule gives the exact identity
\[
\left.\frac{d^3}{ds^3}
\prod_{q\in S}\sigma_q(s)\right|_{s=0}
=6\prod_{q\in S}\ell_q,
\qquad |S|=3.
\]
Thus the three-prime term is not a guessed correction: it is exactly the mixed third derivative of three simple local zeros. Monroe's Theorem 18.4 realizes the corresponding definite pairs in an Eichler order of the quaternion algebra ramified at S and infinity. The isogeny decoration must be retained when identifying the order elements with CM-pair data.

## 5. Exact archimedean Green term

Set
\[
u=\sinh^2(d/2),\qquad
G_0= g_0(u)=\log(1+1/u),\qquad
w(G)=\frac1{e^G-1}.
\]
The Green-coordinate convolution gives
\[
\Gamma(1+s)\Gamma(1-s)g(u,s)
=
\int_0^{G_0}
\left(\frac{w(G)}{w(G_0-G)}\right)^s dG.
\]
Writing
\[
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4),
\]
one obtains the exact integral definition
\[
g_2(u)
=
\frac12\int_0^{G_0}
\left[
\log\frac{w(G)}{w(G_0-G)}
\right]^2dG
-\zeta(2)G_0.
\]
It also satisfies
\[
\Delta g_2=\frac{g_0}{u},
\qquad
\Delta=\frac{d}{du}\left(u(u+1)\frac{d}{du}\right).
\]
This integral formula, rather than a fitted trilogarithm expression, is the canonical exact definition of the archimedean local term. It closes the definition of g_2; it does not by itself prove the global height comparison.

Reference: Monroe v15, Theorem 18.6 and Corollary 18.7, same DOI as above.

## 6. The adjoint determinant target

Let U = E(Q)_free, of rank two. There is a canonical integral isomorphism
\[
\Gamma^2 U\simeq\mathfrak{sl}(U)\otimes\det U.
\]
The canonical map
\[
\delta_U:(\Gamma^2U)^{\otimes2}\longrightarrow(\det U)^{\otimes2}
\]
has matrix
\[
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}
\]
in the basis \(\gamma_2(e_1),\gamma_2(e_2),e_1e_2\). Under the isomorphism with the adjoint representation, this is the invariant trace form. Applying the Néron–Tate metric to \((\det U)^{\otimes2}\) sends \((e_1\wedge e_2)^{\otimes2}\) to \(\operatorname{Reg}_{\mathbb Q}(E)\).

Therefore the exact rank-two target is the adjoint height form
\[
\mathfrak h_{\mathrm{ad}}
=
\operatorname{Reg}_{\mathbb Q}(E)\,\delta_U.
\]
This explains the dimension-three trace-zero quaternionic datum: it is the local inner-form geometry naturally associated with the rank-two adjoint representation, rather than an arbitrary ternary auxiliary space.

For M = E(K)_free = U \oplus \mathbb ZS, with S the anti-invariant rank-one generator, the standard BSD normalization is
\[
\det H_K^{\mathrm{BSD}}
=
8\operatorname{Reg}_{\mathbb Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\]
The rank-one factor is governed by classical Gross–Zagier. The new comparison is precisely the adjoint rank-two factor.

## 7. The single global statement still required

The local data now have a coherent specification:

- the real component is the exact iterated Green kernel g_2;
- the one-prime components are the Gross-length derivatives and their second-order weights;
- the three-prime components are the mixed products 6 product ell_q, carried by the definite coherent neighbors;
- the finite local pair data must retain the centered Bruhat–Tits profiles;
- the f_E projection stays on the split modular source X_0(389).

The required theorem is the existence of a canonical, L-function-independent, profile-valued derived adjoint pairing on the Heegner data whose f_E-component is exactly \(\mathfrak h_{\mathrm{ad}}\), i.e. whose value on the primitive determinant class is \(\operatorname{Reg}_{\mathbb Q}(E)\). After adjoining the rank-one Gross–Zagier factor, this becomes the Néron–Tate determinant on E(K).

Equivalently, one must prove that the third-order Heegner-pair functional defined by these local terms is the determinant pairing, not merely that its modular projection numerically agrees with the third derivative of the Rankin–Selberg kernel.

This is the arithmetic comparison asked for in Monroe's Question 17.5. It remains open. The local identities, counting formulas, coherent-neighbor moduli, and the exact integral formula for g_2 do not imply it automatically. No BSD conclusion is claimed until this global comparison is proved.


## 8. The exact Cauchy–Binet mechanism behind the factor 6

There is a sharp candidate shape for the first local jets. Let M be the rank-three Mordell–Weil lattice and suppose the first jet at q is a rank-one form
\[
H_q^{(1)}=\ell_q\,v_qv_q^{\mathsf T},
\qquad v_q\in M
\]
in the common integral orientation. If
\[
H(s)=s\sum_q H_q^{(1)}+O(s^2),
\]
then
\[
\left.\frac{d^3}{ds^3}\det H(s)\right|_{s=0}
=6\det\left(\sum_q\ell_qv_qv_q^{\mathsf T}\right).
\]
Cauchy–Binet gives
\[
\det\left(\sum_q\ell_qv_qv_q^{\mathsf T}\right)
=
\sum_{q_1<q_2<q_3}
\ell_{q_1}\ell_{q_2}\ell_{q_3}
\det(v_{q_1},v_{q_2},v_{q_3})^2.
\]
Therefore the contribution of a triple S is exactly
\[
6\prod_{q\in S}\ell_q
\]
if and only if its three local directions form a unimodular frame:
\[
|\det(v_{q_1},v_{q_2},v_{q_3})|=1.
\]

This is an exact algebraic explanation of Monroe's 3! coefficient for the three-distinct-prime stratum, conditional only on the proposed rank-one shape and the unimodularity of the local directions. It is not yet a proof that the derived specializations have this shape. The centered Bruhat–Tits profile is the candidate source of the directions v_q; the scalar Gross length \ell_q is only their weight.

For a single prime, the independent exact identity
\[
\sigma_q'''(0)=\ell_q\kappa_q
\]
identifies the local third jet. To place it inside the same determinant family, that third jet must be paired with two complementary non-vanishing directions (or equivalent background jets). The rank-one first-jet calculation above does not by itself establish this one-prime contribution. The mixed two-prime terms and the archimedean g_2 term likewise require their own compatible jets in the *same* family.

## 9. Integral projection and the 1600 criterion

The modular lattice calculation already gives the candidate denominator
\[
(e_f\otimes e_f)(L\otimes L)
=\frac1{1600}\,\mathbb Z(f\otimes f),
\]
with 1600 = 40\cdot40 from the modular-degree/congruence-lattice factors.

Hence, if the profile-valued derived adjoint class is first constructed integrally in the unprojected modular tensor lattice, its f\otimes f projection has denominator dividing 1600. If the period-normalized projected scalar is exactly \Xi_E, this would prove
\[
1600\,\Xi_E\in\mathbb Z.
\]
Combined with the already established interval
\[
0.9999230069151<\Xi_E<1.0000761857286,
\]
the integer 1600\Xi_E would lie strictly between 1599 and 1601, forcing \Xi_E=1.

The conditional point is essential: the classical projection denominator alone does not prove that the *derived* profile-valued class is integral, nor that its real realization is the stated \Xi_E. Those two compatibilities are precisely the integral/archimedean reciprocity contained in the single global comparison theorem.


## 10. Exact orientation lemma from quaternionic adjoint transport

Let B be a quaternion algebra over Q, V = B^0 its trace-zero subspace, and R an order in B. For any nonzero gamma in B, conjugation
\[
\operatorname{Ad}_{\gamma^{-1}}:V\longrightarrow V,
\qquad x\longmapsto\gamma^{-1}x\gamma
\]
preserves reduced norm and reduced trace. Hence it lies in
\[
\operatorname{SO}(V,-\operatorname{nrd});
\]
in particular its determinant on the three-dimensional rational space V is exactly 1.

For the conjugate order R_gamma = gamma^{-1}R gamma, it restricts to an integral lattice isomorphism
\[
\operatorname{Ad}_{\gamma^{-1}}:R^0\xrightarrow{\sim}R_\gamma^0.
\]
Thus the isogeny decoration in the three-prime centralizer construction transports an oriented integral basis of the trace-zero lattice to an oriented integral basis of the conjugate trace-zero lattice. This gives a canonical determinant-one transport, not merely a rational similarity.

Its precise use is conditional but sharp: if the three local profile directions at q_1,q_2,q_3 are shown to be the three components of this transported integral frame, then their determinant is a unit and the Cauchy–Binet factor above is exactly the required 6 product ell_q. The quaternionic adjoint identity proves the orientation/volume preservation; it does not yet prove that the local deformation profiles select those three directions. That selection is the remaining content of the profile-valued comparison map.


## 11. Global no-go for one fixed rank-one direction per prime

The rank-one Cauchy–Binet ansatz in §8 is useful for diagnosing the factor 6, but it cannot be the global construction if its direction v_q depends only on q and not on the triple S or the decorated pair gamma.

### 11.1 Every inert triple really occurs

Write chi = chi_{-11} and r(a) = sum_{d|a} chi(d), as in Monroe. Let q_1,q_2,q_3 be any three distinct odd primes inert in K = Q(sqrt(-11)), and put d = q_1 q_2 q_3.

Since chi(q_i) = -1 and chi(a) = (a/11) for a prime a not dividing 11,
\[
(d/11)=-1,\qquad (-389/11)=-1,
\]
so the residue class -389d modulo 11 is a nonzero square. By Dirichlet's theorem choose a prime L, different from 389, such that
\[
L\equiv -389d\pmod {11}.
\]
Then chi(L) = (L/11) = 1, so r(L) = 1 + chi(L) = 2. Set
\[
n=d,\qquad m=(L+389d)/11.
\]
This is a positive integer and 389 does not divide m. The vanishing set S(n) in Monroe §17.2 is exactly {q_1,q_2,q_3}. His definite-pair counting formula (Theorem 18.4) gives
\[
\#\{\gamma\in R_S/\{\pm1\}:
\operatorname{nrd}(\gamma)=m,\ \operatorname{index}(\gamma)=n\}
=r(L)r(1)=2.
\]
Thus every triple of distinct odd inert primes occurs with nonzero multiplicity in the definite-pair expansion. In particular, for any five such primes, all ten of their three-element subsets occur. Monroe's per-pair coefficient for each is exactly
\[
6\prod_{q\in S}\ell_q.
\]
This uses the explicit vanishing-set and coefficient formulas in §§17.2 and 18.4 of Version 15.

### 11.2 Five-vector obstruction

Suppose there were fixed integral directions v_q in one rank-three lattice such that the rank-one forms
\[
H_q^{(1)}=\ell_q v_qv_q^{\mathsf T}
\]
reproduced every per-pair triple coefficient through Cauchy–Binet. Then for every triple of distinct inert primes,
\[
\det(v_{q_1},v_{q_2},v_{q_3})^2=1.
\]
Choose five distinct odd inert primes q_1,...,q_5. The first three vectors form a unimodular basis, so a GL_3(Z) change of basis makes them e_1,e_2,e_3. The determinant conditions with each of q_1,q_2,q_3 force
\[
v_{q_4}=(\pm1,\pm1,\pm1),\qquad
v_{q_5}=(\pm1,\pm1,\pm1).
\]
But then
\[
\det(e_1,v_{q_4},v_{q_5})
=(v_{q_4})_2(v_{q_5})_3-(v_{q_4})_3(v_{q_5})_2
\in\{-2,0,2\},
\]
contradicting the required value ±1. Therefore:

\[
\boxed{\text{No fixed prime-indexed integral rank-one frame can realize all Monroe triples.}}
\]

This is a genuine global no-go for the universal q-only vector ansatz, not an obstruction to BSD itself.

### 11.3 Corrected target: a triple- and pair-dependent adjoint module

The local directions must depend on the full decorated datum (S,gamma), not on q alone. The natural carrier already present in the moduli construction is
\[
R_S^0=\{x\in R_S:\operatorname{trd}(x)=0\},
\]
the rank-three trace-zero lattice of the S-specific definite quaternion order. The ideal/isogeny gamma transports its conjugate lattices by
\[
x\longmapsto\gamma^{-1}x\gamma,
\]
an orientation-preserving reduced-norm isometry.

The required comparison is therefore not a family of fixed vectors v_q, and it cannot be a direct quadratic-space isometry from R_{S,\gamma}^0 to \Gamma^2U. At the real place, B_S is definite, so its trace-zero norm space is definite; by contrast
\[
\Gamma^2U\otimes\mathbf R
\simeq\mathfrak{sl}_2(\mathbf R)\otimes\det(U)_{\mathbf R}
\]
has the split, indefinite adjoint form. The signatures already rule out a rational isometry. This is exactly why the incoherent adjoint datum and its coherent neighbors must be retained: B_S (ramified at S and infinity) realizes the definite CM-pair fiber, while B_{S\setminus\{q\}} (ramified at the other two finite primes) realizes the q-neighbor. The global f\otimes f projection remains on the split modular source.

The corrected target is a Hecke-compatible, integral **derived relative-trace correspondence**, varying with (S,\gamma), from the isogeny-decorated groupoid built out of R_{S,\gamma}^0 and its coherent neighbors to the split f\otimes f component. It must not be interpreted as an isometry of the definite and split ternary spaces. Its regularized determinant-line output must be independent of the presentation of the same Heegner correspondence and equal the canonical generator of (\det U)^{\otimes2}, with the exact integral index dictated by the modular projector.

This is sharper than the q-only rank-one ansatz and avoids the impossible direct transfer. It is still a construction to be proved: the existence of R_S^0 and orientation-preserving conjugation do not furnish the global relative-trace correspondence. The single remaining theorem is its coherent descent through the isogeny-decorated CM-pair groupoid, with the prescribed real g_2 jet and the integral f\otimes f normalization.
