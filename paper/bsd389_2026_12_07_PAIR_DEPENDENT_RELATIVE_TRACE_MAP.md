# BSD 389a1 — 7 December 2026: the pair-dependent relative-trace map

## 1. Purpose

This note constructs the rational relative-trace correspondence from a definite three-prime quaternionic CM pair to the split adjoint module. It does not assert the global height identity or BSD. It closes the algebraic map and gives its exact integral defect, so the remaining arithmetic comparison has a concrete object and a computable normalization.

Write
\[
K=\mathbf Q(\sqrt{-11}),\qquad
\mathcal O_K=\mathbf Z[\omega],\quad \omega=(1+\sqrt{-11})/2,
\]
and let \(U=E(\mathbf Q)_{\rm free}=\mathbf ZP_1\oplus\mathbf ZP_2\).

Fix a three-prime set \(S\) from Monroe's definite-pair expansion, put \(d=\prod_{q\in S}q\), and let \(B=B_S\) be the definite quaternion algebra ramified at \(S\cup\{\infty\}\). Let \(R=R_S\) be the oriented Eichler order of level \(N=389\), with reduced discriminant \(389d\) and \(R\cap K=\mathcal O_K\). Fix an optimal embedding
\[
\iota:\mathcal O_K\hookrightarrow R.
\]
For a nonzero isogeny decoration \(\gamma\in R\), put
\[
R_\gamma=\gamma^{-1}R\gamma,\qquad
\iota_\gamma(a)=\gamma^{-1}\iota(a)\gamma.
\]
The arrow \(\gamma\), not merely the unordered pair of CM points, is retained.

## 2. The relevant three-prime pairs are transverse

The relative-trace construction requires
\[
\iota(K)\ne\iota_\gamma(K).
\]
For the actual three-prime terms this follows from Monroe's explicit counting coordinates, not from a genericity assumption.

