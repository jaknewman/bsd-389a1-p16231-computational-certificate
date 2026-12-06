# BSD 389a1 — rank-three special-homomorphism construction for the arithmetic comparison

**Date:** 2026-12-06  
**Scope:** construct the rank-three quadratic lattice attached to each definite quaternionic pair, identify the exact local geometric theorem that can realize rank-three intersections, and formulate the global arithmetic comparison. This note does **not** claim the missing global moduli interpretation or BSD formula has been proved.

## 1. The target is a rank-three arithmetic intersection

For \(E=389a1\), \(K=\mathbf Q(\sqrt{-11})\), the unresolved comparison is the arithmetic part of Monroe v15, Conjecture 17.4(b), equivalently Question 17.5:
\[
\text{complete third-order Heegner-pair sum}
\stackrel{?}{=}
C_{\mathrm{BSD}}\,
\det\big(\langle P_i,P_j\rangle_{\mathrm{NT},K}\big)_{1\le i,j\le3},
\]
with \(C_{\mathrm{BSD}}\) fixed by the standard period, measure, Tamagawa and torsion normalizations in that conjecture.

The aim here is to replace a scalar pair weight by a geometric object of rank three.

## 2. A canonical rank-three lattice attached to a definite pair

Let \(S\) be an odd-cardinality set of inert primes (with the allowed ramified prime \(11\)), let \(d=\prod_{q\in S}q\), and use the quaternion algebra
\[
B_S=K+Kj,\qquad j^2=-389d,\qquad ja=\bar a j,
\quad a=\sqrt{-11}.
\]
Write
\[
\gamma=\alpha+\beta j\in R_S,\qquad
m=\operatorname{nrd}(\gamma)
=N(\alpha)+389d\,N(\beta),
\]
and put
\[
A=N(\alpha)-389d\,N(\beta).
\]
Theorem 18.4 of Monroe gives the index
\[
n=11d\,N(\beta)
\]
and the angle relation
\[
\sin^2\theta_\gamma=\frac{389d\,N(\beta)}m,
\qquad
\cos(2\theta_\gamma)=\frac A m.
\]
In particular,
\[
m^2-A^2=4\cdot389d\,N(\alpha)N(\beta).
\tag{2.1}
\]

Consider the three elements of the left-right \(K\)-bimodule \(B_S\):
\[
x_0=\gamma,\qquad x_1=\gamma a,\qquad x_2=a\gamma.
\]
They are the natural three special-homomorphism directions: the quasi-isogeny itself, followed by the source CM action, and preceded by the target CM action.

Give \(B_S\) the reduced-norm quadratic form \(q(x)=\operatorname{nrd}(x)\), with polar form
\[
(x,y)=\frac12\operatorname{trd}(x\bar y).
\]
Using \(a^2=-11\), \(ja=-aj\), and \(\gamma=\alpha+\beta j\), direct multiplication gives
\[
\begin{aligned}
q(x_0)&=m,\\
q(x_1)&=q(x_2)=11m,\\
(x_0,x_1)&=(x_0,x_2)=0,\\
(x_1,x_2)&=11A.
\end{aligned}
\]
Thus the rank-three lattice
\[
L_\gamma=\mathbf Zx_0+\mathbf Zx_1+\mathbf Zx_2
\]
has Gram matrix
\[
\boxed{
T_\gamma=
\begin{pmatrix}
m&0&0\\
0&11m&11A\\
0&11A&11m
\end{pmatrix}.
}
\tag{2.2}
\]
For \(\alpha\beta\ne0\), it is nondegenerate, and
\[
\boxed{
\det T_\gamma
=121m(m^2-A^2)
=44\cdot389\,m\,n\,N(\alpha).
}
\tag{2.3}
\]
The sign of the off-diagonal entries changes if the orientation of the source/target convention is reversed; the determinant and local isometry class do not.

This construction is intrinsic to the pair \((\gamma,a)\). It is not yet a moduli interpretation: it is the explicit quadratic datum that a moduli interpretation must realize.

## 3. The exact local geometric input: rank-three derived intersections

