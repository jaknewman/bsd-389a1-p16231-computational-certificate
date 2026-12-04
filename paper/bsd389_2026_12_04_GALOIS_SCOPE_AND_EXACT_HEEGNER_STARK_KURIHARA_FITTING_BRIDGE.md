# BSD 389a1: exact Heegner–Stark / Kurihara comparison through quadratic descent, with explicit uniform Galois scope

**4 December 2026. Proven curve-specific comparison of two published Euler-system ideal packages.** This does **not** show either low-degree derived system nonzero and does **not** prove Sha-finiteness or the exact complex BSD equality.

## 1. Fixed data, and scope

Take the conductor-389 optimal non-CM elliptic curve
\[
E/\mathbf Q:\ y^2+y=x^3+x^2-2x,
\quad K=\mathbf Q(\sqrt{-11}),\quad F=E^{(-11)}.
\]
We have \({\rm rk} E(\mathbf Q)=2\), \({\rm rk}F(\mathbf Q)=1\), and \({\rm rk} E(K)=3\). Gross–Zagier–Kolyvagin for the analytic-rank-one F proves that its **entire** Tate–Shafarevich group is finite; denote \(M_F=\#\Sha(F/\mathbf Q)\), a fixed finite positive integer (its actual numerical value is not needed).

Let p≥5, p≠389. Suppose the residual representation
\(\bar\rho_{E,p}(G_{\mathbf Q})={\rm GL}_2(\mathbf F_p)\) is surjective, and assume p satisfies **all** conditions of Macias Castillo–Sano Hypothesis 3.6, including good ordinary reduction and non-anomalousness over K. Under these assumptions the Heegner–Stark system \(\epsilon^{\rm Hg}_{n,0}\) exists at every n≥1; Kim's Kurihara Fitting formulas are available by the published Castella–Sano nonvanishing package, with the exactly stated assumptions in the earlier repo audit.

Define
\[
X_{E,p}=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee,\quad
X_{F,p}=\operatorname{Sel}_{p^\infty}(F/\mathbf Q)^\vee,\quad
X_{K,p}=\operatorname{Sel}_{p^\infty}(E/K)^\vee.
\]
Use the convention that \((p^\infty)=(0)\), and let \(s_p=v_p(M_F)\).

## 2. NEW exact cross-Euler-system ideal factorization: theorem

**Theorem.** Under the stated joint hypotheses, for every n≥1,
\[
\boxed{ I_3(\epsilon^{\rm Hg}_{n,0})
  =\left( \operatorname{Fitt}_{2,\mathbf Z_p}(X_{E,p})\,
           \operatorname{Fitt}_{1,\mathbf Z_p}(X_{F,p})
    \right)(\mathbf Z/p^n).}\tag{1}
\]
Since \(\Sha(F/\mathbf Q)\) is finite,
\[
\operatorname{Fitt}_{1,\mathbf Z_p}(X_{F,p})=(p^{s_p}),
\]
so the formula simplifies to
\[
\boxed{ I_3(\epsilon^{\rm Hg}_{n,0})
       =p^{s_p}\operatorname{Fitt}_{2,\mathbf Z_p}(X_{E,p})
         \cdot(\mathbf Z/p^n).}\tag{2}
\]
In particular, for all primes not dividing the one fixed integer \(M_F\),
\[
\boxed{ I_3(\epsilon^{\rm Hg}_{n,0})
       =\operatorname{Fitt}_{2,\mathbf Z_p}(X_{E,p})
         \cdot(\mathbf Z/p^n).}\tag{3}
\]

**Proof.** The quadratic Weil-restriction isogeny
\(\operatorname{Res}_{K/\mathbf Q}(E_K)\sim E\times F\)
has 2-power degree, and its induced maps on all p-primary Selmer groups are isomorphisms for odd p by compatibility of local Kummer conditions. Shapiro then gives
\(X_{K,p}\cong X_{E,p}\oplus X_{F,p}\).
The Kummer exact sequences give
\[
X_{E,p}\cong\mathbf Z_p^2\oplus \Sha(E/\mathbf Q)[p^\infty]^\vee,\quad
X_{F,p}\cong\mathbf Z_p\oplus\Sha(F/\mathbf Q)[p^\infty]^\vee.
\]
Here the first Sha-dual is a finitely generated \(\mathbf Z_p\)-module, possibly with nonzero **free** rank; the second is finite.

The Fitting formula for free summands over \(\mathbf Z_p\) yields
\[
\operatorname{Fitt}_{3}(X_{E,p}\oplus X_{F,p})
=\operatorname{Fitt}_{2}(X_{E,p})
 \operatorname{Fitt}_{1}(X_{F,p}).
\]
To see this also when the first Sha-dual has positive free rank, both sides are zero: the left module has free rank >3. Otherwise the ranks are exactly 2 and 1 and both sides are the Fitting-zero ideal of the corresponding finite torsion sums, which is multiplicative by direct sum.

Macias Castillo–Sano (2026) Theorem **3.12** with m=0 and i=3 identifies
\[
 I_3(\epsilon^{\rm Hg}_{n,0})
 =\operatorname{Fitt}_{3,\mathbf Z/p^n}
      (\operatorname{Sel}_{p^n}(E/K)^\vee).
\]
Because E(K) has no p-torsion and its local Kummer structures match the classical ones under Hypothesis 3.6, the standard compatibility of p^n-Selmer with p∞-Selmer gives
\(\operatorname{Sel}_{p^n}(E/K)^\vee\cong X_{K,p}/p^nX_{K,p}\).
Fitting ideals commute with base change. Hence (1), (2) and (3). No Sha-finiteness of E/Q was used. QED.

## 3. Exact relation to the genuine degree-two Kurihara collection

Castella–Sano (2026) together with Kim, Theorem **1.8**, gives
\(\rho_p=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)=2+t_p\),
where \(t_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]\), and a Fitting formula for i≥\(\rho_p\) of matching parity. Define
\[
d_p=\begin{cases}
\partial^{(2)}(\widetilde\delta)-\partial^{(\infty)}(\widetilde\delta),
 &\rho_p=2,\\
\infty,&\rho_p>2.
\end{cases}
\]
Then \(\operatorname{Fitt}_{2}(X_{E,p})=(p^{d_p})\), with the usual convention for \(\infty\). Consequently
\[
\boxed{
 I_3(\epsilon^{\rm Hg}_{n,0})=(p^{\,s_p+d_p})
  \ \text{in }\mathbf Z/p^n, \qquad
 s_p=v_p(M_F).
}\tag{4}
\]
The p∞-Selmer corank of E could be >2; in this case both sides are **zero**, and (4) remains correct.

