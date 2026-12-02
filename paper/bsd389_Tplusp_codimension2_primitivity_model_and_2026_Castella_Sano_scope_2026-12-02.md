# BSD 389a1 — the exact (p,T)-primitivity obstruction; a mu=0 countermodel and the 25 November 2026 Castella–Sano theorem

**2026-12-02. Rigorous new abstract algebraic no-go/positive determinant criterion; source audit of arXiv:2611.34704. NOT a proof of finiteness of Sha(E/Q) or exact complex BSD.**

## 1. Why mu=0 and a nonzero FIRST derived Heegner class do not imply Fitt_3 is a unit

For an arbitrary odd prime p and integer m>=1, set
\[
 R=\mathbb Z_p[[T]],\quad q=p^m,\quad y(T)=T(T+q).
\]
Then \(\operatorname{ord}_{T=0}y=1\) and its Iwasawa \(\mu\)-invariant is zero, because its coefficient of \(T^2\) is the unit 1:
\[
 y=T^2+qT,\quad y/T\bmod T=q=p^m.
\]
Thus the *first generic* T-derived class is nonzero over \(\mathbb Q_p\), but nonprimitive over \(\mathbb Z_p\); its p-adic divisibility m can be arbitrarily large despite \(\mu(y)=0\).

Now define
\[
 A(T)=\operatorname{diag}(T,T,T+q,T+q)
\]
and the perfect two-term free complex (cohomological degrees 1,2)
\[
 C=\bigl[R^5\xrightarrow{\ [A(T)\ \ 0]\ }R^4\bigr].
\]
Exact cohomology over R:
\[
 H^1(C)=R\,e_5,\qquad
 H^2(C)=(R/(T))^2\oplus (R/(T+q))^2.
\]
The determinant line \(\det_R^{-1}(C)\) is a free rank-one R-module with its standard integral basis z. After tensoring with the fraction field, the canonical determinant trivialization associated to the chosen bases sends z to
\[
 \det A(T)\,e_5=T^2(T+q)^2\,e_5=y(T)^2e_5.
\]
After the explicitly chosen identification \(R e_5\cong (R e_5)^{\otimes 2}\) by \(e_5\mapsto e_5\otimes e_5\), this satisfies the same *formal shape*
\(\pi(z)=y\otimes y\) as in Macias Castillo–Sano, Theorem 3.9 (2026).
**Warning:** our identification is model-specific, not the paper's canonically self-dual Selmer comparison; no claim that C occurs for an elliptic curve.

Specialize to T=0, using the *derived* tensor product, which in the chosen free model is simply the termwise specialization. Then
\[
 C_0=[\mathbb Z_p^5\xrightarrow{\operatorname{diag}(0,0,q,q,0)}
 \mathbb Z_p^4].
\]
The zero-column notation refers to the fifth domain column. Consequently:
\[
 \boxed{H^1(C_0)=\mathbb Z_p^3,\quad
 H^2(C_0)=\mathbb Z_p^2\oplus(\mathbb Z_p/p^m)^2.}
\]
The finite torsion is square-order \(p^{2m}\) as required of a Cassels–Tate-like self-dual group.

For the deliberately Selmer-shaped module
\[
 X_p=\mathbb Z_p^3\oplus(\mathbb Z_p/p^m)^2,
\]
we have
\[
 \boxed{\operatorname{Fitt}_{2}(X_p)=0,\qquad
 \operatorname{Fitt}_{3}(X_p)=(p^{2m})\ne\mathbb Z_p.}
\]
Also the p-Selmer-shaped finite quotient has dimension 5, not 3, at n=1.

On the analytic/characteristic side:
\[
 \det A(T)=T^2(T+p^m)^2
 =p^{2m}T^2+2p^mT^3+T^4.
\]
It has **exact T-order 2** and \(\mu=0\), but its leading quadratic coefficient is \(p^{2m}\). Thus the first nonzero T-coefficient is *not* a p-unit.

