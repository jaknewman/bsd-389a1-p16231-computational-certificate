# BSD 389a1 — A rank-three exact Selmer-complex countermodel: canonical integral determinant + Heegner \(\mu=0\) + generic nonvanishing do NOT imply primitive derivative

**2026-12-04.** The theorem proved below is algebraic, not an actual counterexample elliptic curve. It removes a precise logical shortcut in applying Macias Castillo–Sano (2026) Theorem 3.9 to \(K=\mathbf Q(\sqrt{-11})\). It does not settle global Sha or the exact complex BSD equality.

## 1. Verified published input

In Daniel Macias Castillo–Takamichi Sano, *On Selmer complexes, Stark systems and derived \(p\)-adic heights* (arXiv:2603.23978v1, March 25, 2026), Theorem 3.9, under Hypothesis 3.6 and ordinary good reduction at p, a \(\Lambda=\mathbf Z_p[[T]]\)-**basis**
\(\mathfrak z_\infty^{\rm Hg}\) of the inverse determinant line exists, and the generic-fibre isomorphism sends it to \(y_\infty\otimes y_\infty\).
Their Theorem 3.12 compares the associated Stark system to Fitting ideals of finite Selmer groups. Theorem 4.2 compares *two definitions* of derived \(p\)-adic heights, without asserting nonvanishing.

Read the phrase **generic fibre** literally: the isomorphism is over the fraction field \(Q(\Lambda)\), and a specialisation of the *determinant line* is not a specialisation of this generic trivialisation. Crucial extra valuations and Bockstein obstructions can appear at \(T=0\).

For 389a1 over \(K=\mathbf Q(\sqrt{-11})\), the rank is 3, the classical Heegner trace is zero, and the independently proved finite torsion is zero. This permits \(y_0=0\) despite an integral Heegner determinant basis.

## 2. A fully explicit exact formal model matching rank three and symplectic torsion

Fix any **odd** prime \(p\) and any integers \(m,a\ge1\). Put
\[
 R=\mathbf Z_p[[T]],\qquad f_a(T)=T+p^a.
\]
Define a perfect two-term complex \(C_{m,a}\) in degrees 1,2:
\[
 C^1=R^5 \xrightarrow{d_{m,a}} C^2=R^5,\qquad
 d_{m,a}=\operatorname{diag}(0,T^m,T^m,f_a,f_a).
 \tag{1}
\]
It is a complex of free \(R\)-modules, so its inverse determinant line
\(\Delta_{m,a}=\det_R^{-1}(C_{m,a})\)
is **free of rank one**, with the basis \(z\) obtained from the displayed standard bases, for every \(m,a\).

Its cohomology over \(R\) is
\[
 H^1(C_{m,a})=R e_0,\qquad
 H^2(C_{m,a})=R f_0
    \oplus(R/T^m)^2\oplus(R/f_a)^2.
 \tag{2}
\]
After extending scalars to \(Q(R)\), the determinant's rational trivialisation against the two free rank-one cohomology terms is multiplication, up to sign, by the product of the four nonzero diagonal entries:
\[
 \Phi(z)=T^{2m}(T+p^a)^2(e_0\otimes f_0^{-1}).
 \tag{3}
\]
A fixed basis identification \(f_0^{-1}\mapsto e_0\) converts (3) into a *square*:
\[
 \pi(z)=y_\infty\otimes y_\infty,\quad
 y_\infty=T^m(T+p^a)e_0.
 \tag{4}
\]
The identification in this toy complex is an explicit choice of bases; it is **NOT** a claim that the model carries the canonical arithmetic self-duality of an elliptic curve.

This simultaneously realises:
1. a **primitive integral** determinant generator \(z\);
2. a nonzero norm-compatible-class analogue \(y_\infty\in H^1(C_{m,a})\);
3. vanishing at augmentation: \(y_\infty\bmod T=0\);
4. **Iwasawa \(\mu(y_\infty)=0\)**: its coefficient of \(T^{m+1}\) equals 1, so \(y_\infty\notin p H^1(C_{m,a})\);
5. nonvanishing at **every nontrivial finite-order** character \(T=\zeta_{p^n}-1\). Indeed
   \(v_p(\zeta_{p^n}-1)=1/(p^{n-1}(p-1))<1\), whereas \(v_p(-p^a)=a\ge1\), so neither \(T\) nor \(T+p^a\) vanishes;
6. an arbitrarily \(p\)-divisible **first nonzero derived coefficient**:
\[
 (T^{-m}y_\infty)\bmod T=p^a e_0.
 \tag{5}
\]

