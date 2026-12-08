# BSD 389a1 — 8 December 2026: the adjoint Kummer lattice inside an O(3,2) Shimura threefold

## Status and scope

This note gives a concrete, L-value-independent construction of an orthogonal quadratic space and a pair-indexed family of top-degree arithmetic cycles. It also constructs the Hecke correspondences between the pair-dependent levels. It does **not** prove that their \(f\otimes f\)-projection is the Néron–Tate determinant, and it does not claim BSD is closed.

**Important scope correction (8 December audit):** this fixed split-space
construction is an auxiliary arithmetic cycle, not yet a realization of
the triple-incoherent quaternionic local factors. The relative-trace map
used below is linear but not an isometry; the Bruinier–Yang theorem
available here is a first-derivative formula. The exact obstructions and
the corrected third-jet target are recorded in
paper/bsd389_2026_12_08_THIRD_JET_INCOHERENT_AUDIT.md.

The key point is that the rank-two determinant module already has the correct split ternary quadratic form. Adding one hyperbolic plane gives the five-dimensional quadratic space of signature \((3,2)\). The pair-dependent relative-trace map then places every decorated quaternionic pair into this *fixed* orthogonal space.

## 1. The canonical split ternary lattice

Let
\[
U=E(\mathbf Q)_{\rm free}=\mathbf ZP_1\oplus\mathbf ZP_2,
\]
with the fixed integral frame from the previous note. Put
\[
L=\Gamma^2U,\qquad
f_0=\gamma_2(P_1),\quad f_1=P_1P_2,\quad f_2=\gamma_2(P_2).
\]
Use the orientation \(\delta=P_1\wedge P_2\) to identify
\((\det U)^{\otimes2}\simeq\mathbf Z\). The canonical divided-power determinant form
\[
\delta_U:L\otimes L\longrightarrow(\det U)^{\otimes2}
\]
has Gram matrix
\[
G_{\delta}=
\begin{pmatrix}
0&0&1\\
0&-2&0\\
1&0&0
\end{pmatrix}
\]
in \((f_0,f_1,f_2)\). Define
\[
\langle x,y\rangle_L=-\delta_U(x,y).
\]
Then
\[
G_L=
\begin{pmatrix}
0&0&-1\\
0&2&0\\
-1&0&0
\end{pmatrix},
\qquad \det G_L=-2,
\]
so \(L\) is an even integral lattice of signature \((2,1)\).

This is exactly the split adjoint form. Under the integral adjoint isomorphism
\[
\Gamma^2U\simeq\mathfrak{sl}(U)\otimes\det U,
\]
the form \(-\operatorname{tr}(XY)\) corresponds to \(\delta_U\); hence
\(\operatorname{tr}(XY)\) corresponds to \(-\delta_U\).

Let \(H=\mathbf Ze\oplus\mathbf Zf\) be the hyperbolic plane with
\[
\langle e,e\rangle=\langle f,f\rangle=0,\qquad
\langle e,f\rangle=1.
\]
Set
\[
W_U=L_{\mathbf Q}\oplus H_{\mathbf Q}.
\]
Its integral lattice \(L\oplus H\) has determinant \(2\) and signature
\[
\boxed{\operatorname{sig}(W_U)=(3,2).}
\]
Thus \(\operatorname{SO}(W_U)\) is the split orthogonal group of type
\(\operatorname{SO}(3,2)\), isogenous to \(\operatorname{PGSp}_4\); its
Shimura variety has complex dimension three.

The construction uses only the integral Mordell–Weil lattice \(U\) and its
divided-power determinant form. It does not use a Néron–Tate height, an
\(L\)-value, or \(\Sha\).

## 2. Transport of each decorated pair into the fixed adjoint lattice

Fix \(K=\mathbf Q(\sqrt{-11})\), the basis \((1,\omega)\) of
\(\mathcal O_K\), and the integral frame
\[
\varphi:\mathcal O_K\xrightarrow{\sim}U,\qquad
1\mapsto P_1,\quad \omega\mapsto P_2.
\]
The integral adjoint identification gives an isometry
\[
\theta:\bigl(\mathfrak{sl}(K),\operatorname{tr}(XY)\bigr)
\xrightarrow{\sim}(L_{\mathbf Q},-\delta_U).
\]
In the bases \(H,E,F\) of \(\mathfrak{sl}(K)\) and \(f_0,f_1,f_2\) of \(L\),
it is the inverse of
\[
f_0\mapsto-E,\qquad f_1\mapsto H,\qquad f_2\mapsto F.
\]
Its determinant is a unit.