**Formal no-go theorem.** Each of the following is simultaneously compatible with a nonunit Fitt_3 of arbitrarily high valuation: a free determinant line with an integral basis, a nonzero rank-one Iwasawa class y, ord_T y=1, mu(y)=0, a characteristic determinant which is y², and an exact rank-three specialization. These data alone cannot prove Sha=0 at one p, much less prime-uniform Sha finiteness.

For every p, choose m=1 in the same model: then Fitt_3=(p²) at all primes, so a "global nonzero integer C" controlling all these ideals does not exist. This is only an abstract mathematical countermodel, NOT a claim about E=389a1 or a realized global Selmer complex.

## 2. Positive matrix theorem: when the quadratic coefficient is a unit, the special torsion is killed

Let \(R=\mathbb Z_p[[T]]\), \(A(T)\in M_n(R)\), \(A_0=A(0)\), and suppose
\(\operatorname{rank}_{\mathbb Q_p}(A_0)\le n-2\).
Put \(a_2=[T^2]\det A(T)\).

**Theorem (exact coefficient/minor criterion).**
\[
 \boxed{a_2\in\mathbb Z_p^\times
 \ \Longrightarrow\
 \operatorname{coker}(A_0:\mathbb Z_p^n\to\mathbb Z_p^n)
 \text{ is torsion-free of rank 2}.}
\]

*Proof.* Expand det A(T) multilinearly in its columns. A term of T-degree exactly 2 uses either (i) n−2 columns of A_0 and two columns of A_1; or (ii) n−1 columns of A_0 and one A_2. The second class is identically zero because rank_Qp(A_0) <= n−2. If every (n−2)-minor of A_0 were divisible by p, all terms of type (i) would vanish mod p, contradicting a_2 a unit. Therefore some (n−2)-minor of A_0 is a unit in Z_p; the Q_p rank bound forces rank exactly n−2. By Smith normal form over Z_p, all nonzero invariant factors are units, hence the cokernel is free rank 2. QED.

There is a sharper equivalence. After the above unit minor is obtained, elementary invertible row/column operations over Z_p put A_0 into block form diag(I_{n−2},0_2). Schur complement gives a 2×2 matrix B(T) with B(0)=0:
\[
 \det A(T)=u(T)\det B(T),\qquad B(T)=T B_1+O(T^2),
\]
where \(u(0)\in\mathbb Z_p^\times\).
Thus \(a_2=u(0)\det B_1\) is a unit if and only if (a) the nonzero invariant factors of A_0 are units, and (b) the first Bockstein map from the 2-dimensional kernel to the 2-dimensional cokernel is invertible modulo p.

**Scope:** this theorem applies to a correct square presentation *after* one has proved it represents the desired arithmetic Selmer complex with compatible local conditions, and after one has independently established a_2 unit. There is NO proof of this a_2-unit hypothesis for all admissible p of E=389a1. The theorem is an exact diagnostic, not a way to infer its arithmetic hypothesis from \(\mu=0\).

## 3. Audited NEW paper from 25 Nov 2026: why its leading coefficient theorem cannot supply Sha finiteness

Francesc Castella and Takamichi Sano, *On the equivariant Heegner point main conjecture and refined conjectures of Birch-Swinnerton-Dyer type*, arXiv:2611.34704v1, submitted **25 November 2026**, 56 pages:
https://arxiv.org/abs/2611.34704

The paper proves remarkable *p-primary* refinements of Darmon's theta-element leading coefficient formula for good ordinary p split in K (Theorem A = Theorem 2.6), establishes an integral equivariant Heegner main conjecture (Theorem B = 3.15), and treats a mod-p derived strengthening (Theorem C = 8.10).

