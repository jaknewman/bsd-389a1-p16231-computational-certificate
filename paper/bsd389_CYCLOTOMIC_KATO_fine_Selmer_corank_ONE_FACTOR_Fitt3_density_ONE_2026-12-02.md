# BSD 389a1 — Direct cyclotomic Kato route: fine Selmer corank = 1 + corank Sha[p∞], a ONE-auxiliary-factor criterion for all eligible ordinary p (density 1)

**Date 2026-12-02. Rigorous instantiation of BCGS Theorem C / Corollary C, plus a local rank theorem, p-parity, and a Chebotarev family.**
**Status: a real widening from the Heegner split-prime family (density 1/2) to a direct rational cyclotomic Kato family (density 1); neither the low-order nonvanishing itself nor global Sha finiteness nor the complex BSD leading-term formula is proved here.**

## 1. Precise published result and hypotheses

Let E/Q be the elliptic curve
\[
E:y^2+y=x^3+x^2-2x,\qquad N=389,\quad \operatorname{rank}E(\mathbb Q)=2.
\]
It is non-CM, since \(j(E)=112^3/389\notin\mathbb Z\).

Source: Ashay Burungale, Francesc Castella, Giada Grossi, Christopher Skinner, *Non-vanishing of Kolyvagin systems and Iwasawa theory*, revised 2 January 2026, **Theorem C and Corollary C**, arXiv:2312.09301, author's manuscript:
https://web.math.ucsb.edu/~castella/Kolyvagin.pdf
See printed pp. 4–5 for the theorem and corollary and §3.1 for strict local conditions.

For any prime p>3 satisfying:
1. p is a prime of good **ordinary** reduction for E;
2. \(E(\mathbb Q_p)[p]=0\);
3. the residual representation \(E[p]\) of \(G_{\mathbb Q}\) is **irreducible** (sufficient to ensure the rational cyclotomic Iwasawa main-conjecture hypothesis in the published 'in particular' clause);

Theorem C proves the *genuine Kato-derived Kolyvagin system* is nonzero, and Corollary C gives
\[
\boxed{
 \operatorname{ord}(\kappa^{\rm Kato})
 =\operatorname{corank}_{\mathbb Z_p}
   H^1_{\rm str}(\mathbb Q,E[p^\infty]).
}\tag{1}
\]
Here \(\operatorname{ord}(\kappa^{\rm Kato})\) is the MINIMAL number of Kato auxiliary prime factors of a squarefree conductor n for which the cohomology class \(\kappa_n^{\rm Kato}\in H^1(\mathbb Q,T_pE/I_nT_pE)\) is nonzero. The strict/fine Selmer group on the right has the *usual finite local conditions away from p*, with local condition **zero at p**.

**Important source distinction:** Theorem C does NOT identify \(\operatorname{ord}(\kappa)\) with the full Selmer corank. Corollary C relates it to the STRICT Selmer corank. The subtraction of exactly one local rank for 389a1 is the new arithmetic step proved below.

## 2. THEOREM: strict Selmer corank equals 1 plus Sha divisible corank for E rank 2

Let
\[
 S_p=\operatorname{Sel}_{p^\infty}(E/\mathbb Q),\qquad
 A_p=\Sha(E/\mathbb Q)[p^\infty],\qquad
 t_p=\operatorname{corank}_{\mathbb Z_p} A_p.
\]
The usual Kummer exact sequence yields
\[
0\longrightarrow E(\mathbb Q)\otimes\mathbb Q_p/\mathbb Z_p
\longrightarrow S_p
\longrightarrow A_p
\longrightarrow0.
\tag{2}
\]
Since \(\operatorname{rank}E(\mathbb Q)=2\),
\[
\operatorname{corank}_{\mathbb Z_p} S_p=2+t_p.
\tag{3}
\]

The strict Selmer group equals \(\ker(\operatorname{loc}_p:S_p\to H^1(\mathbb Q_p,E[p^\infty]))\). The image of this localization is contained in the **local Kummer subgroup**
\[
 E(\mathbb Q_p)\otimes\mathbb Q_p/\mathbb Z_p
 \subset H^1(\mathbb Q_p,E[p^\infty]),
\]
which has \(\mathbb Z_p\)-corank exactly **one** because \(E\) has good reduction over \(\mathbb Q_p\), and the p-adic elliptic Lie group \(E(\mathbb Q_p)\) has p-adic Lie dimension one.

