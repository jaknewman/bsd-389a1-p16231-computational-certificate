# BSD 389a1 — Exact rank-three Heegner–Stark Fitting criterion from Macias Castillo–Sano (2026)

**2026-12-04 — proved conditional application of a published theorem.** This is an exact arithmetic corollary with all hypotheses stated. It is NOT a proof of p-Sha finiteness or global BSD, and should not be confused with the integral existence of the determinant generator alone.

## Arithmetic setup and theorem

Let
\[
E/\mathbf Q:y^2+y=x^3+x^2-2x,\qquad K=\mathbf Q(\sqrt{-11}).
\]
We have \(\operatorname{rank}E(K)=3\), since \(\operatorname{rank}E(\mathbf Q)=2\) and its \(-11\) twist has analytic and algebraic rank one (Gross–Zagier–Kolyvagin). The twist has finite full Tate–Shafarevich group. Fix a rational prime p>=5 for which the **entire** Hypothesis 3.6 of Macias Castillo–Sano 2026 holds and p is unramified in K: good ordinary reduction, surjective representation restricted to G_K, \(E(K_v)[p]=0\) at bad places, square-free conductor, and non-anomalous at every \(v\mid p\). In particular, do NOT assume this applies to supersingular or anomalous primes.

For n>=1 let
\[
 \epsilon^{\rm Hg}_{n,0}\in {\rm SS}_{0}(E[p^n]/K)
\]
be the genuine canonical finite-level Heegner Stark-system *basis* from the paper's Theorem 3.9/Definition 3.10, and write \(I_3(\epsilon_{n,0}^{\rm Hg})\subset \mathbf Z/p^n\) for its third Stark-system image ideal, as in Corollary 3.5 and Theorem 3.12.

