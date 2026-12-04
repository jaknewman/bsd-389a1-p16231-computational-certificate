# BSD 389a1 — A rank/order inequality for the genuine big Heegner class and the Selmer corank at augmentation

**4 December 2026. A source-verified consequence of the published *integral* Heegner main conjecture.** This note proves the augmentation-control step using published derived base change and finite-level Selmer comparison, while separating the *unproved* first derived nonvanishing. It does NOT prove finiteness of Sha or exact complex BSD.

## 1. Genuine arithmetic setting and cited inputs

Let \(E:y^2+y=x^3+x^2-2x\), \(K=\mathbf Q(\sqrt{-11})\). The algebraic ranks are \(\operatorname{rk}E(\mathbf Q)=2\), \(\operatorname{rk}E^{(-11)}(\mathbf Q)=1\), and \(\operatorname{rk}E(K)=3\). The twist has finite full Sha by Gross–Zagier–Kolyvagin, whereas finiteness of \(\Sha(E/\mathbf Q)\) remains open.

Fix p≥5 of good **ordinary** reduction, unramified in K, satisfying all four parts of Macias Castillo–Sano (2026) Hypothesis 3.6. In particular residual \(G_K\)-surjectivity, no local p-torsion above 389, and non-anomalousness at every place above p are required. No claim is made for supersingular or excluded anomalous primes.

Let \(\Lambda=\mathbf Z_p[[\Gamma_{\mathrm{ac}}]]\simeq\mathbf Z_p[[T]]\). Write \(M={\rm Sel}(\mathbb T)\), the rank-one big Heegner Selmer module, with genuine Heegner system \(y_\infty\in M\). Let \(X\) denote the Pontryagin dual of the corresponding discrete anticyclotomic Selmer group. Localize at \((T)\) and complete:
\[
R=\widehat{\Lambda_{(T)}}\simeq\mathbf Q_p[[T]].
\]
It is a DVR, and p is invertible. Under the established Heegner main conjecture, as used in Macias Castillo–Sano Theorem 3.9 (via Kataoka–Sano 2024, Proposition 5.12 and (5.2.1)), \(M\otimes R\) is a free rank-one \(R\)-module. Choose a generator \(e\), and write
\[
y_\infty=f(T)e,\qquad m=v_T(f)\in\mathbf Z_{\ge0}.
\]
The exact equality of *integral* characteristic ideals implies
\[
\boxed{v_T{\rm char}_R(X_{\rm tors}\otimes R)=2m.}\tag{1}
\]
The involution \(\iota:T\mapsto(1+T)^{-1}-1\) preserves the T-valuation, which explains the factor 2 even if the global formulation is \(f(T)f(T^\iota)\), rather than \(f(T)^2\).

**Source audit:** Kataoka–Sano, *On Euler systems for motives and Heegner points*, J. Assoc. Math. Res. 2 (2024), Eq. (5.2.1), Proposition 5.12, proof: the image of the inverse determinant lattice under the generic \(\pi\) is the torsion characteristic ideal times the two Heegner Selmer lines. Macias Castillo–Sano 2026 Theorem 3.9 proves the existence of the determinant basis mapping to \(y_\infty\otimes y_\infty\) under Hypothesis 3.6.

This entire paragraph is about the **genuine** big Heegner class, not the formal rank-three model or the elementary global MW determinant.

## 2. A separate exact algebraic rank-order lemma

**Lemma (DVR Smith bound).** Let \(R=k[[T]]\) be a DVR, and let \(X\) be a finitely generated \(R\)-module of generic rank one:
\[
X\simeq R\oplus\bigoplus_{j=1}^{s}R/(T^{a_j}),\qquad a_j\ge1
\]
after discarding torsion supported away from \(T\). Then
\[
\dim_k(X/TX)=1+s\le1+\sum_{j=1}^{s}a_j
=1+v_T{\rm char}_R(X_{\rm tors}).\tag{2}
\]
Equality holds iff all nonzero elementary divisors have exponent one. This is a purely unconditional DVR module calculation.

Combining (1) and (2) gives
\[
\boxed{\dim_{\mathbf Q_p}(X_R/TX_R)\le1+2m.}\tag{3}
\]

## 3. The augmentation-control gate is now CLOSED under Hypothesis 3.6

