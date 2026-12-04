# BSD 389a1 — Exact T-primary Smith profile, not merely an order-of-vanishing inequality

**Date 2026-12-04.** The following is an *exact* local Iwasawa-module structure statement for the genuine ordinary anticyclotomic Selmer complex. It strengthens the earlier inequality \(m_p\ge1+t_p/2\) by identifying the **number** of T-primary cyclic factors. It is conditional only on the explicit applicability of published ordinary anticyclotomic theorems (a density-one family of primes by the separate Sato–Tate result), not on any presumed Sha finiteness. It does NOT prove first derived Heegner nonvanishing, all-p Sha finiteness, or exact complex BSD.

## 1. Definitions and full hypotheses

Let \(E:y^2+y=x^3+x^2-2x\) and \(K=\mathbf Q(\sqrt{-11})\). Let \(p\ge7\) be a prime satisfying all four parts of Macias Castillo–Sano (2026) Hypothesis 3.6, good ordinary reduction, and p unramified in K. The explicit density-one subfamily
\(p\notin\{11,97,389\}\), \(a_p\notin\{0,\pm1\}\)
has these properties.

Let \(\Lambda=\mathbf Z_p[[T]]\), \(T=\gamma-1\), and let
\[
  C_\infty=\widetilde R\Gamma_{\mathscr F}(K,\mathbb T),\quad
  A=H^2(C_\infty),\quad
  M=H^1(C_\infty)={\rm Sel}(\mathbb T).
\]
By Kataoka–Sano 2024 Proposition 5.11, \(M\simeq\Lambda\). Let \(y_\infty\in M\) be its actual nonzero big Heegner class and \(e\) a \(\Lambda\)-basis:
\[
  y_\infty=f(T)e,\qquad m_p:=v_T(f)\ge1.
\]
The lower bound \(m_p\ge1\) follows from exact vanishing of the conductor-one Heegner trace plus derived augmentation injection (the genuine divided Heegner class note).

Let
\[
  t_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
\]
The twist by \(-11\) has finite \(\Sha\) by Gross–Zagier–Kolyvagin, so the Selmer corank over K is \(3+t_p\).

Work over the complete DVR
\[
R=\widehat{\Lambda_{(T)}}\simeq\mathbf Q_p[[T]],
\]
where finite p-power torsion is inverted.

## 2. THEOREM: exact number of elementary divisors

**Under these assumptions there exist unique integers \(a_{p,1},\dots,a_{p,2+t_p}\ge1\), up to ordering, for which**
\[
\boxed{
 A\otimes_\Lambda R
 \ \simeq\ R\ \oplus\
 \bigoplus_{j=1}^{2+t_p} R/(T^{a_{p,j}}),
 \qquad
 \sum_{j=1}^{2+t_p}a_{p,j}=2m_p.
 }\tag{1}
\]
In particular
\[
\boxed{
t_p=\dim_{\mathbf Q_p}
     \left((A\otimes_\Lambda R)_{\rm tors}[T]\right)-2.
}\tag{2}
\]
Consequently the torsion of the **actual** localised Iwasawa Selmer complex has **precisely two T-primary cyclic factors** if and only if \(\Sha(E/\mathbf Q)[p^\infty]\) is finite. Their exponents need not be 1.

**Proof.**

(i) By the canonical Nekovář duality comparison in Kataoka–Sano 2024, Lemma 5.9(ii), (v), the module \(A\) has \(\Lambda\)-rank one and its torsion at height-one prime (T) is, up to the Iwasawa involution, the T-primary torsion of the Pontryagin dual \(X_\infty\) of the anticyclotomic Selmer group. Pseudo-null modules vanish on localisation at (T), so its T-adic length is the true characteristic-ideal valuation. The integral Heegner main conjecture, as invoked in Macias Castillo–Sano 2026 Theorem 3.9, gives
\[
 \operatorname{char}_\Lambda(X_{\infty,\mathrm{tors}})
  =\operatorname{char}_\Lambda(M/\Lambda y_\infty)
   \operatorname{char}_\Lambda(M/\Lambda y_\infty)^\iota.
\]
Because \(\iota(T)=-T/(1+T)\), the two factors have identical T-valuation m_p. Therefore the total T-primary torsion length of \(A\otimes R\) is **exactly \(2m_p\)**. DVR structure yields
\[
 A\otimes R\simeq R\oplus \bigoplus_{j=1}^{s_p}R/(T^{a_{p,j}}),
 \qquad\sum_{j=1}^{s_p}a_{p,j}=2m_p.\tag{3}
\]

(ii) Nekovář derived base change, used by Macias Castillo–Sano before Definition 3.10, gives \(C_\infty\otimes^\mathbf L_\Lambda\mathbf Z_p\simeq C_0\) at augmentation. The associated exact sequence includes
\[
0\longrightarrow A/TA
 \longrightarrow H^2(C_0)
 \longrightarrow H^3(C_\infty)[T]\longrightarrow0.
\]
The last term is finite p-primary, by Kataoka–Sano §5.2.2, hence has Q_p-rank zero. Therefore
\[
  \operatorname{rank}_{\mathbf Z_p}H^2(C_0)
  =\dim_{\mathbf Q_p}\bigl((A\otimes R)/T(A\otimes R)\bigr)
  =1+s_p.\tag{4}
\]

