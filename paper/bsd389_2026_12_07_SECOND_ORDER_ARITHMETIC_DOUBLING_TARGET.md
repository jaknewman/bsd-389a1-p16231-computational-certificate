# BSD 389a1 — 7 December 2026: from arithmetic doubling to the second-order derived lift

## 1. The first-order arithmetic doubling theorem is now available

Tuoping Du's November 2026 draft, *Arithmetic theta products and doubling at arbitrary level*, proves for the standard arithmetic theta series on \(X_0(N)\) the global identity
\[
\left\langle\widehat\Phi_{\mathrm{std}}(\tau_1),
\widehat\Phi_{\mathrm{std}}(\tau_2)\right\rangle_{\mathrm{GS}}
=
\frac{\psi(N)}{24}
\left.\frac{\partial}{\partial s}
\mathcal E_N(\operatorname{diag}(\tau_1,\tau_2),s)\right|_{s=0}.
\]
It includes the common-CM-component, finite, cusp, Green-current and convergence corrections. Its double cuspidal projection is a Néron–Tate Gram kernel.

This is a genuine first-order arithmetic doubling theorem and is the correct base case for the present problem.

## 2. Why it does not yet give the rank-two regulator

The same draft makes the scope precise. Its projected-height theorem is for a specified Jacobi newform line attached to a weight-two newform \(G\) with root number \(-1\), and gives a height proportional to \(L'(G,1)\). Corollary 9.30 describes the radical on that line, including the case \(L'(G,1)=0\).

