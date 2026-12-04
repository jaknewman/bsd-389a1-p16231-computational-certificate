# BSD 389a1 — Kato's original theorem: the upper bound uses the **p-adic** L-function, not complex analytic rank; a correct second-coefficient finiteness gate

**4 December 2026. SOURCE-LEVEL MATHEMATICAL AUDIT and exact conditional proposition.** No proof of the global BSD conjecture, the global finiteness of Sha(E/Q), or the complex rank-two leading coefficient is asserted. Do not merge this diagnostic into a proof narrative as though it supplied the missing nonvanishing.

## 1. The source-verified key distinction

The original reference is Kazuya Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque **295** (2004), pp. 117–290:
https://www.numdam.org/item/AST_2004__295__117_0.pdf

Kato's introductory principal-theorem list explicitly distinguishes:
- **Theorem 14.2:** special-value nonvanishing \(L(f,\chi,k/2)\ne0\) implies finiteness of the appropriate Selmer group;
- **Theorem 17.4:** for good ordinary p, the cyclotomic dual Iwasawa Selmer module \(X\) is **torsion over the Iwasawa algebra**, and its characteristic ideal divides (up to documented p-powers) the **p-adic zeta/L-function**;
- **Theorem 18.4:** \(\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}(\mathbf Q,V_pE)\) is bounded by the order of zero of the **p-adic zeta/L-function** at the critical point.

In Chapter IV, §17, Theorem 17.4(1) literally states \(X(T)\) is a torsion \(\Lambda\)-module. Part (2) is a height-one characteristic-ideal inequality against \(L_{p\text{-adic}}(f)\). It does NOT state
\[
  \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
  \le \operatorname{ord}_{s=1}L(E,s)
  \quad\text{for all analytic ranks}.
\tag{FALSE-ATTRIBUTION}
\]
The rightmost order in this falsely attributed statement is **complex**. Conflating it with the p-adic order would collapse a major open rank-two question.

Independent corroboration: W. Stein et al., *Algorithms using Iwasawa theory*, §§6–7, explicitly report Kato's 17.4 as torsionness over \(\Lambda\). They separately prove that the *algebraic p-adic characteristic series* has order at least the Mordell–Weil rank, and equals it **if and only if** the p-adic height is nondegenerate and the p-primary Sha finite. Thus equality of the relevant orders, not generic torsionness, is the actual rank-two obstacle:
https://wstein.org/papers/works/works.pdf

## 2. A March 2026 advertised full proof has an identifiable unsupported step

Xiong Wang, *The Birch and Swinnerton-Dyer Conjecture for Analytic Rank Two: A Complete Proof via Definite Anticyclotomic Iwasawa Theory*, ResearchGate, March 2026, DOI 10.13140/RG.2.2.14539.86569, makes the step explicitly in Proposition **17.2(a)**: "By Theorem 4.8(a), \(\operatorname{corank}\operatorname{Sel}_{p^\infty}(E/\mathbb Q)\le r_{\rm an}(E)=2\)" and then advertises it as "Kato's bound", using it in §17.4 to conclude Sha-finiteness.

https://www.researchgate.net/publication/401385931_The_Birch_and_Swinnerton-Dyer_Conjecture_for_Analytic_Rank_Two_A_Complete_Proof_via_Definite_Anticyclotomic_Iwasawa_Theory

**Verdict:** this invocation does **not** follow from Kato Theorems 17.4 and 18.4. Any purported independent argument establishing that complex-order corank bound would itself be a major new theorem and has to be proved from separate inputs; citing Kato is insufficient. We therefore cannot import that manuscript as a proof of the Sha finiteness of 389a1. The note does not claim the paper has no other possible valid argument; it identifies a decisive gap in the *displayed final inference*.

## 3. CORRECT theorem: a second *cyclotomic p-adic L-coefficient* would suffice

Let \(E:y^2+y=x^3+x^2-2x\) (rank exactly 2, torsion zero), and let p>=5 be a good ordinary non-anomalous prime, with the customary residual hypotheses for Kato's Euler-system divisibility and Mazur's cyclotomic control.

Let \(\Lambda=\mathbf Z_p[[T]]\), \(X_{\rm cyc}\) denote the Pontryagin dual of the classical cyclotomic p∞ Selmer module, and \(L_p(E,T)\in\Lambda\otimes\mathbf Q_p\) the correctly normalised cyclotomic p-adic L-function.

