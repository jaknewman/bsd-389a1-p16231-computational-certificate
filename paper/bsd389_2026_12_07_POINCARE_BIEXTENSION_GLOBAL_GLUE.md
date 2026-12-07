# BSD 389a1 — 7 December 2026: the Poincaré biextension as the global gluing object

This note sharpens the single comparison target in
\`bsd389_2026_12_07_MIXED_HEIGHT_DETERMINANT_COMPARISON.md\).
It does not introduce a second research programme.

## 1. Replace the false cycle target by a genuine height object

Let
\[
\pi:X_0(389)\longrightarrow E
\]
be the optimal modular parametrization, and let
\(\mathcal P_E\) be the rigidified Poincaré biextension on
\(E\times E^\vee\), using the principal polarization to identify
\(E^\vee\simeq E\). Pull it back:
\[
\mathcal P_X=(\pi\times\pi)^*\mathcal P_E
\quad\text{on}\quad X_0(389)\times X_0(389).
\]

For degree-zero divisors \(D,D'\) on \(X_0(389)\), their pushforwards
define classes in \(\operatorname{Pic}^0(E)\). Evaluating the Poincaré
biextension on these two classes gives a one-dimensional biextension
fibre. Its canonical adelic metric has global logarithmic norm equal,
with the fixed BSD normalization, to the Néron–Tate pairing of
\(\pi_*D\) and \(\pi_*D'\).

This is categorically different from the zero-cycle
\(D\boxtimes D'\in\mathrm{CH}^2(X_0(389)^2)\). The latter may have zero
Albanese image and be torsion as discussed by Monroe; the biextension
fibre is a metrized line-valued pairing and is not that Chow class.
Thus the cycle-theoretic obstruction does not rule out this height
construction.

## 2. The rank-three determinant is obtained on the Mordell–Weil side

The \(f\)-isotypic height pairing on
\[
M=E(K)/E(K)_{\rm tors}
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS
\]
is the matrix of global biextension degrees. Its determinant is the
norm on \(\det_{\mathbf Z}M\):
\[
\det H_K^{\rm BSD}
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
  \widehat h_{E^{-11}}(Q_D).
\]
The three local specializations must therefore be compared in this
single biextension line and then polarized by the determinant. No
simultaneous three-prime supersingular curve is required.

## 3. What the local Ribet data must do

For each inert/ramified auxiliary prime \(q\), the one-prime Ribet
bimodule and the special quasi-isogeny \(\phi_{q,\gamma}\) give a local
CM intersection. The desired local comparison is an identification of
that intersection with the \(q\)-adic component of the metrized
Poincaré biextension, after the \(f\)-projection and the common
level-\(389\) orientation are fixed.

At the level of the third-order deformation, the target is
\[
[s]\,\mathcal P_{X,q,s}(\gamma)=\ell_{q,\gamma},
\]
where \(\ell_{q,\gamma}=2m_q\log q\) for inert \(q\), with the separate
ramified-\(11\) normalization. This equation is a required comparison,
not a consequence of the reduced-norm computation alone.

Once the local biextension components are actual symmetric forms
\(H_q\) on the same rank-three lattice, their mixed discriminants
assemble them:
\[
\det\Big(\sum_vH_v\Big)
=\sum_{v_1,v_2,v_3}\operatorname{MD}(H_{v_1},H_{v_2},H_{v_3}).
\]
For three distinct places the six orderings give
\(6\operatorname{MD}(H_{q_1},H_{q_2},H_{q_3})\). Monroe's term
\(6\ell_{q_1,\gamma}\ell_{q_2,\gamma}\ell_{q_3,\gamma}\) is therefore
the exact scalar that this mixed biextension determinant must reproduce.

## 4. Archimedean realization

The ordinary canonical Poincaré metric gives the ordinary Néron–Tate
height. The third-order kernel requires its *deformed/derived*
archimedean metric, not merely the ordinary metric. Its required
second Taylor coefficient on a Heegner pair is
\[
g_2(u)=\frac12\int_0^{G_0}
\left(\log\frac{w(G)}{w(G_0-G)}\right)^2\,dG-\zeta(2)G_0,
\quad
G_0=\log(1+u^{-1}),\quad w(G)=(e^G-1)^{-1}.
\]
The Green-coordinate identity proving this expression is already
available. What is missing is a canonical construction of the
deformed metric on the Poincaré biextension whose \(s^2\)-coefficient
is exactly \(g_2\), with the same rational normalization as the finite
biextension components.

## 5. The one global comparison statement

The candidate global map is therefore the \(f\)-isotypic, adelically
metrized Poincaré-biextension determinant:
\[
\text{regularized third-order Heegner kernel}
\longrightarrow
\det_{\mathbf Z}E(K)_{\rm free}.
\]
It must satisfy, in one theorem:

- the local \(q\)-adic first jets equal the Gross/Ribet lengths;
- the mixed discriminants give the three-distinct-prime terms;
- the archimedean second jet equals \(g_2\);
- the full regularized \(f\otimes f\) value equals the norm of the
  Néron–Tate determinant line.

This is a concrete candidate for the higher Gross–Zagier comparison
asked for in Monroe, Question 17.5. The existence of the Poincaré
biextension and the determinant line is standard; the compatibility
of its deformed local metrics with Monroe's third-order kernel is
**not proved** here. No BSD conclusion is claimed until that
compatibility theorem is established.

## Reference

S. Monroe, Version 15, 3 Dec 2026, §§11.3, 17.5, 18.5:
https://www.academia.edu/182814262/Explicit_Kolyvagin_classes_and_the_anticyclotomic_Selmer_module_of_the_rank-two_curve_389a1_at_p_5
