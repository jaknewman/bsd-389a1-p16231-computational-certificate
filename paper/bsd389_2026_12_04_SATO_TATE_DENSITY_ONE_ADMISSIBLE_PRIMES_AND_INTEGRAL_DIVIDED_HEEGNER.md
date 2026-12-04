# BSD 389a1 — A density-one theorem for ordinary Heegner–Stark applicability and genuine integral divided Heegner classes

**4 December 2026. Proven global prime-density result, unconditional on Sha.** This closes the applicability question on a density-one set of rational primes without checking any new individual prime. It does NOT prove the first-derived class survives augmentation, Sha finiteness, or the complex BSD leading-term formula.

## I. Precise statement

Let \(E/\mathbf Q\) be 389a1:
\[
E:y^2+y=x^3+x^2-2x,\qquad N_E=\Delta_{\min}=389.
\]
Let \(K=\mathbf Q(\sqrt{-11})\); \(389\) splits in K, so the Heegner hypothesis holds. For primes \(p\nmid389\), put \(a_p=p+1-\#E(\mathbf F_p)\).

**Theorem A (density-one published-theorem applicability).** The set of rational primes \(p\ge7\) satisfying the *whole* Hypothesis 3.6 of Macias Castillo–Sano, *On Selmer complexes, Stark systems and derived p-adic heights* (arXiv:2603.23978), together with the required good-ordinary and unramified-in-K assumptions, has natural density **one** among all primes.

Indeed an explicit density-one subfamily is
\[
\mathcal P=\{p\ge7 :p\notin\{11,97,389\},\
                      a_p\notin\{-1,0,1\}\}.
\tag{1}
\]
Every p in (1) is good ordinary, non-anomalous at every \(v\mid p\), is unramified in K, has surjective \(\bar\rho_{E,p}(G_K)\), and satisfies \(E(K_v)[p]=0\) for each \(v\mid 389\). This is an application of an EXISTING theorem, not a proof of a new density law.

**Theorem B (genuine classes on a density-one family).** For every \(p\in\mathcal P\), let
\(\Lambda_p=\mathbf Z_p[[\Gamma_{\mathrm{ac}}]]\simeq\mathbf Z_p[[T]]\) and
\(M_p=\mathrm{Sel}(\mathbb T_p)\). The actual norm-compatible Heegner system \(y_{\infty,p}\in M_p\) is nonzero and \(M_p\) is \(\Lambda_p\)-free of rank 1 by the sources below. Since its conductor-one untwisted classical Heegner trace is zero for this rank-two E, there is a **unique nonzero integral divided class**
\[
\boxed{D_{p,K}\in M_p,\qquad y_{\infty,p}=T D_{p,K}.}
\tag{2}
\]
The Heegner point main conjecture (in the published hypotheses) then supplies a genuine squared augmentation factor
\[
\boxed{(T^2)\ \mid\ {\rm char}_{\Lambda_p}
   (X_{p,\infty,\mathrm{tors}}),}
\tag{3}
\]
using ideal divisibility. All this holds simultaneously on the density-one family WITHOUT assuming finiteness of \(\Sha(E/\mathbf Q)[p^\infty]\).

The **critical unresolved condition** remains
\[
\boxed{D_{p,K}\notin T M_p,}
\tag{4}
\]
which would give actual first-order derivative nonvanishing and (by the previously proved rank-order/augmentation theorem) finite p-Sha. Theorem A/B gives *no* instance of (4), let alone eventual/all-prime validity.

## II. Proof of Theorem A

### (1) Non-CM Sato–Tate eliminates all variable local exceptions up to density zero

The curve has \(j(E)=1404928/389\notin\mathbf Z\). A CM elliptic curve over Q has algebraic-integer j, so E has no CM. Equivalently LMFDB records \({\rm End}(E_{\overline{\mathbf Q}})=\mathbf Z\).

By the **proved** Sato–Tate theorem, \(a_p/(2\sqrt p)\) is equidistributed with respect to the absolutely continuous probability measure
\[
\mu_{\rm ST}(dt)=\frac{2}{\pi}\sqrt{1-t^2}\,dt,\quad -1\le t\le1.
\]
For \(a_p\in\{-1,0,1\}\), its normalisation has magnitude \(\le1/(2\sqrt p)\). Given any \(\epsilon>0\), all sufficiently large such p satisfy \(|a_p/(2\sqrt p)|\le\epsilon\). Hence their upper natural density is at most \(\mu_{\rm ST}([-\epsilon,\epsilon])\), which tends to 0 as \(\epsilon\downarrow0\). Therefore
\[
\boxed{\operatorname{dens}\{p:a_p=0,\pm1\}=0.}\tag{5}
\]
Removing the additional finite set \(\{11,97,389\}\) does not change density one.

### (2) Good ordinarity and non-anomalousness at BOTH split and inert places

For p≥7, Hasse's bound gives \(|a_p|\le2\sqrt p<p\).
For a good elliptic curve E/Q, good *ordinary* reduction is equivalent to \(a_p\not\equiv0\bmod p\), hence to \(a_p\ne0\).

If p splits in K, its local residue fields are \(\mathbf F_p\) and non-anomalousness means
\[
p\nmid\#E(\mathbf F_p)=p+1-a_p
\iff a_p\not\equiv1\bmod p
\iff a_p\ne1.
\tag{6}
\]
If p is inert, the local residue field is \(\mathbf F_{p^2}\) and
\[
\#E(\mathbf F_{p^2})
=p^2+1-(a_p^2-2p)=(p+1)^2-a_p^2,
\]
hence non-anomalousness is
\[
p\nmid\#E(\mathbf F_{p^2})
\iff a_p^2\not\equiv1\bmod p
\iff a_p\ne\pm1.
\tag{7}
\]
Thus \(a_p\notin\{-1,0,1\}\) meets both conditions REGARDLESS of the split/inert behavior. The only possible ramified prime of K is 11, excluded.

### (3) Uniform image, conductor and bad-place local torsion

LMFDB lists E=389a1 as having no exceptional primes for its mod-\(\ell\) representations; consequently \(\bar\rho_{E,p}(G_{\mathbf Q})={\rm GL}_2(\mathbf F_p)\).

For p≥5, the only way its restriction to \(G_K\) can be a proper image is if the quadratic field K is the unique index-two quotient of \(\mathrm{GL}_2(\mathbf F_p)\), arising from the Legendre character of determinant. That quadratic field is \(\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})\), equal to K only for p=11. Thus for p≠11, the image of \(G_K\) is full. (For p=5 this also follows from the abelianization being determinant; the statement is stated for p≥7.)

