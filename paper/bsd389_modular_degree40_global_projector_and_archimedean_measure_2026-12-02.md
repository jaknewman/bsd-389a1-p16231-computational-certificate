# 389a1: degree-40 modular projector, rank-two factor 1600, and exact archimedean area identity


> **2026-12-02 Cassels–Tate/Rosati ADDENDUM (new arithmetic strengthening of Proposition 2).** For every \(p\ge7\), not only is \(\Sha(E)[p^\infty]\) a direct summand of \(\Sha(J_0(389))[p^\infty]\), but the sum is **ORTHOGONAL** for the Cassels–Tate pairing. If \(\pi:J\to E\) is the optimal quotient and \(\iota=\pi^\dagger:E\to J\) its dual, the exact transfer formula is
>
> \[
> \boxed{\langle\iota_*x,\iota_*y\rangle_{\rm CT,J}
> =40\langle x,y\rangle_{\rm CT,E},\qquad
> \langle\iota_*x,z\rangle_{\rm CT,J}=0\ \ \forall\,z\in\ker\pi_* .}
> \]
>
> This uses self-adjointness of \(e=\iota\pi/40\), and holds **without assuming Sha finite**. Mazur's visibility theorem yields \(\mathrm{Vis}_{J_0(389)}(\Sha(E))[p^\infty]=0\) for all p≥7: only the **VISIBLE** Sha classes are killed by modular degree 40, not the whole Sha(E). Historical Stein tables also show \(\mathrm{rank}_{\mathbf Z}J_0(389)(\mathbf Q)=13\), so J is NOT a rank-zero auxiliary variety. Full proof and precise limitation: [degree-40 orthogonal Cassels–Tate splitting, visibility and rank 13](bsd389_DEGREE40_CASSELSTATE_ORTHOGONAL_MODULAR_SHA_SPLITTING_VISIBILITY_2026-12-02.md).
>

**2026-12-02 — STATUS: proved geometric/algebraic consequences of established inputs; neither global Sha finiteness nor the exact BSD leading-coefficient identity is proved.**

## 0. Grounded inputs, definitions, and scope

