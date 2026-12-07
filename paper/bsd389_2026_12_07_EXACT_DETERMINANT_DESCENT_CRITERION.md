# BSD 389a1 — 7 December 2026: the exact determinant-descent criterion

## Scope

This note isolates the algebraic content of the one remaining arithmetic comparison. It does not claim that the Heegner functional has already been constructed, and it does not identify Gross lengths with ordinary local Néron–Tate heights.

Let
\[
M=E(K)_{\mathrm{free}},\qquad K=\mathbf Q(\sqrt{-11}),\qquad \operatorname{rank}_{\mathbf Z}M=3.
\]
Write \(\det M=\bigwedge^3 M\).

## 1. The canonical divided-square determinant

The divided-power module \(\Gamma^2M\) has rank six. There is a canonical symmetric trilinear map
\[
\delta_M:(\Gamma^2M)^{\otimes3}\longrightarrow(\det M)^{\otimes2}
\]
defined on pure divided squares by
\[
\delta_M\bigl(\gamma_2(P)\otimes\gamma_2(Q)\otimes\gamma_2(R)\bigr)
=(P\wedge Q\wedge R)^{\otimes2}.
\]
The right-hand side is homogeneous of degree two in each variable, so the divided-power universal property gives the integral map. The square removes the sign under permutations of \(P,Q,R\).

For any basis \(e_1,e_2,e_3\) of \(M\),
\[
\delta_M\bigl(\gamma_2(e_1)\otimes\gamma_2(e_2)\otimes\gamma_2(e_3)\bigr)
=(e_1\wedge e_2\wedge e_3)^{\otimes2}.
\]
Thus \(\delta_M\) is surjective and primitive.

## 2. Exact factorization criterion

Let
\[
G:(\Gamma^2M)^{\otimes3}\longrightarrow R
\]
be any trilinear functional, where \(R\) is a torsion-free ring (in the application \(R=\mathbf R\)). Then the following are equivalent:

1. \(G\) factors through \(\delta_M\), i.e. there is a unique
   \(\lambda:(\det M)^{\otimes2}\to R\) with \(G=\lambda\circ\delta_M\);
2. \(G\) annihilates \(\ker\delta_M\);
3. for some unique \(c\in R\), and all \(P,Q,R_0\in M\),
   \[
   G\bigl(\gamma_2(P),\gamma_2(Q),\gamma_2(R_0)\bigr)
   =c\,\det(P,Q,R_0)^2,
   \]
   where the determinant is taken in any fixed basis of \(M\).

Proof of (1) iff (2) is the universal property of a quotient by the kernel. For (2) implies (3), identify \((\det M)^{\otimes2}\) with \(R\) using a basis. For (3) implies (1), note that pure divided squares span \(\Gamma^2M\): if \(e_i,e_j\) are basis vectors, then
\[
e_ie_j=\gamma_2(e_i+e_j)-\gamma_2(e_i)-\gamma_2(e_j).
\]
Hence pure tensors of pure divided squares span \((\Gamma^2M)^{\otimes3}\), and equality on them gives equality of the two trilinear maps.

In a basis, \(\Gamma^2M\) has six generators
\[
\gamma_2(e_1),\gamma_2(e_2),\gamma_2(e_3),e_1e_2,e_1e_3,e_2e_3.
\]
Therefore the factorization test is a finite rank-one quotient test on \(6^3=216\) basis tensors. The kernel has rank \(215\).

## 3. Multiplicity one and the relative-invariant formulation

Over \(\mathbf Q\), \(\Gamma^2M_{\mathbf Q}\simeq\operatorname{Sym}^2M_{\mathbf Q}\). For a three-dimensional vector space \(V\), the Littlewood–Richardson/Pieri rule gives
\[
\dim_{\mathbf Q}
\operatorname{Hom}_{\mathrm{GL}(V)}
\left((\operatorname{Sym}^2V)^{\otimes3},(\det V)^{\otimes2}\right)=1.
\]
Indeed, \(s_{(2)}s_{(2)}=s_{(4)}+s_{(3,1)}+s_{(2,2)}\), and after multiplication by \(s_{(2)}\), the partition \((2,2,2)\) occurs exactly once, from \(s_{(2,2)}s_{(2)}\).

Consequently, any \(\mathrm{GL}(M)\)-equivariant line-valued map
\[
(\Gamma^2M)^{\otimes3}\longrightarrow(\det M)^{\otimes2}
\]
is a rational multiple of \(\delta_M\). If it is integral, that multiple is an integer because \(\delta_M\) is primitive.