For each actual three-prime decorated pair \((S,\gamma)\), let
\[
\Phi_\gamma:B_S^0\xrightarrow{\sim}\mathfrak{sl}(K)
\]
be the pair-dependent relative-trace isomorphism already proved. Define
\[
\Psi_\gamma=\theta\circ\Phi_\gamma,\qquad
\Lambda_\gamma=\Psi_\gamma(R_S^0)\subset L_{\mathbf Q}.
\]
Then \(\Lambda_\gamma\) is a full rank-three lattice in the *fixed*
quadratic space \(L_{\mathbf Q}\). This is a linear lattice embedding, not
an isometry from the reduced-norm form on \(B_S^0\); no false
definite/split isometry is being asserted.

Let \(c_\gamma\) be the least positive integer such that
\(c_\gamma\Lambda_\gamma\subseteq L\), and put
\[
J_\gamma=[L:c_\gamma\Lambda_\gamma].
\]
Because \(\theta\) is unimodular and the determinant of \(\Phi_\gamma\)
was computed in the previous note,
\[
\boxed{
J_\gamma
=c_\gamma^3|\det\Phi_\gamma|
=c_\gamma^3\frac{(389d)^2I_\gamma}{121m^4}\in\mathbf Z_{>0},
}
\]
where \(d=\prod_{q\in S}q\), \(m=\operatorname{nrd}(\gamma)\), and
\(I_\gamma=[R_S:\Lambda_\gamma^{\rm rel}]\) is the exact relative-trace
Fitting index of the previous note. This carries the full pair-dependent
integral defect into the orthogonal lattice.

## 3. A canonical nonsingular four-vector index

Choose a \(\mathbf Z\)-basis \(r_1,r_2,r_3\) of \(R_S^0\), and set
\[
x_i=c_\gamma\Psi_\gamma(r_i)\in L\quad(1\le i\le3),\qquad
x_4=e+f\in H.
\]
The four vectors are linearly independent. Their moment matrix in the
standard Kudla convention is
\[
T_\gamma=\frac12\bigl(\langle x_i,x_j\rangle_{W_U}\bigr)_{1\le i,j\le4}.
\]
The first three vectors span a subspace of signature \((2,1)\), and
\(x_4\) is orthogonal to it with \(\langle x_4,x_4\rangle=2\). Therefore
\[
\boxed{\operatorname{sig}(T_\gamma)=(3,1),\quad
T_\gamma\text{ is nonsingular and not positive definite}.}
\]

The determinant is exact. In the basis \(H,E,F\), the trace-form Gram
matrix is
\[
G_{\rm tr}=
\begin{pmatrix}
2&0&0\\
0&0&1\\
0&1&0
\end{pmatrix},\qquad \det G_{\rm tr}=-2.
\]
Consequently the first \(3\times3\) block of \(T_\gamma\) has determinant
\[
\frac1{2^3}(-2)\,c_\gamma^6(\det\Phi_\gamma)^2
=-\frac{J_\gamma^2}{4},
\]
while its fourth diagonal entry is \(1\). Hence
\[
\boxed{\det T_\gamma=-\frac{J_\gamma^2}{4}.}
\]
In particular, the discriminant of the four-vector index is a negative
rational square with the precise denominator \(4\); no factor \(2\) is
discarded.

Changing the basis of \(R_S^0\) by \(\mathrm{GL}_3(\mathbf Z)\) changes
\(T_\gamma\) by the corresponding congruence and does not change the
underlying lattice embedding or its level.

## 4. The pair-indexed Hecke correspondence system