For \(E=389a1\), the invariant character has root number \(+1\) and analytic order two:
\[
L(E,1)=L'(E,1)=0,\qquad L''(E,1)\ne0.
\]
Thus the first-order theorem is outside its sign hypotheses, and the first-order coefficient \(L'(E,1)\) is zero in any case. The first-order doubling identity cannot by itself produce \(\operatorname{Reg}_{\mathbf Q}(E)\). What is needed is its second-order derived extension.

At square-free \(N=389\), Du's scalar-to-vector trace operator has the single active eigenvalue
\[
c_N=3\cdot2^{\omega(N)}=6.
\]
This is the scalar/vector Petersson norm correction. It is **not** the factor \(1600=40^2\), which comes from the two modular parametrization/projector factors in the \(f\otimes f\) arithmetic transfer. The two normalizations must remain separate.

## 3. The precise next object: a second-order derived arithmetic theta lift

The first-order class vanishes on the invariant \(E\)-line, but the analytic order is exactly two. The next object must therefore be a derived coefficient, not another ordinary Heegner point:
\[
\widehat\Theta^{[2]}_{f}
\quad\text{with coefficient module}\quad
\Gamma^2U,\qquad U=E(\mathbf Q)_{\mathrm{free}}.
\]
It must be constructed from a deformation of the arithmetic theta/Green family whose real local coefficient is Monroe's \(g_2\), and whose finite local coefficients are the second-order Gross weights.

The required arithmetic pairing is
\[
\mathfrak G_U^{[2]}:
(\Gamma^2U)^{\otimes2}\longrightarrow\mathbf R,
\]
with exact identity
\[
\boxed{
\mathfrak G_U^{[2]}
=\lambda_{\mathrm{NT},U}\circ\delta_U,
\qquad
\delta_U(\gamma_2(P)\otimes\gamma_2(Q))
=(P\wedge Q)^{\otimes2}.
}
\]
In the basis \(b_1=\gamma_2(P_1)\), \(b_2=\gamma_2(P_2)\), \(b_3=P_1P_2\), its matrix must be
\[
\operatorname{Reg}_{\mathbf Q}(E)
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\]
The adjoint trace-form identification and the Kummer graph cycles recorded in the preceding project notes provide a concrete geometric target for this derived lift.

## 4. Why the order-two coefficient is exactly the needed one

The base-change factorization is
\[
L(E/K,s)=L(E,s)L(E^{-11},s).
\]
Since the orders are \((2,1)\),
\[
\frac{L^{(3)}(E/K,1)}{3!}
=\frac{L''(E,1)}{2!}\,L'(E^{-11},1).
\]
The rank-one factor \(L'(E^{-11},1)\) is already represented by the Gross–Zagier point \(Q_D\). The missing coefficient \(L''(E,1)/2!\) is the analytic counterpart of the second-order determinant on \(U\).

Thus the full rank-three comparison is obtained by tensoring the new order-two determinant class on \(U\) with the already-known order-one class on \(V=\langle S\rangle\).

## 5. The exact construction to pursue

The geometric source is the Kummer threefold over the isogeny correspondence:
- the two-prime component \(q_1,q_2\) supplies the adjoint/Kummer graph module for \(\Gamma^2U\);
- its finite intersections must give the two-prime Gross weights;
- its archimedean Green current must give the renormalized second cumulant \(g_2\);
- the split \(f\otimes f\) projector must be integral after the known \(40^2=1600\) normalization;
- the third, \(q_0\)/anti-invariant component is paired with the known Gross–Zagier point \(S\).

The theorem to prove is therefore a **second-order arithmetic doubling formula on the null Jacobi line**. It is a derived extension of Du's first-order identity, not a consequence of that identity as currently stated.

## Status

**Available:** the all-level first-order arithmetic doubling identity; the exact first-order height Gram interpretation; the rank-two determinant target; the Kummer/adjoint trace-form model; Monroe's exact second Green cumulant and finite Gross weights.

**Still open:** construction of the integral second-order derived theta class and proof that its arithmetic pairing equals the rank-two Néron–Tate determinant with the common \(1600\) normalization.

No full BSD closure is claimed.

## References

- T. Du, *Arithmetic theta products and doubling at arbitrary level*, arXiv:2611.08243 (working draft, Nov. 2026), Theorems 1.1, 1.5–1.6 and Corollaries 9.29–9.32: https://arxiv.org/abs/2611.08243
- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15, §§16–18: https://doi.org/10.5281/ZENODO.24812054
- Existing project notes: \`bsd389_2026_12_07_MIXED_ORDER_2_1_DETERMINANT_REDUCTION.md\`, \`bsd389_2026_12_07_KUMMER_HEEGNER_RANK2_DERIVED_PAIRING.md\`, and \`bsd389_2026_12_07_ADJOINT_TRACE_FORM_BRIDGE.md\`.


## 6. The spectral target: a second-order genus-two arithmetic doubling identity

Du's first-order identity is a pairing of two arithmetic theta series on \(X_0(389)\), with a genus-two Eisenstein derivative on the diagonal. The rank-two block suggests taking the *next nonzero spectral coefficient* of this same genus-two kernel:
\[
\mathcal E^{[2]}_{389}(\tau_1,\tau_2)
=\frac12\left.
\frac{\partial^2}{\partial s^2}
\mathcal E_{389}(\operatorname{diag}(\tau_1,\tau_2),s)
\right|_{s=0},
\]
with the exact normalization and section fixed by the local data of Monroe's kernel.

This is not obtained by differentiating the already-proved arithmetic intersection identity: a new derived arithmetic product must first be constructed. Its Green component is the second Green cumulant \(g_2\), and its finite vertical corrections are the second-order Gross weights. The \(f\otimes f\) cuspidal projection should then induce the bilinear form on \((\Gamma^2U)^{\otimes2}\).

There is an exact local-product explanation for the numerical coefficients in the higher derivative. If local Whittaker factors have expansions
\[
W_v(s)=\sum_{j\geq0}\frac{W_v^{(j)}(0)}{j!}s^j,
\]
then
\[
\left.\frac{d^3}{ds^3}\prod_vW_v(s)\right|_{s=0}
=
\sum_{\sum j_v=3}
\frac{3!}{\prod_vj_v!}\prod_vW_v^{(j_v)}(0).
\]
In particular, if three finite factors vanish simply and
\(W'_{q_i}(0)=\ell_{q_i}\), their contribution is
\[
6\,\ell_{q_0}\ell_{q_1}\ell_{q_2}.
\]
Terms with one second derivative and one first derivative carry the multinomial coefficient \(3\); these are the natural slots for the finite second-order Gross weights and the archimedean \(g_2\). This explains the factorial pattern in Monroe's terms. The identification of the actual local sections with these derivatives still has to be proved.

The three-prime local data are naturally incoherent: take the trace-zero ternary space of the division quaternion algebra at \(q_0,q_1,q_2\), but the split trace-zero space at infinity. Since there are three finite division places and the real place is split, the sum of local quaternion invariants is \(3/2\not\equiv0\pmod{\mathbf Z}\); no single global quaternion algebra has these localizations. This is precisely why one should use an incoherent Eisenstein/relative-trace construction rather than try to transfer \(f\) to one global division algebra. The coherent order \(R_S\), the rank-eight bimodule, and its Kummer graph cycles supply the finite CM realizations; the split modular product carries \(f\otimes f\).

The resulting theorem would identify the second spectral coefficient of the genus-two kernel, after \(f\otimes f\) projection, with
\[
\lambda_{\mathrm{NT},U}\circ\delta_U.
\]
Tensoring that rank-two determinant with the rank-one Gross–Zagier factor for \(S\) gives the third-order comparison over \(K\).

**Status:** the derivative product rule and the incoherent local invariant calculation are proved. The second-order arithmetic product, its local Whittaker realization, and its equality with the rank-two determinant are still the missing theorem. This is the precise higher-order extension of Du's first-order doubling identity.
