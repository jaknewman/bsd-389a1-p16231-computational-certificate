# BSD 389a1 — parity-amplified Fitt_4: a strictly weaker global arithmetic target than Fitt_3


> **2026-12-02 infinite exceptional-family audit.** The \(\operatorname{Fitt}_4\) algebraic/parity criterion remains VALID for all odd primes, including supersingular primes, but the **Heegner-Stark comparison theorem** of Macias Castillo–Sano (2026), Theorems 3.9/3.12, applies only to good ORDINARY p under its other hypotheses. Elkies (1987) proves that E=389a1 has INFINITELY MANY good supersingular rational primes, so proving unit Stark I4 for every prime covered by that ordinary theorem cannot by itself yield a finite exceptional set. A separate supersingular comparison or genuinely all-prime motivic theorem is indispensable. Also the earlier fixed-scalar membership condition is equivalent to global Sha finiteness unless C is independently constructed. Full proof: [global infinite-supersingular coverage obstruction](bsd389_INFINITE_supersingular_coverage_obstruction_and_rationality_equivalence_2026-12-02.md).



> **2026-12-02 strengthened uniform descent and circularity audit.** We have proved \(\operatorname{Fitt}_{4}(X_{p,K})\subseteq\operatorname{Fitt}_{3}(X_{p,E})\) for **every** odd prime p, including primes dividing the finite order of Sha(E^(-7)/Q). This removes the twist-exception qualification from the *inclusion/bound* (although exact equality remains restricted to primes outside the twist support). More fundamentally, the diagonal integer intersection of the Fitt_3(E) ideals is **nonzero iff Sha(E/Q)[odd] is finite**; when finite, its exact generator is **\(\#\Sha_{\rm odd}/\exp\Sha_{\rm odd}\)**. Hence a fixed nonzero comparison scalar, unless constructed independently of Sha, merely rephrases the global conjecture. Full proof: [global compressed Fitting and exception-free descent](bsd389_global_compressed_Fitt_odd_order_over_exponent_and_no_exceptional_twist_descent_2026-12-02.md).


**Date 2026-12-02. Status: exact, unconditional (given documented rank, twist rank-one and standard theorems) prime-uniform theorem.** This establishes a new *sufficient criterion with an easier Fitting index* for controlling all odd-prime Sha, but DOES NOT construct a universal nonzero scalar meeting the criterion and DOES NOT prove full BSD.

## 1. Grounded setting and genuine mathematical inputs

Let
\[
E/\mathbf Q:\ y^2+y=x^3+x^2-2x,\qquad K=\mathbf Q(\sqrt{-7}),\qquad F=E^{(-7)}.
\]
We have \(\operatorname{rank}E(\mathbf Q)=2\). The repository's previously executed exact rational certificate for \(L'(F,1)>0\) implies by Gross–Zagier–Kolyvagin that
\(\operatorname{rank}F(\mathbf Q)=1\) and \(\Sha(F/\mathbf Q)\) is finite. Thus
\(\operatorname{rank}E(K)=3\), and for EVERY odd prime p (including 3 and 389), quadratic Shapiro/isogeny gives
\[
\Sha(E/K)[p^\infty]\simeq\Sha(E/\mathbf Q)[p^\infty]\oplus\Sha(F/\mathbf Q)[p^\infty].\tag{1}
\]

The **unconditional p-parity theorem** of Dokchitser–Dokchitser, *Annals of Mathematics* 172 (2010), 567–596, for *every elliptic curve over Q and every p*, states
\[
\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
\equiv \operatorname{ord}_{s=1}L(E,s)\pmod2.
\]
Since E has proven analytic rank 2 and algebraic rank 2, the divisible corank of \(\Sha(E/\mathbf Q)[p^\infty]\) is **even** at every p:
\[
t_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]
=\operatorname{corank}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)-2
\equiv0\pmod2.\tag{2}
\]
The F-side has divisible corank 0 because its Sha is finite. Thus the divisible corank of the K-side is even, without assuming Sha(E) finite.