He–Zhu, *Kudla–Rapoport conjecture for the product of Drinfeld spaces*, arXiv:2612.03101 (December 2026), constructs special divisors \(Z(x)\) on the product of two Drinfeld spaces and their regularized blow-up. For a nondegenerate rank-three lattice \(L=\langle x_1,x_2,x_3\rangle\) in the relevant four-dimensional quadratic space, the derived intersection is
\[
\operatorname{Int}_Z(L)
=
\chi\!\left(
\mathcal M,\,
\mathcal O_{Z(x_1)}
\otimes_{\mathcal O_{\mathcal M}}^{\mathbf L}
\mathcal O_{Z(x_2)}
\otimes_{\mathcal O_{\mathcal M}}^{\mathbf L}
\mathcal O_{Z(x_3)}
\right).
\]
Their main theorem identifies this with the derivative of the corresponding local representation density:
\[
\boxed{
\operatorname{Int}_Z(L)
=
\partial\operatorname{Den}_{2,2}^{-,-}(L).
}
\tag{3.1}
\]
This is exactly the type of local object required for a rank-three arithmetic intersection. It is an available theorem, not a conjectural local calculation.

The necessary dictionary for the present problem is now precise:

1. At each finite place \(q\), construct an isometric realization of \(L_\gamma\otimes\mathbf Q_q\) in the local special-homomorphism quadratic space of an integral model of the relevant product of Shimura curves.
2. Identify its integral lattice \(L_{\gamma,q}\), not merely its rational span.
3. Prove that the local density derivative in (3.1), with the correct measure and level-\(389\) test function, is exactly the local factor in Monroe's pair formula.

The theorem of He–Zhu applies to odd residue characteristic. A global construction must also supply the appropriate integral model at \(2\) and the corrected factor at \(11\); neither is silently covered by (3.1).

## 4. Why the three-prime term has rank-three intersection shape

For \(q\in S\), Monroe defines
\[
\ell_q=2m_q\log q,\qquad
m_q=\frac{v_q(n)+1}{2}.
\]
The local vanishing factor is odd and has first Taylor term \(\ell_qs\). Hence for \(|S|=3\),
\[
\left.\frac{d^3}{ds^3}
\prod_{q\in S}\big(\ell_qs+O(s^3)\big)
\right|_{s=0}
=
6\prod_{q\in S}\ell_q.
\tag{4.1}
\]
This is the fully mixed third-order contribution. The factor \(3!\) is forced by the third derivative; it is not an empirical coefficient.

Equation (4.1) is the local tensor-product pattern expected from three derived intersection directions. It explains the shape of the \(|S|=3\) term, but by itself does not identify the integral lattices \(L_{\gamma,q}\) or prove the global comparison.

## 5. The global object to construct

The natural candidate is a genus-three arithmetic special-cycle series on an integral model of a product of two Shimura curves (or its required inner form). For each pair and \(\gamma\), its coefficient should be the derived intersection associated with \(L_\gamma\):
\[
\widehat{\mathcal Z}^{(3)}(L_\gamma)
=
\widehat{\mathcal O}_{Z(x_0)}
\otimes^{\mathbf L}
\widehat{\mathcal O}_{Z(x_1)}
\otimes^{\mathbf L}
\widehat{\mathcal O}_{Z(x_2)}.
\]
The hat denotes the arithmetic/Green refinement, not an ordinary algebraic intersection alone.

Its archimedean Green component must be Monroe's explicit \(g_2(u)\) in the indefinite case and the compact angular dilogarithmic term in the definite case. Its finite components must be the local derived intersections (3.1) and their \(2\)- and \(11\)-adic analogues.

Summing over the CM-pair data and the quaternionic elements of norm \(m\) should produce a global arithmetic theta series
\[
\widehat\Theta^{(3)}(q)
=
\sum_{m\ge1}
\left(
\sum_{(z,w,\gamma):\,\operatorname{nrd}(\gamma)=m}
\widehat{\mathcal Z}^{(3)}(L_\gamma)
\right)q^m.
\]
The sought comparison is the identity of its \(f\otimes f\)-isotypic arithmetic degree with the determinant line of \(E(K)\):
\[
\boxed{
\widehat{\deg}\!\left(
e_f\otimes e_f\,\widehat\Theta^{(3)}
\right)
=
C_{\mathrm{BSD}}\,
\det_{\mathbf Z}\big(E(K)_{\mathrm{free}}\big)_{\mathrm{NT}}.
}
\tag{5.1}
\]
Because the Mordell–Weil lattice has already been shown to have basis \(P_1,P_2,S\), the determinant on the right is unambiguous and has no unknown lattice index.

## 6. Exact status: what is constructed and what remains

**Constructed exactly**
- The rank-three quadratic lattice \(L_\gamma\) attached to each quaternionic pair, with Gram matrix (2.2) and determinant (2.3).
- The third-order factorization (4.1) of the three-prime contribution.
- An existing local theorem (3.1) realizing rank-three special cycles as derivatives of local representation densities at odd primes.