The sole bad prime is 389 and the reduction is split multiplicative of type \(I_1\) (conductor and discriminant valuations both 1). Since 389 splits in K, each place v above 389 has \(K_v=\mathbf Q_{389}\). In the Tate parametrization the valuation of the q-parameter is 1. For a prime p≥7, p≠389, an element of order p in \(E(\mathbf Q_{389})\simeq\mathbf Q_{389}^{\times}/q^{\mathbf Z}\) would have to be a p-th root of unity; it exists iff
\(p\mid \#\mathbf F_{389}^{\times}=388=4\cdot97\).
Thus the sole local bad-place exception in this range is p=97. The conductor 389 is squarefree.

This verifies all hypotheses of Macias Castillo–Sano Hypothesis 3.6 on (1). QED Theorem A.

## III. Proof of Theorem B and limitations

Kataoka–Sano (JAMR 2024), Lemma 5.9(ii), Proposition 5.11 (published version; note it is called Hypothesis 5.11 in the old arXiv v1), gives \(H^1(C_\infty)=M_p\) free of rank one. The big Heegner class \(y_{\infty,p}\) is nonzero by Cornut–Vatsal (as cited in §5.2.1 of that paper).

The untwisted base Heegner trace of E over K is zero since \(L(E/K,s)\) vanishes to order ≥3 at 1, the Gross–Zagier formula forces its Néron–Tate height to be zero, and \(E(K)\) has no torsion (proved independently in the prior repository note). The specialised Heegner system therefore vanishes in \(H^1(C_0)\), and derived base-change of the genuine Selmer complex injects
\(M_p/TM_p\hookrightarrow H^1(C_0)\). Hence \(y_{\infty,p}\in TM_p\). Freeness gives the unique *nonzero* class (2). Theorem 3.9 of Macias Castillo–Sano invokes the proved Heegner point main conjecture to identify the genuine determinant generator. The characteristic-ideal identity of Kataoka–Sano §5.2.1 gives
\[
 {\rm char}_{\Lambda_p}(X_{p,\infty,\mathrm{tors}})
  ={\rm char}_{\Lambda_p}(M_p/\Lambda_p y_{\infty,p})
    {\rm char}_{\Lambda_p}(M_p/\Lambda_p y_{\infty,p})^\iota.
\]
The two factors are divisible by (T), yielding (3). QED.

**Do not overstate**: density-one *applicability*, density-one existence of an integral nonzero **divided** class, and forced T² do not prove its first **specialized** derivative nonzero at ANY p. Even proving p-Sha zero for density-one p would not prove finiteness of the full Sha group, because the complementary density-zero set could still contain infinitely many p. In particular Sato–Tate cannot replace the missing derived-height reciprocity or the complex BSD leading-term identity.

## Sources
- Sato–Tate for non-CM curves over Q: https://kskedlaya.org/ant/chapter-25.html and https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/ramanujan-and-satotate-conjectures-for-bianchi-modular-forms/0A073881B84E8654DB6D11D064B78A4B
- E=389a1 CM, conductor, Galois: https://www.lmfdb.org/EllipticCurve/Q/389a1/
- Macias Castillo–Sano (2026) Hypothesis 3.6, Theorems 3.9, 3.12: https://arxiv.org/html/2603.23978
- Kataoka–Sano (JAMR 2024) §§5.2.1–5.2.2, Proposition 5.11, §5.3: https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199
- Earlier genuine integral divided Heegner class argument: [previous construction](bsd389_2026_12_04_GENUINE_INTEGRAL_NONZERO_FIRST_DIVIDED_HEEGNER_CLASS_ALL_ADMISSIBLE_HEEGNER_K.md)
- Earlier rank-order criterion: [augmentation order vs Sha](bsd389_2026_12_04_ANTICYCLOTOMIC_AUGMENTATION_ORDER_VERSUS_SHA_CORANK.md)

**VERDICT:** DENSITY_ONE_MCS_APPLICABILITY_PROVED; DENSITY_ONE_GENUINE_NONZERO_INTEGRAL_DIVIDED_HEEGNER_PROVED; ALL_P_DERIVED_FIRST_SPECIALIZATION_NONVANISHING_OPEN; UNIFORM_SHA_FINITE_OPEN; EXACT_COMPLEX_BSD_OPEN.