Moreover the localization image has corank **at least** one: choose any rational point P of infinite order (we have two explicit generators). The p-adic elliptic logarithm of P is nonzero, since its kernel on \(E(\mathbb Q_p)\) is torsion and P remains non-torsion over \(\mathbb Q_p\). Thus P generates a nonzero subgroup of the free rank-one p-adic Lie quotient; its tensor Kummer image has corank one (finite-index multiplication by \(p^k\) is surjective on \(\mathbb Q_p/\mathbb Z_p\)). So the localization image has corank exactly one.

Taking coranks in the localization kernel short exact sequence, without assuming Sha finite:
\[
\boxed{
\operatorname{corank}_{\mathbb Z_p} H^1_{\rm str}(\mathbb Q,E[p^\infty])
=(2+t_p)-1=1+t_p.
}\tag{4}
\]

This argument is over the ACTUAL p-primary Selmer group and uses only non-torsion rational points and the LOCAL LIE GROUP DIMENSION, not BSD or p-adic L-functions.

**Potential confusion prevented:** It is the localization image *of Selmer*, not all of \(H^1(\mathbb Q_p,E[p^\infty])\), that has corank one. The unrestricted local H¹ group can have higher corank.

## 3. COROLLARY: genuine Kato Kolyvagin class at a SINGLE prime detects p-primary Sha FINITENESS

Combining (1) with (4):
\[
\boxed{
\operatorname{ord}(\kappa^{\rm Kato})=1+t_p.
}\tag{5}
\]

The unconditional Dokchitser–Dokchitser p-parity theorem for E/Q gives
\[
 \operatorname{corank}S_p\equiv w(E)\pmod2
 \quad\text{(as signs)},\qquad w(E)=+1.
\]
Thus \(\operatorname{corank}S_p\) is even, and \(t_p\) is an **EVEN nonnegative integer**. Therefore the order in (5) is 1,3,5,...

As A_p is a cofinitely generated p-primary torsion group, it is FINITE iff its Z_p corank \(t_p\) is 0. Hence for **every** p satisfying the published Theorem C hypotheses:
\[
\boxed{
\begin{aligned}
\Sha(E/\mathbb Q)[p^\infty]\text{ finite}
&\iff \operatorname{ord}(\kappa^{\rm Kato})=1\\
&\iff \exists\ \text{ONE Kato prime }\ell:
              \kappa_{\ell}^{\rm Kato}\ne0\\
&\iff \exists\ \text{squarefree }n,\ \omega(n)\le2:
              \kappa_n^{\rm Kato}\ne0\\
&\iff \operatorname{Fitt}_{3,\mathbb Z_p}
(\operatorname{Sel}_{p^\infty}(E/\mathbb Q)^\vee)\ne(0).
\end{aligned}
}\tag{6}
\]
The last equivalence is the prior **parity-amplified** Fitting theorem: the dual of an infinite A_p has an EVEN positive free rank \(\ge2\), so its first Fitting ideal is zero.

This is strictly more direct than the earlier K=-7 Heegner criterion. The use of **one** Kato auxiliary prime is optimal, and even a class at TWO factors would force one-factor nonvanishing by (5) and parity. It does NOT prove the actual one-factor class is nonzero.

**Caution:** "finite" is not "zero": \(\kappa_\ell\ne0\) does not imply Sha[p∞]=0; the latter needs stronger divisibility/finite-length bounds. Nothing here proves that Sha is finite for a single **unverified** p, let alone globally.

## 4. Correct cyclotomic Kato auxiliary primes, UNLIKE Heegner primes

BCGS Theorem C defines
\[
 I_\ell=(\ell-1,\ a_\ell(E)-\ell-1)\subset\mathbb Z_p.
\]
An auxiliary prime \(\ell\nmid389p\) lies in the Kato system's set precisely when \(I_\ell\subset p\mathbb Z_p\), equivalently
\[
\boxed{\ell\equiv1\pmod p,\qquad a_\ell(E)\equiv2\pmod p.}\tag{7}
\]
These are NOT the earlier Heegner/Kolyvagin conditions \(\ell\equiv-1\), \(a_\ell\equiv0\pmod p\), which correspond to \(\mathrm{Frob}_\ell\sim\operatorname{diag}(1,-1)\).

Under residual surjectivity \(\rho_{E,p}(G_\mathbb Q)=GL_2(\mathbb F_p)\), the identity conjugacy class supplies a rigorously infinite subset of the Kato auxiliary primes. By Chebotarev,
\[
\boxed{
\operatorname{dens}\{\ell:\rho_{E,p}(\mathrm{Frob}_\ell)=I_2\}
=
\frac1{|GL_2(\mathbb F_p)|}
=\frac{1}{(p^2-1)(p^2-p)}.
}\tag{8}
\]
Indeed the determinant of identity is 1 so \(\ell\equiv1\pmod p\); trace=2 so \(a_\ell\equiv2\pmod p\). This gives **infinitely many genuinely eligible one-factor indices** under surjectivity. Their Kato classes need NOT be nonzero; Chebotarev certifies eligibility, not cohomological primitivity.

