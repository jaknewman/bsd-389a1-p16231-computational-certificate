# BSD 389a1 — three-prime CM moduli, local Drinfeld profiles, and the determinant comparison

Date: 2026-12-10

## Scope

This note addresses Monroe §17.5 for \(E=389a1\) and
\(K=\mathbb Q(\sqrt{-11})\): construct an L-function-independent arithmetic
pairing on Heegner data whose local components are the finite Gross–Ribet
profiles and the archimedean Green term, and whose \(f\)-projection is the
rank-three Néron–Tate determinant.

The three-prime moduli object and its local derived profiles are now explicit
for the test set \(S=\{7,13,19\}\). The global determinant comparison is not
claimed proved.

## 1. One global Shimura curve realizing all three finite places

Set
\[
S=\{7,13,19\},\qquad d=1729.
\]
Choose the auxiliary prime \(r=29\). It is inert in \(K\), since
\[
\left(\frac{-11}{29}\right)
=\left(\frac{18}{29}\right)
=\left(\frac{2}{29}\right)=-1.
\]
The primes 7, 13, 19 are also inert in \(K\), while 389 splits. Put
\[
D_0=29\cdot7\cdot13\cdot19=50141.
\]
Let \(B_0\) be the indefinite quaternion algebra of discriminant \(D_0\),
and let \(\mathcal O_0\) be an Eichler order of level 389. Let \(B_{29}\)
be the definite quaternion algebra ramified exactly at 29 and infinity, with
maximal order \(\mathcal S_{29}\).

The common finite ramification set of \(B_0\) and \(B_{29}\) is
\(\Sigma=\{29\}\). Choose the admissible rank-eight Ribet–Molina
\((\mathcal O_0,\mathcal S_{29})\)-bimodule of local type \((2,0)\) at 29.
In Molina's Theorem 3.7 the centralizer order has discriminant
\[
D_0\cdot29/29=7\cdot13\cdot19=1729.
\]
The level correction \(N_0^M\) is the product of common ramified primes
where the local type is \((1,1)\). Since the chosen type is \((2,0)\),
\(N_0^M=1\); hence the centralizer is an oriented Eichler order of level
exactly 389. Choose the orientation so that it is the prescribed order
\(R_S\) in the definite algebra ramified at \(S\cup\{\infty\}\).

Molina's specialization theorem for a prime dividing the discriminant
(Theorem 1.1(1)(iii)) identifies the CM points on
\(X_0(D_0,389)\) with two oriented branches of the corresponding definite
CM set. The local type \((2,0)\) selects one branch; the opposite
\((0,2)\) type gives the other. Thus an optimal embedding
\(\iota:\mathcal O_K\hookrightarrow R_S\), with its orientation, is
genuine CM-specialization data, not a formal embedding chosen only in a
quaternion algebra.

For \(\gamma\in R_S\), set
\[
I_\gamma=R_S\gamma,\qquad
R_\gamma=\gamma^{-1}R_S\gamma,\qquad
J_\gamma=I_\gamma^{-1}=\gamma^{-1}R_S.
\]
The right ideal \(J_\gamma\) is locally free of rank one. Molina's
Theorem 4.6 transports the Ribet bimodule by
\[
M_\gamma=J_\gamma\otimes_{R_S}M_{29},
\qquad
\operatorname{End}^{\mathcal S_{29}}_{\mathcal O_0}(M_\gamma)=R_\gamma.
\]
The embeddings \(\iota\) and
\(\iota_\gamma(a)=\gamma^{-1}\iota(a)\gamma\) therefore correspond to
two CM points on the same Shimura curve, and \(I_\gamma\) records the
isogeny between their superspecial specializations at 29.

All three primes \(7,13,19\) divide \(D_0\). Consequently the local
uniformization of this **same** Shimura curve at each of the three primes is
by the Drinfeld upper half-plane; on the product of two copies, the local
Rapoport–Zink space is the product of two Drinfeld spaces. The auxiliary
prime 29 realizes the centralizer order but is not one of the three places
in the desired coefficient.

References:
- S. Molina, *Ribet bimodules and the specialization of Heegner points*,
  Theorems 1.1(1)(iii), 3.7 and 4.6:
  https://upcommons.upc.edu/bitstreams/cbd09118-d1a8-4b5a-84b0-31d4d86e506e/download
- He–Zhu, *Kudla–Rapoport conjecture for the product of Drinfeld spaces*,
  arXiv:2612.03101, Theorems 1.2.1 and 9.3.1:
  https://arxiv.org/abs/2612.03101

## 2. Explicit three-prime pair and relative-trace lattice

Write
\[
\omega=(1+\sqrt{-11})/2,\qquad
N_{K/\mathbb Q}(a+b\omega)=a^2+ab+3b^2.
\]
Let \(j^2=-389d\) and \(ja=\bar a j\). The different of \(K\) is
\(\mathfrak d=(\sqrt{-11})\). Since
\[
5^2\equiv -389d\equiv3\pmod {11},
\]
the oriented Eichler order may be written locally/globally in the form
\[
R_S=\{\alpha+\beta j:\
\alpha,\beta\in\mathfrak d^{-1},\alpha\equiv5\beta\pmod{\mathcal O_K}\}.
\]
A basis of its trace-zero lattice is
\[
x_1=\sqrt{-11},\quad
x_2=\frac{5+j}{\sqrt{-11}},\quad
x_3=\omega\frac{5+j}{\sqrt{-11}}-5\omega.
\]

