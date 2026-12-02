# BSD 389a1 — proved infinite-supersingular obstruction to ordinary-only strategies, and exact rational-reconstruction equivalence


> **2026-12-02 SCOPE UPDATE (new source-checked advance).** The theorem *within this note* remains correct: an **ordinary-only Heegner–Stark** comparison does not address the infinitely many supersingular p. **But this is NO LONGER a gap in availability of any genuine Kurihara/Selmer comparison:** Castella–Sano (Jan 2026), Theorem B proves nonvanishing mod p of some Kurihara number at both ordinary and supersingular good p for squarefree N, under residual surjectivity and p∤Manin; Chan-Ho Kim, Theorem 1.8 then gives a true structural Selmer comparison for **all such p**. In the case 389a1, the combination gives the rigorously proved equivalence
>
> \[
> \Sha(E/\mathbf Q)[p^\infty]=0
> \iff \exists\ n=q_1q_2:\ \overline\delta_n\ne0 \pmod p
> \]
>
> under the stated good-p/surjectivity hypotheses. See [the updated all-good-prime Kurihara–Kim theorem](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md). **Still OPEN** is the actual existence of such a degree-TWO witness uniformly in p: published nonvanishing only promises some squarefree n with an *unbounded* number of factors. Thus the earlier ordinary-only strategy gap is now a **nonvanishing-degree** gap, not a theorem-coverage gap. Neither full Sha finiteness nor the exact complex BSD equality follows.


**2026-12-02. Rigorous global logical audit based on Elkies, Serre, and a certified rational interval.**
**STATUS: these are genuine mathematical restrictions on possible proof strategies, not proofs of Sha-finiteness or of the exact complex BSD equality.**

## 1. An unconditional, infinite obstruction for this particular curve

Consider
\[
E/\mathbf Q:\quad y^2+y=x^3+x^2-2x,\qquad N=389,\quad j(E)=1404928/389.
\]

The fraction is in lowest terms, since \(389\nmid 1404928=112^3\). A CM elliptic curve has an algebraic integer \(j\)-invariant; over \(\mathbf Q\) such a rational algebraic integer must be an integer. Thus E is **non-CM**.

**Theorem A (Elkies, 1987; specialization to 389a1).** The set
\[
\mathcal P_{\mathrm{ss}}(E)=
\{p:\ p\text{ is a rational prime of good supersingular reduction of }E\}
\]
is **infinite**.

This is immediate from Noam D. Elkies, *The existence of infinitely many supersingular primes for every elliptic curve over Q*, Invent. Math. 89 (1987), 561–568:
https://people.math.harvard.edu/~elkies/math_pubs.html

**Theorem B (Serre; specialization to 389a1).** The same set \(\mathcal P_{\mathrm{ss}}(E)\) has **natural density zero**, because E is non-CM. The complementary good ordinary primes have natural density one. Reference: Noam D. Elkies, *Distribution of supersingular primes*, Astérisque 198-199-200 (1991), p.127 ff., which explicitly cites Serre's proof of density zero:
https://www.numdam.org/item/AST_1991__198-199-200__127_0/

Consequently
\[
\boxed{
\mathcal P_{\mathrm{ss}}(E)\text{ is infinite of density }0,
\quad
\mathcal P_{\mathrm{ord}}(E)\text{ has density }1.
}\tag{1}
\]

This simultaneously shows **why a density-one result cannot replace a finite-support theorem**.

## 2. Source-specific implication for the 2026 Heegner–Stark theorems

D. Macias Castillo and T. Sano, *On Selmer complexes, Stark systems and derived p-adic heights*, arXiv:2603.23978 (2026), §3.2 and Hypothesis 3.6,
https://arxiv.org/html/2603.23978,
make **good ordinary reduction at p** a standing assumption before their Theorems 3.9/3.12. They construct a true integral Heegner–Stark determinant basis and show the equality between Stark coordinate ideals and finite Selmer Fitting ideals for those p satisfying the detailed hypotheses.

**No-go corollary (exact):** Even if we proved
\[
I_4(\epsilon^{\mathrm{Hg}}_{1,0})=\mathbf F_p
\qquad\text{for EVERY admissible ordinary }p
\]
for the fixed Heegner-split field \(K=\mathbf Q(\sqrt{-7})\), the theorem cannot be directly applied at **any** of the infinitely many supersingular rational primes \(\mathcal P_{\mathrm{ss}}(E)\). Thus the theorem by itself can NEVER produce the desired assertion that Sha(E/Q)[p^\infty]=0 *outside a finite exceptional set*.

This is a theorem about the **scope of that published ordinary theorem**, not a claim that supersingular Sha is nonzero. A new signed/supersingular comparison or a genuinely universal global motivic argument is necessary.