Let
\[
E/\mathbf Q:\quad y^2+y=x^3+x^2-2x
\]
be the strong Weil curve 389a1, \(N=389\). The [LMFDB record](https://www.lmfdb.org/EllipticCurve/Q/389a1/) lists:

- **modular degree** \(d=40\);
- **Manin constant** \(c_E=1\);
- algebraic Mordell–Weil rank \(2\), rational torsion trivial.

These data, which should be independently certified for a fully self-contained computer-assisted proof, are not consequences of BSD. The LMFDB field \`sha=1\` denotes a numerical/analytic BSD quantity and **must not** be interpreted as a proven finiteness or order statement.

Let \(J=J_0(389)\), let \(\varphi:X_0(389)\to E\) denote the optimal modular parametrization (based at a rational cusp), and denote the induced quotient by
\[
\pi:J\to E.
\]
Let \(\iota:E\cong E^\vee\to J^\vee\cong J\) be the dual homomorphism, using the canonical principal polarizations.

## 1. The finite-degree identity and a projector over \(\mathbf Z[1/40]\)

**Proposition 1 (standard modular degree identity).** The duality relations give
\[
\boxed{\pi\circ\iota=[40]_E.} \tag{1}
\]
This is the standard equality \(\varphi_*\varphi^*=[\deg\varphi]\) between Jacobians.

Define, in \(\operatorname{End}(J)\otimes\mathbf Z[1/40]\),
\[
e_E=\frac{\iota\pi}{40}.
\]
It is an idempotent:
\[
e_E^2=\frac{\iota(\pi\iota)\pi}{40^2}
=\frac{\iota[40]\pi}{40^2}
=e_E. \tag{2}
\]
It acts as the identity on the \(E\)-isotypic factor, after inverting 40. As \(40=2^3\cdot5\), this construction applies over \(\mathbf Z_p\) for **every** prime \(p\notin\{2,5\}\).

**Proposition 2 (all-prime-except-2,5 direct summand).** For every \(p\nmid40\),
\[
\boxed{\Sha(E/\mathbf Q)[p^\infty]
\text{ is a direct summand of }
\Sha(J/\mathbf Q)[p^\infty].} \tag{3}
\]
The same conclusion holds for the respective \(p^\infty\)-Selmer groups, and for their Pontryagin duals (with the directions of the dual maps reversed).

**Proof.** Morphisms of abelian varieties over \(\mathbf Q\) act functorially on Galois cohomology and preserve the local kernels that define \(\Sha\); similarly they preserve Kummer local conditions defining \(p^\infty\)-Selmer groups. Their induced maps still satisfy
\[
\pi_*\circ\iota_*=[40].
\]
Multiplication by 40 is an automorphism of any \(p\)-primary torsion group when \(p\nmid40\). Consequently
\[
\left([40]^{-1}\circ\pi_*\right)\circ\iota_*=\operatorname{id},
\]
so \(\iota_*\) is split injective. This requires **no** finiteness assumption on \(\Sha\). QED.

**Important boundary.** Equation (3) does **not** make \(\Sha(J)\) finite, nor does it bound its \(E\)-summand; hence it does not imply \(\Sha(E)[p^\infty]=0\), finite support, or any uniform bound for \(\Sha(E)\). Any assertion that the number 40 (or 1600) annihilates \(\Sha(E)\) is unsupported by (1): the composition is multiplication *by* 40, not the zero map.

The proper \(p\)-integral statement for Selmer complexes is their compatibility with these split morphisms and their usual local conditions at \(p\nmid40\); a determinant-line trivialization or zeta isomorphism **does not** follow from the projector alone.

## 2. Exact meaning of 1600 on the rank-two Mordell–Weil lattice

Since \(E(\mathbf Q)_{\rm free}\simeq\mathbf Z^2\), multiplication by 40 induces
\[
\wedge^2[40]:\wedge^2 E(\mathbf Q)_{\rm free}
\longrightarrow\wedge^2 E(\mathbf Q)_{\rm free}
\]
equal to multiplication by
\[
\boxed{40^2=1600.} \tag{4}
\]

In particular \([E(\mathbf Q)_{\rm free}:40 E(\mathbf Q)_{\rm free}]=1600\). For any full rank-two basis \(P_1,P_2\), the canonical Néron–Tate pairing satisfies
\[
\langle 40P_i,40P_j\rangle_{\rm NT}
=40^2\langle P_i,P_j\rangle_{\rm NT}.
\]
Therefore the **height Gram determinant** changes by \(40^4=2\,560\,000\), while the exterior-power determinant/index changes by \(40^2=1600\). These distinct powers must not be conflated.

This gives an **independently established occurrence** of the earlier research factor “1600”. It does **not** identify that older factor's source or prove that it is the normalization of a derived zeta class, a regulator ratio, or the complex BSD leading term.

## 3. Exact archimedean identity from modular geometry

Let \(f\in S_2(\Gamma_0(389))\) be the normalized newform associated with \(E\), and set
\[
\omega_E=\frac{dx}{2y+1}.
\]
With the Manin constant \(c_E=1\), the differential pullback is
\[
\boxed{\varphi^*\omega_E=2\pi i f(z)\,dz.} \tag{5}
\]
Define the Petersson norm in the explicit weight-two convention
\[
\|f\|^2_{\rm Pet}
=\int_{\Gamma_0(389)\backslash\mathfrak H}|f(z)|^2\,dx\,dy,
\]
and the flat period-lattice area
\[
A_E=\frac{i}{2}\int_{E(\mathbf C)}
\omega_E\wedge\overline{\omega_E}
=\operatorname{Area}(\mathbf C/\Lambda_{\omega_E}).
\]

**Proposition 3 (exact, independently of BSD).**
\[
\boxed{4\pi^2\|f\|_{\rm Pet}^2=40 A_E.} \tag{6}
\]

**Proof.** Pulling back the area form by (5) gives
\[
\frac{i}{2}\varphi^*\omega_E\wedge
\overline{\varphi^*\omega_E}
=4\pi^2|f(z)|^2\,dx\,dy.
\]
On the other hand, the degree formula for the finite map \(\varphi\) gives
\[
\int_{X_0(389)(\mathbf C)}
\varphi^*\left(\frac{i}{2}\omega_E\wedge\overline{\omega_E}\right)
=(\deg\varphi)\,A_E=40A_E.
\]
Equate the two integrals. QED.

The formula exactly ties a **complex modular-form norm** to the area of the Néron period lattice. It is not a formula for the real period \(\Omega_E\) alone, and it contains no Néron–Tate regulator. Any conversion of \(A_E\) to \(\Omega_E\) requires a carefully fixed second period and a convention for connected components of \(E(\mathbf R)\).

In particular, (6) does **not** prove
\[
\frac{L''(E,1)}{2}=\Omega_E\,\operatorname{Reg}(E),
\]
and does not relate \(L''(E,1)\) to the height pairing without a separate higher-rank arithmetic/archimedean comparison theorem.

## 4. A rigorous no-go for the tempting 40/1600 uniform-Sha shortcut

The splitting \(\pi_*\iota_*=[40]\) alone cannot prove the finiteness, let alone vanishing, of its \(\Sha(E)\)-factor: algebraically, it is compatible with an arbitrary family of \(p\)-primary groups, even a nonzero family at every \(p\nmid40\). Indeed, for any group \(A_p\), choose \(B_p=A_p\oplus C_p\), \(\iota_p(a)=(a,0)\), and \(\pi_p(a,c)=40a\). Then \(\pi_p\iota_p=40\), while the size and support of \(A_p\) remain completely unrestricted. This is a **formal algebraic countermodel**, not a claim that such \(\Sha\) groups occur for a particular elliptic curve.

Thus neither (1) nor (6) is the missing **uniform p-integral comparison** to the true second Selmer Fitting ideal, nor the **derived archimedean reciprocity** to the \(L\)-function's second derivative.

## 5. Precise next target without repeating local-prime computations

The geometric factor is now explicitly normalized:
- \(\pi\iota=[40]\) over \(\mathbf Q\);
- \(\wedge^2(\pi\iota)=[1600]\) on the free rank-two Mordell–Weil determinant;
- \(4\pi^2\|f\|^2=40A_E\) at infinity.

**Still open and genuinely arithmetic** are:
1. Construct an independent integral *rank-two derived* zeta/height object and prove that its specializations govern \(\operatorname{Fitt}_{2,\mathbf Z_p}(\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee)\) for almost every \(p\), without assuming Sha finiteness or sneaking in a diagonal scalar equivalent to the conclusion.
2. Identify its \(\mathbf C\)-realization with \(L''(E,1)/2\) in the *same* Néron-differential, real-period, and Néron–Tate regulator normalization, beyond the standard differential-area identity.

The separate notes
[global diagonal Fitting intersection](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md) and
[profinite determinant countermodel](bsd389_uniform_global_integral_det_vs_profinite_counterexample_2026-11-01.md)
show why a rational scalar with unspecified local Fitting membership cannot simply be posited as a “new theorem”: its membership is equivalent to the global Sha finiteness target.

**Verdict:** this checkpoint is a correct modular/archimedean normalization and exclusion of one circular shortcut, not a completed BSD proof.

Sources: [LMFDB 389a1](https://www.lmfdb.org/EllipticCurve/Q/389a1/); [LMFDB raw record](https://www.lmfdb.org/EllipticCurve/Q/data/389.a1); standard Jacobian push–pull identity for a finite morphism of curves and weight-two Petersson metric as defined above.