The implication at a prime p not dividing M_F is exact:
\[
\boxed{
 I_3(\epsilon^{\rm Hg}_{1,0})=\mathbf F_p
 \Longleftrightarrow
 \exists\ \text{genuine degree-two Kurihara conductor }q_1q_2:
 \overline\delta_{q_1q_2}\ne0
 \Longleftrightarrow
 \Sha(E/\mathbf Q)[p^\infty]=0.
}\tag{5}
\]
This is a non-circular **cross-theory identification of obstructions**, NOT a proof of the common nonvanishing: any method proving the left statement still needs a genuinely independent arithmetic argument.

For general p dividing M_F, the rightmost Sha(E/Q)-vanishing condition does *not* guarantee the Stark rank-three image is a unit; the fixed twist factor \(p^{s_p}\) remains.

**Pairing constraint:** whenever \(d_p<\infty\), the p-primary Sha(E/Q) is finite and its order is a square for p odd, so \(d_p\) is even. The twist's order has square p-part, so \(s_p\) is even. Thus the finite exponent \(s_p+d_p\) in (4) is even. This is a structural parity constraint, not a way to show it is zero.

## 4. Explicit uniform Galois/local scope for K=-11

The previously loose phrase "residual surjectivity over K for large p" can be sharpened **once and for all** without infinitely many separate tests.

**(a) Galois image.** For p≥5, if \(\bar\rho_{E,p}(G_\mathbf Q)={\rm GL}_2(\mathbf F_p)\), the image of \(G_K\) is either full GL2 or the unique index-2 normal subgroup, kernel of
\(\det^{(p-1)/2}\).
The quadratic field cut out by this determinant character is
\(\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})\).
It equals \(K=\mathbf Q(\sqrt{-11})\) **only for p=11**. Therefore
\[
\boxed{
 p\ge5,\ p\ne11,\quad
 \bar\rho_{E,p}(G_\mathbf Q)={\rm GL}_2(\mathbf F_p)
 \Longrightarrow
 \bar\rho_{E,p}(G_K)={\rm GL}_2(\mathbf F_p).
}\tag{6}
\]
At p=11, residual surjectivity over K is impossible, irrespective of how strong the global Q-image is.