**Upgrade from the previous audit: under the entire published Macias Castillo–Sano Hypothesis 3.6, the rational control needed for the rank-order bound follows from their Selmer-complex results, without adding an independent Sha-finiteness assumption.**

Let \(C_\infty:=\widetilde{\mathbf R}\Gamma_{\mathscr F}(K,\mathbb T)\), and let \(C_0:=\widetilde{\mathbf R}\Gamma_{\mathscr F}(K,T_pE)\). Nekovář's derived base-change theorem (the same Proposition 8.10.10 invoked in Macias Castillo–Sano 2026 immediately before their Definition 3.10) gives
\[
  C_\infty\otimes_{\Lambda}^{\mathbf L}\Lambda/(T)\simeq C_0.
  \tag{AC1}
\]
Its associated hypercohomology long exact sequence yields
\[
 0\longrightarrow H^2(C_\infty)/T H^2(C_\infty)
 \longrightarrow H^2(C_0)
 \longrightarrow H^3(C_\infty)[T]\longrightarrow0.
 \tag{AC2}
\]
Kataoka–Sano 2024, §5.2.2 (printed p. 198), explicitly notes that \(H^3(C_\infty)\) is a **finite** \(p\)-primary module. Thus its rightmost contribution in (AC2) vanishes after tensoring with \(\mathbf Q_p\), without assuming Sha(E/K) finite. Hence
\[
 \operatorname{rank}_{\mathbf Z_p} H^2(C_0)
 =\dim_{\mathbf Q_p}\left(
   \big(H^2(C_\infty)\otimes_\Lambda R\big)/
       T\big(H^2(C_\infty)\otimes_\Lambda R\big)\right).
 \tag{AC3}
\]

On the other hand, Macias Castillo–Sano **Lemma 2.19(ii)** identifies
\[
 H^2(C_0)/p^n
 \ \simeq\
 H^1_{\mathcal F^\ast}(K,E[p^n]^\ast(1))^\ast
\]
under their hypotheses, and their **Proposition 3.7** identifies the group on the right with the dual of the classical \(\operatorname{Sel}_{p^n}(E/K)\), using **Hypothesis 3.6(iv)**. Therefore, by letting \(n\) tend to infinity and comparing the linear-in-\(n\) cardinality growth,
\[
 \operatorname{rank}_{\mathbf Z_p} H^2(C_0)
 =\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/K)
 =3+t_p,
 \tag{AC4}
\]
where the final equality follows from the rank-three Kummer sequence over K, odd-primary quadratic Shapiro/isogeny descent and Gross–Zagier–Kolyvagin's finiteness of the rank-one twist Sha. **No finiteness assumption on \(\Sha(E/\mathbf Q)[p^\infty]\) is used.**

Kataoka–Sano 2024, Eq. (5.2.1) and Proposition 5.12 (printed p. 198), identify \(H^2(C_\infty)\otimes_\Lambda R\) as a generic rank-one \(R\)-module plus a torsion module whose characteristic-ideal \(T\)-valuation is exactly \(2m\), by the integral Heegner main conjecture. Write its elementary divisors as
\[
 H^2(C_\infty)\otimes_\Lambda R
   \simeq R\oplus\bigoplus_{j=1}^{s}R/(T^{a_j}),
 \qquad a_j\ge1,\quad \sum a_j=2m.
 \tag{AC5}
\]
Combining (AC3), (AC4) and (AC5) proves **the actual arithmetic equality**
\[
  3+t_p=1+s\le1+\sum a_j=1+2m.
\]
Thus
\[
\boxed{2\,\operatorname{ord}_{T=0}y_\infty\ge2+t_p.}\tag{5}
\]
For \(p\ge5\), parity gives \(t_p\in2\mathbf Z_{\ge0}\), so
\[
\boxed{\operatorname{ord}_{T=0}y_\infty\ge 1+t_p/2.}\tag{6}
\]

**Unconditional-on-Sha corollary (but conditional on all the actual published local/Galois hypotheses 3.6):**
\[
\boxed{
  (y_\infty/T)\bmod T\ne0 \text{ in the rational big-Heegner Selmer line}
  \Longrightarrow t_p=0
  \Longrightarrow \Sha(E/\mathbf Q)[p^\infty]\text{ finite}.
}\tag{7}
\]
The leftmost first-derivative nonvanishing remains **UNPROVED**: it cannot be deduced from Theorem 3.9's mere primitive determinant basis or from generic nonvanishing/\(\mu=0\). The rank-order implication and the augmentation control are now both established under the cited published hypotheses; no new conjectural control is inserted.