For an elliptic curve and an ODD prime p, the Cassels–Tate pairing on Sha modulo its maximal divisible subgroup induces a perfect **alternating** pairing on the finite p-primary quotient. Thus the finite quotient has a paired elementary-divisor decomposition. Together with (1)–(2), we obtain, noncanonically and with no global Sha finiteness assumption,
\[
\boxed{
A_p:=\Sha(E/K)[p^\infty]
\cong(\mathbf Q_p/\mathbf Z_p)^{2t}
\oplus\bigoplus_{j=1}^s(\mathbf Z/p^{e_j}\mathbf Z)^2,
\quad t,s\ge0,\ e_j\ge1.
}\tag{3}
\]
The same shape is true for \(\Sha(E/\mathbf Q)[p^\infty]\), using rank r=2.

All the module decompositions below are allowed to be noncanonical: Fitting ideals are isomorphism invariants.

## 2. THEOREM: the NEXT Fitting ideal detects both Sha finiteness and Sha vanishing

Let \(L\) be either \(K\) (r=3) or \(\mathbf Q\) for E (r=2). For p odd define
\[
X_{p,L}=\operatorname{Sel}_{p^\infty}(E/L)^\vee,\quad
I_{r,p}=\operatorname{Fitt}_{r,\mathbf Z_p}(X_{p,L}),\quad
J_{r,p}=\operatorname{Fitt}_{r+1,\mathbf Z_p}(X_{p,L}).
\]

By the unconditional Kummer sequence and projectivity of \(\mathbf Z_p^r\),
\[
 X_{p,L}\cong\mathbf Z_p^r\oplus A_p^\vee.
\]
Using (3) and \(\operatorname{Fitt}_{r+1}(X_{p,L})=\operatorname{Fitt}_1(A_p^\vee)\) gives the COMPLETE exact classification:
\[
\boxed{
J_{r,p}=
\begin{cases}
(0),&t\ge1,\\
\mathbf Z_p,&t=s=0,\\
p^{\,2\sum_{j=1}^s e_j-\max_j e_j}\mathbf Z_p,&t=0,\ s\ge1.
\end{cases}
}\tag{4}
\]

**Proof of (4).**
If t>=1, the dual has a free summand \(\mathbf Z_p^{2t}\) of rank >=2, hence \(\operatorname{Fitt}_1=0\). If t=s=0, its dual is zero and \(\operatorname{Fitt}_1(0)=\mathbf Z_p\). Otherwise the dual has a diagonal presentation with 2s invariant factors \((p^{e_1},p^{e_1},\dots,p^{e_s},p^{e_s})\). The \((2s-1)\)-minors generate the ideal with smallest valuation (sum of all exponents minus their maximum), exactly as written. QED.

Consequently, for ALL ODD p and for BOTH fields L:
\[
\boxed{
\Sha(E/L)[p^\infty]\text{ finite}
\iff J_{r,p}\ne(0);
}\tag{5}
\]
\[
\boxed{
\Sha(E/L)[p^\infty]=0
\iff J_{r,p}=\mathbf Z_p.
}\tag{6}
\]
These statements use parity **and** the alternating Cassels–Tate pairing. They do NOT require \(\Sha\) finite in advance. The usual obstruction was the r-th Fitting ideal; one can now use its **strictly larger** \((r+1)\)-st ideal.

