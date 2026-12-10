# BSD 389a1 — audit of the higher arithmetic Siegel–Weil comparison (2026-12-10)

## Scope

This note concerns only the remaining global comparison for the rank-two curve
\(E=389a1\): the construction of an integral, homotopy-coherent arithmetic
object whose local realizations are the three finite-place derived Rapoport–Zink
complexes and whose archimedean realization is the third-order Green term
\(g_2\), followed by its \(f\otimes f\)-projection to the Néron–Tate
determinant.

It does not reopen local Selmer computations or claim BSD.

## Two directly relevant results

### 1. He–Zhu, *Intersections of Hecke correspondences on modular curves*

Reference: https://bqzhu14.github.io/assets/pdf/product.pdf

- The arithmetic model is \(\mathcal M_0(N)\), the blow-up of
  \(X_0(N)\times X_0(N)\) at the supersingular points above primes dividing
  \(N\), with \(N\) odd and square-free. Thus \(N=389\) is within the
  level hypothesis.
- Theorem 9.10.1 identifies the derived intersection
  \[
    \chi\!\left(\mathcal M_0(N),
      \mathcal O_{T(m_1)}\otimes^{\mathbf L}
      \mathcal O_{T(m_2)}\otimes^{\mathbf L}
      \mathcal O_{T(m_3)}\right)
  \]
  with \(-2\) times the corresponding sum of first derivatives of genus-3
  Siegel–Eisenstein Fourier coefficients, **provided no positive-definite
  binary quadratic form represents all three integers**.
- Theorem 9.11.2 gives the corresponding local/global formula for three
  Schwartz-defined Hecke correspondences, with the local RZ intersection
  expressed by a first derivative of a local representation density.

The moduli identification of Monroe's \(|S|=3\) quaternionic pair data with
three Hecke degrees \((m_1,m_2,m_3)\) is itself still open. As a diagnostic,
if the natural candidate is \((m_1,m_2,m_3)=(q_1,q_2,q_3)\), then the
proper-intersection hypothesis fails for the first examples:

- \((2,7,11)\):
  \(Q(x,y)=x^2+xy+2y^2\) represents
  \(2=Q(0,1),\ 7=Q(1,-2),\ 11=Q(1,2)\).
- \((2,7,13)\):
  \(Q(x,y)=2x^2-xy+7y^2\) represents
  \(2=Q(1,0),\ 7=Q(0,1),\ 13=Q(2,1)\).
- \((2,7,17)\):
  the same form represents
  \(2=Q(1,0),\ 7=Q(0,1),\ 17=Q(2,-1)\).

These certificates are therefore a warning against applying Theorem 9.10.1
without first proving the moduli identification and its hypotheses. In any
case, the theorem is a first-derivative formula and does not by itself produce
the required three-place third derivative.

### 2. Chen–Zhu, *Arithmetic Siegel–Weil formula on the product of modular curves*

Reference: https://arxiv.org/abs/2610.20575

- Theorem 1.2.1 proves the full generating-series arithmetic Siegel–Weil
  formula on \(\mathcal E\ell\times\mathcal E\ell\), the
  \(\operatorname{GSpin}(2,2)\) case, including all singular Fourier
  coefficients and the Green-current integral:
  \[
    \sum_T \widehat{\deg}[\widehat{\mathcal Z}(T,y)]q^T
      =-\frac{\operatorname{vol}(\mathcal M(\mathbb C))}{2}
        E'(z,0).
  \]
- Their special cycle \(\mathcal Z(T)\) for rank-three \(T\), if nonempty,
  is supported over the unique prime in \(\operatorname{Diff}(T)\)
  (Lemma 8.2.2). Their theorem is still a **first central derivative**
  formula. It does not give a third derivative when three distinct finite
  local Whittaker factors vanish.
- The theorem is stated at level one. He–Zhu supplies level \(N\) for the
  nonsingular/proper-intersection triple-Hecke case, but not the needed
  multi-place third-order derived class at level \(389\).

## Exact order-of-vanishing obstruction

For the three-place sector \(S=\{q_1,q_2,q_3\}\), the local factors in the
rank-three kernel have simple zeros:
\[
  W_{q_i}(s)=a_i s+O(s^2),\qquad a_i\ne0.
\]
Writing the remaining nonvanishing factors as \(U(s)\), one obtains
\[
  C_T(s)=U(s)\prod_{i=1}^3W_{q_i}(s)
        =U(0)a_1a_2a_3s^3+O(s^4),
\]
hence
\[
  C_T'(0)=C_T''(0)=0,\qquad
  C_T'''(0)=6U(0)a_1a_2a_3.
\]
Thus an ordinary arithmetic Siegel–Weil formula for \(C_T'(0)\), even a
complete one with singular coefficients and Green currents, necessarily gives
zero in this sector. It cannot determine the nonzero third-order term.

The same issue persists in the mixed \(2+1\) and pure \(3\) sectors: one
needs second- and third-order local derived realizations, not merely the
first-order RZ intersection identity.

## The single theorem still required

The remaining target is one four-place higher arithmetic Siegel–Weil theorem
(specialized to the three finite places and the real place of this problem):

1. A homotopy-coherent **three-cube** indexed by \(A\subseteq S\), using the
   eight globally coherent quaternion algebras
   \[
   \operatorname{Ram}(B_A)=(S\setminus A)\cup
   \begin{cases}
     \{\infty\},&|A|\text{ even},\\
     \varnothing,&|A|\text{ odd},
   \end{cases}
   \]
   with finite RZ correspondences as edges and the real Green/Deligne
   transition as the archimedean component.
2. A derived third jet on that cube: first-order local RZ complexes in the
   \(1+1+1\) sector, second/third local jets in the \(2+1\) and \(3\)
   sectors, and the exact archimedean \(g_2\) term.
3. An integral Hecke-equivariant realization of its total determinant line,
   followed by the \(f\otimes f\) projection and the contraction by the
   anti-invariant CM factor, identifying the result with
   \[
     \lambda_{\rm NT,U}\circ\delta_U,
     \qquad
     \delta_U(\gamma_2(P)\otimes\gamma_2(Q))
       =(P\wedge Q)^{\otimes2}.
   \]

The existing facts that \(R_S\) is hereditary and the spin bimodule \(M_S\)
is projective remove the higher-Tor obstruction **once the cube and its maps
exist**. They do not construct the pair-flip maps or their higher face
homotopies. Likewise, the explicit closed form for \(g_2\) fixes the
archimedean kernel but does not prove its compatibility with the finite
integral correspondences.

## Consequence if the theorem is proved

With the established modular projection denominator \(40^2=1600\), the
integral comparison would imply \(1600\Xi_E\in\mathbb Z\). The rigorous
interval already recorded in the project,
\[
  0.9999230069151<\Xi_E<1.0000761857286,
\]
would then force \(\Xi_E=1\).

This implication is rigorous; its premise, the higher arithmetic comparison
theorem above, is not yet established. Therefore BSD is **not** marked closed.

## Status

- He–Zhu local/level-\(389\) first-order input: available under its stated
  proper-intersection hypotheses.
- Chen–Zhu full first-derivative formula with singular coefficients and Green
  currents: available at level one.
- Three-place third derivative: not supplied by either theorem.
- Global homotopy-coherent cube, integral determinant morphism, and exact
  \(f\otimes f\)-to-Néron–Tate comparison: still unproved.
