# BSD 389a1: the correct rank-two derivative is FIRST order; exact two-stage regulator formula


> **2026-12-04 exact primitive GEOMETRIC strict-class clarification.** We have now constructed, without Sha input, a **fixed primitive rank-two MW determinant** \(\Theta_E=P_1\wedge P_2\), with exact positive REAL Néron–Tate squared norm \(\operatorname{Reg}(E)\). For every good \(p\ge5\) with \(E(\mathbf Q_p)[p]=0\), its p-adic shadow yields an ACTUAL primitive **integral strict Selmer Kummer class**
> \[
> Z_p=\frac{\ell_{p,2}}{p^{k_p}}P_1-\frac{\ell_{p,1}}{p^{k_p}}P_2,\quad
> k_p=\min(v_p(\ell_{p,1}),v_p(\ell_{p,2})).
> \]
> By Kummer exactness \(E(\mathbf Q)\otimes\mathbf Z_p\) is saturated in \(\mathrm{Sel}(\mathbf Q,T_pE)\). Crucially, Zp is NOT the missing BKS **derived Euler zeta class**: it exists even if \(\Sha[p^\infty]\) has positive divisible corank. Castella (arXiv:2312.01481, Theorem 5.2.3 and Remark 5.2.5) gives, under exact ordinary auxiliary hypotheses, a true comparison \(\kappa_p^{DR}(E,g)=c_p^{DR}Z_p\); \(c_p^{DR}\ne0\) **iff** the \(\mathbf Q_p\)-Selmer has dimension two, i.e. iff \(\Sha[p^\infty]\) is finite. Thus nonzero geometric Zp alone does not force the *special Euler-system coefficient* nonzero. Full self-contained proof and the sharply localized coefficient obstruction: [4 December 2026 primitive MW determinant / strict Selmer / generalized Kato scalar](bsd389_2026_12_04_PRIMITIVE_GLOBAL_MW_DETERMINANT_STRICT_SELmer_LINE_and_GENERALIZED_KATO_SCALAR.md).
>

**2026-12-02. Source-checked methodological correction and exact algebraic lemma.**
**Status:** legitimate identification of an already-existing *cyclotomic first-order* Kato/Darmon derivative; an exact two-stage Taylor identity; no global Sha finiteness or complex BSD conclusion.

## 1. Why the previous second-order class-divisibility target was wrong

For the rank-two curve \(E: y^2+y=x^3+x^2-2x\), the rank of \(E(\mathbf Q)\) is \(r=2\). The derivative of *Kato's cohomology class* in Burns–Kurihara–Sano (BKS) is in augmentation order \(r-1=1\), whereas the **analytic leading coefficient** of the complex Hasse–Weil \(L\)-function is order \(r=2\). These are different orders, associated to different objects.

Relevant published reference: David Burns, Masato Kurihara and Takamichi Sano, *On derivatives of Kato's Euler system for elliptic curves*, Journal of the Mathematical Society of Japan 76 (2024), 855–919, DOI [10.2969/jmsj/90699069](https://doi.org/10.2969/jmsj/90699069). For the exact mathematical statements used below see [arXiv:1910.07404, Conjecture 1.1 and §4.2, Proposition 4.5 and Definition 4.6](https://arxiv.org/abs/1910.07404).

The general finite-extension formulation distinguishes the following three obligations (Conjecture 1.1):
1. **order of vanishing:** \(\mathcal N_{F/\mathbf Q}(z_F)\in H^1(\mathcal O_{F,S},T_pE)\otimes I^{r-1}\);
2. **integrality:** the analytic BSD element lies in the prescribed integral \(\wedge^r H^1\) lattice;
3. **leading-term comparison:** its Bockstein image equals the derivative in \(I^{r-1}/I^r\).

For \(r=2\), the right target is **\(I/I^2\)**, *not* \(I^2/I^3\) for the Euler-system **cohomology class**. The second power occurs in the analytic scalar leading coefficient and can emerge after the regulator is applied.

