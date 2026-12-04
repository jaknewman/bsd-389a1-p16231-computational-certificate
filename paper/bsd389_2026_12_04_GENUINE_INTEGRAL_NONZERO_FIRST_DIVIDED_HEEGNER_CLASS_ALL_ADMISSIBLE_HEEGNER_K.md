# BSD 389a1 — A GENUINE nonzero integral *first divided* Heegner class, independent of Sha, at every admissible ordinary p and Heegner K

**4 December 2026. A constructive arithmetic consequence of published theorems plus the independently proved ALL-QUADRATIC torsion rigidity.** It constructs an ACTUAL nonzero integral Heegner class \(D_{p,K}\in {\rm Sel}(\mathbb T)\) satisfying \(y_\infty=(\gamma-1)D_{p,K}\), without assuming any finiteness of Sha(E/Q). It does **NOT** prove that \(D_{p,K}\bmod(\gamma-1)\) is nonzero, which is the strict low-augmentation-order condition that could imply p-primary Sha finiteness.

## 1. Precise assumptions

Let \(E:y^2+y=x^3+x^2-2x\), conductor 389, rank analytically and algebraically 2. Choose **any** imaginary quadratic Heegner field \(K=\mathbf Q(\sqrt D)\) with negative fundamental discriminant \(D\) coprime to 389 and \((D/389)=+1\).

Fix a rational prime p>=5 for which ALL of Macias Castillo–Sano (arXiv:2603.23978, 2026) Hypothesis 3.6 holds, including ordinary good reduction at p, residual \(G_K\)-surjectivity, local no-p-torsion at bad places and non-anomalousness above p; also assume p unramified in K, as in the actual anticyclotomic setup.

Define
\[
  \Gamma={\rm Gal}(K_\infty/K)\cong\mathbf Z_p,\quad
  \Lambda=\mathbf Z_p[[\Gamma]],\quad T=\gamma-1,
\]
where \(\gamma\) is any topological generator. Let \(\mathbb T=T_pE\otimes_{\mathbf Z_p}\Lambda\) (distinguish the capital *variable* T from the Tate module \(T_pE\)). Let
\[
 M={\rm Sel}(\mathbb T)
  =H^1(C_\infty),\quad
 C_\infty=\widetilde R\Gamma_{\mathscr F}(K,\mathbb T)
\]
with its **true ordinary Greenberg local conditions**, and let \(y_\infty\in M\) denote the ACTUAL norm-compatible big Heegner system.

**Published exact inputs, no Sha-finiteness assumption:**

1. Kataoka–Sano 2024, Lemma 5.9(ii), identifies \(M=H^1(C_\infty)\); Proposition **5.11** says \(M\) is a FREE \(\Lambda\)-module of rank ONE; its §5.2.1 invokes Cornut–Vatsal to prove \(y_\infty\ne0\) in \(M\).
2. Nekovář's Selmer-complex derived specialization, as used explicitly by Macias Castillo–Sano 2026 before Definition 3.10, gives
\[
 C_\infty\otimes_\Lambda^{\mathbf L}\Lambda/(T)\simeq C_0,\quad
 C_0=\widetilde R\Gamma_{\mathscr F}(K,T_pE).
\]
3. The classical Heegner specialization \(y_0\in H^1(C_0)\), coming from \(y_\infty\), is the Kummer class of the UNTWiSTED Heegner trace \(P_K\), up to a known nonzero integral normalizing factor depending on the Heegner system. Our independent *global* theorem proves \(P_K=O_E\) for **every** such K, using analytical rank two, Artin formalism, Gross–Zagier, and maximal residual Galois images:
[all quadratic torsion and all classical Heegner traces zero](bsd389_2026_12_04_UNIFORM_ALL_QUADRATIC_TORSION_ZERO_AND_ALL_HEEGNER_TRACES_ZERO.md).
Hence \(y_0=0\).

