# BSD 389a1 — a nonzero norm-kernel K2 symbol and its tame-residue height

**Date:** 2026-12-06  
**Scope:** the explicit symbol \(\kappa_4=\{V,\phi^*w_4\}\), its transfer, its tame residues, and the exact height normalization. This does not claim the rank-two BSD formula.

## 1. Modular curve, parametrization, and modular unit

Let \(X=X_0(389)\), \(E=389a1\), and let
\[
\phi:X\longrightarrow E
\]
be the optimal modular parametrization. The exact modular degree is \(40\), and \(g(X)=32\). Put
\[
H(z)=\left(\frac{\eta(z)}{\eta(389z)}\right)^6,
\qquad
V(z)=389^{-3}H(z)^2
=389^{-3}\left(\frac{\eta(z)}{\eta(389z)}\right)^{12}.
\]
The eta-quotient cusp-order formula gives
\[
\operatorname{div}(H)=97([0]-[\infty]),\qquad
\operatorname{div}(V)=194([0]-[\infty]).
\]
In particular, \(V:X\to\mathbf P^1\) has degree \(194\).

Let \(W=W_{389}\) be the Fricke involution. The eta transformation formula gives the exact identities
\[
H(Wz)=\frac{389^3}{H(z)},\qquad V(Wz)=V(z)^{-1}.
\tag{1}
\]
The optimal parametrization sends both rational cusps to \(O\): their difference is torsion by Manin–Drinfeld, and \(E(\mathbf Q)_{\rm tors}=0\). The Fricke eigenvalue is \(-1\), so
\[
\phi\circ W=[-1]\circ\phi.
\tag{2}
\]

## 2. Exact proof that \(\operatorname{Norm}_\phi(V)=1\)

Since both cusps map to \(O\),
\[
\operatorname{div}(\operatorname{Norm}_\phi H)
=\phi_*\operatorname{div}(H)=0.
\]
Thus \(\operatorname{Norm}_\phi H=c\in\mathbf Q^\times\) is constant. Equations (1)–(2), applied to the degree-\(40\) fibers, give
\[
c=\operatorname{Norm}_\phi H(-T)
=\prod_{\phi(x)=T}H(Wx)
=\frac{389^{3\cdot40}}{\operatorname{Norm}_\phi H(T)}
=\frac{389^{120}}c.
\]
Hence \(c^2=389^{120}\), so \(c=\pm389^{60}\). The sign is immaterial:
\[
\boxed{
\operatorname{Norm}_\phi(V)
=389^{-3\cdot40}(\operatorname{Norm}_\phi H)^2=1.
}
\tag{3}
\]
This proves the norm-one assertion without a numerical norm computation.

For any \(w\in\mathbf Q(E)^\times\), the projection formula in Milnor \(K\)-theory now gives
\[
\boxed{
\operatorname{Cor}_{\mathbf Q(X)/\mathbf Q(E)}
\{V,\phi^*w\}
=\{\operatorname{Norm}_\phi(V),w\}
=\{1,w\}=0.
}
\tag{4}
\]

## 3. The explicit function \(w_4\)

Use the points
\[
P=(0,0),\quad Q=(1,0),\quad 2P=(3,5),\quad
S=\left(-\frac{14}{25},\frac{91}{125}\right).
\]
The exact group law gives
\[
P+Q+2P+S=O.
\]
Set
\[
g(x,y)=\frac{y(5y-6x-7)}{x+2}.
\]
The line \(y=0\) meets \(E\) at \(P,Q,(-2,0)\), while
\[
5y-6x-7=0
\]
meets \(E\) at \(2P,S,(-2,-1)\). The two points above \(x=-2\) cancel against the denominator \(x+2\), and \(g\) has a pole of order \(4\) at \(O\). Therefore
\[
\operatorname{div}(g)=[P]+[Q]+[2P]+[S]-4[O].
\]
Define
\[
w_4(T)=\frac{g(T)}{g(-T)}
=\frac{y(5y-6x-7)}
{(y+1)(5y+6x+12)}.
\]
Then
\[
\operatorname{div}(w_4)
=[P]+[Q]+[2P]+[S]
-[-P]-[-Q]-[-2P]-[-S],
\tag{5}
\]
and \(w_4(-T)=w_4(T)^{-1}\).

