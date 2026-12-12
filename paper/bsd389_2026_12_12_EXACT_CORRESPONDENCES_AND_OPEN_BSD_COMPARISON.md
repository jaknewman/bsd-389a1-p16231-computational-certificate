# Exact determinant correspondences for the elliptic curve 389a1

## Mellin periods, modular heights, quadratic base change, and the precise remaining BSD comparison

**Working manuscript — 12 December 2026**

### Abstract

Let
\[
E/\mathbf Q:\qquad y^2+y=x^3+x^2-2x
\]
be the elliptic curve 389a1. We collect and prove a set of exact correspondences attached to this curve. First, the second central \(L\)-derivative has a convergent modular Mellin representation as a logarithmic-square period. Second, the degree-\(40\) optimal modular parametrization transports the Néron–Tate pairing to the modular Jacobian with the exact factor \(40\), and transports its rank-two determinant with factor \(1600\). Third, over \(K=\mathbf Q(\sqrt{-11})\), the Mordell–Weil lattice has an explicit index-one decomposition into the rational rank-two lattice and the rank-one quadratic-twist lattice. Fourth, the second Green coefficient occurring in the quaternionic pair kernel is an exact period of a length-three unipotent Kummer connection. Fifth, for one explicit definite triple, an integral relative-trace complex admits an explicit Smith/CRT chain equivalence to the two-copy normalized Gross complexes at the three selected primes.

These results give compatible algebraic, analytic, and local determinant structures, but they do not yet provide a single global motivic complex with compatible étale, finite-local, and Deligne realizations. We identify the desired comparison precisely and explain why it is equivalent, in the rank-two rational component, to the still-unproved BSD leading-term identity. No proof of BSD is claimed.

---

## 1. The curve and normalizations

Throughout,
\[
E:\ y^2+y=x^3+x^2-2x,\qquad N_E=389.
\]
Its minimal discriminant is \(+389\), its rational torsion subgroup is trivial, and its Mordell–Weil group has rank two with saturated basis
\[
P_1=(0,0),\qquad P_2=(1,0).
\]
We write
\[
U=E(\mathbf Q)_{\mathrm{free}}
=\mathbf ZP_1\oplus\mathbf ZP_2,
\qquad
\operatorname{Reg}_{\mathbf Q}(E)
=\det\bigl(\langle P_i,P_j\rangle_{\mathrm{NT}}\bigr)_{i,j=1}^2.
\]
The real BSD period \(\Omega_E^{\mathrm{BSD}}\) is taken over both real connected components. The associated modular form is the normalized weight-two newform \(f\) of level \(389\), and the optimal modular parametrization
\[
\pi:X_0(389)\longrightarrow E
\]
has degree \(40\) and Manin constant \(1\).

The numerical data recorded in LMFDB are useful consistency checks, but all interval statements used below are based on independent rational certificates described in the project archive. In particular, the BSD relation displayed by LMFDB is marked as a numerical comparison, not as a proof.

## 2. The exact Mellin representation of the second central derivative

Let
\[
M(s)=\int_0^\infty f(iy)y^{s-1}\,dy.
\]
The Mellin transform of a weight-two newform gives
\[
M(s)=\frac{\Gamma(s)}{(2\pi)^s}L(E,s).
\tag{2.1}
\]
The analytic rank is two, so
\[
L(E,1)=L'(E,1)=0.
\]
Differentiating (2.1) twice at \(s=1\) therefore gives
\[
M(1)=M'(1)=0,\qquad
M''(1)=\frac{L''(E,1)}{2\pi}.
\]
Consequently,
\[
\frac{L''(E,1)}2
=\pi\int_0^\infty f(iy)(\log y)^2\,dy.
\tag{2.2}
\]