**CRITICAL CIRCULARITY AUDIT.** BKS Theorem 1.3 for general real abelian extensions assumes, among other conditions, finiteness of both \(\Sha(E/F)[p^\infty]\) and \(\Sha(E/\mathbf Q)[p^\infty]\). It cannot be used to *prove* the latter. The *separate cyclotomic* result of BKS Proposition 4.5 proves \(z_n\in I_n^{a}H_n^1\), \(a=\max(0,r_{\rm alg}-1)\), in the Iwasawa setting via Kato's results and appropriate cohomological freeness hypotheses. Proposition 4.5 and Definition 4.6 define the cyclotomic derivative; they do not prove it is nonzero, a primitive element, or an isomorphism of Selmer determinant lines. Do not silently transfer any theorem to all p unless its actual residual and local hypotheses are checked.

The BKS comparison \(\kappa_\infty=\mathrm{Boc}_\infty(\eta^{\rm BSD})\) remains the generalized Perrin–Riou conjectural leading-term identity in rank two; sections that *define* \(\eta^{\rm BSD}\) in terms of \(H^1\) over \(\mathbf Q_p\) assume \(p\)-primary Sha finiteness (Hypothesis 2.2(iii)). This prohibits treating that identity as an independent proof of Sha-finiteness.

## 2. Exact universal first-derivative lemma over the Iwasawa algebra

Let \(R\) be a commutative ring, \(\Lambda=R[[T]]\), and \(H\) a \(\Lambda\)-module on which \(T\) acts injectively (e.g. any free \(\Lambda\)-module). For any
\[
z\in TH
\]
there is a **unique** \(w\in H\) such that \(z=T w\).

The class
\[
\boxed{\kappa(z):=(w\bmod TH)\otimes(T\bmod T^2)
  \in (H/TH)\otimes_R(T)/(T^2)} \tag{1}
\]
is canonical with respect to the choice of coordinate \(T=\gamma-1\): replacing \(T\) by another generator \(T'=a(T)T\) with \(a(T)\in\Lambda^\times\) changes \(w\) to \(w'=a(T)^{-1}w\), and modulo \(T\) the two scaling factors cancel in the tensor product.