**Decisive source check:** immediately before Conjecture 2.2, the authors state *"throughout we assume the finiteness of the Tate–Shafarevich group Sha(E/K)"* (their printed p.10). Theorem 2.6 has detailed local/representation hypotheses (a)–(g) including p ordinary, split in K, non-anomalous at p, p∤h_K, and ramification at each bad prime. Its conclusion describes a formula explicitly involving #Sha(E/K), **which is already assumed finite** by that section's standing premise. Remark 2.7 explains that the theorem can instead assume the finiteness of the p-primary part and use that order. Therefore using Theorem 2.6 to deduce Sha(E/K)[p∞] finite would be *circular* for our goal.

The genuinely independent determinant/Iwasawa main-conjecture portion of the paper does NOT by itself force the T² leading coefficient to be a p-unit, as the preceding algebraic example demonstrates. Their proof of Theorem B specifically invokes a \(\mu=0\) theorem, but that does not supply the missing (p,T)-primitivity in our fixed-rank-three specialization.

The authors themselves explicitly leave for future work the prime cases that are non-ordinary or non-split in K (Introduction §1.5, (a)–(b)). Therefore the new theorem cannot produce a complete all-prime finiteness result by a fixed K alone. Nor is the p-adic Darmon formula an **archimedean complex** identity for L''(E,1)/2.

**The rank-three K=-7 case matters:** since E(Q) has rank two and the independently certified twist E^{(-7)} has rank one, E(K) has rank three; the correct Fitting index over K is i=3, already shown in our prior note. In the 2026 Castella–Sano formula the augmentation degree r−1 is 2 for r=3; that is the order of the theta element, not a proof of unit leading coefficient.

## 4. Corrected non-circular research target

The useful target is no longer "prove Heegner y is nonzero" nor "mu=0" nor "find an abstract determinant basis": all are compatible with p²-torsion at every p.

A potential *sufficient* arithmetic strategy would be:
- for a fixed Heegner-split K with rank 3 (e.g. Q(sqrt(-7))), construct the **actual** local-condition-correct integral Selmer complex and its derived Bockstein operator;
- prove, for all but finitely many p by ONE global arithmetic comparison, that the normalized **T² leading coefficient of its determinant** is a p-adic unit (or divides one fixed nonzero integer) and that no exceptional pseudo-null/specialization contribution survives;
- then use the exact Fitt_3(K) to Fitt_2(E/Q) descent already proved to transfer p-primary Sha control;
- separately establish the exact complex archimedean leading coefficient comparison (not furnished by p-adic Gross–Zagier/Darmon).

This is **not achieved** by Theorem 2.6, Theorem 3.15, or the toy model. At present no known comparison from the material examined proves the required uniform leading-unit statement for 389a1.

See related repository notes:
- [Heegner nonvanishing and (p,T) obstruction](bsd389_Heegner_Iwasawa_nonvanishing_vertical_horizontal_primitivity_gap_2026-12-02.md).
- [Correct Fitt3 over K=-7](bsd389_split_Heegner_Kminus7_CORRECT_Fitt3_Stark_descent_p_parity_2026-12-02.md).
- [All-prime rational diagonal Fitting obstruction](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md).


## 5. SHARPENED NO-GO: identical FULL characteristic series and Heegner class, opposite Fitt_3 outcomes

The earlier model can be made significantly sharper: even fixing **the entire characteristic power series** \(\det A(T)=y(T)^2\) does not determine the rank-three specialization's Fitting ideal.

Fix p, m>=1, q=p^m, y=T(T+q), R=Z_p[[T]]. Consider two perfect complexes of the same two-term shape \(C_i=[R^5\xrightarrow{[A_i(T)\;0]}R^4]\) with
\[
 A_{\mathrm{clean}}(T)=\operatorname{diag}(y,y,1,1),\qquad
 A_{\mathrm{tors}}(T)=\operatorname{diag}(T,T,T+q,T+q).
\]
**Identical generic data:**
\[
 \det A_{\mathrm{clean}}(T)
 =\det A_{\mathrm{tors}}(T)
 =T^2(T+q)^2
 =y(T)^2.
\]
Both determinant lines have an honest integral R-basis; both generic determinant identifications (after choosing the same bases) map that basis to the same \(y\otimes y\) expression. Both y have exact T-order 1 and mu=0, with derived coefficient q at T=0.