**Still to prove**
- A global moduli problem whose special-homomorphism lattice is \(L_\gamma\), including the definite \(|S|=3\) cases.
- The integral local embedding and density identity matching \(L_{\gamma,q}\) to every Monroe local factor, including \(2\) and \(11\).
- The archimedean Green-current identification with the already explicit \(g_2\) and compact angular term.
- The global arithmetic theta/height identity (5.1), independently of \(L\)-functions.

The last item is the arithmetic higher Gross–Zagier theorem itself. Monroe states that, once the analytic identity is supplied, this comparison is equivalent to BSD for \(E/K\). The construction above makes its required rank-three geometry explicit; it does not claim that the global theorem has been proved.


## 7. Clifford invariant: why the ordinary modular-surface cycle is insufficient for \(|S|=3\)

Put \(\delta=389d\). The three vectors diagonalize as
\[
x_0=\gamma,\qquad x_1+x_2=2\alpha a,\qquad
x_1-x_2=-2\beta a j.
\]
They are mutually orthogonal, with norms
\[
m,\qquad 44N(\alpha),\qquad 44\delta N(\beta).
\]
Thus
\[
L_\gamma\simeq\langle m,44N(\alpha),44\delta N(\beta)\rangle.
\]
For a diagonal ternary form \(\langle r_1,r_2,r_3\rangle\), its even Clifford algebra is
\[
C^+=(-r_1r_2,-r_1r_3).
\]
Consequently
\[
C^+(L_\gamma)
=(-44mN(\alpha),-44\delta mN(\beta)).
\]
The quaternion identity \((u,v)\simeq(u+v,-uv)\) gives
\[
C^+(L_\gamma)
\simeq(-11,-\delta N(\alpha)N(\beta)).
\]
Since \(N(\alpha)N(\beta)=N(\alpha\beta)\) is a norm from \(K=\mathbf Q(\sqrt{-11})\), the cyclic-algebra norm relation yields
\[
\boxed{C^+(L_\gamma)\simeq(-11,-389d)=B_S.}
\tag{7.1}
\]
This is an exact invariant of the rank-three lattice.

For the standard modular surface \(\mathcal M=\mathrm{Ell}\times\mathrm{Ell}\), Chen–Zhu define \(Z(T)\) by triples of homomorphisms with moment matrix \(T\). Their Lemma 8.2.2(d) says that a nonsingular rank-three cycle, if nonempty, is supported at the unique finite prime in
\[
\operatorname{Diff}(T)=\{p:T\text{ is not represented in }M_2(\mathbf Q_p)\}.
\]
For a positive-definite ternary form, this local obstruction set is the finite ramification set of its even Clifford algebra. By (7.1), for \(T=T_\gamma\) it is \(S\). Thus when \(|S|=3\), the ordinary cycle \(Z(T_\gamma)\) on \(\mathrm{Ell}\times\mathrm{Ell}\) is empty. It cannot produce Monroe's nonzero three-prime term.

This also limits the direct use of the He–Zhu product-Drinfeld theorem: its special-homomorphism space is the split \(M_2(F)\). At a prime \(q\in S\), the ternary Clifford algebra is division, so the required local embedding is not supplied by that split model.

**Geometric consequence.** The missing object must be a genuinely multi-place inner-form/relative derived class whose local quadratic data retain the full ramification set \(S\), rather than a single ordinary special cycle on the split modular surface. The local Euler characteristics must tensor across the three places; their first-order factors then give
\[
\left.\frac{d^3}{ds^3}\prod_{q\in S}(\ell_qs+O(s^3))\right|_{s=0}
=6\prod_{q\in S}\ell_q.
\]
The global descent of this multi-place object, its real regulator, and its \(f\otimes f\) height identity remain to be constructed and proved.


## 8. Correction on the arithmetic completion of the ordinary cycle

The fact that the algebraic cycle is empty is not, in general, enough to conclude that an arithmetic cycle class vanishes. In this specific rank-three positive-definite case, however, Chen–Zhu Theorem 14.2.1 proves more: the Green current \(g(T,y)\) is zero for positive-definite \(T\); if \(Z(T)=\varnothing\), both sides of their arithmetic-degree formula vanish. Thus the ordinary arithmetic class on the split modular surface really does not supply the \(|S|=3\) term.

This rules out using the Chen–Zhu genus-three class as the direct solution. The multi-place relative \(K_3\)/higher-Chow target and its local-height determinant polarization are formulated separately in
paper/bsd389_2026_12_06_MULTIPLACE_RELATIVE_K3_REGULATOR_TARGET.md.
