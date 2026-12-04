# BSD 389a1 — Exact quadratic-base-change rank-three identity and the missing higher Gross–Zagier map

**2026-12-04.** This note gives a genuine exact global geometric/analytic construction, *not* an independent proof of global finiteness of Sha or the classical rank-two BSD leading coefficient. No local-prime computations are used.

## 1. An explicit independent anti-invariant global point

Let \(E/\mathbb Q:y^2+y=x^3+x^2-2x\) (conductor 389, rank 2, trivial rational torsion) and \(K=\mathbb Q(w)\), \(w^2=-11\). The field has fundamental discriminant -11 and \((\frac{-11}{389})=+1\); hence 389 splits in K, satisfying the Heegner hypothesis.

The point
\[
 S=\left(\tfrac14,-\tfrac12+\tfrac{w}{8}\right)\in E(K)
\]
is exact. Direct substitution yields \(y^2+y=-27/64=x^3+x^2-2x\). Because the inversion on this minimal model is \(-(x,y)=(x,-y-1)\), conjugation satisfies
\[
 \sigma S=\left(\tfrac14,-\tfrac12-\tfrac w8\right)=-S.
\]
It corresponds to a non-torsion rational point of the quadratic twist \(E^{(-11)}\), which has analytic rank 1 (Balakrishnan–Çiperiani–Lang–Mirza–Newton, *Shadow lines in the arithmetic of elliptic curves*, section 5.1). Consequently Gross–Zagier–Kolyvagin gives \(\operatorname{rank}E^{(-11)}(\mathbb Q)=1\) and \(\Sha(E^{(-11)}/\mathbb Q)\) finite.

Since \(\operatorname{rank}E(\mathbb Q)=2\),
\[
 \operatorname{rank}E(K)
 =\operatorname{rank}E(\mathbb Q)+\operatorname{rank}E^{(-11)}(\mathbb Q)=3.
\]
The three global points \(P_1=(0,0),\,P_2=(1,0),\,S\) are independent.

By Galois invariance of the Néron–Tate bilinear pairing \(\langle\cdot,\cdot\rangle_K\), the anti-invariant S is orthogonal to the rational P_i:
\[
 \langle P_i,S\rangle_K
 =\langle \sigma P_i,\sigma S\rangle_K
 =-\langle P_i,S\rangle_K=0.
\]
Therefore the Gram determinant on the explicit rank-three sublattice \(\Lambda=\langle P_1,P_2,S\rangle\) is
\[
 \boxed{\det(\langle P_i,P_j,S\rangle_K)
 =\operatorname{Reg}(E/\mathbb Q)\,\widehat h(S)}
\]
with the common absolute-height normalization. More formally, the Gram matrix is block diagonal, with rank-two block \(G_E\) and last entry \(\widehat h(S)\). If \(I=[E(K)/E(K)_{\rm tors}:\mathbb Z\overline P_1+\mathbb Z\overline P_2+\mathbb Z\overline S]\) denotes the finite index of the actual displayed sublattice in the full Mordell–Weil free lattice, then
\[
 \boxed{\operatorname{Reg}(E/K)=\operatorname{Reg}(E/\mathbb Q)\widehat h(S)/I^2.}
\]
Do **not** silently set \(I=1\); even index 2 can occur in quadratic base change.

## 2. Analytic identity with correct factorial normalization

Artin formalism gives the exact equality of meromorphic functions
\[
 L(E/K,s)=L(E/\mathbb Q,s)\,L(E^{(-11)}/\mathbb Q,s).
\]
Since the two factors have respective central vanishing orders 2 and 1, the central base-change order equals 3 and the *normalized* leading coefficient satisfies the exact **unconditional analytic identity**
\[
 \boxed{
 \frac{L^{(3)}(E/K,1)}{3!}
 =\frac{L''(E,1)}{2!}\,L'(E^{(-11)},1).
 }
\]
No factor of 3 remains when using factorial-normalized leading coefficients. This identity does not use Sha or BSD.

## 3. Exact arithmetic splitting for every odd p

The Weil restriction \(R=\operatorname{Res}_{K/\mathbb Q}(E_K)\) is 2-power isogenous over \(\mathbb Q\) to \(E\times E^{(-11)}\). On base change to K, the isogeny is the standard matrix
\(\begin{psmallmatrix}1&1\\1&-1\end{psmallmatrix}\)
on \(E_K\times E_K\), of degree 4.

For every odd p, the p-primary parts of the Tate modules, cohomology and local Selmer conditions identify under this prime-to-p isogeny. By Shapiro's lemma and its local compatibility,
\[
 \boxed{
 \Sha(E/K)[p^\infty]\ \simeq\
 \Sha(E/\mathbb Q)[p^\infty]\ \oplus\
 \Sha(E^{(-11)}/\mathbb Q)[p^\infty].
 }
\]
At p=2, do not claim a canonical isomorphism: the degree-four isogeny may alter 2-primary components. Finiteness of Sha, however, is invariant under isogeny; Shapiro remains valid. Because \(\Sha(E^{(-11)}/\mathbb Q)\) is finite by analytic rank one, the following equivalence is exact:
\[
 \boxed{\Sha(E/K)\text{ finite}\quad\Longleftrightarrow\quad
 \Sha(E/\mathbb Q)\text{ finite}.}
\]
This does **not** establish finiteness of either side.