## 2. THEOREM: unique nonzero *integral* first divided class exists independently of Sha

**Theorem.** Under §1 assumptions, there exists a **unique**, nonzero class
\[
 \boxed{
 D_{p,K,\gamma}\in {\rm Sel}(\mathbb T)
 \quad\text{such that}\quad
 y_\infty=(\gamma-1)D_{p,K,\gamma}.
 }\tag{1}
\]
It is genuinely integral in the compact Greenberg Selmer module, not merely a rationalized class. Its zero/nonzero property does not depend on the choice of \(\gamma\), and changing \(\gamma\) changes \(D\) only by a unit of \(\Lambda\). No \(\Sha(E/K)\) or \(\Sha(E/\mathbf Q)\) finiteness is assumed.

**Proof.** From the derived specialization triangle
\[
 C_\infty\xrightarrow{T}C_\infty
 \longrightarrow C_0\longrightarrow C_\infty[1]
\]
comes the canonical exact sequence
\[
 0\longrightarrow H^1(C_\infty)/T H^1(C_\infty)
 \longrightarrow H^1(C_0)
 \longrightarrow H^2(C_\infty)[T]\longrightarrow0.
 \tag{2}
\]
Thus the specialization map \(M/TM\hookrightarrow H^1(C_0)\) is **injective**, even if \(H^2(C_\infty)[T]\ne0\). Since the image of \(y_\infty\) is the Kummer class of \(P_K=O_E\), it vanishes in \(H^1(C_0)\), hence already vanishes in \(M/TM\). Therefore \(y_\infty\in TM\), proving integral existence of (1). By Kataoka–Sano Proposition 5.11, \(M\cong\Lambda\) is T-torsion-free, hence multiplication by T is injective and D is unique. By Cornut–Vatsal and the source's §5.2.1, \(y_\infty\ne0\); thus \(D\ne0\).