**Stronger logical countermodel** (not a realized elliptic-curve Sha): to each rational prime assign
\[
A_p=
\begin{cases}
0,&p\text{ good ordinary},\\
(\mathbf Z/p\mathbf Z)^2,&p\text{ good supersingular},\\
0,&p\text{ in the remaining finite set}.
\end{cases}
\]
Every finite p-group A_p carries a perfect alternating pairing when nonzero, its even dimension respects p-parity, and the rank-two Selmer-shaped module \(X_p=\mathbf Z_p^2\oplus A_p^\vee\) has \(\operatorname{Fitt}_3(X_p)=\mathbf Z_p\) at EVERY ordinary prime. Yet the abstract global direct sum \(\bigoplus_p A_p\) is infinite. Therefore **ordinary-prime Selmer vanishing, even for a density-one set, plus Cassels–Tate parity is logically insufficient** to infer global finiteness.

For fixed K, the additional condition that p split in K (when it is assumed by *other* p-adic theorems, e.g. split-at-p anticyclotomic formulas) also misses infinitely many good ordinary inert p: by quadratic Chebotarev, inert primes have density 1/2, and subtracting the supersingular density-zero set leaves ordinary inert primes of density 1/2. **Do not incorrectly attribute a split-at-p hypothesis to Macias Castillo–Sano Theorems 3.9/3.12:** their §3.2 assumes p is unramified in K, which is weaker.

## 3. Exact audit of the proposed bounded-denominator "shortcut"

The branch's previously established independent interval arithmetic certificates for L''/2, the positive real Néron period and the rank-two regulator yield a rigorous rational interval for
\[
\Xi_E=\frac{L''(E,1)}{2\Omega_E\,\operatorname{Reg}(E)}
\]
such that, for every integer \(D\) with \(1\le D\le12988\),
\[
\boxed{1-\frac1D<\Xi_E<1+\frac1D.}\tag{2}
\]
(See [the exact arithmetic period-regulator-analytic note](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md) for all computational inputs and hypotheses; the original scripts remain auditable.)

**Theorem C (not just one-way sufficiency):** For ANY FIXED integer \(D\in[1,12988]\),
\[
\boxed{
D\,\Xi_E\in\mathbf Z
\quad\Longleftrightarrow\quad
\Xi_E=1.
}\tag{3}
\]

**Proof.** If the left side holds, the integer \(D\Xi_E\) lies strictly between the adjacent integers D−1 and D+1 by (2), so it equals D. Conversely if \(\Xi_E=1\) then \(D\Xi_E=D\in\mathbf Z\). QED.

In particular the proposed "modular-degree" candidate
\[
1600\Xi_E\in\mathbf Z
\]
is **EQUIVALENT**, under the already certified numerical bound, to the exact equality
\[
L''(E,1)/2=\Omega_E\,\operatorname{Reg}(E).
\]
Thus proving this bounded-denominator condition would indeed settle the *analytic equality*, but it is NOT a demonstrably easier theorem; in the present case it already has exactly the same logical strength as the target equality. The geometric identity \(40^2=1600\) does not imply it, and an unconstructed rational determinant scalar does not remove this difficulty.

**Crucial distinction:** (3) is *not* equivalent to full BSD as a whole; even exact \(\Xi_E=1\) does not prove Sha(E/Q) is finite. We would still need global Sha control.

## 4. Corrected research target (two genuinely nonformal missing inputs)

The preceding theorems exclude any claim that "all ordinary primes" can be upgraded to "all but finitely many primes" via density, and any claim that choosing an \(D\le12988\) is a new rationality theorem. A final rank-two proof requires:

1. **Arithmetic:** construct, WITHOUT already assuming Sha-finiteness, an integral comparison controlling the true \(\operatorname{Fitt}_3\) over Q (or \(\operatorname{Fitt}_4\) over K=-7) at **every sufficiently large p, including the infinitely many supersingular p**. The previously proved global diagonal-intersection theorem shows that merely asserting the existence of its fixed nonzero rational scalar is equivalent to global Sha finiteness, not its proof.
2. **Archimedean:** independently prove an *element-level* motivic/height reciprocity that identifies \(L''(E,1)/2\) exactly with \(\Omega_E\operatorname{Reg}(E)\) up to the **proven** order of Sha. A bounded-denominator hypothesis with D≤12988 is only a re-expression of the first analytic equality, not a supplied independent rationality argument.

**VERDICT:** These two lines remain open for E=389a1. The published 2026 ordinary Heegner–Stark results and the exact interval certificates do not by themselves close either one. The proven new contribution here is a sharp **infinite-family coverage obstruction** and an exact **equivalence/circularity correction**, rather than a false declaration of BSD.

### References and project dependencies

- Elkies 1987, bibliographic record: https://people.math.harvard.edu/~elkies/math_pubs.html
- Elkies 1991/Serre density-zero theorem: https://www.numdam.org/item/AST_1991__198-199-200__127_0/
- LMFDB 389a1 j-invariant: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Macias Castillo–Sano (2026), §3.2 and Hypothesis 3.6, Theorems 3.9/3.12: https://arxiv.org/html/2603.23978
- Previous global order/exponent and Fitting intersection: [global compressed ideal](bsd389_global_compressed_Fitt_odd_order_over_exponent_and_no_exceptional_twist_descent_2026-12-02.md)
- Previous rational interval: [full independent real period/regulator/analytic coefficient](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md)