The symbol under study is
\[
\boxed{\kappa_4=\{V,\phi^*w_4\}
\in K_2^M(\mathbf Q(X)).}
\tag{6}
\]
By (4), its corestriction to \(\mathbf Q(E)\) is zero.

## 4. Exact nonvanishing by tame residues: \(196>194\)

At a point \(x\in X(\overline{\mathbf Q})\) above one of the eight points in (5), suppose \(x\) is unramified for \(\phi\). Then \(v_x(V)=0\), \(v_x(\phi^*w_4)=\pm1\), and the tame symbol is
\[
\partial_x\kappa_4=V(x)^{\pm1}.
\tag{7}
\]
Thus a trivial tame residue at such a point forces \(V(x)=1\).

Riemann–Hurwitz for the degree-\(40\) map \(X\to E\) gives total ramification
\[
\deg R_\phi=2g(X)-2=62.
\]
Each of the eight fibers in (5) has total degree \(40\). If a point in a fiber has ramification index \(e\ge2\), then \(e\le2(e-1)\). Consequently the number of unramified points across these eight fibers is at least
\[
8\cdot40-2\deg R_\phi
=320-124
=\boxed{196}.
\tag{8}
\]
If all their tame residues were trivial, all \(196\) points would be zeros of \(V-1\). But \(V-1\) has at most \(\deg(V)=194\) zeros. Contradiction.

Therefore at least one tame residue is nontrivial. By (1)–(2), its Fricke partner is another unramified point over the negative target point and has the same residue, also nontrivial: at \(Wx\), the order of \(\phi^*w_4\) is \(-1\), while \(V(Wx)=V(x)^{-1}\), so the tame symbol is \(V(Wx)^{-1}=V(x)\). The eight target points are not \(2\)-torsion, so the partner is distinct. We have proved
\[
\boxed{
\kappa_4\ne0,\qquad
\operatorname{Cor}(\kappa_4)=0,
}
\]
with at least two nontrivial tame residues.

This is a nonzero element of the **function-field** \(K_2\) lying in the kernel of transfer. Since its tame residues are nontrivial, it is not an unramified class in \(K_2(X)\).

## 5. A family of zero-transfer symbols whose residues recover the canonical height

The height limit previously denoted \(B_T\) has an exact proof, but its source is the degree ratio of the two maps \(V\) and \(\phi\).

Let \(T\in E(\mathbf Q)\) be non-torsion. For each sufficiently large \(n\), choose any
\[
x_{n,T}\in X(\overline{\mathbf Q}),\qquad
\phi(x_{n,T})=nT.
\]
Only finitely many \(n\) meet the branch locus. Thus \(x_{n,T}\) can be chosen unramified for all sufficiently large \(n\).

To realize \(V(x_{n,T})\) as a tame residue, fix \(P,Q\) as above and put
\[
C_R=-(R+P+Q),\qquad
D_R=[R]+[P]+[Q]+[C_R]-4[O].
\]
The divisor \(D_R\) is principal by the group law on \(E\). Choose \(g_R\) with \(\operatorname{div}(g_R)=D_R\), and set
\[
w_R(U)=\frac{g_R(U)}{g_R(-U)},\qquad
\kappa_R=\{V,\phi^*w_R\}.
\]
For \(R=nT\) outside the finite collision set, \(w_R\) has a simple zero at \(R\). Hence
\[
\partial_{x_{n,T}}\kappa_{nT}=V(x_{n,T}).
\tag{9}
\]
Equation (3) gives \(\operatorname{Cor}(\kappa_{nT})=0\).