This representation-theoretic statement is a uniqueness result, not an existence theorem for the Heegner map. In particular, basis-independence of a scalar formula alone does not establish the required \(\mathrm{GL}(M)\)-equivariance. That covariance must be proved from the construction.

## 4. The actual BSD comparison in determinant-line language

The Néron–Tate pairing gives a real linear functional
\[
\lambda_{\mathrm{NT}}:(\det M)^{\otimes2}\longrightarrow\mathbf R
\]
with
\[
\lambda_{\mathrm{NT}}\bigl((P\wedge Q\wedge R)^{\otimes2}\bigr)
=\det\bigl(\langle P_i,P_j\rangle_{\mathrm{NT}}\bigr)_{P_i,P_j=P,Q,R}.
\]
Thus the target is
\[
\mathfrak D_{\mathrm{NT}}=\lambda_{\mathrm{NT}}\circ\delta_M.
\]
For the fixed basis \((P_1,P_2,S)\),
\[
\mathfrak D_{\mathrm{NT}}
\bigl(\gamma_2(P_1),\gamma_2(P_2),\gamma_2(S)\bigr)
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^{-11}}(Q_D).
\]

The required Heegner construction must first produce a trilinear functional
\[
\mathfrak G_{\mathrm{Heeg}}^{(3)}:(\Gamma^2M)^{\otimes3}\to\mathbf R
\]
from the isogeny-decorated CM-pair groupoid, independently of the \(L\)-function. The exact arithmetic comparison is then the single statement
\[
\boxed{\mathfrak G_{\mathrm{Heeg}}^{(3)}
=\lambda_{\mathrm{NT}}\circ\delta_M.}
\]
Equivalently, it must annihilate \(\ker\delta_M\), and its induced functional on the determinant line must be exactly \(\lambda_{\mathrm{NT}}\).

The finite Gross terms and the archimedean \(g_2\)-term must be the finite and real realizations of this *same* determinant-line functional. Merely matching the value on the one chosen basis triple is insufficient: the kernel-annihilation/relative-invariant property is what makes the result a genuine determinant pairing rather than a basis-dependent scalar coincidence.

## 5. Normalization and the factor 1600