Assume precisely the following established theorem-level inputs at this p:
- \(X_{\rm cyc}\) is \(\Lambda\)-torsion;
- at the height-one prime \((T)\), its characteristic divisor is bounded by \(L_p(E,T)\):
\[
 v_T {\rm char}_\Lambda(X_{\rm cyc})
 \le v_T L_p(E,T);
\tag{K}
\]
- the rational specialisation \(X_{\rm cyc}/T X_{\rm cyc}\) has the same \(\mathbf Q_p\)-dimension as \(\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee\otimes\mathbf Q_p\). Under good ordinary/non-anomalous standard control this is valid up to finite kernel and cokernel.

Write \(r_p=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)=2+t_p\), \(t_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]\).

**Theorem (exact one-way implication).** If
\[
 \boxed{\operatorname{ord}_{T=0} L_p(E,T)=2,}
\tag{C2}
\]
then
\[
\boxed{t_p=0,\qquad \Sha(E/\mathbf Q)[p^\infty]\text{ is finite}.}
\tag{SF}
\]

**Proof.** At the DVR \(R=\mathbf Q_p[[T]]\), decompose
\(X_{\rm cyc}\otimes R\simeq\bigoplus_j R/(T^{a_j})\).
The length \(\sum a_j\) is \(v_T\operatorname{char}X_{\rm cyc}\), while its mod-T dimension is the **number** of elementary divisors. Hence by (K) and control:
\[
  2+t_p = r_p \le
     v_T{\rm char}_\Lambda(X_{\rm cyc})
     \le v_TL_p(E,T).
\tag{1}
\]
If (C2) holds then \(t_p\le0\), so \(t_p=0\). Since the p∞ Selmer is cofinitely generated, p∞ Sha of corank zero is finite. QED.

**Note:** this proof is a standard Kato/control argument, not a discovery of an unconditional nonzero second coefficient. It is STRICTLY stronger as an assumption than \(\operatorname{ord}_{s=1}L(E,s)=2\): the latter is about a complex-valued function, and **no theorem identified here** converts it unconditionally into (C2).

**Concrete coefficient target.** If the normalised p-adic L-function has leading order at least 2, then (C2) is equivalent to the NONZERO second Taylor coefficient \([T^2]L_p(E,T)\ne0\) in \(\mathbf Q_p\). This is an independent *possible sufficient witness*, analogous to the true first derived Heegner class and the nonzero degree-two Kurihara modular symbol; it is not shown to exist for all p. Unit status would be stronger and relevant to finite Sha order.

## 4. Sharp formal countermodel against the misquoted Kato step

Fix any odd p. Let
\[
X=\bigl(\mathbf Z_p[[T]]/(T)\bigr)^{\oplus4},
\quad L_p(T)=T^4,
\]
and separately let a *complex* analytic L-series formally have a double central zero. Then \(X\) is \(\Lambda\)-torsion, the Kato-style divisibility \(char(X)\mid L_p\) holds with equality, and the p-adic function has the expected lower vanishing order at least 2. Yet
\[
\dim_{\mathbf Q_p}(X/TX\otimes\mathbf Q_p)=4,
\]
compatible with rank-two Mordell–Weil plus two extra p-divisible Sha directions.

This is **not** an elliptic curve counterexample. It shows abstractly why the actual Iwasawa torsionness/divisibility and the *independent* complex analytic order 2 do not imply corank 2. The missing input is precisely the **upper bound** \(v_T L_p(E,T)\le2\) or an equivalent independent low-order special-element nonvanishing.

## 5. Conclusive research decision

For E=389a1, the potential global proof has to independently prove a p-adic second Taylor coefficient nonzero (or a true first Heegner derivative / Kurihara degree-two class) for all sufficiently large p, with a plan covering the nonordinary exceptions; this is **not supplied** by Kato's original theorem, generic main-conjecture equalities, Sato–Tate density-one admissibility, or the complex rank-two leading coefficient alone.

Even if (SF) were established for all p, the **exact complex** BSD leading-coefficient identity remains a logically separate obligation.

**AUDIT STATUS:** KATO_COMPLEX_ANALYTIC_RANK_BOUND_MISATTRIBUTION_FOUND; CORRECT_KATO_P_ADIC_L_SECOND_COEFFICIENT_CRITERION_PROVED_UNDER_STANDARD_HYPOTHESES; SECOND_COEFFICIENT_GLOBAL_NONVANISHING_OPEN; GLOBAL_SHA_FINITENESS_OPEN; COMPLEX_BSD_EXACT_OPEN.