**(b) Bad-local p-torsion.** The conductor and minimal discriminant are both +389, and the reduction at 389 is split multiplicative \(I_1\): \(c_6=-856\), and \(-c_6\equiv78\equiv95^2\bmod389\). Moreover 389 splits in K, since \((\frac{-11}{389})=1\). At each v|389 the local field is Q_389.

On the Tate curve, the Tate parameter has valuation 1. For p≠389, any p-torsion class in \(K_v^\times/q^\mathbf Z\) must be represented by a pth root of unity; hence
\[
E(K_v)[p]\ne0
\Longleftrightarrow \mu_p\subset\mathbf Q_{389}
\Longleftrightarrow p\mid 389-1=388=4\cdot97.
\]
For p≥5 and p≠389, this happens **exactly at p=97**. Thus
\[
\boxed{\text{MCS Hypothesis 3.6(ii) is automatic for every }p\ge5,\ p\ne389,97.}\tag{7}
\]

**(c) Remaining genuinely nonuniform condition.** Theorem 3.9 additionally requires p **ordinary and non-anomalous at all v|p**. If p is split in K, the latter condition is
\(p\nmid \#E(\mathbf F_p)=p+1-a_p\).
If p is inert, it is
\(p\nmid \#E(\mathbf F_{p^2})=(p+1)^2-a_p^2\).
For p≥7 the respective exceptional traces are \(a_p=1\) and \(a_p=\pm1\), by Hasse. (At p=5, the elementary congruence formulation must be used.) These ordinary/non-anomalous restrictions remain, and may exclude infinitely many p; this anticyclotomic theorem alone does NOT give all-prime control or a proof of BSD.

The explicit finite exceptions p=11 and 97 concern **the hypotheses for applying the Heegner–Stark theorem**, not any claim of nonvanishing or known Sha. Do not conflate applicability and outcome.

## 5. Final theorem boundary

The two Euler-system packages satisfy an exact common **Fitting ideal** comparison whenever their hypotheses intersect, with a single fixed finite rank-one twist factor. The proof uses genuine Selmer complexes, published theorem statements and classical quadratic isogeny. It removes ambiguity about *which object* a future nonvanishing theorem should control.

It does **not** create a unit in the third Stark ideal or in the second Kurihara ideal. These nonvanishing assertions remain exactly equivalent to the p-Sha obstruction, so no independent global finiteness proof results.

The independent archimedean normalization \(L''(E,1)/2=\Omega_E\,{\rm Reg}(E)\#\Sha(E/\mathbf Q)\) also remains open; none of (1)-(7) entails it.

Sources:
- Macias Castillo–Sano, *On Selmer complexes, Stark systems and derived p-adic heights* (arXiv:2603.23978v1), Hypothesis 3.6, Proposition 3.7, Theorems 3.9 and 3.12: https://arxiv.org/html/2603.23978
- Chan-Ho Kim, *The structure of Selmer groups and the Iwasawa main conjecture for elliptic curves*, Theorem 1.8, p. 7: https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf
- Castella–Sano, *On refined nonvanishing conjectures by Kurihara and Kolyvagin*, arXiv:2601.14504v1: https://web.math.ucsb.edu/~castella/Kurihara.pdf
- Prior source-verified [degree-two Kurihara criterion](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md).
- Prior [Heegner–Stark rank-three Fitting criterion](bsd389_2026_12_04_Kminus11_HEEGNER_STARK_FITTING3_EXACT_SHA_PRIMARY_GATE.md).

**PROOF STATUS:** EXACT_CROSS_SYSTEM_FITTING_FACTORISATION_PROVED; UNIFORM_GK_SURJECTIVITY_EXCEPT_p11_PROVED; BAD_LOCAL_P_TORSION_EXCEPT_p97_PROVED; TRUE_UNIT_NONVANISHING_OPEN; GLOBAL_SHA_FINITE_OPEN; ARCHIMEDEAN_EXACT_BSD_OPEN.