The modular parametrization \(\pi:X_0(389)\to E\) has degree \(40\). On the generic fibre,
\[
(\pi\times\pi)_*(\pi^*D\boxtimes\pi^*D')
=40^2(D\boxtimes D')=1600(D\boxtimes D').
\]
This explains the raw geometric factor \(1600\). It does not prove that the \(f\otimes f\)-projected arithmetic class admits integral division by \(1600\). That is part of the integral descent required in the comparison theorem.

Once the correctly normalized scalar \(\Xi_E\) is shown to satisfy \(1600\Xi_E\in\mathbf Z\), the already established interval
\[
0.9999230069151<\Xi_E<1.0000761857286
\]
forces \(1600\Xi_E=1600\), hence \(\Xi_E=1\). The interval is decisive only after the integrality statement has been proved.

## 6. Why the mixed-discriminant shortcut is not a proof

For an actual additive decomposition of the global height matrix \(H=\sum_vH_v\), polarization gives
\[
\det H=\sum_{v_1,v_2,v_3}\operatorname{MD}(H_{v_1},H_{v_2},H_{v_3}),
\]
where \(\operatorname{MD}(A,B,C)=\frac16[t_1t_2t_3]\det(t_1A+t_2B+t_3C)\). The six orderings of three distinct places explain a combinatorial factor \(6\).

But this identity applies only to actual additive components of the Néron–Tate height matrix. At almost all good primes, the fixed Mordell–Weil points are integral and their ordinary local canonical-height contributions vanish, whereas the Gross lengths in Monroe's formula remain positive. Therefore the Gross lengths cannot simply be declared to be ordinary local height matrices. The mixed-discriminant identity explains a possible determinant polarization; it does not construct the required Heegner tensor or prove its local comparison.

## 7. Exact status

**Proved here:** the integral divided-square determinant map, its surjectivity/primitivity, the exact kernel criterion, the finite \(216\)-entry test, and the multiplicity-one uniqueness statement for equivariant line-valued maps.

**Not proved here:** construction of the Heegner trilinear functional from the decorated CM-pair groupoid; its annihilation of \(\ker\delta_M\); the common finite/archimedean determinant-line realization with the prescribed Gross weights and \(g_2\); and the integral \(1600\)-normalization.

These are not four separate projects. They are the construction and verification of one arithmetic determinant-line comparison. No BSD closure is claimed until it is established.

## References

- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15 (3 Dec 2026), especially §§11.3, 17.4–17.5, 18.5. DOI: https://doi.org/10.5281/ZENODO.24812054
- Existing project note: \`bsd389_2026_12_07_TRIPLE_PRIME_RIBET_CENTRALIZER_REALIZATION.md\`.


## 8. Explicit integral coordinate table for the 216 tests

Fix the ordered basis
\[
a_1=\gamma_2(e_1),\quad a_2=\gamma_2(e_2),\quad
a_3=\gamma_2(e_3),\quad
a_4=e_1e_2,\quad a_5=e_1e_3,\quad a_6=e_2e_3
\]
of \(\Gamma^2M\). Direct polarization of
\[
e_ie_j=\gamma_2(e_i+e_j)-\gamma_2(e_i)-\gamma_2(e_j)
\]
gives the complete table for \(\delta_M(a_i,a_j,a_k)\). It is symmetric in the three indices, and its only nonzero entries are:

\[
\begin{array}{c|c}
\text{index pattern}&\delta_M(a_i,a_j,a_k)/(e_1\wedge e_2\wedge e_3)^{\otimes2}\\
\hline
\{i,j,k\}=\{1,2,3\}&1\\
(1,6,6)\text{ and permutations}&-2\\
(2,5,5)\text{ and permutations}&-2\\
(3,4,4)\text{ and permutations}&-2\\
\{i,j,k\}=\{4,5,6\}&2
\end{array}
\]
All other \(195\) ordered triples have value \(0\). There are respectively \(6+3+3+3+6=21\) nonzero ordered entries.

Therefore a candidate \(G\) factors through \(\delta_M\) if and only if, for one scalar \(c\), its 216 basis values obey exactly the same table multiplied by \(c\): six entries \(c\), nine entries \(-2c\), six entries \(2c\), and 195 zero entries. The scalar is simply
\[
c=G(a_1,a_2,a_3).
\]
This is an explicit integral certificate for the kernel-annihilation condition; it does not require guessing a basis of the rank-215 kernel.

The table is a coordinate description of the canonical map, not a computation of the Heegner functional. The unresolved arithmetic step is to prove that the finite Gross and archimedean \(g_2\) contributions satisfy these 216 identities with the common normalization.


## 9. Archimedean component: the exact second Green cumulant

The real local term is more rigid than an arbitrary trilogarithm. Put
\[
G_0=g_0(u)=\log(1+u^{-1}),\qquad
w(G)=\frac1{e^G-1},\qquad
\ell_{G_0}(G)=\log\frac{w(G)}{w(G_0-G)}.
\]
Monroe's Green-coordinate convolution identity is
\[
\Gamma(1+s)\Gamma(1-s)\,g(u,s)
=\int_0^{G_0}e^{s\ell_{G_0}(G)}\,dG.
\]
Since \(\ell_{G_0}(G_0-G)=-\ell_{G_0}(G)\), all odd moments vanish. Expanding the identity at \(s=0\) gives
\[
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4),
\qquad
g_2(u)=\frac12\int_0^{G_0}\ell_{G_0}(G)^2\,dG-\zeta(2)G_0.
\]
Thus \(g_2\) is the renormalized second cumulant of the first Green coordinate. The subtraction is fixed by
\[
\Gamma(1+s)\Gamma(1-s)=1+\zeta(2)s^2+O(s^4);
\]
it is not a free additive normalization.

Equivalently, differentiating the hypergeometric differential equation gives the inhomogeneous radial Green equation
\[
\Delta_{\mathrm{rad}}g_2(u)=\frac{g_0(u)}{u},
\qquad
\Delta_{\mathrm{rad}}
=u(u+1)\frac{d^2}{du^2}+(2u+1)\frac{d}{du},
\qquad
u=\sinh^2(d/2).
\]
The convolution identity fixes the boundary/regularization choice for this solution. In particular, the archimedean object required by the comparison is a canonical *second-order* Green realization, consistent with the divided-square input \(\Gamma^2M\), not the ordinary first-order Poincaré metric alone.

This closes the analytic construction of the prescribed local function \(g_2\). It does **not** close its motivic interpretation: the unresolved step is to show that this second Green cumulant is the real Deligne realization of the same integral determinant-line class whose finite realizations produce the Gross weights. That is precisely the archimedean face of the one global comparison theorem.

Reference: Monroe, Version 15, Theorem 18.6 and Corollary 18.7; the hypergeometric equation and the explicit \(g_2\) formula are in §§16.5 and 18.2.
