# BSD 389a1 — 7 December 2026: the mixed-height determinant is the global target

## Status and correction of the construction

The global target should **not** be sought as a new ordinary cycle on
\(X_0(389)^2\), nor as a single supersingular object attached to the
three-prime quaternion algebra.

Monroe's Version 15, §§11.3 and 17.5, identifies the obstruction precisely:
products \(A\boxtimes B\) of degree-zero derived Heegner divisors have zero
Albanese image and are expected to be torsion in \(\mathrm{CH}^2\otimes
\mathbf Q\); decomposable higher-Chow regulators do not give the central
height. The missing object is not another cycle. It is an arithmetic
comparison identifying the third-order Heegner kernel with the
Néron–Tate determinant. The target is therefore the Mordell–Weil
determinant line.

This correction does not invalidate the one-prime local Ribet data or the
diagonal tuple attached to \(\gamma\in R_S\). It changes the global gluing
target: the local data must act on one common rank-three Mordell–Weil
lattice, rather than be pushed into a fictitious simultaneous
supersingular moduli space.

## 1. The canonical global determinant line

Put
\[
M=E(K)/E(K)_{\mathrm{tors}},\qquad
K=\mathbf Q(\sqrt{-11}),\qquad \operatorname{rank}_{\mathbf Z}M=3.
\]
Use the integral basis
\[
\mathcal B=(P_1,P_2,S),\quad
P_1=(0,0),\quad P_2=(1,0),\quad
S=\phi(Q_D),\quad Q_D=(-11/4,117/8)\in E^{-11}(\mathbf Q).
\]
Let \(H_v\in\operatorname{Sym}^2(M_{\mathbf R}^{\vee})\) be the local
Néron–Tate height form at a place \(v\) of \(K\), normalized so that
\[
H_K^{\mathrm{BSD}}=\sum_v H_v.
\]
Then the global target is the metrized determinant line
\[
\mathscr L_{\mathrm{NT}}=\det_{\mathbf Z}M
\]
with squared norm induced by \(\det H_K^{\mathrm{BSD}}\). In the above
basis, the already-fixed normalization is
\[
H_K^{\mathrm{BSD}}
=2\begin{pmatrix}H_E&0\\0&\widehat h_{E^{-11}}(Q_D)\end{pmatrix},
\qquad
\det H_K^{\mathrm{BSD}}
=8\,\operatorname{Reg}_{\mathbf Q}(E)\,
  \widehat h_{E^{-11}}(Q_D).
\]
No alternative factor of \(2\) is being introduced.

## 2. Exact algebraic gluing identity: mixed discriminants

For symmetric \(3\times3\) matrices \(A,B,C\), define the mixed
discriminant by
\[
\operatorname{MD}(A,B,C)
=\frac{1}{6}[t_1t_2t_3]\,
  \det(t_1A+t_2B+t_3C).
\]
It is symmetric and trilinear, and
\(\operatorname{MD}(A,A,A)=\det A\). Consequently, for any finite
decomposition \(H=\sum_v H_v\),
\[
\boxed{\quad
\det H=\sum_{v_1,v_2,v_3}
\operatorname{MD}(H_{v_1},H_{v_2},H_{v_3}).
\quad}
\]
This is an exact identity, not a conjecture. For an unordered triple of
distinct finite places \(\{q_1,q_2,q_3\}\), its contribution is
\[
6\,\operatorname{MD}(H_{q_1},H_{q_2},H_{q_3}).
\]
Thus the factor \(3!=6\) in Monroe's three-prime coefficient has a
canonical possible home: it is the six orderings in the polarization of a
rank-three determinant. This is the correct global mechanism to test.
It also explains why no single geometric object over one finite field is
needed to assemble the three local places.

## 3. The exact local matching required at three primes