Normalize the modular parametrization by
\[
\pi^*\omega_E=2\pi i f(z)\,dz.
\]
Along the positive imaginary axis put
\[
\alpha(y)=\int_0^{iy}\pi^*\omega_E
=-2\pi\int_0^y f(it)\,dt.
\]
Since
\[
d\!\left(\frac12(\log y)^2\right)
=\log y\,\frac{dy}{y},
\]
integration by parts, with vanishing endpoint terms, transforms (2.2) into
\[
\boxed{
\frac{L''(E,1)}2
=\int_0^\infty\alpha(y)\log y\,\frac{dy}{y}.
}
\tag{2.3}
\]
Equivalently,
\[
\boxed{
\frac{L''(E,1)}2
=-\frac12\int_0^{i\infty}
\pi^*\omega_E\,(\log y)^2.
}
\tag{2.4}
\]
The integrals converge at both endpoints by cuspidality and the order-two central zero. Equations (2.3)–(2.4) are exact analytic identities. They give a canonical modular-path realization of the analytic leading coefficient; they do not evaluate it in terms of a Mordell–Weil regulator.

## 3. Exact transport of the height pairing to the modular Jacobian

Put
\[
X=X_0(389),\qquad J=J_0(389).
\]
The parametrization induces homomorphisms
\[
\pi^*:E=\operatorname{Pic}^0(E)\longrightarrow J,
\qquad
\pi_*:J\longrightarrow E
\]
which are adjoint under the canonical principal polarizations and satisfy
\[
\pi_*\pi^*=[40].
\tag{3.1}
\]
Use the symmetric line bundle \(2\Theta_J\) on the principally polarized Jacobian, so that its canonical height has the same degree-two normalization as the standard elliptic canonical height. Functoriality of the Néron–Tate pairing and (3.1) give, for all \(R,S\in E(\mathbf Q)\),
\[
\boxed{
\langle\pi^*R,\pi^*S\rangle_{J,2\Theta}
=40\langle R,S\rangle_E.
}
\tag{3.2}
\]

Set \(D_i=\pi^*P_i\). Taking determinants in (3.2) yields
\[
\boxed{
\det\bigl(\langle D_i,D_j\rangle_{J,2\Theta}\bigr)
=40^2\operatorname{Reg}_{\mathbf Q}(E)
=1600\operatorname{Reg}_{\mathbf Q}(E).
}
\tag{3.3}
\]
This is an exact functorial height identity. It explains the geometric origin of the factor \(1600\). It is not an independent construction of the regulator and does not imply that \(1600\) times the analytic BSD quotient is an integer.

Combining (2.4) and (3.3), the desired archimedean comparison can be written on the modular curve as
\[
\boxed{
-\frac12\int_0^{i\infty}
\pi^*\omega_E\,(\log y)^2
\stackrel{?}{=}
\frac{\Omega_E^{\mathrm{BSD}}}{1600}
\det\bigl(\langle D_i,D_j\rangle_{J,2\Theta}\bigr).
}
\tag{3.4}
\]
By (2.4) and (3.3), (3.4) is exactly the rank-two BSD leading-term equality
\[
\boxed{
\frac{L''(E,1)}2
\stackrel{?}{=}
\Omega_E^{\mathrm{BSD}}\operatorname{Reg}_{\mathbf Q}(E).
}
\tag{3.5}
\]
Thus the modular-Jacobian formulation changes the geometric language of the comparison, but not its mathematical strength.

## 4. Quadratic base change and the exact rank-three Mordell–Weil lattice

Let
\[
K=\mathbf Q(\sqrt{-11}),\qquad E^D=E^{-11}.
\]
A convenient model for the quadratic twist is
\[
E^D:\quad
y_D^2+y_D=x_D^3-11x_D^2-242x_D-333.
\]
The point
\[
Q_D=\left(-\frac{11}{4},\frac{117}{8}\right)
\]
generates the rank-one Mordell–Weil group of the twist. Under the twisting isomorphism its image is
\[
S=\left(\frac14,-\frac12+\frac{\sqrt{-11}}8\right)\in E(K),
\qquad
S^\sigma=-S.
\tag{4.1}
\]
Direct substitution verifies that \(S\) lies on \(E\).