**Opposite integral specialization outcomes:**
\[
 A_{\mathrm{clean}}(0)=\operatorname{diag}(0,0,1,1),\quad
 A_{\mathrm{tors}}(0)=\operatorname{diag}(0,0,q,q).
\]
Both specialized complexes have \(H^1\simeq\mathbb Z_p^3\), but
\[
 H^2(C_{\mathrm{clean},0})\simeq\mathbb Z_p^2,\qquad
 H^2(C_{\mathrm{tors},0})\simeq\mathbb Z_p^2\oplus(\mathbb Z_p/p^m)^2.
\]
For the respective rank-three-Selmer-shaped modules
\(X_{\mathrm{clean}}=\mathbb Z_p^3\) and
\(X_{\mathrm{tors}}=\mathbb Z_p^3\oplus(\mathbb Z_p/p^m)^2\), this yields:
\[
 \boxed{
 \operatorname{Fitt}_3(X_{\mathrm{clean}})=\mathbb Z_p,\qquad
 \operatorname{Fitt}_3(X_{\mathrm{tors}})=(p^{2m}).
 }
\]

**Theorem (exact formal information barrier).** The characteristic ideal, even its full distinguished generator and a normalized fraction-field determinant/Heegner-square identity, does not determine the Fitt_3 of a T=0 specialization. In particular neither generic nonvanishing, a vanishing mu invariant nor a given T² leading coefficient can *by themselves* recover the full specialization's elementary divisors. A genuinely **integral comparison of complexes/higher Fitting coordinates** is necessary.

This also makes a correction to Section 2's positive coefficient criterion: a p-unit T² coefficient is a **sufficient**, not **necessary**, condition for torsion-free specialization. In the clean model Fitt_3 is already a unit, while \([T^2]\det A=p^{2m}\) is nonunit. Requiring leading-coefficient units for almost all p may therefore be strictly *stronger* than proving Sha vanishes for almost all p. The economically correct target remains the actual Stark \(I_3\) / full Selmer \(\operatorname{Fitt}_3\), not the quadratic determinant coefficient alone.

These are deliberately abstract examples and do not claim to satisfy the full self-dual arithmetic/local-condition structure in Macias Castillo–Sano. They establish the limits of **only** the listed formal data, not a counterexample to the paper's actual Fitting theorem.

Independent executable gate:
[verification/bsd389_Tplusp_mu0_T2_leading_vs_Fitt3_formal_gate_2026_12_02.py](../verification/bsd389_Tplusp_mu0_T2_leading_vs_Fitt3_formal_gate_2026_12_02.py).


## 6. Specialization of the NEW Darmon augmentation-order formula to K=Q(sqrt(-7))

The 25-Nov-2026 paper distinguishes the ordinary Heegner theta augmentation bound \(r-1\) from a possibly larger *forced derived order*
\[
 \rho=2(\max\{r^+,r^-\}-1)
\]
(Introduction §1.4, before Theorem C). For E=389a1 and the already certified rank-one twist E^{(-7)}, the Galois eigenspace dimensions are **exactly** \(r^+=2\) and \(r^-=1\). Hence \(r=3\) and
\[
 \boxed{r-1=2,\qquad \rho=2.}
\]

This is an exact simplification in our specifically chosen Heegner-split field: there is **no additional parity-forced augmentation order above 2**. The first potentially meaningful theta coefficient is in \(I^2/I^3\), precisely where the rank-three Stark/Fitt_3 comparison should be tested. The paper's deeper mod-p derived refinement is useful in cases with \(|r^+-r^-|>1\), but for the \((2,1)\) rank split it does not by itself fix any extra forced-vanishing problem.

This calculation does **not** show the coefficient is nonzero or p-primitive. Theorem 2.6's Sha-finiteness assumption remains decisive and non-circularity must be respected.