For \(S=\{q_1,q_2,q_3\}\), Monroe's per-pair coefficient is
\[
6\prod_{q\in S}\ell_{q,\gamma}.
\]
The determinant interpretation requires canonical local height tensors
\(H_{q,\gamma}\in\operatorname{Sym}^2(M_{\mathbf R}^{\vee})\), extracted
from the one-prime specialization data, for which
\[
\operatorname{MD}
 (H_{q_1,\gamma},H_{q_2,\gamma},H_{q_3,\gamma})
 =
 \prod_{q\in S}\ell_{q,\gamma},
\]
with the same orientation and level-\(389\) normalization at all three
places. The local length formula
\[
\ell_{q,\gamma}=2m_q\log q
\]
at inert \(q\), and the separate ramified-\(11\) normalization, determine
the scalar side. They do **not** by themselves construct the tensors
\(H_{q,\gamma}\). That tensor-valued specialization, compatible with the
common lattice \(M\), is the precise arithmetic gluing map still needed.

This condition must be proved from the local Néron model/Poincaré
biextension and the one-prime Ribet specialization; it must not be imposed
by choosing arbitrary matrices. The old diagonal adelic-pair construction
supplies candidate local inputs, not this missing map.

## 4. The archimedean component is a prescribed Green 2-jet

The archimedean term is not an ordinary Néron local height. Monroe's
Green-coordinate formula gives, for \(u>0\),
\[
G_0=g_0(u)=\log(1+u^{-1}),\qquad
w(G)=\frac{1}{e^G-1},
\]
and
\[
g_2(u)=\frac12\int_0^{G_0}
 \left(\log\frac{w(G)}{w(G_0-G)}\right)^2\,dG
 -\zeta(2)G_0.
\]
The archimedean part of the same comparison must construct a canonical
second jet of the Green metric on the determinant/biextension line whose
value on the Heegner pair is exactly this \(g_2(u_\gamma)\), with the
normalization above. The formula for \(g_2\) is proved; its realization as
the archimedean component of the Néron–Tate determinant is not.

## 5. One theorem, not a new list of independent tasks

The required theorem is the existence of a canonical adelic
height-determinant comparison on the common lattice \(M\) such that:

1. its finite local tensors are the one-prime Gross/Ribet specializations;
2. their mixed discriminants give the three-prime terms
   \(6\prod_{q\in S}\ell_{q,\gamma}\);
3. its archimedean second jet is \(g_2(u_\gamma)\), and its one-prime
   components give the complete finite/definite per-pair terms;
4. after the \(f\otimes f\) projection and the exact regularization, its
   global value is the normalized third-order Heegner coefficient and
   simultaneously the norm of \(\mathscr L_{\mathrm{NT}}\).

In scalar form, the final comparison is the higher Gross–Zagier identity
\[
\mathcal K_f^{(3)}
 = C_{\mathrm{Mon}}\,
   \det H_K^{\mathrm{BSD}}
 = 8C_{\mathrm{Mon}}\,
   \operatorname{Reg}_{\mathbf Q}(E)
   \widehat h_{E^{-11}}(Q_D),
\]
where \(C_{\mathrm{Mon}}\) is the exact normalization already specified
by the kernel/BSD convention; it is not to be guessed or absorbed into
the local tensors.

## 6. What is proved and what is not

**Proved algebraically here:** the global determinant line is canonical;
the height determinant has the stated factor \(8\); and the mixed
discriminant identity gives the exact six-ordering mechanism for three
distinct places.

**Known local/analytic input:** the one-prime Gross lengths, the
three-prime scalar coefficient \(6\prod\ell_q\), and the archimedean
formula for \(g_2\).

**Still open:** constructing the canonical maps from the local
specialization data to the local height tensors, proving the
archimedean Green-jet compatibility, and proving their single global
comparison. These are three faces of the same comparison theorem, not
three new research programmes. Until that theorem is proved, BSD is not
closed.

## References

- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer
  module of the rank-two curve 389a1 at \(p=5\)*, Version 15, 3 Dec 2026,
  §§11.3, 17.3–17.5, 18.5:
  https://www.academia.edu/182814262/Explicit_Kolyvagin_classes_and_the_anticyclotomic_Selmer_module_of_the_rank-two_curve_389a1_at_p_5
- The preceding local adelic-pair note:
  \`bsd389_2026_12_07_DIAGONAL_ADELIC_PAIRS_THREE_PRIMES.md\`.