## 3a. Uniform cofinite comparison without prime-by-prime computation

The explicit points P1,P2,S have rank three in E(K). Thus their span has some fixed finite integral index I, and for **every** p not dividing I, the embedding of their Zp-completed lattice is an isomorphism onto the rank-three completed Mordell–Weil free lattice of E(K). No computation of I is required to prove this cofinite claim.

Moreover, since the rank-one twist E^(-11) has finite Sha by Gross–Zagier–Kolyvagin, there exists a fixed finite set S0 of rational primes containing 2 and the prime divisors of #Sha(E^(-11)/Q) such that, for every p outside S0,
\[
 \Sha(E/K)[p^\infty]\simeq\Sha(E/\mathbb Q)[p^\infty].
\]
This is a genuine **prime-uniform comparison** between the two arithmetic problems, but it does not assert that either side is zero. It shows in particular that merely changing fields cannot remove the large-prime Sha obstruction without an independent new theorem over K.

## 3b. A complete, unconditional no-go for the ordinary Heegner trace

Both 5 and 23 split in K: \(-11\equiv 2^2\pmod5\), \(-11\equiv 9^2\pmod{23}\). They are primes of good reduction for E. Direct finite-field counting gives
\[
  \#E(\mathbf F_5)=9,\qquad \#E(\mathbf F_{23})=28.
\]
At either prime above 5 or 23, the extension of Q_p is unramified (in fact split), and \(p>2\); the formal group has no nontrivial local torsion in the kernel of reduction, because \(e=1<p-1\). Reduction is injective on the **whole** torsion subgroup of \(E(K)\). The order of that subgroup therefore divides
\[
  \gcd(9,28)=1.
\]
Thus
\[
  \boxed{E(K)_{\rm tors}=0.}
\]
The independently executed exact standard-library certificate is
[verification/bsd389_Kminus11_torsion_gate_2026_12_04.py](../verification/bsd389_Kminus11_torsion_gate_2026_12_04.py).
It also verifies the reductions \(S\bmod5=(4,1)\) and \(S\bmod23=(6,15)\).

Let \(y_K\in E(K)\) be the **classical, untwisted Heegner trace** associated with the modular parametrization and this Heegner field (not a derived Heegner class, nor a ring-class character twist). Since \(L(E/K,s)\) has exact order 3 at 1, \(L'(E/K,1)=0\). By the original Gross–Zagier formula
\[
  L'(E/K,1)=C_{E,K}\,\widehat h(y_K),\qquad C_{E,K}>0.
\]
Hence \(y_K\) is torsion and so, by the newly proved torsion theorem, it is **exactly the identity point**:
\[
  \boxed{y_K=O_E.}
\]
This eliminates a tempting but invalid direct use of ordinary Gross–Zagier/Kolyvagin for the rank-three leading term: it has *no nontorsion initial Heegner trace*. It does not rule out higher derived Heegner classes or nontrivial character twists.

**Published shadow-line hypothesis audit.** In Balakrishnan–Çiperiani–Lang–Mirza–Newton, *Shadow lines in the arithmetic of elliptic curves*, Algorithm 4.3 lists **finiteness of the p-primary part of Sha(E/Q)** explicitly as an input hypothesis (printed page 12). The paper's example 5.1 for E=389a1 and K=Q(sqrt(-11)) supplies the same S, but its p-adic shadow-line calculation cannot be invoked to establish this finiteness: such an inference would be circular.

Sources:
- https://math.bu.edu/people/jbala/ShadowLines.pdf (Algorithm 4.3 and Example 5.1; printed pp. 12–13).
- Original Gross–Zagier formula, as summarized by the University of Michigan reading seminar: https://websites.umich.edu/asnowden/notes/gz/L01.pdf.

## 4. Honest strategic verdict and precise new theorem needed

A number-field rank-three higher Gross–Zagier comparison that computes \(L^{(3)}(E/K,1)/3!\) as the exact regulator/determinant of the **actual rank-three** arithmetic Selmer complex (with correctly normalized finite torsion factors), together with the known rank-one twist input, would provide a route toward the rank-two archimedean comparison over \(\mathbb Q\).

But a first-derivative Gross–Zagier theorem cannot supply this comparison: the ordinary Heegner trace is torsion because \(L'(E/K,1)=0\). Higher derivative Gross–Zagier identities over global *function fields* exist (Yun–Zhang); they are not automatically number-field theorems.

This transformation **does not reduce rank** (it raises it to 3), and it is not itself a breakthrough on Sha. It is an exact and independent global re-expression with a concrete geometric rank-three lattice and a clearly specified *new* analytic comparison obligation. Do not claim that a third-derivative comparison exists until proved. The original two BSD blockers remain OPEN.

### Sources

- Balakrishnan–Çiperiani–Lang–Mirza–Newton, *Shadow lines in the arithmetic of elliptic curves*, §5.1, explicit \(389.a1\), \(K=\mathbb Q(\sqrt{-11})\), anti-invariant point and rank-one twist: https://math.bu.edu/people/jbala/ShadowLines.pdf
- Source on function-field scope of higher Gross–Zagier: Yun–Zhang, *Shtukas and the Taylor expansion of L-functions (II)*, Annals of Mathematics (2019): https://annals.math.princeton.edu/2019/189-2/p02
- Source on full rank-two real regulator for E: [previous verified independent regulator and analytic window](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).
