# BSD 389a1 — determinant-level construction of the quaternionic left-hand side

Date: 2026-12-11

## Scope and status

This note constructs a single global determinant line from the integral relative-trace complex, the three He–Zhu local derived intersections at \(S=\{7,13,19\}\), and the exact archimedean third-order coefficient. It is deliberately a statement about the **left-hand determinant only**.

The construction below is rigorous at the level of perfect complexes and determinant lines. It does **not** identify the resulting complex with the geometric totalization of the integral quaternionic Morita cube. That chain-level identification is not silently assumed.

## 1. The global integral relative-trace complex

Let \(L=R_S^0\) be the trace-zero lattice with basis
\[
x_1=\sqrt{-11},\quad
x_2=(5+j)/\sqrt{-11},\quad
x_3=\omega(5+j)/\sqrt{-11}-5\omega,
\]
and let \(M=\operatorname{End}_{\mathbb Z}(\mathcal O_K)^0\simeq\mathfrak{sl}_2(\mathbb Z)\), where
\(\omega=(1+\sqrt{-11})/2\). The relative-trace map
\[
\Phi_\gamma:L_{\mathbb Q}\longrightarrow M_{\mathbb Q}
\]
is the map defined by
\[
\beta_{\gamma,x}(a,b)=\operatorname{trd}(a\,x\,\gamma^{-1}b\gamma),
\qquad
\Phi_\gamma(x)=G_K^{-1}(\beta_{\gamma,x})-
\tfrac12\operatorname{tr}(G_K^{-1}\beta_{\gamma,x})I.
\]
It is injective because its determinant is nonzero.

Define the saturated integral source
\[
L^\sharp=L\cap\Phi_\gamma^{-1}(M).
\]
This is canonical relative to the integral orders \(R_S\) and
\(\operatorname{End}_{\mathbb Z}(\mathcal O_K)\). The resulting two-term
complex
\[
K_\gamma^{\mathrm{lin}}=
[L^\sharp\xrightarrow{\Phi_\gamma}M]
\]
in degrees \(0,1\) is a perfect complex over \(\mathbb Z\), with finite
cohomology only in degree \(1\).

For the test pair
\[
(a',b')=(10+\omega,1),\qquad
\gamma=-(a'+b'j)/\sqrt{-11},\qquad
(n,m)=(1729,61154),
\]
the HNF basis matrix of \(L^\sharp\) is
\[
H=
\begin{pmatrix}
61154&0&61016\\
0&1345388&1345267\\
0&0&11
\end{pmatrix}.
\]
In the standard trace-zero matrix basis \((H_0,E,F)\) of \(M\), the
matrix of \(\Phi_\gamma\) on this basis is
\[
N=
\begin{pmatrix}
-61154&1284121&1223080\\
305657&-16508190&-16201855\\
122308&-1223080&-1100998
\end{pmatrix}.
\]
Its Smith normal form is
\[
\operatorname{SNF}(N)=
\operatorname{diag}(1,672581,152003306),
\]
with
\[
672581=7\cdot13\cdot19\cdot389,\qquad
152003306=2\cdot7\cdot13\cdot19\cdot113\cdot389.
\]
Consequently
\[
H^0(K_\gamma^{\mathrm{lin}})=0,\qquad
H^1(K_\gamma^{\mathrm{lin}})
\simeq\mathbb Z/672581\oplus\mathbb Z/152003306.
\]
The determinant is
\[
\det N
=2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2.
\]
Under the canonical acyclicity trivialization over \(\mathbb Q\), the
integral determinant lattice of \(K_\gamma^{\mathrm{lin}}\) is therefore
\[
2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2\,\mathbb Z.
\]

In particular, this one global complex already accounts for the complete
integral support of the relative-trace map: \(2,7,13,19,113,389\).
The denominators at \(11\) and \(30577\) have been absorbed by the
canonical saturated source \(L^\sharp\); they do not leave residual
cokernel there.

## 2. The three local derived complexes

For \(q\in S\), let \(\mathcal M_q\) be the blow-up of the product of the
two Drinfeld formal models at its superspecial singular points. Put
\(y_i=\Phi_\gamma(x_i)\). The local complex is
\[
C_{q,\gamma}=
R\Gamma\!\left(
\mathcal M_q,\,
\mathcal O_{\mathcal Z(y_1)}
\otimes_{\mathcal O_{\mathcal M_q}}^{\mathbb L}
\mathcal O_{\mathcal Z(y_2)}
\otimes_{\mathcal O_{\mathcal M_q}}^{\mathbb L}
\mathcal O_{\mathcal Z(y_3)}
\right).
\]
The special cycles are Cartier divisors on the blown-up model, so their
structure sheaves are perfect. The triple intersection has proper
zero-dimensional support; hence \(C_{q,\gamma}\) is a perfect torsion
complex. Its rationalization is acyclic.

For this pair the local Gram invariants are \((0,2,2)\). The He–Zhu
identity gives
\[
\chi(C_{q,\gamma})=-2(q-1).
\]
Thus, with the convention
\(\det C=\bigotimes_i(\det C^i)^{(-1)^i}\), the canonical
acyclicity trivialization identifies the local determinant lattice with
\[
\det(C_{q,\gamma})_{\mathrm{int}}
=q^{2(q-1)}\breve{\mathbb Z}_q,
\]
where \(\breve{\mathbb Z}_q\) is the coefficient ring of the
He–Zhu Rapoport–Zink model. The global relative-trace complex base-changes
to this ring, and its determinant lattice becomes
\[
\det(K_\gamma^{\mathrm{lin}}\otimes\breve{\mathbb Z}_q)_{\mathrm{int}}
=q^2\breve{\mathbb Z}_q.
\]
The exact difference between the local geometric determinant and the
global relative-trace determinant is therefore
\[
q^{2(q-1)}/q^2=q^{2(q-2)}.
\]