The restriction-of-scalars isogeny
\[
E\times E^D\longrightarrow \operatorname{Res}_{K/\mathbf Q}E
\]
has cokernel on rational points killed by \(2\). The \(2\)-division polynomial of \(E\) is
\[
4X^3+4X^2-8X+1;
\]
it is irreducible over \(\mathbf Q\), and its splitting field has unique quadratic subfield \(\mathbf Q(\sqrt{389})\). Hence \(E(K)[2]=0\).

To prove that the displayed lattice is \(2\)-saturated, suppose \(2T=R\) for one of the seven nonzero classes
\[
R=aP_1+bP_2+cS,\qquad (a,b,c)\in\{0,1\}^3\setminus\{(0,0,0)\}.
\]
If \(x_R\) is the \(x\)-coordinate of \(R\), then \(x(T)\) is a root of
\[
F_R(X)=
(3X^2+2X-2)^2
-(x_R+1+2X)(4X^3+4X^2-8X+1).
\tag{4.2}
\]
For rational \(x_R\), reduction of \(F_R\) at the indicated prime is irreducible of degree four. For nonrational \(x_R\), a root in \(K\) would force the norm polynomial \(F_RF_R^\sigma\) to have a factor of degree at most two over \(\mathbf Q\). The exact reductions are:

| Class \(R\) | Prime | Exact reduction certificate |
|---|---:|---|
| \(S\), \(P_2\), \(P_1+P_2\) | \(3\) | \(X^4-X^3-1\) irreducible |
| \(P_1\) | \(23\) | \(X^4+4X^2-2X+3\) irreducible |
| \(P_2+S\) | \(23\) | (X^4+3X^3+7X^2-8X-2)(X^4-4X^3+6X+2), both factors irreducible |
| \(P_1+S\) | \(23\) | (X^4+3X^3+7X^2-8X-2)(X^4-3X^3+X^2+4X+8), both factors irreducible |
| \(P_1+P_2+S\) | \(29\) | norm polynomial is \((X^4-7X^3+10X^2+13X-11)^2\), with irreducible quartic factor |

Thus none of the seven nonzero classes is divisible by \(2\) in \(E(K)\). Since the quotient by the displayed lattice is killed by \(2\), we obtain
\[
\boxed{
E(K)_{\mathrm{free}}
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS.
}
\tag{4.3}
\]
In particular, the index is exactly one.

The \(+1\) and \(-1\) eigenspaces for \(\sigma\) are orthogonal under the absolute Néron–Tate pairing. Hence the absolute height matrix is block diagonal, with rank-two block from \(E/\mathbf Q\) and rank-one block from \(E^D/\mathbf Q\). The standard BSD regulator over the degree-two field multiplies each height entry by \(2\); since the rank is three,
\[
\boxed{
\operatorname{Reg}^{\mathrm{BSD}}_K(E)
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
\widehat h_{E^D}(Q_D).
}
\tag{4.4}
\]

Artin formalism gives the identity of \(L\)-functions
\[
L(E/K,s)=L(E/\mathbf Q,s)L(E^D/\mathbf Q,s).
\tag{4.5}
\]
The analytic orders of the two factors are two and one. Therefore the factorial-normalized leading coefficients satisfy the exact identity
\[
\boxed{
\frac{L^{(3)}(E/K,1)}{3!}
=
\frac{L''(E,1)}{2!}\,L'(E^D,1).
}
\tag{4.6}
\]
No extra factor of \(3\) occurs in this normalization.

With the discriminant-normalized BSD periods,
\[
\Omega_{E/K}^{\mathrm{BSD}}
=\frac12\Omega_E^{\mathrm{BSD}}\Omega_{E^D}^{\mathrm{BSD}}.
\tag{4.7}
\]
Consequently, if all three BSD leading-term formulas hold and
\[
B_F=\frac{|\Sha(E/F)|\prod_v c_v(E/F)}
{|E(F)_{\mathrm{tors}}|^2},
\]
then their period and regulator factors force
\[
\boxed{
B_K=\frac14 B_{\mathbf Q}(E)B_{\mathbf Q}(E^D).
}
\tag{4.8}
\]
Equation (4.8) is conditional on the three BSD formulas; it is not an unconditional identity between the Tate–Shafarevich groups.