Monroe's Theorem 18.4 writes \(\gamma=\alpha+\beta j\), with
\[
B=K+Kj,\qquad j^2=-389d,\qquad ja=\bar a j,
\]
and introduces \(a'=-11\alpha,\ b'=-11\beta\). Its index and norm equations are
\[
n=d\,N_{K/\mathbf Q}(b'),\qquad
N_{K/\mathbf Q}(a')=11m-389n.
\]

Choose \(n=d\). Then \(N(b')=1\), so \(b'=\pm1\), while \(a'\ne0\) whenever \(11m-389d>0\). Such witnesses exist for every admissible triple:

- If \(11\nmid d\), the three primes of \(S\) are inert, so \(\chi_{-11}(d)=-1\). Since \(\chi_{-11}(-389)=-1\), the residue class \(-389d\bmod 11\) is a nonzero square. Dirichlet gives a prime \(L\equiv-389d\pmod{11}\), with \(\chi_{-11}(L)=1\) and \(r(L)=2\). Set \(m=(L+389d)/11\).
- If \(11\mid d\), set \(L=11\) and \(m=(11+389d)/11\). Then \(r(L)=1\) and the factor \(\delta(n)=2\).

In both cases Monroe's count is
\[
\delta(n)\,r(11m-389n)\,r(n/d)=2.
\]
For each counted \(\gamma\), \(N(b')=1\) and \(N(a')=L>0\), so both \(\alpha\) and \(\beta\) are nonzero.

The normalizer of \(K\) in \(B^\times\) is
\[
N_{B^\times}(K)=K^\times\sqcup K^\times j.
\]
In the decomposition \(\gamma=\alpha+\beta j\), membership in this normalizer forces \(\beta=0\) or \(\alpha=0\). Neither occurs for the witnesses above. Hence
\[
\boxed{\iota(K)\ne\iota_\gamma(K)}
\]
for the three-prime pairs in question.

This is the needed transversality statement. It also shows why the isogeny decoration is essential.

## 3. Rational relative trace: an isomorphism, not an isometry

Let \(B^0=\ker(\operatorname{trd}_B)\). Define
\[
\beta_{\gamma,x}(a,b)
=\operatorname{trd}_B\!\left(\iota(a)x\iota_\gamma(b)\right),
\qquad x\in B^0,\quad a,b\in K.
\]
Since the two embedded quadratic fields are distinct, their products span \(B\):
\[
K\cdot\iota_\gamma(K)=B.
\]
Equivalently, the multiplication map
\[
K\otimes_{\mathbf Q}K\longrightarrow B,\qquad
a\otimes b\longmapsto \iota_\gamma(b)\iota(a)
\]
is an isomorphism. The reduced-trace pairing on \(B\) is nondegenerate. Consequently
\[
B^0\xrightarrow{\sim}
\operatorname{Bil}_0(K),
\qquad
\operatorname{Bil}_0(K)=
\{\beta\in\operatorname{Hom}_{\mathbf Q}(K\otimes K,\mathbf Q):
\beta(1,1)=0\}.
\]

Use the nondegenerate field-trace pairing on \(K\) to define \(T_{\gamma,x}\in\operatorname{End}_{\mathbf Q}(K)\) by
\[
\operatorname{Tr}_{K/\mathbf Q}\!\left(aT_{\gamma,x}(b)\right)
=\beta_{\gamma,x}(a,b).
\]
Then \(\operatorname{Tr}_{K/\mathbf Q}(T_{\gamma,x}(1))=0\). Set
\[
\Phi_\gamma(x)
=T_{\gamma,x}
-\frac12\operatorname{tr}_{\mathbf Q}(T_{\gamma,x})I.
\]
This gives a canonical, pair-dependent isomorphism
\[
\boxed{\Phi_\gamma:B^0\xrightarrow{\sim}\mathfrak{sl}(K).}
\]

Proof of injectivity: if \(\Phi_\gamma(x)=0\), then \(T_{\gamma,x}=cI\). But
\[
0=\beta_{\gamma,x}(1,1)
=\operatorname{Tr}_{K/\mathbf Q}(c)=2c,
\]
so \(T_{\gamma,x}=0\), hence \(\beta_{\gamma,x}=0\). Since the product map \(K\otimes K\to B\) is onto and the reduced-trace pairing is nondegenerate, \(x=0\). Both spaces have dimension three.

The map is not an isometry for \(-\operatorname{nrd}_B\). It is a linear relative-trace correspondence. Thus the definite/split signature obstruction is avoided rather than contradicted.

## 4. Integral lift and exact Fitting index

The rational map above has a canonical integral lift after retaining the isogeny degree
\[
m=\operatorname{nrd}(\gamma).
\]
Since \(\gamma^{-1}=\bar\gamma/m\), cyclicity of reduced trace gives
\[
m\,\beta_{\gamma,x}(a,b)
=\operatorname{trd}_B\!\left(
x\,\bar\gamma\,\iota(b)\,\gamma\,\iota(a)
\right).
\]
Every factor on the right belongs to \(R\). Hence
\[
\Theta^\flat_\gamma:R^0\longrightarrow
\operatorname{Bil}_0(\mathcal O_K,\mathbf Z),
\qquad
x\longmapsto m\,\beta_{\gamma,x}
\]
is integral and injective of full rank.

Put
\[
\Lambda_\gamma
=\left\langle
\bar\gamma\,\iota(b)\,\gamma\,\iota(a):
a,b\in\mathcal O_K
\right\rangle_{\mathbf Z}
\subset R,
\qquad
I_\gamma=[R:\Lambda_\gamma].
\]
Let \(G_R=(\operatorname{trd}(r_ir_j))\) be the reduced-trace Gram matrix of an integral basis of \(R\). Since the reduced discriminant of \(R\) is \(389d\),
\[
|\det G_R|=(389d)^2.
\]
Also \(\operatorname{trd}(R)=\mathbf Z\), because \(\omega\in R\) and \(\operatorname{trd}(\omega)=1\).

The full map \(R\to(\mathcal O_K\otimes\mathcal O_K)^\vee\) has matrix \(M_\gamma^{\mathsf T}G_R\), where \(M_\gamma\) is the inclusion matrix of \(\Lambda_\gamma\subset R\). Its determinant is \((389d)^2 I_\gamma\). On the quotient by the trace-zero sublattices, evaluation at \(1\otimes1\) is multiplication by \(m\), since
\[
(m\beta_{\gamma,x})(1,1)=m\,\operatorname{trd}(x).
\]
The determinant formula for the two exact sequences therefore gives
\[
\boxed{
\left[
\operatorname{Bil}_0(\mathcal O_K,\mathbf Z):
\Theta^\flat_\gamma(R^0)
\right]
=\frac{(389d)^2 I_\gamma}{m}.
}
\]
In particular, the right side is an integer. This is the exact pair-dependent integral defect; it is not silently discarded or replaced by a universal rank-one vector.

## 5. Determinant line and the rank-two BSD block

For a rank-two lattice \(L\), the canonical adjoint identification is
\[
\Gamma^2L\simeq\mathfrak{sl}(L)\otimes\det L.
\]
The invariant trace form \(-\operatorname{tr}(XY)\) on \(\mathfrak{sl}(L)\) induces the canonical determinant pairing
\[
\delta_L:(\Gamma^2L)^{\otimes2}\longrightarrow(\det L)^{\otimes2}.
\]
For \(L=U\), its matrix in
\[
\gamma_2(P_1),\quad\gamma_2(P_2),\quad P_1P_2
\]
is
\[
\begin{pmatrix}0&1&0\\1&0&0\\0&0&-2\end{pmatrix},
\]
and the Néron–Tate scalar is \(\operatorname{Reg}_{\mathbf Q}(E)\).

The field lattice has the oriented basis \((1,\omega)\). Fix the integral frame isomorphism of free abelian groups
\[
\varphi:\mathcal O_K\xrightarrow{\sim}U,
\qquad
\varphi(1)=P_1,\quad \varphi(\omega)=P_2.
\]
This is a lattice identification, not a ring homomorphism. It induces \(\Gamma^2\varphi\) and the determinant-line map
\[
1\wedge\omega\longmapsto P_1\wedge P_2.
\]
Its square is independent of the simultaneous orientation sign. Thus the relative-trace adjoint pairing transports to the same rank-two determinant pairing as the BSD block:
\[
(\det\mathcal O_K)^{\otimes2}
\simeq(\det U)^{\otimes2}.
\]
The isogeny degree \(m\), the Fitting index above, and the modular projector normalization must all be retained in this transport. The global height theorem must justify that this chosen integral frame is the arithmetic normalization, rather than merely a convenient basis choice.
## 6. One third jet, not several unrelated corrections

Let \(W_{v,S,\gamma}(s)\) be the normalized local factors of the third-order Gross–Zagier kernel for a fixed decorated pair. In the truncated jet algebra \(\mathbf Q[s]/(s^4)\), define
\[
J_{v,S,\gamma}(s)
=\sum_{j=0}^{3}\frac{W_{v,S,\gamma}^{(j)}(0)}{j!}s^j.
\]
The complete per-pair third-order coefficient is the single expression
\[
\boxed{
6\,[s^3]\prod_v J_{v,S,\gamma}(s).
}
\]
The coefficient formula is the Leibniz rule:
\[
6[s^3]\prod_vJ_v(s)
=\sum_{\sum j_v=3}
\frac{3!}{\prod_vj_v!}\prod_v W_v^{(j_v)}(0).
\]

This simultaneously organizes:
- the three distinct simple finite zeros, giving \(6\prod_{q\in S}\ell_q\);
- the one-prime third local jet \(\ell_q\kappa_q\);
- the finite mixed second-order weights;
- the archimedean second Green coefficient \(g_2\) and its \(g_0\)-correction;
- the compact angular dilogarithm on the definite real neighbor.

No claim is made that these are all jets of one determinant matrix. They are jets of the one normalized local product, with the pair-dependent relative-trace map supplying the adjoint coefficient space.

## 7. The single global comparison theorem now has a concrete statement

The constructed algebraic object is
\[
(B_S^0,\ R^0,\ \gamma,\ \iota,\ \iota_\gamma,\
\Phi_\gamma,\ \Theta^\flat_\gamma),
\]
together with its integral defect
\[
(389d)^2I_\gamma/m.
\]
It varies with the full decorated pair \((S,\gamma)\), so the five-vector obstruction for a fixed \(q\)-only frame does not apply.

The remaining theorem is the arithmetic height realization of the sum of these pair-dependent third jets on the split modular source:
\[
\mathfrak Z^{(3)}_{f\otimes f}
\stackrel{?}{=}
\lambda_{\rm NT,U}\circ\delta_U
\quad\text{in the common determinant line}.
\]
It must prove, in one comparison, that the profile-normalized integral defects cancel to the known \(40^2=1600\) modular-projector denominator, that the real metric is the exact \(g_2\)/compact Green realization, and that the resulting scalar is the Néron–Tate regulator. If this yields \(1600\Xi_E\in\mathbf Z\), the existing interval around \(1\) forces \(\Xi_E=1\).

**Status:** the pair-dependent rational relative-trace isomorphism, its transversality for the actual three-prime witnesses, and its exact integral Fitting index are proved above. The global arithmetic height identity is not proved by these algebraic facts. This is the one remaining comparison, not a reason to reopen local-prime computations or to claim BSD prematurely.

## References

- S. Monroe, Version 15, §§17.2–18.5: https://www.academia.edu/182814262/Explicit_Kolyvagin_classes_and_the_anticyclotomic_Selmer_module_of_the_rank-two_curve_389a1_at_p_5
- S. Molina, *Ribet bimodules and the specialization of Heegner points*, Theorem 3.7 and the centralizer formula: https://upcommons.upc.edu/server/api/core/bitstreams/cbd09118-d1a8-4b5a-84b0-31d4d86e506e/content
- K. Ribet, *Bimodules and abelian surfaces*: https://math.berkeley.edu/~ribet/Articles/bimodules.pdf


## 7. Exact determinant of the trace-zero projection

The half-trace in \(\Phi_\gamma\) looks as if it should introduce another factor \(2\). On the actual three-dimensional space \(\operatorname{Bil}_0(K)\), however, that factor cancels. This can be checked explicitly.

Use the integral basis \((1,\omega)\) of \(\mathcal O_K\), with
\[
\omega=(1+\sqrt{-11})/2,\qquad
G_K=\bigl(\operatorname{Tr}_{K/\mathbf Q}(e_ie_j)\bigr)
=\begin{pmatrix}2&1\\1&-5\end{pmatrix},
\quad \det G_K=-11.
\]
A bilinear form in \(\operatorname{Bil}_0\), defined by \(\beta(1,1)=0\), has matrix
\[
B=\begin{pmatrix}0&b\\c&d\end{pmatrix}
\]
in the basis \((1,\omega)\). Its associated endomorphism is
\[
T=G_K^{-1}B
=
\begin{pmatrix}
c/11&(5b+d)/11\\
-2c/11&(b-2d)/11
\end{pmatrix}.
\]
Subtracting half the trace gives
\[
\Psi(B)=T-\tfrac12\operatorname{tr}(T)I
=
\begin{pmatrix}
(c-b+2d)/22&(5b+d)/11\\
-2c/11&-(c-b+2d)/22
\end{pmatrix}.
\]
Relative to the integral bases \((b,c,d)\) of \(\operatorname{Bil}_0\) and
\[
H=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
E=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
F=\begin{pmatrix}0&0\\1&0\end{pmatrix}
\]
of \(\mathfrak{sl}_2(\mathbf Z)\), the matrix of \(\Psi\) is
\[
\begin{pmatrix}
-1/22&1/22&1/11\\
5/11&0&1/11\\
0&-2/11&0
\end{pmatrix},
\qquad
\boxed{\det\Psi=-1/121.}
\]
In particular, the half-trace does **not** contribute an additional factor \(2\) to the determinant of the actual rank-three relative-trace map. More precisely, \(22\Psi\) has integer matrix
\[
M=\begin{pmatrix}
-1&1&2\\
10&0&2\\
0&-4&0
\end{pmatrix},
\qquad \operatorname{SNF}(M)=\operatorname{diag}(1,2,44).
\]
Thus, after integral changes of basis, the three elementary factors of \(\Psi\) are
\[
\frac1{22},\qquad\frac1{11},\qquad 2,
\]
whose product is \(1/121\). The apparent half-trace denominator is exactly offset by the factor \(2\) in the third direction; it must not be counted as an extra independent factor.

Since \(\Theta^\flat_\gamma=m\beta_\gamma\) has index
\[
\mathfrak d_{S,\gamma}=\frac{(389d)^2I_\gamma}{m}
\]
in \(\operatorname{Bil}_0\), and the domain has rank \(3\),
\[
|\det\beta_\gamma|=\frac{\mathfrak d_{S,\gamma}}{m^3}.
\]
Therefore the exact rational determinant of the pair-dependent map is
\[
\boxed{\quad
|\det\Phi_\gamma|
=\frac{\mathfrak d_{S,\gamma}}{121m^3}
=\frac{(389d)^2I_\gamma}{121m^4}.
\quad}
\]
This closes the rational determinant of \(\Phi_\gamma\) relative to the stated integral bases. The remaining index-two issue is the Kummer divided-power lattice itself; it must be combined with this exact determinant and the Hecke projection, not counted a second time through the half-trace.

There is an exact cancellation when the Kummer lattice and the adjoint form are transformed together. In the jet basis \((H,2E,F)\), the matrix of \(\Psi\) is
\[
\frac1{22}
\begin{pmatrix}
-1&1&2\\
5&0&1\\
0&-4&0
\end{pmatrix},
\]
whose integer numerator has Smith normal form \(\operatorname{diag}(1,1,44)\). Thus
\[
|\det(\Psi|_{J^2})|=\frac1{242}
=\frac12|\det\Psi|.
\]
The invariant trace-form Gram determinant is \(2\) in the divided-power adjoint basis and \(8\) in the jet sublattice basis. Therefore the determinant of the pulled-back bilinear form is identical in the two bases:
\[
2\left(\frac1{121}\right)^2
=
8\left(\frac1{242}\right)^2
=\frac2{121^2}.
\]
So the index-two change of basis does **not** create an extra factor \(4\) in this rank-three pulled-back determinant. The lattice index remains essential for integral monodromy and for the determinant line, but it must be paired with the transformed relative-trace map. In particular, one must not automatically replace the modular denominator \(1600\) by \(6400\). In particular, relative to the jet basis \(J^2\),
\[
|\det\Phi_\gamma|_{J^2}
=\frac{\mathfrak d_{S,\gamma}}{242m^3},
\qquad
\det(G_{\rm ad}|_{J^2})=8,
\]
and the exact pulled-back Gram determinant is
\[
\boxed{\quad
\det(\Phi_\gamma^*G_{\rm ad})
=
8\left(\frac{\mathfrak d_{S,\gamma}}{242m^3}\right)^2
=
2\left(\frac{\mathfrak d_{S,\gamma}}{121m^3}\right)^2.
\quad}
\]






## 8. Integral adjoint identification and one-dimensionality of the global comparison

The rank-two adjoint identification is integral, not merely rational. For
\(L=\mathbf Z e_1\oplus\mathbf Z e_2\), let
\[
f_0=\gamma_2(e_1),\quad f_1=e_1e_2,\quad f_2=\gamma_2(e_2),
\qquad \delta=e_1\wedge e_2.
\]
The map
\[
\Gamma^2L\longrightarrow\mathfrak{sl}(L)\otimes\det L
\]
given by
\[
f_0\mapsto -E_{12}\otimes\delta,\qquad
f_1\mapsto
\begin{pmatrix}1&0\\0&-1\end{pmatrix}\otimes\delta,\qquad
f_2\mapsto E_{21}\otimes\delta
\]
is an integral equivariant isomorphism. The raising operator sends
\(f_1\mapsto2f_0,\ f_2\mapsto f_1\), exactly matching
\(\operatorname{ad}(E_{12})\) on the displayed basis. Moreover, the invariant form
\(-\operatorname{tr}(XY)\) pulls back to \(\delta_L\). In the ordered basis
\((f_0,f_1,f_2)\), both have Gram matrix
\[
\begin{pmatrix}
0&0&1\\
0&-2&0\\
1&0&0
\end{pmatrix}.
\]

Using the fixed integral frame
\(\varphi:\mathcal O_K\to U\), the split adjoint module
\(\mathfrak{sl}(K)\) is therefore identified with the BSD determinant module
\(\Gamma^2U\), and its trace form is exactly \(\delta_U\). This does not make
\(\Phi_\gamma\) an isometry from the definite quaternion norm; it identifies
the *pulled-back relative-trace form* with the correct adjoint form.

There is also a representation-theoretic reduction. The \(3\)-dimensional
\(\operatorname{Sym}^2\) representation of \(\operatorname{SL}_2\) is
irreducible, and its invariant symmetric bilinear form is unique up to scalar.
Consequently, any basis-independent, Hecke-equivariant global arithmetic
pairing on \(\Gamma^2U\) with values in \((\det U)^{\otimes2}\) must have the
form
\[
\boxed{\quad
\mathcal H_{\rm ar}=c_E\,\delta_U.
\quad}
\]
The BSD comparison is therefore reduced to determining the single scalar
\(c_E\), rather than proving three independent matrix-entry identities. The
required scalar is
\[
c_E=\operatorname{Reg}_{\mathbf Q}(E).
\]
The interval for \(\Xi_E\) and the \(1600\)-integrality criterion would force
this scalar equality, but the integral Hecke-projected class establishing
\(1600\Xi_E\in\mathbf Z\) has not yet been constructed.