Take
\[
a'=10+\omega,\qquad b'=1,\qquad
\gamma=-\frac{a'+b'j}{\sqrt{-11}}.
\]
The congruence at the different is satisfied because
\(a'\equiv5b'\pmod{\sqrt{-11}}\). Its reduced norm and index are
\[
m=\operatorname{nrd}(\gamma)
=\frac{N(a')+389dN(b')}{11}
=61154,
\qquad
n=dN(b')=1729.
\]
Thus this is the exact \((S,n,m)=(\{7,13,19\},1729,61154)\) test pair.

For \(x\in B_S^0\), define
\[
\beta_{\gamma,x}(a,b)
=\operatorname{trd}\bigl(a\,x\,\gamma^{-1}b\gamma\bigr),
\qquad a,b\in K,
\]
and let \(G_K\) be the trace Gram matrix in the basis \((1,\omega)\):
\[
G_K=\begin{pmatrix}2&1\\1&-5\end{pmatrix}.
\]
The pair-dependent relative-trace map is
\[
\Phi_\gamma(x)=T_x-\tfrac12\operatorname{tr}(T_x)I,
\qquad T_x=G_K^{-1}\,\bigl(\beta_{\gamma,x}(e_i,e_j)\bigr)_{i,j}.
\]
In the trace-zero matrix basis
\(H=\left(\begin{smallmatrix}1&0\\0&-1\end{smallmatrix}\right)\),
\(E=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\),
\(F=\left(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\right)\),
the exact matrix of \(\Phi_\gamma\), with columns \((x_1,x_2,x_3)\), is
\[
M_\gamma=
\begin{pmatrix}
-1 & \frac{1284121}{1345388} & \frac{11067631}{1345388}\\
\frac{305657}{61154} & -\frac{8254095}{672694} &
-\frac{7151967}{672694}\\
2 & -\frac{10}{11} & -\frac{60}{11}
\end{pmatrix}.
\]
Its determinant is exactly
\[
\det M_\gamma
=\frac{51117267776393}{452517217636}
=\frac{113(389\cdot1729)^2}{121\cdot61154^2}.
\]
For each \(q\in\{7,13,19\}\), the local Smith exponents of \(M_\gamma\)
are \((0,1,1)\). The Gram matrix of the image lattice for
\(Q(X)=-\det X\) on \(\mathfrak{sl}_2(\mathbb Q_q)\) has elementary
divisors \((0,2,2)\). All denominators in \(M_\gamma\) are units at these
three primes, so the image is an integral rank-three lattice there.

This is the explicit integral lattice to which the local Drinfeld
intersection theorem can be applied. It also recovers the recorded
relative-trace determinant defect \(v_q(\det\Phi_\gamma)=2\) at each
\(q\in S\).

## 3. The full local derived profile supplied by He–Zhu

At each \(q\in S\), the local special-homomorphism space for the product
of Drinfeld spaces is
\[
V_q\simeq M_2(\mathbb Q_q),\qquad
V_q^0\simeq\mathfrak{sl}_2(\mathbb Q_q).
\]
After the framing identification
\(\operatorname{End}_{\mathbb Q}(K)\otimes\mathbb Q_q\simeq V_q\),
the relative-trace lattice above lies in \(V_q^0\subset V_q\) and is
nondegenerate. He–Zhu's Theorem 1.2.1(ii) proves for every nondegenerate
rank-three lattice \(L\subset V_q\) that
\[
\operatorname{Int}^{\mathcal Z}_q(L)
=\partial\operatorname{Den}_{2,2}^{-,-}(L).
\]
More strongly, their Theorem 9.3.1 proves the corresponding identity as a
**function** on the orthogonal complement of any fixed rank-two base lattice:
\[
\operatorname{Int}^{\mathcal Z}_{L^b}(x)
=\partial\operatorname{Den}_{L^b}(x).
\]
This is a genuine profile-valued local derived intersection theorem, not
merely a scalar Gross lifting length. It supplies the finite local profile
for the full relative-trace lattice at each of 7, 13 and 19.

For the displayed test pair, the Gram elementary divisors are \((0,2,2)\).
A unit vector splits off orthogonally, leaving a rank-two complement with
fundamental invariants \((2,2)\). He–Zhu Lemma 2.3.1 and Lemma 2.4.1 then
give the exact local scalar
\[
\partial\operatorname{Den}_{2,2}^{-,-}(L_q)
=6-2\left(q+2\frac{q-1}{q-1}\right)=2-2q.
\]
For example, the values at \(q=7,13,19\) are respectively
\(-12,-24,-36\). These are exact integral derived intersection numbers.
For this test pair they satisfy
\[
\partial\operatorname{Den}_{2,2}^{-,-}(L_q)
=-(q-1)\operatorname{length}_{\mathbb Z_q}
\bigl(\operatorname{coker}\Phi_{\gamma,q}\bigr),
\]
since the Smith exponents of \(\Phi_{\gamma,q}\) are \((0,1,1)\).

A second exact pair with \(v_7(n)=3\) is obtained from
\[
n=84721=7^3\cdot13\cdot19,\quad
a'=-2-3\omega,\quad b'=7,\quad
m=2996046.
\]
For this pair the local Smith exponents of \(\Phi_\gamma\) at 7 are
\((0,2,2)\), and the Gram invariants are \((0,4,4)\). The same He–Zhu
formula gives
\[
\partial\operatorname{Den}_{2,2}^{-,-}(L_7)
=10-2\left(7^2+2\frac{7^2-1}{7-1}\right)
=-120.
\]
Thus the full local profile varies with the pair and with the local
conductor exponent, exactly as required for a profile-valued construction.

The profile in He–Zhu is structurally the right local object to compare
with Monroe's centered two-parameter Gross–Keating profile: both are
functions obtained by intersecting a variable special divisor with a fixed
rank-two base configuration. The precise identification of Monroe's two
axes with the base lattice \(L^b\), and of the centered Gross–Keating
divisor with the variable special cycle \(\mathcal Z(x)\), is not asserted
here. He–Zhu's theorem proves the density identity once that moduli
identification is made; it does not itself construct that identification.

## 4. Determinant line: exact algebra, and the obstruction it does not remove

Let \(U=E(K)_{\mathrm{free}}\), of rank three. The canonical
L-function-independent determinant pairing is
\[
\mathcal D_{\mathrm{NT}}:
\det U\otimes\det U\longrightarrow\mathbb R,
\]
\[
(u_1\wedge u_2\wedge u_3,\,
v_1\wedge v_2\wedge v_3)
\longmapsto
\det\bigl(\langle u_i,v_j\rangle_{\mathrm{NT}}\bigr).
\]
Its value on a basis wedge is \(\operatorname{Reg}(E/K)\).

For any local matrices \(H_v\) whose sum is the global height matrix, define
\[
D(A,B,C)=[xyz]\det(xA+yB+zC).
\]
Then
\[
\begin{aligned}
\det\Bigl(\sum_vH_v\Bigr)
={}&\sum_v\det(H_v)
+\frac12\sum_{v\ne w}D(H_v,H_v,H_w)\\
&+\sum_{v<w<u}D(H_v,H_w,H_u).
\end{aligned}
\]
This algebraically explains the place-multiplicity strata \(3\), \(2+1\),
and \(1+1+1\). It does **not** construct the matrices \(H_v\) from the
Gross–Ribet profiles.

In particular, the scalar lengths \(\ell_q\) do not determine a mixed
determinant. The exact counterexample with positive-definite integral
matrices of determinant one is recorded in
\texttt{bsd389\_2026\_12\_07\_SCALAR\_GROSS\_LENGTHS\_MIXED\_DETERMINANT\_OBSTRUCTION.md}.
Therefore no rank-one local matrix or unimodular-frame assertion is made here.

## 5. The single remaining comparison: Poincaré determinant reciprocity

The target height line is canonical: let \(\mathcal P_E\) be the rigidified
Poincaré biextension on \(E\times E^\vee\simeq E\times E\), with its
canonical adelic metric. Its global logarithmic norm is the
Néron–Tate pairing. The remaining issue is not to invent this target, but to
construct its source-side transfer.

Let \(\mathcal T\) denote the required Hecke-equivariant derived transfer
from the CM/Ribet groupoid on \(X_0(D_0,389)\), through the coherent
quaternionic three-cube, to the \(f\otimes f\)-isotypic correspondences on
\(X_0(389)\times X_0(389)\). This transfer is **not yet constructed**.
If it exists, it sends an ordered Heegner pair \((D,D')\) to degree-zero
divisors \(D_f,D_f'\) on the two factors of
\(X_0(389)\times X_0(389)\). The optimal modular parametrization
\(\pi:X_0(389)\to E\) sends these to points of \(E^\vee\); using the
principal polarization \(\lambda_E:E\simeq E^\vee\) on the first factor
and the identity on the second gives
\[
P_D=\lambda_E^{-1}(\pi_*D_f)\in E,\qquad
Q_{D'}=\pi_*D_f'\in E^\vee.
\]

For a Heegner pair \((D,D')\), let \(C_{q,\gamma}\) denote the perfect
derived intersection complex of the corresponding three special divisors
on the local product of Drinfeld spaces at \(q\), and let
\(C_{\infty,\gamma}\) be the Deligne/Green complex with the exact
\(g_2\) coefficient. The required single comparison is an integral,
Hecke-equivariant isomorphism of adelic determinant lines
\[
\left(\bigotimes_{q\in S}\det C_{q,\gamma}\right)
\otimes\det C_{\infty,\gamma}
\ \xrightarrow{\ \sim\ }\ 
\mathcal P_E(P_D,Q_{D'}),
\]
compatible with the \(f\otimes f\) projector and, after polarization
over a rank-three basis, with the determinant pairing on
\(E(K)_{\mathrm{free}}\). Its étale realization must identify the same
line with the Bloch–Kato Selmer determinant.

This is the one missing global reciprocity morphism. It must construct
\(\mathcal T\) and prove in one statement that the profile-valued finite
local data and the archimedean \(g_2\) metric are the local realizations
of the same Poincaré biextension determinant. The local He–Zhu theorem
supplies the finite derived profiles; the explicit Green formula supplies
the real coefficient; neither supplies this global isomorphism.

The project has therefore closed the three-prime moduli interpretation,
the explicit relative-trace lattice, and the finite local derived-density
calculation for the test triple. It has **not** proved the global
Poincaré/Selmer determinant isomorphism, so BSD is not marked proved.


## 6. Exact Brauer multiplicity and the integral determinant normalization

There is a further exact algebraic constraint on the coherent cube. It
explains why its determinant cannot be normalized by counting paths or by
inserting a rational scalar.

Let \(A\subsetneq B\subseteq S\), put \(I=B\setminus A\), and let
\(k=|I|\). For each \(i\in S\), let \(H_i\) be the quaternion algebra
ramified exactly at \(q_i\) and infinity. The edge changes the Brauer
class by \([H_i]\), so
\[
B_C\otimes B_{C\cup\{i\}}^{\mathrm{op}}\simeq M_2(H_i).
\]
A simple edge bimodule therefore has rational dimension 8 and rank 2 on
each quaternion side.

For a saturated path
\(\pi=(i_1,\ldots,i_k)\) from \(A\) to \(B\), its balanced tensor
product has dimension
\[
\dim_{\mathbb Q} E_\pi
=\frac{8^k}{4^{k-1}}
=2^{k+2},
\]
because every intermediate quaternion algebra has rational dimension 4.

Define \(D_I\) to be the quaternion algebra whose ramification set is
\(I\) when \(k\) is even and \(I\cup\{\infty\}\) when \(k\) is
odd. This is an even-cardinality set of places and
\[
[D_I]=\sum_{i\in I}[H_i].
\]
The endpoint algebra \(B_A\otimes B_B^{\mathrm{op}}\) has degree 4 and
Brauer class \([D_I]\), hence is \(M_2(D_I)\). Its simple module
\(P_{A,B}\) has rational dimension 8. Semisimplicity over \(\mathbb Q\)
then gives
\[
E_\pi\simeq P_{A,B}^{\oplus 2^{k-1}}.
\]
This multiplicity is intrinsic as a module over the division algebra:
\[
V_\pi=
\operatorname{Hom}_{B_A\otimes B_B^{\mathrm{op}}}
(P_{A,B},E_\pi)
\]
is a right \(D_I^{\mathrm{op}}\)-module of rank \(2^{k-1}\), since
\(\operatorname{End}(P_{A,B})\simeq D_I^{\mathrm{op}}\). Thus the
square and full-cube multiplicities are respectively quaternionic ranks
2 and 4, not canonically chosen rational vector spaces of dimensions 2
and 4.

For the full path \(\varnothing\to S\), one has
\[
D_S=B_{\varnothing},\qquad
\operatorname{disc}(D_S)=7\cdot13\cdot19=1729,
\]
and \(V_\pi\) has rank 4 over \(D_S^{\mathrm{op}}\). In particular,
the nontrivial Brauer class cannot be discarded by choosing a
\(\mathbb Q\)-basis of a putative scalar multiplicity space.

If one forgets the action of the tensor product of the edge
commutants, the isomorphism set is indeed a torsor under
\(\operatorname{Aut}_{D_I^{\mathrm{op}}}(V)\). Retaining that full
commutant action refines this statement: the path modules become simple
modules over a split endpoint-plus-commutant algebra, so their intertwiner
space is one-dimensional over \(\mathbb Q\). A reference path therefore
gives a coherent **rational** identification of all paths in the interval.
This removes the higher-dimensional rational face ambiguity. It does not
show that the chosen intertwiners preserve the geometric integral
lattices; that integral determinant comparison remains separate.

The integral version must retain the actual path bimodule lattice and
**construct** a compatible integral endpoint Morita progenerator; its
existence and compatibility are not assumed here. If such a progenerator
\(P_{A,B,\mathbb Z}\) and an order \(\mathcal O_{D_I}\) are supplied,
the multiplicity object is the derived Morita complex
\[
V_{\pi,\mathbb Z}
=R\operatorname{Hom}_{\mathcal A_{A,B}}
(P_{A,B,\mathbb Z},E_{\pi,\mathbb Z}),
\qquad
\mathcal A_{A,B}=\mathcal O_A\otimes
\mathcal O_B^{\mathrm{op}}.
\]
Its integral class must be retained in the relevant
\(\mathcal O_{D_I}\)-module category and then passed through the
appropriate noncommutative determinant/K-theoretic construction (with
reduced norm where defined); it is not determined by the rational rank
\(2^{k-1}\). Face and three-cell coherence maps must act on these
multiplicity complexes, not merely on the simple endpoint bimodules.

This calculation closes the **rational Morita-multiplicity calculation**
for every interval of the cube. It does not construct the integral
Morita progenerators, their coherent face maps, or the global
Poincare/Selmer determinant isomorphism. It therefore sharpens the
normalization required by the one remaining reciprocity morphism but does
not prove BSD.


## 7. The commutant-augmented cube: rational coherence

The rational path ambiguity can be reduced further by retaining, rather
than forgetting, the quaternion algebra which commutes with each edge
bimodule.

For each \(i\in S\), let \(H_i\) be the quaternion algebra ramified
exactly at \(q_i\) and at infinity. The coherent cube satisfies
\[
[B_{A\cup\{i\}}]=[B_A]+[H_i]
\]
in \(\operatorname{Br}(\mathbb Q)\). For an interval \(A\subseteq B\),
put \(I=B\setminus A\), \(k=|I|\), and define
\[
\mathscr C_{A,B}
=
B_A\otimes B_B^{\mathrm{op}}
\otimes\bigotimes_{i\in I}H_i^{\mathrm{op}}.
\]
Its Brauer class is
\[
[B_A]-[B_B]-\sum_{i\in I}[H_i]
=-2\sum_{i\in I}[H_i]=0,
\]
because every quaternion Brauer class has order two. Its degree is
\(2^{k+2}\), hence
\[
\mathscr C_{A,B}\simeq M_{2^{k+2}}(\mathbb Q).
\]

For each edge \(A\to A\cup\{i\}\), the rank-eight edge bimodule, with
its right \(H_i\)-commutant action, is a simple module for
\(\mathscr C_{A,A\cup\{i\}}\). Compose edge bimodules along a saturated
path \(\pi\) using balanced tensor products over the intermediate
quaternion algebras. The result \(E_\pi\) carries the action of
\(\mathscr C_{A,B}\), and
\[
\dim_{\mathbb Q}E_\pi
=\frac{8^k}{4^{k-1}}
=2^{k+2}.
\]
It is nonzero and unital. Since \(\mathscr C_{A,B}\) is the split matrix
algebra of this degree, \(E_\pi\) is its unique simple module. Therefore,
after the canonical permutation of the \(H_i\)-tensor factors, any two
saturated paths with the same endpoints satisfy
\[
E_\pi\simeq E_{\pi'},\qquad
\dim_{\mathbb Q}
\operatorname{Hom}_{\mathscr C_{A,B}}(E_\pi,E_{\pi'})=1.
\]

Choose one reference path \(\pi_0(A,B)\) for each interval and a
nonzero rational intertwiner \(u_\pi:E_\pi\to E_{\pi_0(A,B)}\).
Define the path-change map by
\[
u_{\pi'}^{-1}u_\pi:E_\pi\longrightarrow E_{\pi'}.
\]
These maps compose by cancellation, so all rational square and
three-cell coherence relations hold exactly. The construction is
noncanonical only through the choice of a generator of each
one-dimensional intertwiner line. In this precise sense, the
**rational coherent cube is constructed**.

For the full interval \(I=S\), the commutant algebra
\(\bigotimes_{i\in S}H_i^{\mathrm{op}}\) is isomorphic to
\(M_4(B_\varnothing^{\mathrm{op}})\), since its Brauer class is
\([B_\varnothing]\). Its simple module has rank four over
\(B_\varnothing^{\mathrm{op}}\), recovering the quaternionic
multiplicity found in Section 6, but now with the full commutant action
retained. The rank-four multiplicity is not an extra scalar factor to
be guessed: it is the simple module structure forced by the split
augmented algebra.

### Integral boundary

Let \(\mathcal O_A\) and \(\mathcal H_i\) be the chosen integral orders.
A full lattice stable under the finite order
\[
\mathcal O_A\otimes\mathcal O_B^{\mathrm{op}}
\otimes\bigotimes_{i\in I}\mathcal H_i^{\mathrm{op}}
\]
can be chosen in each rational path module. But the reference-path
intertwiners need not carry one such geometric lattice onto another.
Their cones can contain finite torsion, and the rational construction
does not identify those torsion cones with the He--Zhu derived
intersection complexes or with the archimedean Deligne/Green complex.
That identification, together with the \(f\otimes f\) projector and
the Poincare/Selmer determinant comparison, is still unproved.

Thus this section closes the rational path-coherence part of the cube;
it does not assert an integral or arithmetic isometry and does not prove
BSD.


## 8. Integral local determinant-line comparison for the test pair

Fix \(q\in S\), and write \(\mathcal O_q\) for the ring of integers of
the completed maximal unramified extension of \(\mathbb Q_q\), with
fraction field \(K_q\). Let \(L_{\mathrm{tr},q}\) be the trace-zero source
lattice with basis \((x_1,x_2,x_3)\), and let
\(\mathfrak{sl}_2(\mathcal O_q)\) be the standard target lattice. The
relative-trace map gives a two-term perfect complex
\[
\mathcal K_{q,\gamma}
=
\left[
L_{\mathrm{tr},q}
\xrightarrow{\ \Phi_{\gamma,q}\ }
\mathfrak{sl}_2(\mathcal O_q)
\right]
\]
in cohomological degrees \(0,1\). Its Smith exponents are \((0,1,1)\);
therefore
\[
H^0(\mathcal K_{q,\gamma})=0,\qquad
\operatorname{length}_{\mathcal O_q}
H^1(\mathcal K_{q,\gamma})=2.
\]
After tensoring with \(K_q\), this complex is acyclic.

Put \(y_i=\Phi_{\gamma,q}(x_i)\), so that
\((y_1,y_2,y_3)\) is a basis of the image lattice
\(L_q=\Phi_{\gamma,q}(L_{\mathrm{tr},q})\). Let
\(\mathcal C_{q,\gamma}\) be the derived global-section complex of the
three He–Zhu special divisors attached to this basis:
\[
\mathcal C_{q,\gamma}
=
R\Gamma\!\left(
\mathcal M_q,\,
\mathcal O_{\mathcal Z(y_1)}
\otimes^{\mathbb L}
\mathcal O_{\mathcal Z(y_2)}
\otimes^{\mathbb L}
\mathcal O_{\mathcal Z(y_3)}
\right).
\]
The support is proper and contained in the special fibre, so this is a
perfect torsion complex over \(\mathcal O_q\), and its rationalization is
acyclic. The He–Zhu identity and the exact calculation in §3 give
\[
\chi(\mathcal C_{q,\gamma})=-2(q-1).
\]

Use the determinant convention
\[
\det C=\bigotimes_i(\det C^i)^{(-1)^i}.
\]
For a perfect torsion complex over a DVR, the canonical trivialization
of its determinant after inverting \(q\) identifies its integral
determinant lattice with \(q^{-\chi(C)}\mathcal O_q\). Thus
\[
\det(\mathcal C_{q,\gamma})\rightsquigarrow
q^{\,2(q-1)}\mathcal O_q,
\qquad
\det(\mathcal K_{q,\gamma})\rightsquigarrow
q^2\mathcal O_q.
\]
The two determinant lattices are consequently identical after taking
the indicated tensor power. The identity on their common rational line
gives the unique integral determinant-line isomorphism compatible with
the acyclicity trivializations:
\[
\boxed{\quad
\det(\mathcal C_{q,\gamma})
\ \xrightarrow{\ \sim\ }\
\det(\mathcal K_{q,\gamma})^{\otimes(q-1)}.
\quad}
\]

This proves a local **determinant-line** comparison for the displayed
test pair at each \(q=7,13,19\). It does not assert a quasi-isomorphism
between the two complexes, nor does it provide the Hecke-compatible
face maps for all CM pairs. In particular, it does not identify the
archimedean Green determinant with the Poincaré biextension. The global
reciprocity morphism in §5 remains unproved.


## 9. Local automorphic obstruction to the ordinary f-projector

The classical automorphic transfer proposed for the non-split vertices cannot
carry the newform attached to \(E=389a1\). This is a theorem-level obstruction,
not a missing numerical check.

The LMFDB record gives
\[
N_E=389,\qquad \operatorname{Bad}(E)=\{389\}.
\]
Thus every \(q\in S=\{7,13,19\}\), and also the auxiliary prime \(29\), is a
good-reduction prime for \(E\). The local representation \(\pi_{E,q}\) of
\(\mathrm{GL}_2(\mathbb Q_q)\) is therefore an unramified principal series.

For a quaternion division algebra \(D_q/\mathbb Q_q\), the local
Jacquet--Langlands correspondence has image precisely the discrete-series
representations of \(\mathrm{GL}_2(\mathbb Q_q)\). In particular, an
unramified principal series is not in its image. Hence there is no
automorphic representation on \(B_A^\times\) whose ordinary Jacquet--Langlands
transfer is \(\pi_E\) whenever \(B_A\) is ramified at any \(q\in S\).

In the coherent cube,
\[
\operatorname{Ram}_f(B_A)=S\setminus A.
\]
For every proper subset \(A\subsetneq S\), at least one \(q\in S\setminus A\)
is ramified. Consequently the ordinary cuspidal \(f\)-isotypic component is
zero at all seven non-split vertices. Only the split vertex \(A=S\) can carry
the ordinary \(f\)-component. The auxiliary Ribet--Molina curve of
discriminant \(29\cdot7\cdot13\cdot19\) has the same obstruction, since it is
ramified at good primes of \(E\).

**Proof.** If a cuspidal representation of \(B_A^\times(\mathbb A)\) transferred
to \(\pi_E\), its local component at every ramified \(q\) would transfer to
\(\pi_{E,q}\). Local Jacquet--Langlands forces that transfer to be discrete
series. But \(\pi_{E,q}\) is unramified principal series because \(q\nmid389\).
Contradiction. This proves the assertion.

**Corollary.** No ordinary Hecke-equivariant face map built solely from
classical Jacquet--Langlands cohomology can produce the \(f\otimes f\)
component at the split vertex from the seven non-split vertices. The
commutant-augmented rational cube does not evade this obstruction: its
one-dimensional rational intertwiner lines concern algebraic bimodules, not
the missing automorphic representation.

Thus the desired transfer in (18) cannot be the ordinary cohomological
Jacquet--Langlands transfer. If it exists, it must be a genuinely derived
geometric correspondence whose local terms are not merely ordinary
automorphic cohomology groups of the quaternionic vertices. The present
He--Zhu intersection complexes provide local derived intersection data, but
they have not been equipped with such a global Hecke-equivariant functor.

There is also a formal correction to the displayed determinant comparison.
Each \(\det C_{q,\gamma}\) is a line over \(\mathbb Q_q\) (with an integral
\(\mathbb Z_q\)-lattice); lines over different completions cannot literally
be tensor-multiplied over \(\mathbb Q\). A global statement must first specify
one rational determinant line and its restricted adelic family of lattices,
\[
\widehat{\mathscr D}_\gamma
=
\bigotimes_{v<\infty}'(\mathscr D_{\gamma,\mathbb Q_v},
                         \mathscr D_{\gamma,v}^{\,0})
\ \widehat\otimes\
\mathscr D_{\gamma,\mathbb R},
\]
including reference lattices at every finite place. The current construction
specifies the three profiles at \(7,13,19\), but not the reference structures
at all other places (in particular the bad prime \(389\)); the auxiliary
prime \(29\) must also be accounted for or proved canonically trivial.
Therefore (13), as originally written, is not yet a well-typed global
adelic determinant isomorphism.

This closes the **ordinary Jacquet--Langlands route** and identifies the
precise category and adelic formulation required for any valid replacement.
It does not prove that the derived replacement exists, and it does not prove
BSD.

References:
- LMFDB, 389.a1: https://www.lmfdb.org/EllipticCurve/Q/data/389.a1
- Loeffler--Weinstein, *On the computation of local components of a newform*:
  https://math.stanford.edu/~conrad/JLseminar/refs/LW.pdf
- Local Jacquet--Langlands correspondence for \(\mathrm{GL}_2\):
  https://masaooi.github.io/LLC.pdf


## 10. Global Smith form of the relative-trace map

The rational matrix \(M_\gamma\) in Section 2 can be analyzed integrally at
**every** prime, not only at \(7,13,19\). This is an exact finite computation.

Let
\[
D=1345388=2^2\cdot11\cdot30577,\qquad A=DM_\gamma.
\]
Then \(A\in M_3(\mathbb Z)\), and its Smith normal form over \(\mathbb Z\) is
\[
\operatorname{SNF}(A)
=
\operatorname{diag}
\left(
1,\,
1345162,\,
204503423852728
\right),
\]
where
\[
1345162=2\cdot7\cdot13\cdot19\cdot389,
\]
and
\[
204503423852728
=
2^3\cdot7\cdot11\cdot13\cdot19
\cdot113\cdot389\cdot30577.
\]

Since \(M_\gamma=A/D\), its local elementary-divisor exponents relative to
the displayed source and target lattices are:

| prime \(p\) | exponents of \(M_\gamma\) |
|---:|:---:|
| \(2\) | \((-2,-1,1)\) |
| \(7\) | \((0,1,1)\) |
| \(11\) | \((-1,-1,0)\) |
| \(13\) | \((0,1,1)\) |
| \(19\) | \((0,1,1)\) |
| \(113\) | \((0,0,1)\) |
| \(389\) | \((0,1,1)\) |
| \(30577\) | \((-1,-1,0)\) |
| all other \(p\) | \((0,0,0)\) |

In particular,
\[
\det M_\gamma
=
\frac{113\cdot389^2\cdot7^2\cdot13^2\cdot19^2}
     {2^2\cdot11^2\cdot30577^2}.
\]
Thus
\[
\operatorname{div}(\det M_\gamma)
=
2[7]+2[13]+2[19]+2[389]+[113]
-2[2]-2[11]-2[30577].
\]
The product formula for this rational determinant is exact.

This proves two useful points.

1. The relative-trace map itself has a completely determined global
   determinant divisor; there is no undetermined rational scalar in its
   linear-algebra normalization.
2. The three He--Zhu profiles at \(7,13,19\) do not exhaust the integral
   support of this map. Any global integral comparison using \(M_\gamma\)
   must also account for \(2,11,113,389,30577\), or prove that their
   contributions are cancelled by specified reference lattices or
   correction complexes.

The table is a Smith-form computation for the rational linear map
\(M_\gamma\). It does **not** assert that He--Zhu intersection complexes
exist at the additional primes, nor that these elementary divisors are
the local factors of the Poincaré biextension. It closes the global
linear-algebra normalization of \(\Phi_\gamma\), but not the derived
geometric transfer of Section 5.



## 11. Canonical global integral lattice for the relative-trace map

The full Smith computation also gives an explicit integral source lattice,
not merely its determinant divisor.

Let
\[
L=\mathbb Zx_1\oplus\mathbb Zx_2\oplus\mathbb Zx_3,\qquad
M=\mathfrak{sl}_2(\mathbb Z)
\]
in the bases of Section 2, and define the saturated preimage
\[
L^\sharp=L\cap\Phi_\gamma^{-1}(M).
\]
This is a canonical finite-index sublattice of \(L\).

Its Hermite-normal-form basis matrix, with columns expressed in the
\((x_1,x_2,x_3)\)-basis, is
\[
H=
\begin{pmatrix}
61154&0&61016\\
0&1345388&1345267\\
0&0&11
\end{pmatrix}.
\]
In particular,
\[
[L:L^\sharp]=\det H
=905034435272
=2^3\cdot11^2\cdot30577^2.
\]

Multiplying the relative-trace matrix by this basis matrix gives the
integral matrix
\[
N=M_\gamma H
=
\begin{pmatrix}
-61154&1284121&1223080\\
305657&-16508190&-16201855\\
122308&-1223080&-1100998
\end{pmatrix}
\in M_3(\mathbb Z).
\]
Its Smith normal form is
\[
\operatorname{SNF}(N)
=
\operatorname{diag}
\left(
1,\,
672581,\,
152003306
\right),
\]
where
\[
672581=7\cdot13\cdot19\cdot389,\qquad
152003306=2\cdot7\cdot13\cdot19\cdot113\cdot389.
\]
Thus
\[
[M:\Phi_\gamma(L^\sharp)]
=\det N
=2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2.
\]

We have therefore constructed an actual global integral injection
\[
\boxed{\quad
\Phi_\gamma:L^\sharp\hookrightarrow\mathfrak{sl}_2(\mathbb Z)
\quad}
\]
with explicitly known finite cokernel. Its determinant relative to the
original lattice \(L\), rather than \(L^\sharp\), is
\[
\frac{[M:\Phi_\gamma(L^\sharp)]}{[L:L^\sharp]}
=
\frac{113\cdot389^2\cdot7^2\cdot13^2\cdot19^2}
     {2^2\cdot11^2\cdot30577^2}
=\det M_\gamma.
\]

Locally, \(L^\sharp_p=L_p\) at \(7,13,19,113,389\); the cokernel lengths
of the integral map there are respectively \(2,2,2,1,2\). At \(2\),
\(11\), and \(30577\), the source lattice is modified by indices
\(2^3,11^2,30577^2\), respectively. This is the integral realization of
the positive and negative elementary-divisor exponents in Section 10.

This closes the **global integral linear-algebra transfer** associated with
\(\Phi_\gamma\). It provides a single integral map and accounts for every
prime in its determinant divisor. It still does not identify its cokernel
complex with the global CM/Rapoport--Zink derived intersection complex, or
with the Deligne determinant line of the Poincaré biextension. That
geometric identification is a different assertion and is not implied by
the Smith form.



## 12. Exact integral determinant model of the Poincare target

The target of the global comparison can itself be constructed as a single
integral determinant line. This removes any ambiguity about how its finite
places and its archimedean metric are normalized.

Let \(K=\mathbb Q(\sqrt{-11})\), let
\(\pi:\mathscr E\to\operatorname{Spec}\mathcal O_K\) be the minimal
regular proper model of \(E/K\), and let \(P,Q\in E(K)\). In the present
case the only bad rational prime is 389; it splits in \(K\), and the
reduction at each prime above 389 is of type \(I_1\). Thus every geometric
fiber of \(\mathscr E\) is irreducible. The sections \(P,Q,O\) therefore
define relative degree-zero line bundles
\[
\mathcal L_P=\mathcal O_{\mathscr E}(P-O),\qquad
\mathcal L_Q=\mathcal O_{\mathscr E}(Q-O),
\]
with degree zero on every irreducible component of every fiber.

Write \(\lambda_E:E\xrightarrow{\sim}E^\vee\) for the canonical
principal polarization. The Deligne pairing and the determinant-of-
cohomology formula give the canonical isomorphisms
\[
\mathcal P_E(P,Q)
\;\simeq\;
\langle\mathcal L_P,\mathcal L_Q\rangle^{-1}
\;\simeq\;
\det R\pi_*(\mathcal L_P\otimes\mathcal L_Q)^{-1}
\otimes\det R\pi_*\mathcal L_P
\otimes\det R\pi_*\mathcal L_Q
\otimes\det R\pi_*\mathcal O_{\mathscr E}^{-1}.
\tag{12.1}
\]
Here \(\mathcal P_E\) denotes the Poincare biextension pulled back along
\((1,\lambda_E)\). The inverse in (12.1) fixes the convention for the
biextension. The determinant functor is applied to perfect complexes over
\(\mathcal O_K\); hence the right side is one integral line, with its
lattice at every finite place, rather than a tensor product of unrelated
local lines.

At the complex place, the canonical determinant metric in (12.1) is the
Poincare metric. Equivalently, its logarithmic norm is the normalized
archimedean Neron pairing, with the sign determined by the inverse in
(12.1). This is the determinant-of-cohomology/Deligne-pairing realization
proved for families of curves by Holmes--de Jong, Proposition 3.5 and
Corollary 4.2; their extension result in Proposition 4.3 treats the
semistable nodal boundary. See
https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2015/0022/0005/MRL-2015-0022-0005-a005.pdf.

Consequently, for the Heegner points \(P_D,Q_{D'}\), the desired target is
not an abstract or partially normalized line: it is the explicit perfect
determinant line on the right of (12.1), with its canonical complex metric.
All finite places, including the two places above 389, are built into this
single object. No additional free archimedean scalar is available.

**Exact status.** Formula (12.1) closes the construction and normalization
of the Poincare target. It does not by itself construct the comparison map
from the quaternionic/Rapoport--Zink derived complex. The one remaining
assertion is the existence of a canonical determinant isomorphism
\[
\det(\mathcal C^{\mathrm{quat,der}}_\gamma)
\;\xrightarrow{\;?\;}\;
\det R\pi_*(\mathcal L_{P_D}\otimes\mathcal L_{Q_{D'}})^{-1}
\otimes\det R\pi_*\mathcal L_{P_D}
\otimes\det R\pi_*\mathcal L_{Q_{D'}}
\otimes\det R\pi_*\mathcal O_{\mathscr E}^{-1},
\tag{12.2}
\]
compatible with the coherent cube, all integral local lattices, and the
canonical complex metric. Neither the rational Morita cube nor the Smith
form proves (12.2). This is the global arithmetic comparison itself; it is
not legitimate to mark BSD closed until (12.2) is constructed and proved.


## 13. The global line-class obstruction over Q(sqrt(-11)) vanishes

There is no residual ideal-class obstruction to the final determinant
comparison over \(K=\mathbb Q(\sqrt{-11})\).

The discriminant is \(-11\). Minkowski's bound for an ideal class is
\[
\frac{2}{\pi}\sqrt{11}<2.12.
\]
Thus every ideal class contains an integral ideal of norm 1 or 2.
Since \(-11\equiv5\pmod8\), the prime 2 is inert, so no ideal of norm 2
exists. Hence
\[
h_K=1.
\]
The only units are \(\mathcal O_K^\times=\{\pm1\}\), since \(K\) is
neither \(\mathbb Q(i)\) nor \(\mathbb Q(\sqrt{-3})\).

**Lemma.** Let \(\overline L_1,\overline L_2\) be hermitian invertible
\(\mathcal O_K\)-modules. If their normalized Arakelov degrees agree,
then they are isometric. The isometry is unique up to multiplication by
\(\pm1\).

**Proof.** Since \(h_K=1\), choose generators \(e_i\) of \(L_i\).
For a hermitian line over an imaginary quadratic integer ring, its
normalized Arakelov degree is determined by the norm of such a generator
(the finite-place norms are 1 because it generates the integral module).
Equality of degrees therefore gives
\(\|e_1\|_\infty=\|e_2\|_\infty\). The map
\(e_1\mapsto e_2\) is an isometry. Any two such maps differ by a unit,
and the only units are \(\pm1\). \(\square\)

Apply the lemma to the determinant line assembled from the integral
quaternionic/Rapoport--Zink local lattices and the archimedean Green metric,
and to the Poincare determinant line (12.1). Once the former is genuinely
defined as a hermitian \(\mathcal O_K\)-line, the sought global isometry
is equivalent, up to the single sign fixed by the rational orientation, to
the scalar identity
\[
\widehat{\deg}\,\det(\mathcal C^{\mathrm{quat,der}}_\gamma)
=
\widehat{\deg}\,\mathcal P_E(P_D,Q_{D'}).
\tag{13.1}
\]
Thus the comparison has no hidden class-group or ideal-theoretic obstruction:
its entire content is the arithmetic height identity (13.1). This is a
reduction, not a proof of (13.1); the global derived object and this height
identity must not be conflated.