## 3. A global perfect-complex representative of the determinant correction

For each \(q\in S\), define the explicit perfect torsion complex
\[
T_q=[\,\mathbb Z\xrightarrow{q^{\,2(q-2)}}\mathbb Z\,]
\]
in degrees \(0,1\). Its only cohomology is
\(\mathbb Z/q^{2(q-2)}\) in degree \(1\), and its determinant lattice,
under the acyclicity trivialization, is \(q^{2(q-2)}\mathbb Z_q\) at
\(q\) and a unit lattice at every other prime.

Set
\[
C_\gamma^{\mathrm{det}}
=
K_\gamma^{\mathrm{lin}}\oplus T_7\oplus T_{13}\oplus T_{19}.
\]
This is an actual perfect complex over \(\mathbb Z\), not merely a
collection of unrelated local lines. Its local determinant lattices at
\(7,13,19\) are exactly those of the three He–Zhu complexes:
\[
\det(C_\gamma^{\mathrm{det}})_{\mathrm{int},q}
=q^2q^{2(q-2)}\mathbb Z_q
=q^{2(q-1)}\mathbb Z_q.
\]
At every prime outside \(S\), its determinant lattice is the one supplied
by the global integral relative-trace complex.

Its degree-one cohomology is explicitly
\[
H^1(C_\gamma^{\mathrm{det}})
\simeq
\mathbb Z/672581
\oplus\mathbb Z/152003306
\oplus\mathbb Z/7^{10}
\oplus\mathbb Z/13^{22}
\oplus\mathbb Z/19^{34}.
\]
Therefore the single global finite determinant ideal is
\[
\boxed{
\mathfrak a_\gamma
=
2\cdot7^{12}\cdot13^{24}\cdot19^{36}
\cdot113\cdot389^2\,\mathbb Z.
}
\]
This includes the nontrivial relative-trace contributions at \(2,113,389\)
and the He–Zhu contributions at \(7,13,19\). There is no residual
determinant contribution at \(11,29,30577\) in this explicitly defined
linear determinant model.

**What this proves:** the three local derived-intersection determinant
lattices and the global integral relative-trace lattice admit one
simultaneous global perfect-complex representative. No tensor product of
lines over unrelated completions is being asserted.

**What it does not prove:** \(T_q\) is a determinant-level representative
of the local correction, not a quasi-isomorphism to \(C_{q,\gamma}\).
For a DVR, the determinant of a perfect torsion complex depends only on
its Euler characteristic, so this replacement is valid for determinant
lines; it does not identify the local cohomology modules or the geometric
path-cone complexes.

## 4. The archimedean determinant metric

For the same pair,
\[
y_\gamma=\frac{389n}{11m+389n}
=\frac{672581}{1345275},\qquad
u_\gamma=\frac{y_\gamma}{1-y_\gamma}
=\frac{672581}{672694},
\]
and
\[
G_\gamma=-\log y_\gamma
=\log\!\left(\frac{1345275}{672581}\right).
\]
The exact trilogarithmic expression is
\[
g_2(u_\gamma)
=\frac{G_\gamma^3}{6}
+\zeta(2)G_\gamma
+G_\gamma\operatorname{Li}_2(y_\gamma)
+2\operatorname{Li}_3(y_\gamma)-2\zeta(3).
\]
Accordingly, the per-pair third-order coefficient is
\[
\begin{aligned}
A_{\infty,\gamma}
={}&6g_2(u_\gamma)
+3\bigl(\gamma_E^2+\zeta(2)+\lambda(\gamma)\bigr)G_\gamma\\
={}&G_\gamma^3
+6G_\gamma\operatorname{Li}_2(y_\gamma)
+12\operatorname{Li}_3(y_\gamma)-12\zeta(3)\\
&\quad
+3\bigl(\gamma_E^2+3\zeta(2)+\lambda(\gamma)\bigr)G_\gamma.
\end{aligned}
\]
This defines an explicit real metric line on
\(\det(C_\gamma^{\mathrm{det}})_{\mathbb R}\): if \(1\) denotes the
rational determinant generator fixed by the relative-trace orientation,
set
\[
\|1\|_\infty=\exp(-A_{\infty,\gamma}).
\]
This is a determinant-level realization of the prescribed archimedean
coefficient. It is not yet a construction of a Deligne Green complex on a
global arithmetic Shimura variety.

## 5. Resulting left-hand determinant

The finite and archimedean constructions give the explicit hermitian
adelic determinant line
\[
\boxed{
\overline{\mathscr D}^{\,\mathrm{quat,det}}_\gamma
=
\left(
\mathbb Q,\,
\mathfrak a_\gamma,\,
\|1\|_\infty=e^{-A_{\infty,\gamma}}
\right).
}
\]
It is a well-defined rank-one adelic hermitian object, and its finite
determinant lattice is represented by the perfect complex
\(C_\gamma^{\mathrm{det}}\).

The construction closes the **determinant bookkeeping** of the left-hand
side for the displayed test pair. It does not yet prove that
\(C_\gamma^{\mathrm{det}}\) is the determinant image of the geometric
quaternionic derived totalization. The missing geometric assertion is a
chain-level construction of the coherent integral Morita/path-cone
complex whose local cones give the He–Zhu complexes (rather than merely
their Euler-characteristic determinant classes), together with a geometric
Deligne/Green complex inducing the displayed metric. No statement about
the Poincaré target or its comparison is made here.