(iii) Macias Castillo–Sano 2026 Lemma 2.19(ii) and Proposition 3.7, under Hypothesis 3.6, identify finite-level \(H^2(C_0)/p^n\) with dual classical p^n-Selmer groups. Their growth as n→∞ gives
\[
 \operatorname{rank}_{\mathbf Z_p} H^2(C_0)
 =\operatorname{corank}_{\mathbf Z_p}
   \operatorname{Sel}_{p^\infty}(E/K)=3+t_p.\tag{5}
\]
Hence \(1+s_p=3+t_p\), i.e. \(s_p=2+t_p\), proving (1). In a DVR, \((R/T^{a})[T]\) is one-dimensional over the residue field for every a≥1, so (2) follows. QED.

**Corollary 1: complete simple-zero criterion.**
\[
 \boxed{
 D_{p,K}\bmod T\ne0
 \iff m_p=1
 \iff (A\otimes R)\simeq R\oplus (R/T)^2.
 }\tag{6}
\]
For the forward implication, m=1 and (1) force \(2+t_p\le2\), so t=0 and the only two exponents are (1,1). The converse follows by the length equality \(2m=1+1=2\). The leftmost equivalence is the actual unique integral division \(y_\infty=T D_{p,K}\) inside the free rank-one module M. This is a true equivalence between a *specific* first derivative and a *specific* exact semisimple T-primary Smith profile—not merely a numerical inequality.

**Corollary 2: nilpotence defect.** Define the **higher-augmentation defect**
\[
 d_p:=\sum_j(a_{p,j}-1)
      =2m_p-(2+t_p)\ge0.
\tag{7}
\]
This measures total non-semisimplicity of the T-primary torsion of the true \(\Lambda_{(T)}\)-Selmer module. It is a nonnegative **even integer** (by p-parity, \(t_p\) even), and
\[
 \boxed{m_p=1+\frac{t_p+d_p}{2}.}\tag{8}
\]
Thus exact first-order derivative nonvanishing requires BOTH the disappearance of extra divisible Sha directions \(t_p=0\) AND zero nilpotence defect \(d_p=0\). Conversely, with both conditions met, the derivative is genuinely nonzero.

The symbol \(d_p\) is **not** known to vanish, even when \(t_p=0\). A nondegenerate first derived/Bockstein height is precisely the sort of independent arithmetic information that can eliminate higher T-powers.

## 3. Interpretation and strict limits

This algebraic classification applies **simultaneously for a density-one set of primes** of the fixed non-CM curve 389a1 (under the published ordinary hypotheses). It is genuinely stronger than the bound \(2m_p\ge2+t_p\). It explains exactly how an unexpectedly high derived order can arise either from extra Selmer directions \(t_p>0\) or from higher nilpotent Jordan blocks \(d_p>0\).

**It does not prove** that \(d_p=0\), that \(t_p=0\), or that \(D_{p,K}\bmod T\ne0\). Indeed setting \((a_1,a_2)=(2,2)\) gives \(t_p=0\), \(m_p=2\), \(d_p=2\); similarly four factors \((1,1,1,1)\) give \(t_p=2\), \(m_p=2\), \(d_p=0\). Such profiles are algebraic models, not proven realizations by elliptic curves. Characteristic-ideal equality alone gives the **sum** of exponents, not the **number**; the comparison with genuine classical Selmer supplies the number.

Density-one applicability is not cofinite applicability. Even a proof for all p in that density-one set would not alone establish full Sha finiteness. The complex leading-coefficient identity remains logically separate.

## Primary sources and audit anchors

- Kataoka–Sano, *On Euler systems for motives and Heegner points*, JAMR 2 (2024), Lemma 5.9, Proposition 5.11, Proposition 5.12 and (5.2.1): https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199
- Macias Castillo–Sano, *On Selmer complexes, Stark systems and derived p-adic heights*, arXiv:2603.23978 (2026), Lemma 2.19, Proposition 3.7, Hypothesis 3.6 and Theorem 3.9: https://arxiv.org/html/2603.23978
- Previous [density-one global applicability theorem](bsd389_2026_12_04_SATO_TATE_DENSITY_ONE_ADMISSIBLE_PRIMES_AND_INTEGRAL_DIVIDED_HEEGNER.md).
- Previous [rank-order inequality and augmentation-control proof](bsd389_2026_12_04_ANTICYCLOTOMIC_AUGMENTATION_ORDER_VERSUS_SHA_CORANK.md).

**STATUS:** EXACT_GLOBAL_DENSITY_ONE_T_PRIMARY_SMITH_COUNT_PROVED; ORDINARY_FIRST_DERIVED_NONVANISHING_OPEN; UNIFORM_SHA_FINITE_OPEN; COMPLEX_BSD_EXACT_OPEN.