### Remark 4.1. The ordinary Heegner trace

Since \(L'(E/K,1)=0\), the classical Gross–Zagier formula makes the ordinary Heegner trace torsion. In this example \(E(K)_{\mathrm{tors}}=0\): reduction at the two split good primes \(5\) and \(23\) gives \(\#E(\mathbf F_5)=9\) and \(\#E(\mathbf F_{23})=28\), so the torsion order divides \(\gcd(9,28)=1\). Thus the ordinary trace is the identity. This explains why the rank-three problem cannot be solved by simply reusing the ordinary first-derivative Heegner point.

## 5. The correct first-order Kato derivative in algebraic rank two

Under the cohomological freeness and Euler-system hypotheses in Burns–Kurihara–Sano, the Iwasawa–Darmon derivative of Kato's Euler-system class has augmentation order \(r-1\), where \(r\) is the algebraic rank. In particular, in rank two the cohomological derivative is first order:
\[
z_p\in I H_p,\qquad
\kappa_p(z_p)\in (H_p/IH_p)\otimes I/I^2.
\tag{5.1}
\]
This is the correct order for the Kato class. It must not be confused with the order-two vanishing of the complex \(L\)-function.

The distinction can be seen in a purely algebraic two-stage identity. Let \(\Lambda=R[[T]]\), let \(H\) be a finite free \(\Lambda\)-module on which \(T\) acts injectively, and suppose
\[
z=Tw,\qquad \mathcal L(w)=Ta(T)
\]
for a \(\Lambda\)-linear regulator \(\mathcal L:H\to\Lambda\). If \(u(T)\in\Lambda^\times\), then
\[
F(T)=u(T)\mathcal L(z)=T^2u(T)a(T),
\]
and hence
\[
\boxed{
[T^2]F(T)=u(0)a(0).
}
\tag{5.2}
\]
Thus an order-one cohomological derivative can produce an order-two analytic coefficient after applying a regulator with one further zero. This is a formal identity under the displayed hypotheses; it does not prove that the required second vanishing or its archimedean comparison holds for 389a1.

Burns–Kurihara–Sano formulate the corresponding leading-term comparison as the Generalized Perrin–Riou conjecture. Their order-of-vanishing result and the construction of the Iwasawa–Darmon derivative provide the correct first-order framework. The rank-two leading-term identity remains conjectural in general. Moreover, their finite-level BSD element is introduced under a finiteness hypothesis on the relevant \(p\)-primary Tate–Shafarevich group. It therefore cannot be used circularly as an independent proof of that finiteness.

## 6. The second Green coefficient as a Kummer period

We now record the exact local archimedean object that occurs in the quaternionic pair kernel. For \(u>0\), put
\[
G_0=\log(1+u^{-1}),\qquad
r_u(t)=\frac{t(u+t)}{u(1-t)},\qquad
\eta_u=\frac{dt}{u+t}.
\]
Define
\[
\Pi_u(s)=\int_0^1 r_u(t)^s\,\eta_u.
\tag{6.1}
\]
The involution
\[
t\longmapsto t^*=\frac{u(1-t)}{u+t}
\]
reverses the interval, preserves \(\eta_u\) with orientation reversal, and sends \(r_u\) to \(r_u^{-1}\). Therefore \(\Pi_u(s)\) is even and \(\Pi'_u(0)=0\).

The Green-coordinate convolution identity is
\[
\Pi_u(s)=\Gamma(1+s)\Gamma(1-s)g(u,s),
\qquad
g(u,s)=g_0(u)+s^2g_2(u)+O(s^4),
\]
with \(g_0(u)=G_0\). Since
\[
\Gamma(1+s)\Gamma(1-s)
=1+\zeta(2)s^2+O(s^4),
\]
we get the exact period formula
\[
\boxed{
g_2(u)=
\frac12\int_0^1\log^2(r_u(t))\,\frac{dt}{u+t}
-\zeta(2)\log(1+u^{-1}).
}
\tag{6.2}
\]

There is an algebraic unipotent connection behind the non-gamma part of (6.2). Let
\[
U_u=\mathbf P^1_{\mathbf Q}\setminus\{0,1,-u,\infty\},
\qquad
\omega_u=d\log r_u.
\]
On the trivial rank-three bundle over \(U_u\), consider
\[
\nabla=d-N\omega_u,\qquad
N=
\begin{pmatrix}
0&1&0\\
0&0&1\\
0&0&0
\end{pmatrix}.
\tag{6.3}
\]
Its horizontal section contains the coefficients
\[
1,\quad \log r_u,\quad \frac12(\log r_u)^2.
\]
Pairing the top divided-power coefficient with \(\eta_u\) gives the first term in (6.2); the correction \(-\zeta(2)g_0(u)\) is fixed by the universal gamma factor. Thus \(g_2\) is an exact length-three Kummer period on a four-punctured projective line.

Equivalently, if \(y=u/(1+u)\) and \(G=-\log y\), the same function has the closed form
\[
\boxed{
g_2(u)=
\frac{G^3}{6}+\zeta(2)G
+G\operatorname{Li}_2(y)
+2\operatorname{Li}_3(y)-2\zeta(3).
}
\tag{6.4}
\]
The Mellin representation (2.4) and the Kummer period (6.2) are two different archimedean constructions. No morphism identifying them has been established.

## 7. Quaternionic relative trace and its integral defect

Let \(K=\mathbf Q(\sqrt{-11})\), let \(B\) be the definite quaternion algebra ramified at \(S\cup\{\infty\}\), and let \(R\) be the oriented Eichler order of level \(389\) and reduced discriminant \(389d\), where \(d=\prod_{q\in S}q\). Fix an optimal embedding \(\iota:\mathcal O_K\hookrightarrow R\). For a nonzero isogeny decoration \(\gamma\in R\), define
\[
R_\gamma=\gamma^{-1}R\gamma,\qquad
\iota_\gamma(a)=\gamma^{-1}\iota(a)\gamma.
\]
For the transverse CM pairs occurring in the three-prime terms, the two embedded quadratic fields are distinct.

Write \(B^0\) for the trace-zero subspace and
\[
\operatorname{Bil}_0(K)=
\{\beta:K\otimes_{\mathbf Q}K\to\mathbf Q
\text{ bilinear}:\beta(1,1)=0\}.
\]
The reduced-trace pairing defines
\[
\beta_{\gamma,x}(a,b)
=\operatorname{trd}_B\bigl(\iota(a)x\iota_\gamma(b)\bigr).
\]
Transversality implies that products of the two embedded quadratic fields span \(B\), so reduced-trace nondegeneracy gives a rational isomorphism
\[
B^0\xrightarrow{\sim}\operatorname{Bil}_0(K).
\]
Using the field-trace pairing to identify bilinear forms with endomorphisms of \(K\), and subtracting half the scalar trace, gives the pair-dependent adjoint correspondence
\[
\boxed{
\Phi_\gamma:B^0\xrightarrow{\sim}\mathfrak{sl}(K).
}
\tag{7.1}
\]
This is a linear correspondence, not an isometry.

Let \(m=\operatorname{nrd}(\gamma)\), and let
\[
\Lambda_\gamma=
\left\langle
\bar\gamma\,\iota(b)\,\gamma\,\iota(a):
a,b\in\mathcal O_K
\right\rangle_{\mathbf Z}
\subset R,
\qquad
I_\gamma=[R:\Lambda_\gamma].
\]
The identity \(\gamma^{-1}=\bar\gamma/m\) gives an integral map
\[
\Theta^\flat_\gamma:R^0\longrightarrow\operatorname{Bil}_0(\mathcal O_K,\mathbf Z),
\qquad
x\longmapsto m\,\beta_{\gamma,x}.
\]
The reduced-trace Gram determinant of \(R\) is \((389d)^2\). Comparing the full lattices and their trace-zero sublattices yields
\[
\boxed{
\left[
\operatorname{Bil}_0(\mathcal O_K,\mathbf Z):
\Theta^\flat_\gamma(R^0)
\right]
=\frac{(389d)^2I_\gamma}{m}.
}
\tag{7.2}
\]
This is the exact pair-dependent integral defect. In particular, the rational relative-trace isomorphism does not discard the isogeny degree or its lattice index.

## 8. An explicit integral chain equivalence for one definite triple

Take
\[
S=\{7,13,19\},\qquad d=1729,
\]
and
\[
\gamma=-\frac{10+\omega+j}{\sqrt{-11}},
\qquad \omega=\frac{1+\sqrt{-11}}2,
\qquad \operatorname{nrd}(\gamma)=61154.
\]
For the saturated relative-trace source, the resulting two-term complex is
\[
K_\gamma^{\mathrm{lin}}=
[\mathbf Z^3\xrightarrow{N}\mathbf Z^3]
\]
with
\[
N=
\begin{pmatrix}
-61154&1284121&1223080\\
305657&-16508190&-16201855\\
122308&-1223080&-1100998
\end{pmatrix}.
\tag{8.1}
\]
The following matrices are unimodular:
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
UNV=\operatorname{diag}(1,A,B),
\]
where
\[
A=672581=7\cdot13\cdot19\cdot389,\qquad
B=152003306=2\cdot7\cdot13\cdot19\cdot113\cdot389.
\tag{8.2}
\]
Let
\[
P=
\begin{pmatrix}
0&1&0\\
0&0&1
\end{pmatrix},
\qquad
C_c=[\mathbf Z\xrightarrow{c}\mathbf Z].
\]
Then
\[
f^0=PV^{-1},\qquad f^1=PU
\]
define a chain map
\[
K_\gamma^{\mathrm{lin}}\longrightarrow C_A\oplus C_B.
\]
The chain identity is
\[
\operatorname{diag}(A,B)PV^{-1}=PUN.
\]
The omitted first Smith coordinate is the contractible complex \([\mathbf Z\xrightarrow{1}\mathbf Z]\), so this is a quasi-isomorphism.

For squarefree \(c\), the maps
\[
\rho_c^0(x)=\left(\frac{c}{p}x\right)_{p\mid c},
\qquad
\rho_c^1(x)=(x)_{p\mid c}
\]
give a chain quasi-isomorphism
\[
C_c\longrightarrow\bigoplus_{p\mid c}[\mathbf Z\xrightarrow{p}\mathbf Z].
\]
The degree-one map is the Chinese-remainder isomorphism on cohomology. Applying it to both \(A\) and \(B\) gives
\[
\boxed{
K_\gamma^{\mathrm{lin}}\simeq
T_2\oplus T_7^{\oplus2}\oplus T_{13}^{\oplus2}
\oplus T_{19}^{\oplus2}\oplus T_{113}\oplus T_{389}^{\oplus2},
}
\tag{8.3}
\]
where \(T_p=[\mathbf Z\xrightarrow{p}\mathbf Z]\).

At each \(q\in\{7,13,19\}\), the localization of (8.3) has exactly two noncontractible copies of \([\mathbf Z_q\xrightarrow{q}\mathbf Z_q]\). These are chain-equivalent to the two-copy normalized Gross Koszul models for this definite triple. The determinant is
\[
|\det N|
=2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2.
\tag{8.4}
\]
This is an explicit integral chain-level correspondence for one triple. It does not identify the source with a global geometric totalization, and it does not map it to the Bloch–Kato Selmer complex.

## 9. Determinant representation constraints

For a rank-two lattice \(U\), the divided-square module has a canonical adjoint description
\[
\Gamma^2U\simeq\mathfrak{sl}(U)\otimes\det U.
\]
The invariant trace form on \(\mathfrak{sl}(U)\) induces a canonical determinant pairing
\[
\delta_U:(\Gamma^2U)^{\otimes2}
\longrightarrow(\det U)^{\otimes2}.
\]
In the basis
\[
\gamma_2(P_1),\quad\gamma_2(P_2),\quad P_1P_2,
\]
its matrix is
\[
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\tag{9.1}
\]
The three-dimensional symmetric-square representation is irreducible, so an invariant symmetric form is unique up to scalar. Therefore any genuinely equivariant rank-two arithmetic pairing of this type must be a scalar multiple of \(\delta_U\). This is a uniqueness theorem, not an existence theorem; the scalar is not determined by representation theory.

For a rank-three lattice \(M\), there is likewise a canonical primitive determinant map
\[
\delta_M:(\Gamma^2M)^{\otimes3}\longrightarrow(\det M)^{\otimes2},
\]
characterized on pure divided squares by
\[
\delta_M\bigl(\gamma_2(P)\otimes\gamma_2(Q)\otimes\gamma_2(R)\bigr)
=(P\wedge Q\wedge R)^{\otimes2}.
\tag{9.2}
\]
A trilinear functional factors through \(\delta_M\) if and only if it annihilates \(\ker\delta_M\). Equivalently, there must be a single scalar \(c\) such that its value on every pure divided-square triple is
\[
c\,\det(P,Q,R)^2.
\tag{9.3}
\]
This is a finite algebraic criterion for a proposed Heegner functional to descend to the Mordell–Weil determinant line. The required global Heegner functional has not yet been constructed.

## 10. Why the global comparison morphism is not yet available

The constructions above live in several different categories:

1. the modular Mellin period is a real period of a modular differential along a path on \(X_0(389)\);
2. the Néron–Tate regulator is a metric on the determinant of the Mordell–Weil lattice;
3. the Kummer connection in Section 6 is a local de Rham/Betti object depending on a rational pair parameter \(u\);
4. the relative-trace and Gross complexes in Section 8 are integral perfect complexes for a fixed decorated quaternionic pair;
5. the Selmer determinant is a \(p\)-adic determinant line obtained from a global Galois complex and its local conditions.

A morphism between determinant lines can always be chosen after choosing generators of one-dimensional rational vector spaces. Such a choice is not the desired theorem. The required morphism must arise from one integral global source and must be compatible with all finite localizations, the étale realization, and the archimedean Deligne/Green realization.

In particular, the explicit chain map in Section 8 ends at normalized Gross Koszul models, not at the Bloch–Kato Selmer complex. The Kummer connection in Section 6 gives the correct local Green period, but no map from its globalized version to the Mordell–Weil determinant has been constructed. The ordinary Poincaré biextension gives the Néron–Tate bilinear pairing, but it does not identify the higher Gross–Green coefficients with that pairing.

The missing object would have to be a single integral motivic or derived arithmetic complex \(C_{\mathrm{Heg}}^{(3)}\), with compatible maps
\[
C_{\mathrm{Heg},p}^{(3)}
\longrightarrow C_{f,p}(E)
\]
for the étale/Selmer realization and
\[
C_{\mathrm{Heg},\infty}^{(3)}
\longrightarrow C_{\mathcal D,\infty}
\]
for the Deligne/Green realization. Its determinant would have to map to the Néron–Tate determinant and have real regulator equal to the Mellin period (2.4), with one common rational normalization. The local complexes and periods in this paper are candidates for its realizations, but they do not construct the source or the comparison maps.

There is also no shortcut through the modular degree. The factor \(1600=40^2\) in (3.3) is a functorial height factor. It does not establish
\[
1600\Xi_E\in\mathbf Z,\qquad
\Xi_E=
\frac{L''(E,1)/2}
{\Omega_E^{\mathrm{BSD}}\operatorname{Reg}_{\mathbf Q}(E)}.
\tag{10.1}
\]
Indeed, the certified interval
\[
0.9999230069151<\Xi_E<1.0000761857286
\tag{10.2}
\]
implies, for every integer \(1\le D\le12988\),
\[
D\Xi_E\in\mathbf Z\quad\Longleftrightarrow\quad\Xi_E=1.
\tag{10.3}
\]
Thus the proposed bounded-denominator assertion is already logically equivalent to the exact BSD equality at the precision of the present interval. It is not an independently easier consequence of the modular projector.

The p-adic leading-term comparison cannot fill this gap by itself. In rank two, the Kato cohomology derivative is first order in the augmentation ideal, and the second-order analytic coefficient arises only after a further regulator operation. The Generalized Perrin–Riou leading-term comparison of Burns–Kurihara–Sano is conjectural in this rank-two setting. It does not provide an unconditional identification of the real Mellin period with the Néron–Tate determinant.

We therefore record the remaining comparison as the single open identity
\[
\boxed{
-\frac12\int_0^{i\infty}
\pi^*\omega_E\,(\log y)^2
=
\frac{\Omega_E^{\mathrm{BSD}}}{1600}
\det\bigl(\langle\pi^*P_i,\pi^*P_j\rangle_{J,2\Theta}\bigr).
}
\tag{10.4}
\]
By Sections 2 and 3, this is precisely the rank-two BSD leading-term identity for 389a1. The paper does not claim it.

---

## 11. Certified numerical enclosure

Independent exact-rational certificates in the accompanying repository give
\[
4.98042512171011014
<\Omega_E^{\mathrm{BSD}}<
4.98042512171011016
\]
and
\[
0.1524560923844
<\operatorname{Reg}_{\mathbf Q}(E)
<0.1524641863095.
\]
A separate exact-integer Mellin computation gives
\[
0.759278<
\frac{L''(E,1)}2
<0.759354.
\]
Combining the three rational enclosures yields (10.2). The displayed decimal endpoints are outward truncations of rational inequalities. These computations establish a very narrow interval around \(1\); they do not establish rationality, integrality, finiteness of \(\Sha\), or the BSD equality.

The exact scripts are:
- verification/bsd389_real_period_agm_cert_2026_12_02.py;
- verification/bsd389_real_regulator_resultant_cert_2026_12_02.py;
- verification/bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py;
- verification/bsd389_full_archimedean_reconstruction_gate_2026_12_02.py.

## 12. Conclusion

The following correspondences are established in this dossier:

- the exact Mellin/logarithmic-square representation of \(L''(E,1)/2\);
- the exact factor-\(40\) height transfer and factor-\(1600\) determinant transfer to \(J_0(389)\);
- the exact index-one decomposition of \(E(K)_{\mathrm{free}}\) for \(K=\mathbf Q(\sqrt{-11})\);
- the exact factorial-normalized third-derivative factorization under quadratic base change;
- the exact Kummer-period realization of the second Green coefficient \(g_2\);
- the pair-dependent rational relative-trace isomorphism and its integral Fitting defect;
- an explicit integral Smith/CRT chain equivalence for the definite triple \(\{7,13,19\}\);
- the canonical determinant representation maps and the precise factorization criterion for a proposed rank-three arithmetic pairing.

The missing statement is not another local computation. It is the construction of one global integral object whose finite étale and archimedean realizations are the objects above and whose determinant comparison is (10.4). Until that morphism is constructed and proved compatible, BSD for 389a1 is not declared closed.

---

## References

1. LMFDB Collaboration, *Elliptic curve 389.a1*, including the minimal model, Mordell–Weil data, modular degree, Manin constant, periods, and numerical BSD comparison: https://www.lmfdb.org/EllipticCurve/Q/389a1/
2. J. E. Cremona, *Elliptic curve data*, all-generators files for conductors \(0\)–\(9999\) and \(40000\)–\(49999\): https://github.com/JohnCremona/ecdata
3. D. Burns, M. Kurihara, T. Sano, *On derivatives of Kato's Euler system for elliptic curves*, Journal of the Mathematical Society of Japan 76 (2024), 855–919, DOI: 10.2969/jmsj/90699069. In particular, Conjecture 1.1 and Conjecture 4.8 formulate the relevant leading-term comparison.
4. S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at \(p=5\)*, Version 15, 3 December 2026, DOI: 10.5281/zenodo.24812054.
5. Project archive and exact verification scripts: https://github.com/jaknewman/bsd-389a1-p16231-computational-certificate

### Status declaration

This is a research manuscript recording exact correspondences and a precise open comparison. It is **not** a proof of the Birch–Swinnerton-Dyer conjecture for 389a1, nor a claim that the global motivic-to-Selmer/Deligne morphism has been constructed.
