# BSD 389a1 — exact remaining frontier after the 6 December audit

**Date:** 2026-12-06  
**Scope:** distinguish what is already constructed from the genuinely missing derived arithmetic comparison and the original higher Gross–Zagier pairing.

## 1. The global Mordell–Weil determinant already exists

Let
\[
E/\mathbf Q:\ y^2+y=x^3+x^2-2x,\qquad K=\mathbf Q(\sqrt{-11}),
\qquad E^D=E^{-11}.
\]
The saturated rational Mordell–Weil basis is
\[
P_1=(0,0),\qquad P_2=(1,0),\qquad E(\mathbf Q)_{\rm tors}=0.
\]
Thus the global integral Mordell–Weil determinant
\[
\boxed{\Theta_E=P_1\wedge P_2\in\det_{\mathbf Z}E(\mathbf Q)_{\rm free}}
\]
is already a primitive generator, independent of Sha. Its real Néron–Tate norm is exactly
\[
\boxed{\|\Theta_E\|_{\rm NT}^2
=\det(\langle P_i,P_j\rangle)_{i,j=1}^2
=\operatorname{Reg}_{\mathbf Q}(E)>0.}
\]
The regulator has an independently certified real interval. This is the **Mordell–Weil determinant**, not the missing derived Euler-system class. The equality between this regulator and the complex leading coefficient is not proved.

## 2. The rank-three base-change lattice also has index exactly one

The twist \(E^{-11}\) has rank one with generator
\[
Q_D=(-11/4,117/8),
\]
and its image is
\[
S=\phi(Q_D)=(1/4,-1/2+\sqrt{-11}/8),\qquad S^\sigma=-S.
\]
The exact 2-saturation argument in
paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md
proves
\[
\boxed{
E(K)_{\rm free}
=\mathbf ZP_1\oplus\mathbf ZP_2\oplus\mathbf ZS.
}
\]
Hence
\[
\det E(K)_{\rm free}
\simeq \det E(\mathbf Q)_{\rm free}
       \otimes E^{-11}(\mathbf Q)_{\rm free}
\]
integrally. The unknown Mordell–Weil index has been removed.

The period and regulator conventions are:
\[
\Omega_{E/K}^{BSD}
=\frac12\Omega_E^{BSD}\Omega_{E^{-11}}^{BSD},
\qquad
\operatorname{Reg}_{K}^{BSD}(E)
=8\operatorname{Reg}_{\mathbf Q}(E)
  \operatorname{Reg}_{\mathbf Q}(E^{-11}).
\]
Thus their product over \(K\) is four times the product of the two rational-field period-regulator products. Conditional on the three BSD formulas, this gives
\[
B_K=\frac14 B_{\mathbf Q}(E)B_{\mathbf Q}(E^{-11}),
\quad
B_F=\frac{|\Sha(F)|\prod_vc_v}{|E(F)_{\rm tors}|^2}.
\]
This is a conditional quotient identity, not an unconditional comparison of Sha groups. The separate 2-primary Sha comparison is not supplied by the degree-four isogeny.

## 3. A primitive strict Selmer line also exists—but it is not the derived Kato class

For every good non-anomalous \(p\ge5\) for which \(E(\mathbf Q_p)[p]=0\), the actual rational generators give a primitive integral class
\[
Z_p\in\operatorname{Sel}_0(\mathbf Q,T_pE)
\]
by taking the primitive kernel of the one-dimensional local Kummer map. This construction does not assume Sha finite. The exact formula and proof are in
paper/bsd389_2026_12_04_PRIMITIVE_GLOBAL_MW_DETERMINANT_STRICT_SELmer_LINE_and_GENERALIZED_KATO_SCALAR.md.

This proves that the global Mordell–Weil determinant has a genuine integral p-adic strict-Selmer shadow. It does **not** prove that the *special derived Euler/Kato class* is nonzero. A formal Selmer-complex countermodel already shows that a primitive determinant basis, generic nonvanishing and \(\mu=0\) do not force the first nonzero augmentation coefficient to be a p-adic unit:
paper/bsd389_2026_12_04_HEEGNER_DETERMINANT_SPECIALIZATION_mu0_NOT_DERIVED_UNIT_COUNTERMODEL.md.

## 4. The exact missing arithmetic scalar

Under the precise auxiliary hypotheses of Castella–Hsieh / Castella for generalized Kato classes, the derived class lies on the strict Selmer line, so one may write
\[
\boxed{\kappa_p^{DR}(E,g)=c_p^{DR}\,Z_p.}
\]
The published comparison gives, under those hypotheses,
\[
\boxed{
c_p^{DR}\ne0
\quad\Longleftrightarrow\quad
\Sha(E/\mathbf Q)[p^\infty]\text{ is finite}.
}
\]
The hypotheses are prime-dependent (in particular the cited theorem is an ordinary-prime theorem with an auxiliary CM form and nonvanishing conditions); it is not a theorem for every p, and it does not automatically cover all supersingular or residual-exceptional primes.

This identifies the precise gap:

1. **Nonvanishing:** prove \(c_p^{DR}\ne0\) for every p outside a genuinely finite exceptional set. This would give cofinite p-primary finiteness.
2. **Integral valuation:** determine \(v_p(c_p^{DR})\) in the correct determinant lattice, including Tamagawa and local-condition factors. Nonzero alone gives finiteness, not \(\Sha[p^\infty]=0\). To prove the predicted trivial Sha, the corrected leading coefficient must be a unit.
3. **Uniformity:** make the construction compatible across p, including supersingular and residual-exceptional primes, and obtain a single arithmetic support bound. A finite list of p-primary certificates is not a global finiteness theorem.

At p=5, the first-layer primitivity result is conditional on the published Stage-XXVII arithmetic certificate. At p=2, the independent 2-descent gives \(\Sha(E/\mathbf Q)[2^\infty]=0\). Neither result supplies the all-prime comparison.

The relevant published higher-rank Kato results prove nonvanishing under explicit Iwasawa hypotheses; they do not turn the primitive Mordell–Weil determinant into a uniformly primitive derived class. See BCGS and the generalized-Kato comparison:
https://arxiv.org/abs/2312.09301
https://arxiv.org/abs/2312.01481

## 5. The exact missing archimedean reciprocity

The real period and regulator are fixed, and the independent interval for
\[
\Xi_E=\frac{L''(E,1)/2}{\Omega_E^{BSD}\operatorname{Reg}_{\mathbf Q}(E)}
\]
is very close to \(1\). That interval is not an equality theorem and cannot establish integrality of \(\Xi_E\).

The missing archimedean statement is an independently defined arithmetic/derived regulator whose real realization is exactly the Néron–Tate determinant and whose complex period normalization is exactly the leading coefficient \(L''(E,1)/2\), with the finite Selmer/Fitting factor independently identified. This is the rank-two higher Gross–Zagier / Bloch–Kato determinant comparison. Merely naming the determinant line or choosing \(\Xi_E\) as its scalar would be circular.

Over \(K\), Monroe v15 makes the target explicit in Question 17.5: an arithmetic intersection pairing on Heegner data, independent of L-functions, with:
- the trilogarithmic Green term \(g_2\) at infinity;
- the squared local Gross lengths and split-prime weights;
- the definite quaternionic contributions for \(|S|=3\);
- value equal to a \(3\times3\) Néron–Tate determinant.

The counting identities for the definite orders are proved, but the moduli interpretation for \(|S|=3\) and the global arithmetic pairing are open. The paper itself states that Conjecture 17.4(b), given (a), is equivalent to BSD over \(K\). Thus this is not a consequence of the local counting theorem.

## 6. Important analytic-scope correction

The new Rankin/Hecke note constructs a canonical cusp-corrected holomorphic projection and computes its f-pairing exactly by unfolding. That is a valid analytic construction.

It does **not yet** prove Monroe v15 Conjecture 17.4(a) for the per-pair object of Definition 17.3. The missing coefficientwise theorem must identify the actual pair decomposition—including the complete shifted theta factor, finite terms, the ramified-11 sign, archimedean terms, three-prime contributions and cusp constants—with the canonical Hecke projection. The original fitted exponential cutoff is also not proved equivalent to it.

Therefore the precise status is:
- exact Rankin pairing for the newly defined canonical projection: **proved**;
- identity of that projection with Monroe's original per-pair regularization: **open**;
- higher Gross–Zagier arithmetic pairing and determinant reciprocity: **open**.

The canonical projection must not be used to claim that the manuscript's original Conjecture 17.4(a) has been proved.

## 7. Exact closure theorem sought

A complete proof for \(389a1/\mathbf Q\) would require a single coherent comparison package with three independent maps:

\[
\begin{array}{c}
\text{Heegner / generalized-Kato derived class}\\
\downarrow\ \text{integral leading-term comparison}\\
\det_{\mathbf Z_p} C_f(E/\mathbf Q,T_pE)
\end{array}
\qquad
\begin{array}{c}
\Theta_E=P_1\wedge P_2\\
\downarrow\ \text{Néron--Tate realization}\\
\operatorname{Reg}_{\mathbf Q}(E)
\end{array}
\]
and a proved archimedean reciprocity identifying their rational normalizations with \(L''(E,1)/2\).

The p-adic comparison must control the *finite* Sha Fitting ideal, not only the rational Selmer corank or a primitive Mordell–Weil line. The archimedean comparison must be established independently of BSD, not inferred from the conjectural arithmetic side.

**Final verdict:** the global Mordell–Weil determinant, its real Néron–Tate norm, the rank-three lattice index-one decomposition, and the primitive strict Selmer shadows are already constructed. The remaining work is not to construct another MW wedge. It is to prove the derived coefficient \(c_p^{DR}\) has the correct nonzero integral valuation uniformly in p, and to establish the higher Gross–Zagier archimedean reciprocity (including the coefficientwise identification of the original per-pair kernel). These are the exact unresolved BSD-level statements. No global Sha finiteness or complete BSD proof is claimed.