Let \(A_p=\Sha(E/K)[p^\infty]\), and set
\[
t_p=\operatorname{corank}_{\mathbf Z_p}(A_p).
\]
If \(t_p=0\), \(A_p\) is finite and define \(e_p=v_p(\#A_p)\).

**Theorem (exact Fitting-3 formula, no a priori Sha finiteness):** for every n>=1,
\[
\boxed{
I_3(\epsilon_{n,0}^{\rm Hg})
=\begin{cases}
(0),&t_p>0,\\[2pt]
(p^{e_p})\quad \bmod p^n,&t_p=0.
\end{cases}}
\tag{*}
\]
Here if \(e_p\ge n\), the displayed ideal in \(\mathbf Z/p^n\) is zero.

In particular,
\[
\boxed{
\exists n\ge1:\ I_3(\epsilon_{n,0}^{\rm Hg})\ne(0)
\Longleftrightarrow \Sha(E/K)[p^\infty]\text{ finite};
}
\tag{**}
\]
and
\[
\boxed{
I_3(\epsilon_{1,0}^{\rm Hg})=\mathbf F_p
\Longleftrightarrow\Sha(E/K)[p^\infty]=0.
}
\tag{***}
\]

## Proof

Put \(X=\operatorname{Sel}_{p^\infty}(E/K)^\vee\), a finitely generated \(\mathbf Z_p\)-module. By Kummer and \(\operatorname{rank}E(K)=3\),
\[
X\simeq \mathbf Z_p^{3+t_p}\oplus B_p^\vee,
\]
where \(B_p\) is the finite summand of \(A_p\) (this splitting is as abstract \(\mathbf Z_p\)-modules). Consequently:
- if \(t_p>0\), the free rank of X exceeds 3, so \(\operatorname{Fitt}_{3,\mathbf Z_p}(X)=0\);
- if \(t_p=0\), then \(B_p=A_p\) is finite and
\[
\operatorname{Fitt}_{3,\mathbf Z_p}(X)
=\operatorname{Fitt}_{0,\mathbf Z_p}(A_p^\vee)
=(p^{e_p}).
\]
For every n, Pontryagin duality and exactness of \(\operatorname{Hom}(-,\mathbf Q_p/\mathbf Z_p)\) give
\[
\operatorname{Sel}_{p^n}(E/K)^\vee\simeq X/p^nX.
\]
Fitting ideals commute with base change \(\mathbf Z_p\to\mathbf Z/p^n\). Hence
\[
 \operatorname{Fitt}_{3,\mathbf Z/p^n}
 (\operatorname{Sel}_{p^n}(E/K)^\vee)
 =\operatorname{Fitt}_{3,\mathbf Z_p}(X)\cdot(\mathbf Z/p^n).
\]
By the **actual published** Macias Castillo–Sano Theorem 3.12 at level m=0, the left side equals \(I_3(\epsilon_{n,0}^{\rm Hg})\). This proves (*). Formula (**) follows because a finite e admits n>e and rank obstruction gives zero for every n if t>0. Formula (***) is (*), with n=1. \(\square\)

## Relating K back to Q at odd p

For odd p, restriction of scalars and the degree-four quadratic isogeny yield
\[
\Sha(E/K)[p^\infty]
\simeq
\Sha(E/\mathbf Q)[p^\infty]\oplus
\Sha(E^{(-11)}/\mathbf Q)[p^\infty].
\]
The twist's Sha group is finite. Thus criterion (**) is **also exactly equivalent** to finiteness of \(\Sha(E/\mathbf Q)[p^\infty]\) at any admissible p. Furthermore the twist contributes no p-primary torsion outside the **fixed finite set** of its Sha-order prime divisors. Therefore outside that fixed set, (***) is exactly equivalent to \(\Sha(E/\mathbf Q)[p^\infty]=0\).

No individual twist-Sha order computation or conductor change is needed for this cofinite formulation.

## The logical frontier: a basis does not force any degree-three image to be nonzero

The fact that \(\epsilon_{n,0}^{\rm Hg}\) is a *basis* of the Stark-system module does NOT force \(I_3(\epsilon_{n,0}^{\rm Hg})\ne0\): the third image can vanish for all n if the true specialised Selmer free rank is 5 or more, and it can vanish modulo p if finite Sha[p] is nonzero. The source's Theorem 3.12 controls ideals by the images, not by the mere module's freeness.

An exact formal countermodel accommodating rank-three specialization, \(\mu=0\), vanishing classical Heegner trace, and arbitrarily large finite paired torsion is archived separately:
[rank-three determinant specialization countermodel](bsd389_2026_12_04_HEEGNER_DETERMINANT_SPECIALIZATION_mu0_NOT_DERIVED_UNIT_COUNTERMODEL.md).

**A *new* independent theorem** would need to prove a *genuine degree-three* nonzero Stark image \(\epsilon_{n,0}^{\rm Hg}\) for some n, and ideally a unit image for all sufficiently large admissible p. Neither conclusion follows from the theorems cited. This ordinary-anticyclotomic criterion also cannot on its own treat all supersingular and anomalous primes, and does not prove the exact complex BSD equality.

References:
- Macias Castillo–Sano 2026, Theorems 3.9, 3.12, Hypothesis 3.6: https://arxiv.org/html/2603.23978
- Previous exact K=-11 arithmetic setup: [rank-three K=-11 notes](bsd389_2026_12_04_Kminus11_EXPLICIT_RANK3_BASECHANGE_and_HIGHER_GROSS_ZAGIER_BOUNDARY.md)
- Previous all-good-p rank-two Kurihara equivalence over Q: [Kurihara-Kim audit](bsd389_ALL_GOOD_PRIMES_CastellaSano_Kim_Kurihara_DEGREE2_IFF_SHA_ZERO_2026-12-02.md)

**PROOF STATUS:** Conditional rank-three Heegner–Stark Fitt-3 criterion PROVED by published source + Kummer; actual degree-3 nonzero Stark image OPEN; global Sha finiteness OPEN; exact complex BSD OPEN.