If \(\gamma'=\gamma^u\) with \(u\in\mathbf Z_p^\times\), then
\[
 T'=\gamma'-1=T\,u(T),\qquad u(T)\in\Lambda^\times,\ u(0)=u,
\]
so the new divided class is \(D_{\gamma'}=u(T)^{-1}D_\gamma\). QED.

## 3. The exact residual obstruction, not solved by the theorem

Define the **specialized first derived Heegner class**
\[
 \boxed{\overline D_{p,K}
 :=D_{p,K,\gamma}\bmod T M\in M/TM,\quad
  \text{defined up to }\mathbf Z_p^\times.}\tag{3}
\]
Although \(D_{p,K,\gamma}\ne0\) in \(M\), its reduction \(\overline D_{p,K}\) **may be zero**: a nonzero class can lie in \(T M\), e.g. \(D=T e\). The theorem shows only
\[
 {\rm ord}_{T=0}y_\infty\ge1,\qquad
 D_{p,K,\gamma}\ne0.
\]
It does **NOT** establish
\[
 \boxed{\overline D_{p,K}\ne0}
 \quad\Longleftrightarrow\quad
 \boxed{y_\infty\notin T^2M}
 \quad\Longleftrightarrow\quad
 \boxed{{\rm ord}_{T=0}y_\infty=1}.
\]
The rightmost equivalence is exact because M is free rank one. This is the **one remaining order-of-vanishing condition** for the first derived Heegner system at p.

Under the published ordinary Heegner main conjecture and the source-verified rational augmentation control documented in [the previous rank/order theorem](bsd389_2026_12_04_ANTICYCLOTOMIC_AUGMENTATION_ORDER_VERSUS_SHA_CORANK.md), the nonzero condition \(\bar D_{p,K}\ne0\) implies \(\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]=0\), hence its finiteness. But the implication cannot be reversed without an additional nondegenerate-derived-height theorem, and the criterion is still an unproved nonvanishing.

**Correct strength of the gain:** Construction of a *genuine* integral nonzero **divided class** in the actual \(\Lambda\)-adic Selmer group is CLOSED independently of Sha. *Primitivity at augmentation* and the specialized *true derived nonvanishing* remain OPEN.

## 4. A forced quadratic augmentation factor in the genuine characteristic ideal

Kataoka–Sano §5.2.1 Conjecture 5.7, proved in the stated ordinary setting by Burungale–Castella–Kim and invoked by Macias Castillo–Sano Thm 3.9, gives
\[
 {\rm char}_\Lambda(M/\Lambda y_\infty)\,
 {\rm char}_\Lambda(M/\Lambda y_\infty)^\iota
 ={\rm char}_\Lambda(X_\infty),
 \tag{4}
\]
where \(X_\infty\) is the *torsion submodule* of the dual anticyclotomic Selmer group and \(\iota(\gamma)=\gamma^{-1}\).

Choose a \(\Lambda\)-basis \(e\) of M and write \(D=g(T)e\ne0\). Then
\[
 y_\infty=Tg(T)e,\qquad
 {\rm char}_\Lambda(X_\infty)
  =\bigl(T\iota(T)\,g(T)g^\iota(T)\bigr)
  =\bigl(T^2 g(T)g^\iota(T)\bigr)
 \tag{5}
\]
as IDEALS (the sign and \(1+T\) factor are units). Therefore:
\[
\boxed{T^2\mid {\rm char}_\Lambda(X_\infty)}
\quad\text{for EVERY admissible ordinary p/K, without Sha-finiteness}.
\tag{6}
\]
Moreover
\[
 \boxed{
 \overline D_{p,K}\ne0
 \iff g(0)\ne0
 \iff {\rm ord}_{T=0}{\rm char}_\Lambda(X_\infty)=2.
 }\tag{7}
\]
Notice: \(g(0)\ne0\) means **nonzero in \(\mathbf Q_p\)**; it does not mean \(g(0)\) is a \(\mathbf Z_p\)-unit. Finite p-Sha can remain despite (7).

Again, (7) is a precise comparison, NOT a proof of its hypotheses. The universal factor (6) is a genuine unconditional-on-Sha consequence of the rank-two vanishing + classical Gross–Zagier + the published main conjecture.

## 5. Scope and final obligations

- **CLOSED:** all-quadratic torsion rigidity; classical Heegner trace identically zero for all Heegner K; integral divisibility \(y_\infty\in T{\rm Sel}(\mathbb T)\), unique **nonzero** integral first divided Heegner class; forced \(T^2\)-factor in genuine anticyclotomic Selmer torsion characteristic ideal under the full published ordinary hypotheses.
- **OPEN:** \(\overline D_{p,K}\ne0\) (which would rule out a second T-divisibility); an all-good-prime analogue encompassing supersingular and anomalous primes; global Sha finiteness; and the exact archimedean complex BSD identity.

### Primary sources
- Kataoka–Sano, *On Euler systems for motives and Heegner points*, JAMR 2 (2024), §5.2.1, Lemma 5.9(ii), Proposition 5.11, equation (5.2.1) and Proposition 5.12:
  https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199
- Macias Castillo–Sano, *On Selmer complexes, Stark systems and derived p-adic heights* (2026), Hypothesis 3.6, Theorem 3.9 and derived base-change before Definition 3.10:
  https://arxiv.org/html/2603.23978
- LMFDB 389.a1 (all-p maximal Galois image, rank 2):
  https://www.lmfdb.org/EllipticCurve/Q/389a1/

**VERDICT:** GENUINE_NONZERO_INTEGRAL_FIRST_DIVIDED_HEEGNER_CLASS_PASS; UNIVERSAL_T2_CHAR_FACTOR_PASS_UNDER_MCS_HYPOTHESES; AUGMENTATION_DERIVED_CLASS_PRIMITIVITY_OPEN; ALL_PRIMES_SHA_FINITE_OPEN; COMPLEX_BSD_EXACT_OPEN.
