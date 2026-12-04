# BSD 389a1 — A rank/order inequality for the genuine big Heegner class and the Selmer corank at augmentation

**4 December 2026. A sharpened, rigorously conditional/standard-control consequence of the published *integral* Heegner main conjecture.** This note distinguishes (1) the \(\Lambda\)-integral determinant main-conjecture theorem, (2) augmentation control, and (3) the *unproved* first derived nonvanishing. It does NOT prove finiteness of Sha or exact complex BSD.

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

## 3. The exact augmentation control gate — must be stated, not hidden

To compare the left side with the **classical** Selmer corank, one requires the rational augmentation-control isomorphism
\[
\boxed{(X_R/TX_R)\xrightarrow{\sim}
\bigl(\operatorname{Sel}_{p^\infty}(E/K)^\vee\bigr)\otimes_{\mathbf Z_p}\mathbf Q_p,}
\tag{AC}
\]
up to a naturally specified duality. Equivalently, one only needs equality of the two vector-space dimensions. The standard ordinary/non-anomalous control theorem is the appropriate source; Macias Castillo–Sano's Proposition 3.7 identifies the finite-level *Greenberg* conditions with classical Selmer conditions under Hypothesis 3.6(iv), and their derived specialization of Selmer complexes underlies their Theorem 3.12. **Do not assume (AC) is automatic merely from determinant freeness**: it is a separate control/derived-base-change check. In any application one must verify its actual local/global hypotheses.

With (AC) in force, odd-primary quadratic Shapiro/isogeny gives
\[
\dim_{\mathbf Q_p}(X_R/TX_R)
=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/K)
=3+t_p,
\quad t_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],
\tag{4}
\]
because the rank-one twist's Sha is finite. Substitution in (3) yields the concrete bound
\[
\boxed{2\,\operatorname{ord}_{T=0}y_\infty\ \ge\ 2+t_p.}
\tag{5}
\]
By p-parity, \(t_p\) is even for this E, so more explicitly
\[
\boxed{\operatorname{ord}_{T=0}y_\infty\ge1+\frac{t_p}{2}.}
\tag{6}
\]

**Crucial one-way consequence, under (AC) and all the published theorem hypotheses:**
\[
\boxed{y_\infty/T\bmod T\ne0\text{ over }\mathbf Q_p
\quad\Longrightarrow\quad t_p=0
\quad\Longrightarrow\quad\Sha(E/\mathbf Q)[p^\infty]\text{ finite}.}\tag{7}
\]
The first condition asserts the first augmentation derivative is genuinely nonzero *in the rational rank-one Heegner Selmer line*, not merely that the generic Heegner system is nonzero, or has \(\mu=0\). The theorem itself does NOT establish this hypothesis. If \(t_p\ge2\), (6) forces the first derivative to vanish.

**Scope note:** If (AC) is not independently verified at a given p, only the robust inequality (3) is asserted there; the Sha consequence (7) must not be used. This protects the application from tacit nonordinary or local-error assumptions.

## 4. Sharp limitations, both proved by elementary models

**Finite Sha can be arbitrarily large despite a nonzero first derivative.** Over \(\mathbf Z_p[[T]]\), take
\[
C_a:\quad R^5\xrightarrow{\mathrm{diag}(0,T,T,T+p^a,T+p^a)}R^5.
\]
The determinant comparison can be modeled by \(y_\infty=T(T+p^a)e\). Over \(\mathbf Q_p[[T]]\) its order is exactly 1, but its derived coefficient is \(p^a\). Specializing the integral complex at T=0 gives \(\mathbf Z_p^3\) in H1 and \(\mathbf Z_p^3\oplus(\mathbf Z_p/p^a)^2\) in H2. Thus the finite torsion has order \(p^{2a}\), unbounded with a. Hence **first rational nonvanishing implies at most finiteness, not triviality**. Proving a *unit* and an integral comparison would be a strictly stronger step.

**Conversely, no equivalence:** take \(y_\infty=T^m(T+p^a)\) with m≥2 in the analogous perfect complex, while the special free cohomological rank remains 3. Then \(t_p=0\) can be compatible with higher augmentation order (degenerate derived height). Thus (7) is a sufficient criterion, not a proved necessary condition.

The formal examples are not elliptic curves, and do not claim to satisfy the entire geometric Heegner package.

## 5. Where a genuinely new proof must enter

The theorem above closes the **rank-order implication** from an independently first-order nonzero genuine big Heegner class to p-Sha finiteness, under the explicitly stated control gate. It does NOT construct that first derivative, and it does not yield cofinite applicability because the published Heegner theorem is ordinary and non-anomalous.

A realistic new approach must:
1. prove \(y_\infty/T\bmod T\ne0\) in the *true* anticyclotomic Selmer line from independent global geometry or a higher explicit reciprocity, rather than from the rank/corank being 3;
2. establish the analogue uniformly beyond split ordinary p, or use a different all-good-prime Euler system; and
3. prove the exact **complex** leading coefficient comparison independently of BSD.

A geometric p-adic regulator on the three known MW points, even if nonzero, is insufficient by itself: extra Selmer directions may still exist, as certified by the archived formal extra-Selmer countermodel.

**Sources**
- Macias Castillo–Sano (2026), Theorems 3.9 and 3.12, Hypothesis 3.6, Proposition 3.7: https://arxiv.org/html/2603.23978
- Kataoka–Sano (2024), eq. (5.2.1), Proposition 5.12, and proof on printed page 198: https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199
- Burungale–Castella–Kim (2021), *A proof of Perrin-Riou's Heegner point main conjecture*.
- Earlier [formal specialization model](bsd389_2026_12_04_HEEGNER_DETERMINANT_SPECIALIZATION_mu0_NOT_DERIVED_UNIT_COUNTERMODEL.md) and [cross-system Fitting comparison](bsd389_2026_12_04_GALOIS_SCOPE_AND_EXACT_HEEGNER_STARK_KURIHARA_FITTING_BRIDGE.md).

**Status:** EXACT_DVR_RANK_ORDER_LEMMA_PROVED; HEegNER_MAIN_CONJECTURE_CHARACTERISTIC_IDEAL_PUBLISHED; AUGMENTATION_CONTROL_REQUIRED_AND_EXPLICIT; TRUE_FIRST_DERIVED_NONVANISHING_OPEN; UNIFORM_SHA_FINITE_OPEN; EXACT_COMPLEX_BSD_OPEN.
