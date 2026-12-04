# BSD 389a1 — A real global primitive rank-two motivic/MW determinant, an integral strict Selmer line for every good non-anomalous p, and the EXACT derived Kato coefficient obstruction

**4 December 2026. Proven arithmetic class, precise conditional comparison from published Castella–Hsieh / Castella, and strict scope.** This does **not** prove global finiteness of Sha or the exact complex BSD equality. It DISAMBIGUATES the genuinely independent primitive *Mordell–Weil/Kummer class* from the missing primitive *derived Euler-system / zeta class*; confusing the two would amount to assuming BSD.

## 1. One FIXED global integral source, with an exact real realization

For
\[
E/\mathbf Q:y^2+y=x^3+x^2-2x,
\]
Cremona's independently established **saturated** rational Mordell–Weil basis is
\[
P_1=(0,0),\qquad P_2=(1,0),\qquad E(\mathbf Q)_{\rm tors}=0.
\]
Define the **integral primitive MW determinant**
\[
\boxed{\Theta_E=P_1\wedge P_2\ \in
       \bigwedge\nolimits_{\mathbf Z}^2 E(\mathbf Q)_{\rm free}\simeq\mathbf Z.}\tag{1}
\]
It is a literal basis generator, without any dependence on Sha, auxiliary primes, main conjectures or BSD.

For the standard LMFDB/Sage Néron–Tate height normalization, the canonical height is the exact *doubling x-height limit*
\[
 \widehat h(P)=\lim_{n\to\infty}4^{-n}h_x([2^n]P).
\]
Its associated bilinear pairing is \(\langle P,Q\rangle=(\widehat h(P+Q)-\widehat h(P)-\widehat h(Q))/2\).
The positive norm squared of the determinant is the genuine real BSD regulator
\[
\boxed{
  \|\Theta_E\|^2_{\rm NT}=
  \det(\langle P_i,P_j\rangle)_{i,j=1}^2
  =\operatorname{Reg}(E)>0.
}\tag{2}
\]
The independently archived certified real interval is
\(0.1524560923844<\operatorname{Reg}(E)<0.1524641863095\).
These claims do NOT identify the second complex derivative \(L''(E,1)/2\) with the regulator, which would be the unresolved archimedean BSD comparison.

## 2. THEOREM: actual INTEGRAL primitive rank-one STRICT p-Selmer class without Sha input