Let
\[
\mathscr L_\gamma=c_\gamma\Lambda_\gamma\oplus H\subset L\oplus H
\]
and let \(K_\gamma\subset\operatorname{SO}(W_U)(\mathbf A_f)\) be its
lattice stabilizer. It is compact open. For two decorated pairs define
\[
K_{\gamma,\gamma'}=K_\gamma\cap K_{\gamma'}.
\]
This is again compact open and has finite index in each factor. For neat
levels, the natural maps
\[
\operatorname{Sh}(K_{\gamma,\gamma'})
\longrightarrow\operatorname{Sh}(K_\gamma),\qquad
\operatorname{Sh}(K_{\gamma,\gamma'})
\longrightarrow\operatorname{Sh}(K_{\gamma'})
\]
are finite étale Hecke correspondences. Triple intersections of levels
give the composition law. Thus the pair labels \((S,\gamma)\) define a
genuine correspondence category of orthogonal Shimura levels; the
isogeny decoration is retained through the actual lattice
\(\Lambda_\gamma\), not forgotten by passing to an unordered CM pair.

This constructs the level-transition correspondences on the *fixed split*
\(\operatorname{SO}(W_U)\) source. It does **not** yet construct the
transition groupoid between the three distinct coherent-neighbor global
quadratic spaces \(B_{S,q_i}^0\oplus H\): those are different rational
inner forms, not different levels of one group. Nor does it prove that
the split-source pull-push maps coincide with the geometric isogeny
arrows on the CM moduli problem. Both compatibilities belong to the
final comparison theorem.

## 5. Arithmetic cycle supplied by the existing O(3,2) theorem

For each \(\gamma\), take
\[
\varphi_\gamma=\mathbf 1_{\widehat{\mathscr L}_\gamma^{\,4}},
\qquad
\mathscr L_\gamma=c_\gamma\Lambda_\gamma\oplus H.
\]
This is a compactly supported \(K_\gamma\)-invariant Schwartz
function, and the tuple above lies in its support. The nonsingular
index \(T_\gamma\) defines a top-degree arithmetic special cycle on a toroidal compactification of the orthogonal Shimura
threefold. Since \(T_\gamma\) has signature \((3,1)\), its generic
special cycle is empty; the arithmetic class is represented by its
archimedean Green current.

Bruinier–Yang prove the arithmetic Siegel–Weil identity for every
nonsingular \(T\) that is not positive definite in signature \((3,2)\):
the arithmetic degree of this top-degree arithmetic cycle equals the
central derivative of the corresponding incoherent genus-four Siegel
Eisenstein Fourier coefficient. Their theorem includes the
archimedean Green-current formula and is valid for arbitrary compact-open
level in the non-positive-definite case. Therefore it applies to every
\(T_\gamma\) above.

This is an actual theorem for the constructed cycle, not a proposed
higher-Gross–Zagier formula. It supplies an L-independent arithmetic
class and an exact automorphic expression for its degree.

## 6. What this does—and does not—close

The construction now provides:

1. A fixed rational quadratic space \(W_U\) of signature \((3,2)\),
   canonically built from \(\Gamma^2U\) and one hyperbolic plane.
2. A pair-dependent full lattice \(\Lambda_\gamma\) obtained from the
   proved relative-trace map, with exact index \(J_\gamma\).
3. A nonsingular four-vector index \(T_\gamma\) of signature \((3,1)\)
   and determinant \(-J_\gamma^2/4\).
4. A Hecke correspondence system between all pair-dependent levels on
   the fixed split \(\operatorname{SO}(W_U)\) source.
5. An existing arithmetic Siegel–Weil theorem evaluating the arithmetic
   degree of each associated top-degree cycle.

The automorphic projector for the newform \(f\) remains on the original
split \(\operatorname{PGL}_2\) modular source; this construction does
not transfer \(f\) to any division quaternion algebra. No Shimura
embedding of that modular curve into \(\operatorname{Sh}(\operatorname{SO}(W_U))\)
is asserted here. The required relative theta/Hecke correspondence
between the split modular source and the O(3,2) arithmetic cycles is
part of the single comparison theorem below.

The one remaining theorem is now sharply formulated: prove that the
weighted \(f\otimes f\)-projection of these pair-indexed arithmetic
classes, with the exact local jet weights from Monroe and the exact
indices \(J_\gamma\), is the determinant pairing
\[
\mathfrak Z^{(3)}_{f\otimes f}
=\lambda_{\rm NT,U}\circ\delta_U
\quad\text{in }(\det U)_{\mathbf R}^{\otimes2}.
\]
This requires one global comparison theorem, whose essential components
are not proved here:

- construct the transition correspondences between the distinct
  coherent-neighbor rational quadratic spaces and identify them with
  the pair's CM isogeny arrows;
- the four-vector Whittaker/Green coefficient for \(T_\gamma\) must first
  be separated by vanishing order: for a triple \(|S|=3\) sector its
  third jet is \(6g_0(u_\gamma)\prod_{q\in S}\ell_q\), whereas
  \(6g_2(u_\gamma)+3(\gamma_E^2+\zeta(2)+\lambda(\gamma))g_0(u_\gamma)\)
  belongs to a one-simple-zero sector; neither identification follows
  from the first-derivative Bruinier–Yang formula;
- the push-pull along the pair-level correspondences and the split
  \(f\otimes f\) projector must be shown to equal the Néron–Tate
  determinant, with the already fixed \(40^2=1600\) normalization.

The exact Kummer period for \(g_2\), the relative-trace determinant,
and the O(3,2) arithmetic degree are now three independently defined
objects that can be compared. They have not yet been proved equal.
Accordingly this note records a substantial construction, not a BSD
proof.

## References

- J. H. Bruinier and T. Yang, *Arithmetic degrees of special cycles and derivatives of Siegel Eisenstein series*, JEMS 23 (2021), especially Theorem 1.2 and Theorem 1.4:
  https://ems.press/journals/jems/articles/17440
- Pair-dependent relative-trace map and exact determinant:
  paper/bsd389_2026_12_07_PAIR_DEPENDENT_RELATIVE_TRACE_MAP.md.
- Exact Kummer-polylogarithmic period:
  paper/bsd389_2026_12_08_KUMMER_POLYLOG_DERIVED_PERIOD.md.


## Critical audit added 8 December 2026

The construction above is an auxiliary arithmetic cycle on the fixed split
space. It must not be identified with the triple-incoherent Monroe object
without a further theorem.

First, the relative-trace map \(\Phi_\gamma:B_S^0\to\mathfrak{sl}(K)\)
is only a rational linear isomorphism. At every \(q\in S\), the local
quaternion algebra \(B_{S,q}\) is division, whereas the adjoint
quaternion underlying \(\mathfrak{sl}_2(\mathbb Q_q)\) is split. Their
trace-zero ternary quadratic forms have different Clifford invariants;
at infinity the former is definite and the latter has signature \((2,1)\).
Witt cancellation shows that adding a hyperbolic plane cannot turn this
into an isometry. Thus \(\Phi_\gamma\) transports a lattice but not
the local quaternionic quadratic form.

Second, for the fixed split space \(W_U\), the incoherent quadratic
space used in Bruinier–Yang has finite components equal to \(W_U\) and
positive-definite component at infinity. Since \(T_\gamma\) is
represented by the rational tuple \((x_1,\ldots,x_4)\) at every finite
place and has signature \((3,1)\), its Diff set is exactly
\(\{\infty\}\). Theorem 1.2(2) therefore gives a first derivative
whose only differentiated local factor is the archimedean one. It does
not give three finite simple zeros at the primes in \(S\). If instead
one uses incoherent data for which \(\operatorname{Diff}(C,T)=S\)
with \(|S|=3\), Theorem 1.2(1) says the *first* derivative vanishes;
a nonzero third derivative requires a higher-order arithmetic
Siegel–Weil theorem.

The characteristic function
\(\varphi_\gamma=\mathbf 1_{\widehat{\mathscr L}_\gamma^{\,4}}\)
also does not isolate the selected tuple \((x_1,\ldots,x_4)\).
Its Fourier coefficient is a sum over *all* rational tuples
\(x\in W_U^4(\mathbb Q)\) with \(Q(x)=T_\gamma\) that lie in the
chosen adelic lattice. The selected tuple proves non-emptiness of that
sum, but it is not the whole coefficient unless a separate orbital
isolation or exact multiplicity theorem is proved. Thus the cycles are
indexed by \((T_\gamma,\varphi_\gamma)\), not canonically by the
single decorated pair \((S,\gamma)\).

Third, the jet bookkeeping separates the two Monroe sectors. If
\[
A_\gamma(s)=g_0+g_2s^2+O(s^4),\qquad
F_q(s)=\ell_qs+O(s^3),
\]
then for three distinct simple-zero places
\[
\left.\frac{d^3}{ds^3}
 A_\gamma(s)\prod_{q\in S}F_q(s)\right|_{s=0}
=6g_0\prod_{q\in S}\ell_q.
\]
The terms \(g_2\), \(\lambda(\gamma)\), and the quadratic gamma
normalization first enter at order five in this three-zero sector.
By contrast, for one simple zero
\[
D_\gamma(s)=s\exp(C_\gamma s^2/2),
\]
one has
\[
(A_\gamma D_\gamma)'''(0)
=6g_2+3C_\gamma g_0.
\]
Hence the latter coefficient is the one-zero sector and must not be
assigned to the triple-\(S\) four-vector cycle.

The corrected target is a third-order arithmetic theta class for the
incoherent local datum with the three division places, together with a
derived gluing of its coherent neighbors. Its degree must realize the
third derivative of the full local Whittaker product. The fixed split
\(O(3,2)\) cycle remains useful as an auxiliary determinant-lattice
construction, but it does not close this comparison.
