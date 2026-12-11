# BSD 389a1 — explicit integral chain map for the definite triple

Date: 2026-12-11

## Scope

This note constructs an actual integral chain map from the saturated relative-trace complex for
\[
S=\{7,13,19\},\qquad
\gamma=-(10+\omega+j)/\sqrt{-11},
\]
to a global primary decomposition whose three \(S\)-adic legs are the two-copy Gross Koszul complexes. The statement is in the category of perfect complexes. The local maps are explicit after choosing bases of the rank-two Morita multiplicity modules and Koszul generators.

It does not identify this map with a morphism induced by a single global Shimura moduli object; Molina's geometric specialization is one-prime-at-a-time. No such global geometric provenance is assumed below.

## 1. The source complex and its Smith decomposition

The source is
\[
K_\gamma^{\mathrm{lin}}=
[\mathbb Z^3\xrightarrow{N}\mathbb Z^3],
\quad
N=
\begin{pmatrix}
-61154&1284121&1223080\\
305657&-16508190&-16201855\\
122308&-1223080&-1100998
\end{pmatrix}
\]
in degrees \(0,1\).

The following integral matrices have determinant \(1\):
\[
U=
\begin{pmatrix}
-116312&-23271&0\\
-1223079&-61154&-458711\\
2446160&122308&917423
\end{pmatrix},
\quad
V=
\begin{pmatrix}
1&-234803407738&-26532756153401\\
0&1&112\\
0&0&1
\end{pmatrix}.
\]
Direct multiplication gives
\[
UNV=D=\operatorname{diag}(1,A,B),
\]
where
\[
A=672581=7\cdot13\cdot19\cdot389,
\qquad
B=152003306=2\cdot7\cdot13\cdot19\cdot113\cdot389.
\]
Also
\[
V^{-1}=
\begin{pmatrix}
1&234803407738&234774486745\\
0&1&-112\\
0&0&1
\end{pmatrix}.
\]

Let
\[
P=\begin{pmatrix}0&1&0\\0&0&1\end{pmatrix}.
\]
The pair of maps
\[
f^0=PV^{-1}:\mathbb Z^3\to\mathbb Z^2,
\qquad
f^1=PU:\mathbb Z^3\to\mathbb Z^2
\]
is a chain map
\[
K_\gamma^{\mathrm{lin}}\longrightarrow
C_A\oplus C_B,
\qquad
C_c=[\mathbb Z\xrightarrow{c}\mathbb Z].
\]
Indeed,
\[
\operatorname{diag}(A,B)PV^{-1}
=PDV^{-1}
=PUN.
\]
It is a quasi-isomorphism: the omitted first Smith coordinate is the contractible complex
\([\mathbb Z\xrightarrow{1}\mathbb Z]\), and both remaining differentials are injective.

## 2. Integral CRT splitting

For squarefree \(c=\prod_{p\mid c}p\), define
\[
\rho_c^0:\mathbb Z\to\bigoplus_{p\mid c}\mathbb Z,
\quad
x\mapsto (c x/p)_{p\mid c},
\]
\[
\rho_c^1:\mathbb Z\to\bigoplus_{p\mid c}\mathbb Z,
\quad
x\mapsto (x)_{p\mid c}.
\]
These form a chain map
\[
C_c\longrightarrow\bigoplus_{p\mid c}T_p,
\qquad T_p=[\mathbb Z\xrightarrow{p}\mathbb Z].
\]
The chain identity is \(p(c/p)x=cx\) in each component. On \(H^1\), the map is the Chinese-remainder isomorphism
\[
\mathbb Z/c\mathbb Z\xrightarrow{\sim}
\bigoplus_{p\mid c}\mathbb Z/p\mathbb Z.
\]
It is therefore a quasi-isomorphism.

Applying this to \(A\) and \(B\) gives the single global perfect complex
\[
\mathscr T_S=
T_2\oplus T_7^{\oplus2}\oplus T_{13}^{\oplus2}
\oplus T_{19}^{\oplus2}\oplus T_{113}\oplus T_{389}^{\oplus2}
\]
and an integral quasi-isomorphism
\[
\boxed{K_\gamma^{\mathrm{lin}}\xrightarrow{\sim}\mathscr T_S.}
\]