**Proof.** Existence comes from \(z\in TH\), uniqueness from injectivity of \(T\). Under \(T'=a(T)T\), one has \(z=T'w'\) with \(w'=a^{-1}w\), while \(T'\equiv a(0)T\bmod T^2\), proving independence. QED.

The construction itself says nothing about \(\kappa(z)\neq0\). In fact
\[
\boxed{\kappa(z)\ne0
\iff z\in TH\setminus T^2H}\tag{2}
\]
whenever \(H/TH\) is \(R\)-torsion free (so the natural tensor identification is faithful). If \(R=\mathbf Z_p\) and \(H/TH\) is a finite free \(\mathbf Z_p\)-module, *primitivity* means \(\kappa(z)\notin p\big((H/TH)\otimes I/I^2\big)\). This is a separate **mod-p** assertion, not a consequence of mere existence.

## 3. Exact two-stage regulator formula

Let \(R\) be an integral domain, \(H\) a finite free \(\Lambda=R[[T]]\)-module, \(\mathcal L:H\to\Lambda\) be \(\Lambda\)-linear, \(u(T)\in\Lambda^\times\), and \(z=Tw\in TH\). Set
\[
F(T)=u(T)\mathcal L(z)=T u(T)\mathcal L(w).
\]
Assume the **independently verified** divisibility \(F\in T^2\Lambda\), which by invertibility of \(u\) is equivalent to \(\mathcal L(w)\in T\Lambda\).

Writing \(\mathcal L(w)=T a(T)\), we obtain an **unconditional formal identity under these explicit assumptions**:
\[
\boxed{[T^2]F=u(0)a(0)
=u(0)\Big[\frac{\mathcal L(w)}{T}\Big]_{T=0}.} \tag{3}
\]
The right-hand expression is the **derived regulator of the first cohomological derivative**, not a second derivative \(z/T^2\) of the original class.

If \(\mathcal L:H\to\Lambda\) is only a simplified model for the true Perrin–Riou/Coleman regulator, the actual arithmetic application still requires its precise integral normalization and local-condition-compatible Bockstein comparison. Nor does an order-two *complex* \(L\)-zero on its own establish \(\operatorname{ord}_{T=0}F\ge2\) for a \(p\)-adic \(L\)-function.

**Minimal example:**
\[
H=\Lambda,\quad z=T,\quad \mathcal L(x)=T x,\quad u=1.
\]
Then \(\kappa(z)=1\otimes T\) is primitive and \(F=T^2\) has unit quadratic coefficient. But \(z\notin T^2H\); requiring that stronger divisibility would incorrectly reject this valid two-stage situation.

## 4. Why this does *not* automatically kill Sha (sharp algebraic countermodel)

For every prime \(p\), use the same primitive first-order toy model
\(\Lambda_p=\mathbf Z_p[[T]],\ z_p=T,\ \mathcal L_p(x)=T x\), so the coefficient \([T^2]F_p=1\) at **every p**.

Separately, take a perfectly presented abstract family
\[
X_p=\mathbf Z_p^2\oplus(\mathbf Z_p/p)^2,\quad
\operatorname{Fitt}_{2,\mathbf Z_p}(X_p)=(p^2).
\]
This respects the even valuation/square cardinality expected for finite \(p\)-primary Sha, yet has nontrivial torsion at **every** prime.

Thus even the trio
- a canonical primitive cohomological derivative \(\kappa_p\);
- a unit second analytic coefficient at every \(p\);
- a perfect rank-two Selmer-shaped module \(X_p\)

does NOT logically imply finite support of torsion **without an actual map/comparison theorem relating the derivative and regulator to this particular \(X_p\)**. This model is only an abstract logical counterexample, not a claimed arithmetic elliptic curve.

This sharpens our global program: the missing input is not the mere existence of a cyclotomic derivative; it is an **independent integral zeta–Selmer determinant comparison, with a rationally descended global normalization**.

## 5. What recent literature *does* and *does not* supply

- BKS (2024) establishes the cyclotomic derivative and proves substantial results for leading terms, but its rank-two generalized Perrin–Riou *leading-term equality* is conjectural and the relevant finite-level theorem invokes Sha-finiteness.
- Macias Castillo–Sano, [*On Selmer complexes, Stark systems and derived p-adic heights*, arXiv:2603.23978 (2026)](https://arxiv.org/html/2603.23978), Theorem 1.5 (also 3.4), constructs canonical determinant-to-Stark-system isomorphisms under its hypotheses. This provides a rigorous framework in which a **basis** of the determinant line governs Fitting ideals. It does **not** identify the Kato-derived class \(\kappa_p\) with such a basis for 389a1, nor give an all-prime rational descent or complex equality.
- Calonge Fabregat, [*Elliptic units, derived Heegner classes and the p-adic BSD quotient of CM elliptic curves of rank two*, arXiv:2611.09192 (2026)](https://arxiv.org/abs/2611.09192), is for CM elliptic curves \(y^2=x^3-Dx\), unlike non-CM 389a1; its comparison with the complex quotient is formulated as a conjecture even in that special CM setting.

## 6. Precise remaining proof obligations, no repeated local computations

**A. Integral prime-uniform comparison:** Exhibit an independently constructed rank-two derived motivic/Euler-system element in an arithmetic integral determinant lattice and prove, without presupposing Sha-finiteness, that it maps to a primitive basis/Stark system controlling the *true* rank-two Selmer Fitting ideal for all but a fixed finite set of primes. The cyclotomic \(\kappa_p\) is a valid candidate ingredient, not the proof of that comparison.

**B. Exact archimedean reciprocity:** Derive an element-level theorem equating the common rational normalization of that determinant class with the exactly normalized complex moment
\[
L''(E,1)/2=\frac{2\pi}{\sqrt{389}}
\int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy,
\]
and the Néron real period and Néron–Tate regulator. The latter is not implied by a \(p\)-adic regulator formula.

**Verdict:** A spurious T²-class-divisibility blocker is removed. The canonical first-order cohomological derivative exists in the suitable cyclotomic setting, but its nonvanishing/primitivity and integral determinant/archimedean comparisons remain the **nonformal** BSD obstructions.

Related previous note (now requiring interpretation through this correction):
[second Mellin moment, generic T²-lifting obstruction, and Cassels–Tate](bsd389_rank2_second_mellin_moment_bockstein_obstruction_and_Cassels_Tate_2026-12-02.md).