**Quantitative advantage.** In the finite nonzero case put
\(S=\sum_j e_j\), \(e_{\max}=\max_j e_j\), \(h=2S-e_{\max}\). Then
\[
v_p(\#A_p)=2S,\quad
h\le 2S\le 2h,\quad
\boxed{\#A_p\le p^{2h},\quad\exp(A_p)\mid p^h.}\tag{7}
\]
The upper bound 2h is sharp when s=1.

## 3. EXACT new odd-prime quadratic descent at the easier index

Let \(X_{p,E}\), \(X_{p,F}\) denote the Selmer duals over Q of E and F. For odd p,
\[
X_{p,K}\cong X_{p,E}\oplus X_{p,F}.
\]
The F-side has Mordell–Weil rank one and **finite** Sha. Let
\(B_p=\Sha(F/\mathbf Q)[p^\infty]^\vee\). Then
\[
X_{p,K}\cong\mathbf Z_p^3\oplus A_{p,E}^\vee\oplus B_p.
\]
Taking Fitt_4 gives the exact convolution
\[
\boxed{
\operatorname{Fitt}_4(X_{p,K})
=
\operatorname{Fitt}_3(X_{p,E})\operatorname{Fitt}_0(B_p)
+
\operatorname{Fitt}_2(X_{p,E})\operatorname{Fitt}_1(B_p).
}\tag{8}
\]
Here the sum is sum of ideals, not numerical addition, and the factors are ideals in \(\mathbf Z_p\). In particular, if \(p\nmid\#\Sha(F/\mathbf Q)\), then \(B_p=0\), \(\operatorname{Fitt}_0(0)=\operatorname{Fitt}_1(0)=\mathbf Z_p\) but \(\operatorname{Fitt}_2(X_{p,E})\subseteq\operatorname{Fitt}_3(X_{p,E})\); hence
\[
\boxed{\operatorname{Fitt}_4(X_{p,K})=\operatorname{Fitt}_3(X_{p,E}).}\tag{9}
\]
In fact directly \(X_{p,K}\simeq X_{p,E}\oplus\mathbf Z_p\) under this hypothesis, so (9) is immediate.

Unlike the previous Fitt_3(K)-Fitt_2(Q) relation, the criterion (9) lets us work with the easier *next higher* Fitting ideal simultaneously over K and Q.

## 4. A genuinely non-circular finite-level Stark unit test at index 4

Under Hypothesis 3.6 of Macias Castillo–Sano, arXiv:2603.23978 (2026), fix a good ordinary prime p>=5 for K=-7, and use Theorem 3.12 at n=1, m=0:
\[
I_4(\epsilon_{1,0}^{\rm Hg})
=\operatorname{Fitt}_{4,\mathbf F_p}(\operatorname{Sel}_p(E/K)^\vee).
\]
Hypothesis 3.6(i) says the E[p] representation of G_K is surjective, so E(K)[p]=0. Kummer thus gives
\[
\dim_{\mathbf F_p}\operatorname{Sel}_p(E/K)
=3+\dim_{\mathbf F_p}\Sha(E/K)[p]
=3+2k_p,\quad k_p\in\mathbf Z_{\ge0}.\tag{10}
\]
A vector space of dimension d over \(\mathbf F_p\) has \(\operatorname{Fitt}_i=\mathbf F_p\) iff i>=d (otherwise zero). Since d takes the values 3,5,7,..., there is no dimension-4 intermediate case. Hence
\[
\boxed{
I_4(\epsilon_{1,0}^{\rm Hg})=\mathbf F_p
\iff I_3(\epsilon_{1,0}^{\rm Hg})=\mathbf F_p
\iff\Sha(E/K)[p]=0.
}\tag{11}
\]
Since a nonzero p-primary cofinitely generated torsion group always has nonzero p-torsion, the last condition is also equivalent to \(\Sha(E/K)[p^\infty]=0\). Outside the fixed finite exceptional set of primes dividing \(\#\Sha(F/\mathbf Q)\), it is equivalent to \(\Sha(E/\mathbf Q)[p^\infty]=0\).

**Mathematical improvement:** the fourth Stark coordinate is a **strictly weaker unit test** for general modules, yet an equivalent unit test for our arithmetic situation by the proven even-parity constraint. Thus the previous insistence on primitivity of the *third* coordinate was unnecessarily strong. This does not prove that the *fourth* coordinate is a unit.

## 5. Strong global finite-support criterion from ONE fixed scalar in the larger Fitting ideal

Let S be a fixed finite set of rational primes. Suppose a nonzero **explicitly constructed**, Sha-independent integer C satisfies
\[
\boxed{
C\in\operatorname{Fitt}_{4,\mathbf Z_p}(X_{p,K})
\quad\text{for all odd }p\notin S.
}\tag{12}
\]
Then equations (4)–(7) prove, for every such p:
\[
\Sha(E/K)[p^\infty]\text{ finite},\qquad
\#\Sha(E/K)[p^\infty]\le p^{2v_p(C)}.
\]
Hence
\[
\boxed{
\#\bigoplus_{\substack{p\ \mathrm{odd}\\p\notin S}}\Sha(E/K)[p^\infty]
\;\bigm|\; C^2.
}\tag{13}
\]
In particular, at every p outside S and not dividing C, the p-primary Sha vanishes. By quadratic odd-isogeny descent the same conclusion applies to Sha(E/Q). If the primes in S are independently bounded, the **global** Sha(E/Q) would be finite; for S empty, the already-known 2-primary triviality of Sha(E/Q) would yield a global order bound \(\#\Sha(E/Q)\mid C^2\).

**Critical non-circularity caveat:** the mere *existence* of such C is logically equivalent to finiteness of the relevant prime-to-S Sha, by precisely the same diagonal Fitting intersection argument already proved for Fitt_2. The point of the new theorem is that an **independently constructed C only needs membership in the strictly larger Fitt_4, not Fitt_3**. Neither an Iwasawa characteristic generator, a nonzero generic derived class nor a \(\mu=0\) theorem supplies (12) automatically; the existing countermodels show why.

## 6. Source checks and exact verification

- Dokchitser–Dokchitser (2010), unconditional p-parity for every elliptic curve over Q and every p: https://annals.math.princeton.edu/2010/172-1/p11
- Cassels–Tate perfect alternating pairing on finite odd-p Sha modulo maximal divisible: classical Cassels theorem, cf. https://www.math.uzh.ch/sepp/magma-2.26.5-dm/html/text1513.htm
- Macias Castillo–Sano (2026), Theorems 3.9/3.12 and Hypothesis 3.6: https://arxiv.org/html/2603.23978
- Previous rank-3 Heegner field comparison: [corrected Fitt_3(K) criterion](bsd389_split_Heegner_Kminus7_CORRECT_Fitt3_Stark_descent_p_parity_2026-12-02.md)
- Previous global integer circularity audit: [diagonal Fitting criterion](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md)
- Executable exhaustive small-invariant-factor regression: [verification/bsd389_parity_Fitt_next_index_symbolic_gate_2026_12_02.py](../verification/bsd389_parity_Fitt_next_index_symbolic_gate_2026_12_02.py).

**STATUS:** The even-parity structure, the next Fitting ideal classification, the quantitative order bound, and the higher-index finite-level Stark criterion are all exact theorems given the explicitly stated standard external inputs. Construction of a universal C and the exact archimedean leading-term equality remain genuinely unproved.


## 7. OPTIMALITY: parity allows EXACTLY one index of relaxation, not two

The jump from \(\operatorname{Fitt}_r\) to \(\operatorname{Fitt}_{r+1}\) is the **largest possible** universally sound improvement using only the odd-p alternating Cassels–Tate pairing and even divisible corank.

**Formal sharpness witness.** Take any odd p and the symplectic finite p-group
\[
 A=(\mathbf Z/p\mathbf Z)^2,
\]
with its usual perfect alternating pairing, and form the rank-r Selmer-shaped module
\[
 X=\mathbf Z_p^r\oplus A^\vee.
\]
Then exact Smith/Fitting calculations yield
\[
\boxed{
\operatorname{Fitt}_r(X)=(p^2),\quad
\operatorname{Fitt}_{r+1}(X)=(p),\quad
\operatorname{Fitt}_{r+2}(X)=\mathbf Z_p.
}
\]
Thus \(\operatorname{Fitt}_{r+2}\) is already a unit even though \(A\ne0\). No theorem claiming that unit \(\operatorname{Fitt}_{r+2}\) detects Sha-triviality follows from parity/Cassels alone.

**Conclusion:** for K=-7 the optimal detection level is **Fitt_4**, while Fitt_5 cannot work on the available arithmetic axioms; over Q the corresponding optimal index is **Fitt_3**, while Fitt_4 cannot work. This makes the improvement in §2 both *strictly weaker* than the former requirement and *formally optimal*.

The witness is an abstract module satisfying the required pairing and parity conditions, **not an assertion that Sha(389a1) contains it**.