For auditability, order the ten target factors as
\[
(7,13,19,389;\ 2,7,13,19,113,389).
\]
The resulting chain map is given by the following \(10\times3\) integer matrices:
\[
F^0=
\begin{pmatrix}
0&96083&-10761296\\
0&51737&-5794544\\
0&35399&-3964688\\
0&1729&-193648\\
0&0&76001653\\
0&0&21714758\\
0&0&11692562\\
0&0&8000174\\
0&0&1345162\\
0&0&390754
\end{pmatrix},
\quad
F^1=
\begin{pmatrix}
-1223079&-61154&-458711\\
-1223079&-61154&-458711\\
-1223079&-61154&-458711\\
-1223079&-61154&-458711\\
2446160&122308&917423\\
2446160&122308&917423\\
2446160&122308&917423\\
2446160&122308&917423\\
2446160&122308&917423\\
2446160&122308&917423
\end{pmatrix}.
\]
With
\[
\Delta=\operatorname{diag}(7,13,19,389,2,7,13,19,113,389),
\]
exact multiplication verifies
\[
\boxed{\Delta F^0=F^1N.}
\]
The induced map on \(H^1\) is
\[
\mathbb Z/A\oplus\mathbb Z/B
\longrightarrow
\bigoplus_{p\mid A}\mathbb Z/p
\oplus
\bigoplus_{p\mid B}\mathbb Z/p,
\]
sending each class to its residues at the prime divisors of its modulus. It is an isomorphism by CRT. Both complexes have zero \(H^0\). This proves the asserted quasi-isomorphism by an explicit chain map, not merely by comparing Smith invariants.

## 3. Local comparison with the Gross complexes

Fix \(q\in\{7,13,19\}\). In \(\mathscr T_S\otimes\mathbb Z_q\), every \(T_p\) with \(p\ne q\) is contractible because \(p\) is a unit. Exactly two factors remain:
\[
\mathscr T_S\otimes\mathbb Z_q
\simeq
[\mathbb Z_q^2\xrightarrow{qI_2}\mathbb Z_q^2].
\]

The local Gross intersection for this pair has Koszul representative
\[
G_{q,\gamma}=
[\breve{\mathbb Z}_q\xrightarrow{u_q q}\breve{\mathbb Z}_q],
\qquad u_q\in\breve{\mathbb Z}_q^\times,
\]
since \(m_q=1\). Multiplication by \(u_q\) in degree \(1\), and the identity in degree \(0\), is an integral chain isomorphism
\[
[\breve{\mathbb Z}_q\xrightarrow{q}\breve{\mathbb Z}_q]
\xrightarrow{\sim}G_{q,\gamma}.
\]
Taking two copies gives the local Gross complex with rank-two multiplicity.

More explicitly, put
\[
a_q=A/q,\qquad b_q=B/q,\qquad
R_q=\operatorname{diag}(1,a_q^{-1},b_q^{-1}).
\]
Both \(a_q,b_q\) are \(q\)-adic units. Their exact values are
\[
\begin{array}{c|cc}
q&a_q&b_q\\ \hline
7&96083&21714758\\
13&51737&11692562\\
19&35399&8000174
\end{array}
\]
Let \(W_q\) be the free rank-two local Morita multiplicity module, and choose an oriented basis isomorphism
\(\eta_q:\mathbb Z_q^2\to W_q\). The local comparison from \(K_\gamma^{\mathrm{lin}}\otimes\breve{\mathbb Z}_q\) to \(G_{q,\gamma}\otimes W_q\) is
\[
F_q^0=\eta_qPV^{-1},
\qquad
F_q^1=u_q\,\eta_q P R_q U.
\]
It is integral because \(a_q,b_q,u_q\) are units. Its chain identity is
\[
(u_q q I_2)F_q^0=F_q^1N,
\]
which follows from
\[
R_qUNV=\operatorname{diag}(1,q,q).
\]
After the integral changes of basis \((V^{-1},R_qU)\), the source is
\[
[\mathbb Z_q\xrightarrow{1}\mathbb Z_q]
\oplus
[\mathbb Z_q^2\xrightarrow{qI_2}\mathbb Z_q^2].
\]
Projection contracts the first summand and is a quasi-isomorphism onto the two Gross legs. Thus the local chain-level comparison is proved.

## 4. Determinant check and exact closure statement

The global determinant of \(\mathscr T_S\) is
\[
2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2,
\]
which is exactly \(|\det N|\). At each \(q\in S\), its local determinant valuation is \(2\), equal to
\[
2\,\operatorname{length}H^1(G_{q,\gamma})=2m_q.
\]
Consequently the symmetric third-degree contribution is
\[
3!\prod_{q\in S}(2m_q\log q)
=48\log7\log13\log19.
\]

**Conclusion.** The missing integral chain map between the saturated relative-trace perfect complex and the three two-copy local Gross complexes is now explicit and proved for this definite triple. It is noncanonical only through the usual choices of local Koszul generators and oriented bases of the rank-two multiplicity modules; these choices change the determinant trivializations by local units, not the integral determinant ideals or the third-order coefficient.

The construction is a perfect-complex/derived-category comparison. It does not assert that the map is induced by a single global Shimura moduli object, nor does it claim the full Poincaré/Selmer comparison or BSD.