## 5. DENSITY ONE of eligible p (but not cofinite)

For fixed non-CM E=389a1:

- Serre's open-image theorem gives irreducible/surjective mod-p representation for all sufficiently large rational primes p.
- Serre's theorem on supersingular primes gives density zero for the nonordinary set (Elkies shows this exceptional set is nevertheless infinite).
- A sufficient **non-anomalous** hypothesis for E(Q_p)[p]=0 is \(p\nmid\#E(\mathbb F_p)\). For all p>=7, Hasse's bound implies the only possibility for a multiple of p is \(\#E(\mathbb F_p)=p\), equivalently \(a_p(E)=1\). By the non-CM Sato–Tate theorem, the fixed trace \(a_p=1\) set has natural density ZERO: for any epsilon>0, its normalized traces \(a_p/(2\sqrt p)\) eventually lie in [-epsilon,epsilon], whose continuous Sato–Tate measure tends to zero as epsilon→0.

Therefore the set
\[
\mathcal P_{\rm Kato}
=\{p\ge5:\ p\text{ good ordinary},\
p\nmid\#E(\mathbb F_p),\ E[p]\text{ irreducible}\}
\]
has natural density EXACTLY **1**:
\[
\boxed{\operatorname{dens}(\mathcal P_{\rm Kato})=1.}\tag{9}
\]

For each p in this density-one set, (6) is a proved arithmetic equivalence and (8) supplies infinitely many candidate Kato auxiliary primes. This is a genuine **coverage improvement** over the previous Heegner split-p family (density 1/2).

**However:** density one is NOT cofiniteness. The excluded supersingular primes form an **infinite** density-zero family; possible anomalous primes may also be infinite. More importantly the actual one-factor Kato class nonvanishing in (6) is **not demonstrated**, and even p-primary finiteness at all p would not imply finite global Sha without a uniform support bound. These are separate missing arithmetic theorems.

## 6. Comparison with actual prior certificates; no object substitution

Previous archive computations of Kurihara modular-symbol scalars \(\delta_n\), or Heegner classes over the field K=-7, cannot automatically certify \(\kappa^{\rm Kato}_\ell\ne0\). Such use needs an explicitly stated and hypothesis-checked reciprocity between the modular-symbol element and the actual **cyclotomic Kato Kolyvagin cohomology class with the correct local Selmer conditions**.

The earlier Heegner auxiliary prime pattern \((\ell\equiv-1,\ a_\ell\equiv0)\) belongs to a DIFFERENT system than the cyclotomic Kato prime pattern \((\ell\equiv1,\ a_\ell\equiv2)\). The two should not be mixed.

**Next genuinely decisive proof obligation:** construct independently a one-factor class \(\kappa^{\rm Kato}_\ell\ne0\) for all sufficiently large good ordinary p and a complementary supersingular/exceptional theory, then a prime-independent finite-support bound; plus exact complex archimedean realization. None follows from the present equivalence or Chebotarev density.

## Source and project references

- BCGS, *Non-vanishing of Kolyvagin systems and Iwasawa theory*, Theorem C and Corollary C, January 2026 source: https://web.math.ucsb.edu/~castella/Kolyvagin.pdf ; arXiv https://arxiv.org/abs/2312.09301
- Serre open image; Elkies/Serre supersingular distribution: https://www.numdam.org/item/AST_1991__198-199-200__127_0/
- Non-CM Sato–Tate theorem: https://academic.oup.com/imrn/article/2019/22/6988/4834403
- Previous Heegner rank-(2,1) two-factor result:
  [bsd389_Kminus7_TWO_KOLYVAGIN_FACTOR_finite_pSha_criterion_BCGS_2026-12-02.md](bsd389_Kminus7_TWO_KOLYVAGIN_FACTOR_finite_pSha_criterion_BCGS_2026-12-02.md)
- Previous global compressed Fitting theorem:
  [bsd389_global_compressed_Fitt_odd_order_over_exponent_and_no_exceptional_twist_descent_2026-12-02.md](bsd389_global_compressed_Fitt_odd_order_over_exponent_and_no_exceptional_twist_descent_2026-12-02.md)

**VERDICT:** the actual published cyclotomic Kato system supplies a one-prime cohomological criterion equivalent to finiteness of the p-primary Sha for a density-one set of rational primes, without choosing an auxiliary imaginary quadratic field. This is a stronger *criterion*, not a proof of nonvanishing uniformly, Sha finiteness, or full BSD.