## 8. Local archimedean special function now exact (2026-12-06)

The local trilogarithmic Green function \(g_2\) is no longer an open special-function identity. Its closed form has been proved exactly from the hypergeometric differential equation and the \(O(u^{-2})\) boundary condition; see
paper/bsd389_2026_12_06_EXACT_TRILOGARITHMIC_GREEN_PROOF.md.

The remaining archimedean obstruction is therefore strictly global: construct the arithmetic/derived pairing independently of \(L\)-functions and prove that the complete sum of the now-explicit local terms (including the finite and three-prime terms) equals the Néron–Tate determinant. The paper's own §11.3 explains why products of derived divisors and the ordinary higher-Chow regulator do not supply this central comparison. This global comparison is the rank-two higher Gross–Zagier statement, equivalent here to the BSD leading-term identity after the rank-one twist is removed.


## 2026-12-06 addendum — explicit rank-three lattice and local intersection input

For each definite quaternionic pair \(\gamma=\alpha+\beta j\), the three elements
\[
\gamma,\quad \gamma\sqrt{-11},\quad \sqrt{-11}\gamma
\]
form a nondegenerate rank-three quadratic lattice (away from the degenerate endpoints) with Gram matrix
\[
T_\gamma=
\begin{pmatrix}
m&0&0\\
0&11m&11A\\
0&11A&11m
\end{pmatrix},
\quad
m=N(\alpha)+389dN(\beta),\quad A=N(\alpha)-389dN(\beta).
\]
This gives a concrete candidate index for a genus-three arithmetic special-cycle series.

He–Zhu, arXiv:2612.03101, Theorem 1.2.1(ii), prove the local rank-three Kudla–Rapoport identity on a product of Drinfeld spaces:
\[
\operatorname{Int}_Z(L)=\partial\operatorname{Den}_{2,2}^{-,-}(L).
\]
The remaining comparison is to realize \(T_\gamma\) as the integral special-homomorphism lattice in a global product-of-Shimura-curves model, identify its local density derivatives with Monroe's factors, supply the archimedean Green current \(g_2\), and prove that the \(f\otimes f\) arithmetic degree is the Néron–Tate determinant. See
paper/bsd389_2026_12_06_ARITHMETIC_COMPARISON_RANK3_SPECIAL_CYCLES.md.

This is a sharper construction of the missing arithmetic object, not yet a proof of the global identity.


## 9. Multi-place Clifford obstruction (2026-12-06)

For the rank-three lattice \(L_\gamma=\langle\gamma,\gamma a,a\gamma\rangle\), \(a=\sqrt{-11}\), the diagonal form is
\[
\langle m,44N(\alpha),44\cdot389d\,N(\beta)\rangle.
\]
Its even Clifford algebra is exactly \(B_S=(-11,-389d)\). Thus its finite local obstruction set is the full set \(S\), not a singleton. Chen–Zhu's rank-three special cycle on the ordinary split surface \(\mathrm{Ell}\times\mathrm{Ell}\) is therefore empty for \(|S|=3\). The He–Zhu split product-Drinfeld local theorem cannot simply be applied at those places without an inner-form modification.

This is a genuine no-go for the naive geometric construction and sharpens the target: construct a multi-place inner-form/relative derived Heegner object with local factors at every \(q\in S\), tensor them, and prove that its real regulator and \(f\otimes f\) projection give the Néron–Tate determinant. The exact calculation is in
paper/bsd389_2026_12_06_ARITHMETIC_COMPARISON_RANK3_SPECIAL_CYCLES.md.


## 10. Relative motivic lift and determinant polarization (2026-12-06)

The ordinary split rank-three arithmetic special cycle does not solve \(|S|=3\): for positive-definite \(T_\gamma\), Chen–Zhu's Theorem 14.2.1 gives zero Green current, and if the algebraic cycle is empty the full arithmetic degree is zero. A new relative/multi-place object is required.

The concrete target is an integral relative \(K_3\)/higher-Chow class on \(\mathcal X_0(389)^2\), with \(K_2\)-boundaries at all \(q\in S\), exact trilogarithmic regulator \(g_2\), and \(f\otimes f\) regulator \(3!\det H_{\mathrm{NT},K}\). The existing norm-kernel \(K_2\) symbol \(\kappa_4\) is candidate boundary data, not yet a lift.

The determinant identity itself has a precise local expansion: if \(H_v\) are local Néron height matrices and \(H_{\rm NT}=\sum_v H_v\), then the contribution of three distinct rank-one places is
\[
6\ell_{q_1}\ell_{q_2}\ell_{q_3}
\det[u_{q_1},u_{q_2},u_{q_3}]^2.
\]
The three-prime term in Monroe therefore predicts a unimodular local-direction condition. Proving that condition and constructing the relative motivic lift are the two concrete steps in the arithmetic comparison. See
paper/bsd389_2026_12_06_MULTIPLACE_RELATIVE_K3_REGULATOR_TARGET.md.