Now let \(D_V=V^*(\infty)\), of degree \(194\), and \(D_\phi=\phi^*(O)\), of degree \(40\). The line bundle
\[
40D_V-194D_\phi
\]
has degree zero. Heights of degree-zero line bundles on a curve are \(O(\sqrt{h_A})\) for a fixed ample height \(h_A\), by the Abel–Jacobi map and the Néron–Tate height on \(J_X\). Since \(D_\phi\) is ample and
\[
h_{D_\phi}(x_{n,T})
=h_E(nT)+O(1)
=n^2\widehat h_E(T)+O(1),
\]
we obtain
\[
40h(V(x_{n,T}))
=194n^2\widehat h_E(T)+O(n).
\]
Thus, for **every** choice of preimage \(x_{n,T}\),
\[
\boxed{
B_T:=\lim_{n\to\infty}\frac{h(V(x_{n,T}))}{n^2}
=\frac{194}{40}\widehat h_E(T)
=\frac{97}{40}H(T),
}
\tag{10}
\]
where \(H(T):=2\widehat h_E(T)\). In particular, the residues in (9) are nontrivial for all sufficiently large \(n\).

Polarization gives the Néron–Tate bilinear pairing exactly:
\[
\boxed{
\langle P,Q\rangle_{\rm NT}
=\frac{10}{97}\big(B_{P+Q}-B_P-B_Q\big).
}
\tag{11}
\]
For a \(\mathbf Z\)-basis \(P_1,P_2\) of \(E(\mathbf Q)\), the determinant of (11) is \(\operatorname{Reg}(E/\mathbf Q)\).

**Interpretation.** The norm-kernel \(K_2\) symbols have tame residues whose absolute Weil heights recover the Néron–Tate quadratic form, and hence the rank-two regulator. The coefficient \(97/40\) is exactly \(\deg(V)/(2\deg\phi)\). It is not an unexplained numerical constant.

## 6. The exact remaining obstruction: this is not yet the BSD reciprocity

Three statements must be kept distinct:

1. \(\kappa_4\ne0\) and \(\operatorname{Cor}(\kappa_4)=0\): proved by (3)–(8).
2. The tame-residue height construction recovers \(\operatorname{Reg}(E/\mathbf Q)\): proved by (9)–(11).
3. The residue-height determinant equals the \(f\)-isotypic third derivative of the Gross–Zagier kernel: **not proved**.

The height identity (10) is a functorial height comparison; it uses the degrees \(194\) and \(40\), and does not by itself compare any height with \(L''(E,1)\). Also, because \(\kappa_4\) has nontrivial tame residues, it is not an ordinary unramified \(K_2(X)\) class to which the usual Beilinson regulator can simply be applied. A relative/secondary regulator with its boundary terms explicitly included is still needed.

The precise missing reciprocity is an identity, constructed independently of the \(L\)-function, between:
- the secondary/relative regulator of the norm-kernel residue family (including all tame and archimedean boundary terms); and
- the canonical order-three Gross–Zagier pairing whose \(389a1\)-component is proportional to \(L'''(E/K,1)\).

After the rank-one twist factor is removed, this is exactly the rank-two higher Gross–Zagier comparison for \(L''(E,1)\). It is not supplied by the nonzero \(K_2\) class or by (10).

Monroe v15 §§11.3 and Question 17.5 explicitly identify the central leading term with the Néron–Tate determinant and leave the arithmetic comparison open. The ordinary higher-Chow regulator route is at the near-central value, not this central leading term.

## References

- LMFDB, 389a1: modular degree \(40\), trivial rational torsion, root number \(-1\) at \(389\), and the exact minimal equation: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Stein, *The Modular Curve \(X_0(389)\)*, genus \(32\) and the rank-two newform factor: https://www.wstein.org/books/ribet-stein/main.pdf#page=273
- Monroe v15 supplied PDF, §§11.3, 17.3–17.5, 18.2 and 18.4.