Now specialise the actual perfect complex via **derived base change**, which is termwise reduction modulo \(T\) because its terms are free:
\[
 C_{m,a}\otimes_R^{\mathbf L}\mathbf Z_p:
 \quad \mathbf Z_p^5\xrightarrow{\mathrm{diag}(0,0,0,p^a,p^a)}\mathbf Z_p^5.
\]
Direct computation gives
\[
 H^1(C_{m,a}\otimes_R^{\mathbf L}\mathbf Z_p)
      =\mathbf Z_p^{\,3},
 \qquad
 H^2(C_{m,a}\otimes_R^{\mathbf L}\mathbf Z_p)
      =\mathbf Z_p^{\,3}\oplus(\mathbf Z_p/p^a)^2.
 \tag{6}
\]
In particular, the specialised complex has **rank three** and a finite torsion direct summand of order
\[
 \boxed{p^{2a}.} \tag{7}
\]
This summand even admits a perfect alternating pairing, with matrix
\(\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}\)
valued in \(\mathbf Q_p/\mathbf Z_p\) after scaling by \(p^{-a}\), so it respects the basic *finite Sha square-order* constraint.

The integral determinant generator \(z\) remains a generator after derived base change. Hence (1)-(7) prove rigorously:

> **Formal no-go theorem.** A primitive integral determinant basis together with a square-valued generic Heegner realisation, vanishing classical trace, generic nonvanishing at *all* nontrivial finite-order characters, and \(\mu=0\) does NOT force the first nonzero augmentation derivative to be a \(p\)-adic unit; nor does it bound the finite \(p\)-torsion in a rank-three specialised cohomology complex.

This is a countermodel to a **formal deduction from those data alone**, not a model asserted to satisfy *all arithmetic local conditions, self-duality and Euler-system norm relations* of the published theorem.

## 3. The exact numerical distinction and what a new theorem must provide

The generic property \(\mu=0\) means *some* coefficient of \(y_\infty\) is a \(p\)-unit. The desired derived property is that the **first nonzero coefficient at augmentation** is a \(p\)-unit. These are different:

\[
 y_\infty
 =T^m\underbrace{(p^a+T)}_{\text{unit coefficient later, nonunit leading coefficient}}e_0,
 \qquad
 v_p\!\left([T^m]y_\infty\right)=a\ \text{arbitrary}.
\]

The rank-three arithmetic target therefore cannot be just:
- existence of the determinant basis (Macias Castillo–Sano);
- nonvanishing of a big Heegner class at some finite conductor or all sufficiently ramified characters;
- a vanishing-order lower bound;
- or \(\mu=0\) for the big Heegner system.

A potentially decisive **new** statement would independently determine the *first nonzero augmentation order* of the actual Heegner class and the **integral comparison of its leading coefficient to the saturated Mordell–Weil lattice and the torsion-sensitive Selmer determinant**, without assuming finiteness of Sha. No such theorem was established here.

Even a prime-by-prime result would not suffice globally unless it applies uniformly outside finitely many rational primes, including supersingular primes, and is supplemented by a genuinely independent complex archimedean comparison. The \(\mathbf Q\)-rank-two cyclotomic version in Macias Castillo–Sano Remark 3.14 gives a more direct determinant/Stark-system framework, but **not** by itself a proof of degree-two leading-term nonvanishing.

## 4. The useful positive statement from the countermodel

The formal model makes the *necessary data* experimentally falsifiable: a hypothesis guaranteeing merely \(\mu(y_\infty)=0\) cannot work. One needs a **derived \(\mu\)-statement** at the exact first nonzero order, with an arithmetic index formula and a uniformity argument. In the model, this derived primitivity forces \(a=0\) and kills its specialised finite torsion. This last assertion is model-specific and is not promoted to a theorem about real elliptic curves.

## Source and context
- Macias Castillo–Sano (2026), arXiv:2603.23978v1, Theorems 3.9, 3.12, 4.2, Hypotheses 3.6 and 4.1, and Remark 3.14: https://arxiv.org/html/2603.23978
- Previous K=-11 rank-three point and real analytic factorisation: [K=-11 notes](bsd389_2026_12_04_Kminus11_EXPLICIT_RANK3_BASECHANGE_and_HIGHER_GROSS_ZAGIER_BOUNDARY.md).
- Prior exact two-variable height pencil: [height-pencils note](bsd389_2026_12_04_MACIAS_CASTILLO_SANO_INTEGRAL_HEEGNER_DETERMINANT_AND_TWO_VARIABLE_HEIGHT_PENCIL.md).

**PROOF STATUS:** Formal no-go model PASS; actual derived coefficient unit OPEN; eventual/all-p Sha finiteness OPEN; exact complex BSD OPEN. 