**Source check:** Macias Castillo–Sano 2026, Proposition 2.4 (perfectness), Lemma 2.19(ii) (comparison of \(H^2/p^n\) with dual Selmer), Proposition 3.7 (classical local Selmer), Hypothesis 3.6, and the derived specialization identity before Definition 3.10. Kataoka–Sano 2024, printed page 198, equation (5.2.1) and Proposition 5.12, plus the finite-\(H^3\) observation on the same page.

## 4. Sharp limitations, both proved by elementary models

**Finite Sha can be arbitrarily large despite a nonzero first derivative.** Over \(\mathbf Z_p[[T]]\), take
\[
C_a:\quad R^5\xrightarrow{\mathrm{diag}(0,T,T,T+p^a,T+p^a)}R^5.
\]
The determinant comparison can be modeled by \(y_\infty=T(T+p^a)e\). Over \(\mathbf Q_p[[T]]\) its order is exactly 1, but its derived coefficient is \(p^a\). Specializing the integral complex at T=0 gives \(\mathbf Z_p^3\) in H1 and \(\mathbf Z_p^3\oplus(\mathbf Z_p/p^a)^2\) in H2. Thus the finite torsion has order \(p^{2a}\), unbounded with a. Hence **first rational nonvanishing implies at most finiteness, not triviality**. Proving a *unit* and an integral comparison would be a strictly stronger step.

**Conversely, no equivalence:** take \(y_\infty=T^m(T+p^a)\) with m≥2 in the analogous perfect complex, while the special free cohomological rank remains 3. Then \(t_p=0\) can be compatible with higher augmentation order (degenerate derived height). Thus (7) is a sufficient criterion, not a proved necessary condition.

The formal examples are not elliptic curves, and do not claim to satisfy the entire geometric Heegner package.

## 5. Where a genuinely new proof must enter

The theorem above closes the **rank-order implication** from an independently first-order nonzero genuine big Heegner class to p-Sha finiteness, under the source-verified derived-specialization and local hypotheses. It does NOT construct that first derivative, and it does not yield cofinite applicability because the published Heegner theorem is ordinary and non-anomalous.

A realistic new approach must:
1. prove \(y_\infty/T\bmod T\ne0\) in the *true* anticyclotomic Selmer line from independent global geometry or a higher explicit reciprocity, rather than from the rank/corank being 3;
2. establish the analogue uniformly beyond the good ordinary/non-anomalous range, or use a different all-good-prime Euler system; and
3. prove the exact **complex** leading coefficient comparison independently of BSD.

A geometric p-adic regulator on the three known MW points, even if nonzero, is insufficient by itself: extra Selmer directions may still exist, as certified by the archived formal extra-Selmer countermodel.

**Sources**
- Macias Castillo–Sano (2026), Theorems 3.9 and 3.12, Hypothesis 3.6, Lemma 2.19(ii), Proposition 3.7, and derived specialization before Definition 3.10: https://arxiv.org/html/2603.23978
- Kataoka–Sano (2024), eq. (5.2.1), Proposition 5.12, and proof on printed page 198: https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199
- Burungale–Castella–Kim (2021), *A proof of Perrin-Riou's Heegner point main conjecture*.
- Earlier [formal specialization model](bsd389_2026_12_04_HEEGNER_DETERMINANT_SPECIALIZATION_mu0_NOT_DERIVED_UNIT_COUNTERMODEL.md) and [cross-system Fitting comparison](bsd389_2026_12_04_GALOIS_SCOPE_AND_EXACT_HEEGNER_STARK_KURIHARA_FITTING_BRIDGE.md).

**Status:** EXACT_DVR_RANK_ORDER_LEMMA_PROVED; HEEGNER_MAIN_CONJECTURE_CHARACTERISTIC_IDEAL_PUBLISHED; DERIVED_AUGMENTATION_CONTROL_CLOSED_UNDER_MCS_HYPOTHESIS_3_6; TRUE_FIRST_DERIVED_NONVANISHING_OPEN; UNIFORM_SHA_FINITE_OPEN; EXACT_COMPLEX_BSD_OPEN.