Fix **any** prime p>=5 of good reduction, p≠389, such that
\[
\boxed{E(\mathbf Q_p)[p]=0}\tag{3}
\]
(for example, p non-anomalous: \(p\nmid \#E(\mathbf F_p)\)). This includes EVERY good supersingular p>=5, since \(a_p=0\) implies \(\#E(\mathbf F_p)=p+1\).

Write
\[
 M_p=E(\mathbf Q)\otimes\mathbf Z_p\simeq\mathbf Z_p^2
\]
inside the actual compact Kummer Selmer group
\(\mathrm{Sel}(\mathbf Q,T_pE)\), not a formal rank-two model.
The p-adic completion \(E(\mathbf Q_p)^\wedge_p\) has Zp rank one and, by (3), is torsion-free; choose a Zp-basis \(e_p\) and define \(\ell_{p,i}\in\mathbf Z_p\) through
\[
 {\rm loc}_p(P_i)=\ell_{p,i}\,e_p.
\]
At least one \(\ell_{p,i}\ne0\): if the local image of a NON-TORSION rational point were torsion, it would have zero p-adic elliptic logarithm; the kernel of that logarithm on E(Qp) is torsion, so this is impossible.

Let
\[
  k_p=\min\{v_p(\ell_{p,1}),v_p(\ell_{p,2})\}<\infty.
\]
Then the explicit class
\[
\boxed{
  Z_p=
  \frac{\ell_{p,2}}{p^{k_p}}P_1-
  \frac{\ell_{p,1}}{p^{k_p}}P_2
  \ \in M_p\hookrightarrow{\rm Sel}(\mathbf Q,T_pE)
}\tag{4}
\]
satisfies:
1. \(Z_p\ne0\) and \(\mathrm{loc}_p Z_p=0\) **EXACTLY** over the integral local Kummer module;
2. at least one of the two Zp coefficients is a unit, so Zp is **primitive** in the actual MW lattice \(M_p\);
3. the quotient of the actual compact Selmer group by \(M_p\) is \(T_p\Sha(E/\mathbf Q)\), which is torsion-free over Zp, so \(M_p\) is saturated in the whole Selmer group. Thus \(Z_p\) remains **primitive in the actual integral strict Selmer group**
\[
\boxed{
 Z_p\in{\rm Sel}_0(\mathbf Q,T_pE):=
  \ker({\rm Sel}(\mathbf Q,T_pE)\xrightarrow{{\rm loc}_p}
        H^1(\mathbf Q_p,T_pE)).
}\tag{5}
\]
No finiteness of Sha(E/Q)[p∞] was presumed or inferred.

**Proof of saturation:** the Kummer inverse limit yields
\[
0\longrightarrow M_p
\longrightarrow{\rm Sel}(\mathbf Q,T_pE)
\longrightarrow T_p\Sha(E/\mathbf Q)\longrightarrow0.
\]
Here \(T_p\Sha\) is a Zp-submodule of a Qp-vector space dual / equivalently the inverse limit of finite \(p^n\)-torsion under multiplication by p, and is a **free Zp-module** because the classical p∞-Selmer is cofinitely generated. So it has no p-torsion. Thus any class \(pW\in M_p\) in the full Selmer group already has \(W\in M_p\), and the class (4) is primitive in the full and strict Selmer group. QED.

Note the geometric class depends on p after taking the p-adic shadow; the **source** \(\Theta_E\) in (1) is one fixed primitive global determinant. Algebraically, for the \(\mathbf Q_p\)-valued elliptic logarithm,
\[
\boxed{\mathrm{Log}_p(\Theta_E)
=\log_p(P_2)P_1-\log_p(P_1)P_2
 =u_p\,p^{k_p} Z_p,\quad u_p\in\mathbf Q_p^\times,}\tag{6}
\]
with \(u_p\) accounting for the chosen local coordinate and its normalization. This is precisely the "p-adic shadow of a rank-two motivic regulator" direction discussed by Castella–Hsieh (Forum of Mathematics Sigma 2022, Remark 1.6) and Castella (arXiv:2312.01481, Remark 5.2.5), not a new unproved association.

## 3. Exact Selmer dimension and what the primitive class DOES NOT prove

Let
\[
 t_p:=\operatorname{corank}_{\mathbf Z_p}
            \Sha(E/\mathbf Q)[p^\infty].
\]
The exact Kummer sequence and rank 2 yield
\[
\dim_{\mathbf Q_p}{\rm Sel}(\mathbf Q,V_pE)=2+t_p.
\]
The rationalized p-local Kummer group is one-dimensional, and the image of the globally non-torsion P1 is nonzero. Therefore
\[
\boxed{
 \dim_{\mathbf Q_p}{\rm Sel}_0(\mathbf Q,V_pE)=1+t_p.
}\tag{7}
\]
This holds regardless of Sha finiteness and does NOT assume \(\kappa_p^{\rm Kato}\ne0\).

Thus our explicitly primitive \(Z_p\) ALWAYS spans a nonzero strict Selmer line, while the strict Selmer itself can have larger dimension: by p-parity \(t_p=0,2,4,\dots\). In particular primitive *geometry* in the strict Selmer DOES NOT imply \(t_p=0\), and does NOT prove primitivity of Kato's *special* derived zeta class.

## 4. A GENUINE, published comparison with generalized Kato classes and its exact missing scalar

The non-CM work of Castella–Hsieh, *On the nonvanishing of generalised Kato classes for elliptic curves of rank 2* (Forum of Mathematics, Sigma 2022, Thm. A/B) and Francesc Castella, *Nonvanishing of generalised Kato classes and Iwasawa main conjectures*, arXiv:2312.01481, Theorem 5.2.3 / Remarks 5.1.4 and 5.2.5, covers the following setting:
- p>3 good ordinary for E, split in an auxiliary imaginary quadratic field K0;
- residual representation and ramification hypotheses (h1)–(h3);
- a CM weight-one eigenform \(g=\theta_\psi\) attached to an auxiliary character \(\chi\), satisfying the precise nonvanishing \(L(E^{K_0},1)\ne0\), \(L(E/K_0,\chi,1)\ne0\), and the indicated local nontriviality of χ at p;
- E has positive even analytic rank (here 2).

Our *previously certified* fixed auxiliary field \(K_0=\mathbf Q(\sqrt{-3})\) has \(\chi_{K_0}(389)=-1\) and nonzero L(E^{-3},1). For ordinary p split in K0 (p≡1 mod3), many conditions are correctly oriented, but the existence of the auxiliary χ and ALL remaining hypotheses must be checked for each actual use. **No indiscriminate "every p" assertion for the generalized-Kato comparison** is made.

Under exactly those published hypotheses, Castella Theorem 5.2.3 proves
\[
 \kappa_p^{DR}(E,g)\ne0
 \ \Longrightarrow\ 
 \dim_{\mathbf Q_p}{\rm Sel}(\mathbf Q,V_pE)=2,
\]
and conversely if the dimension is 2, the class is nonzero **provided the p-local Selmer localization is nonzero**. Our rational nontorsion P1 proves that localization condition unconditionally.

Remark 5.1.4 locates \(\kappa_p^{DR}\) in the strict Selmer; Remark 5.2.5 identifies its direction with the p-adic shadow when \(\dim\Sel=2\). The logic gives the following EXACT **conditional-on-auxiliary-hypotheses comparison**:
\[
\boxed{
 \kappa_p^{DR}(E,g)=c_p^{DR}\cdot Z_p
 \qquad
 c_p^{DR}\in\overline{\mathbf Q}_p,
}\tag{8}
\]
with
\[
\boxed{
 c_p^{DR}\ne0
 \ \Longleftrightarrow\
 \Sha(E/\mathbf Q)[p^\infty]\text{ is FINITE}.
}\tag{9}
\]
Indeed if \(t_p=0\), the strict Selmer is the one-dimensional space generated by Zp, and Theorem 5.2.3 gives κ nonzero; if \(t_p>0\), its forward direction forces κ to be zero. No assumption of p-Sha finiteness enters the forward direction. If t_p>0 the scalar in (8) is by definition 0; this is NOT a construction of a missing nonzero scalar.

**Crucial distinction:** (8) is an identity only over \(\overline{\mathbb Q}_p\). The paper does NOT prove \(c_p^{DR}\) a p-adic unit uniformly in p, or a complex regulator comparison of that scalar, or globally finite Sha support. The rationality and normalization of the coefficient are studied as conjectural refined elliptic Stark/BSD phenomena.

Thus the curve-specific independent source \(\Theta_E\) and the true integral strict class Zp are EXISTING, NONZERO and PRIMITIVE; the **derived zeta/Euler-system scalar** \(c_p^{DR}\) is the precisely identified remaining arithmetic step. Claiming its nonvanishing (let alone p-unit status) simply from Zp≠0 would be a **false proof of BSD**.

## 5. Archimedean normalization has a SECOND independent missing comparison

The real regulator identity (2) is exact and independently certified. The complex BSD quotient is
\[
 \Xi_E=
 \frac{L''(E,1)/2}{\Omega_E\,{\rm Reg}(E)}.
\]
An independently interval-certified bound \(\Xi_E\sim1\) is strong numerical evidence, but (8) gives NO complex realization of the derived zeta element, and cannot prove \(\Xi_E=1\). Supplying an archimedean reciprocity equating the **complex leading coefficient** with the independently constructed regulator plus genuine Sha Euler characteristic remains a separate theorem to prove. Neither the p-adic shadow Zp nor the rank-two MW determinant Θ_E by themselves provide it.

## 6. What is actually CLOSED, and what remains

**CLOSED (proved):**
- fixed primitive global integral rank-two MW determinant \(\Theta_E\);
- its exact positive Néron–Tate real regulator;
- for every good non-anomalous p, an actual primitive integral strict p-Selmer class Zp from rational generators, independent of Sha and valid also supersingular;
- rigorous 1+t_p dimension formula for the strict rationalized Selmer;
- source-checked bridge to generalized Kato classes under all its auxiliary hypotheses, with a precise coefficient \(c_p^{DR}\) whose **NONVANISHING** exactly detects p-Sha finiteness.

**NOT CLOSED:** constructing/proving p-adic unit nonvanishing of the TRUE special derived zeta class \(c_p^{DR}\) uniformly in all sufficiently large p (and supersingular analogues), a p-independent global Sha annihilator/support bound, or exact complex BSD leading-term formula. These obstacles are NOT removed by the primitive geometric class (4).

## Primary sources
- F. Castella and M.-L. Hsieh, *On the nonvanishing of generalised Kato classes for elliptic curves of rank 2*, Forum of Mathematics Sigma (2022), Theorems A and B / Remarks 1.5–1.6: https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-the-nonvanishing-of-generalised-kato-classes-for-elliptic-curves-of-rank-2/72ED842AB428A7ED619B1B84287A6864
- F. Castella, *Nonvanishing of generalised Kato classes and Iwasawa main conjectures*, arXiv:2312.01481, Theorem 5.2.3 and Remarks 5.1.4, 5.2.5, and explicit stated hypotheses in Choice 5.2.1: https://arxiv.org/html/2312.01481
- Proven Mordell–Weil generators: J. Cremona's Elliptic Curve Data, https://johncremona.github.io/ecdata/
- Exact rank-two archimedean interval: [archimedean independent regulator](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).
- Corrected K=-7 saturation and factor-4 normalization: [4 December 2026 correction](bsd389_2026_12_04_CORRECTION_Kminus7_TWO_SATURATION_halfpoint_S_mod23_29_and_regulator_factor4.md).
- Published Kim/Castella–Sano all-good-p Kurihara criterion: [two-factor Kurihara result](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md).

**FINAL PROOF STATUS:** PRIMITIVE_GEOMETRIC_STRICT_CLASS_PASS; DERIVED_EULER_KATO_SCALAR_NONVANISHING_OPEN; UNIFORM_SHA_FINITE_SUPPORT_OPEN; EXACT_COMPLEX_BSD_OPEN.
