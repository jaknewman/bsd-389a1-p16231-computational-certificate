# BSD 389a1 — Exact sesquilinear sign correction and square-class theorem for the geometric strict regulator

**Date 2026-12-04. PROVED algebraically and independently checked.** This note addresses an exact sign/normalisation issue, **not** global Sha finiteness or the complex BSD leading coefficient.

## 1. Two genuinely different products in the anticyclotomic augmentation ring

Let \(K=\mathbf Q(\sqrt{-11})\), \(\Lambda=\mathbf Z_p[[\Gamma_{\rm ac}]]\simeq\mathbf Z_p[[T]]\), \(I=(T)\), \(T=\gamma-1\), and \(\iota(\gamma)=\gamma^{-1}\). The involution satisfies
\[
 \iota(T)=(1+T)^{-1}-1=-T+T^2+O(T^3).
\]
Thus \(\iota=-1\) on \(I/I^2\). For any \(x,y\in I/I^2\),
\[
 \boxed{x\,\iota(y)=-xy\quad\text{in }I^2/I^3.}\tag{1}
\]
For a two-by-two matrix \(G=(g_{ij})\) of first-order heights, define the ring-product determinant and sesquilinear determinant respectively as
\[
 \det_{\rm ring}(G)=g_{11}g_{22}-g_{12}g_{21},\qquad
 \det_{\rm sesq}(G)=g_{11}\iota(g_{22})-g_{12}\iota(g_{21}).
\]
Therefore, **without any BSD or CM hypothesis**,
\[
 \boxed{\det_{\rm sesq}(G)=-\det_{\rm ring}(G).}\tag{2}
\]
The two determinants are not interchangeable. This exact sign is also explicitly identified in Miquel Calonge Fabregat (Nov. 6, 2026), arXiv:2611.09192, §7.1/§7.3. That author's analytic Katz-measure and derived Heegner theorems are **specific to CM elliptic curves** and are not applicable directly to the non-CM curve E=389a1.

## 2. Concrete rank-(2,1) theorem for E=389a1

Take \(E:y^2+y=x^3+x^2-2x\), \(P_1=(0,0)\), \(P_2=(1,0)\), and \(S=(1/4,-1/2+\sqrt{-11}/8)\in E(K)\). The points are independent and span a finite-index lattice in the rank-three group \(E(K)_{\rm free}\). Denote its actual index by the unknown positive integer \(J\); do not assume \(J=1\).

At a split ordinary p where the Mazur–Tate anticyclotomic height is defined, write
\[
 \ell_i=\log_{\mathfrak p}(P_i),\quad \ell_S=\log_{\mathfrak p}(S),\quad
 a=h_{\rm ac}(P_1,S),\quad b=h_{\rm ac}(P_2,S),\quad
 \Delta_p=\ell_1b-\ell_2a.
\]
Galois signs give
\[
 H=\begin{pmatrix}0&0&a\\0&0&b\\a&b&0\end{pmatrix}.
\]
The geometric strict basis \(U=P_2-(\ell_2/\ell_1)P_1,\ V=S-(\ell_S/\ell_1)P_1\) and complement \(Y=P_1\) have a basis change of determinant 1. Their 2-by-2 height matrix has
\[
 G=\begin{pmatrix}
 0&b-a\ell_2/\ell_1\\
 b-a\ell_2/\ell_1&-2a\ell_S/\ell_1
 \end{pmatrix}.
\]
Thus the **ordinary-product enhanced factor**, already proved by the adjugate theorem in the prior note, is
\[
 \frac{\log_{\mathfrak p}(Y)^2\det_{\rm ring}G}{J^2}
 =-\frac{\Delta_p^2}{J^2}.
\]
Applying (2), its **sesquilinear** counterpart is
\[
 \boxed{
 \frac{\log_{\mathfrak p}(Y)^2\det_{\rm sesq}G}{J^2}
 =+\frac{\Delta_p^2}{J^2}
 =\left(\frac{\Delta_p}{J}\right)^2.
 }\tag{3}
\]
By the adjugate change-of-basis identity, the same statement is valid with an arbitrary strict basis and complement if the full change-of-basis index is included.

**Corollary:** the sesquilinearly normalised *geometric strict* enhanced regulator is a literal square (or zero) in \(\mathbf Q_p\), and whenever \(\Delta_p\ne0\) it has trivial square class even for \(p\equiv3\pmod4\). For these latter p the ordinary-product expression has square class \(-1\), which demonstrates why the sign distinction matters.

This is NOT a square-class theorem for the arithmetic leading coefficient of a p-adic L-function. No nonvanishing of \(\Delta_p\), no integral equality with the full Selmer determinant and no archimedean reciprocity have been inferred.

## 3. Exact symbolic independent check

An exact SymPy calculation of \(G\) gave
\`\`\`
detB 1
ordinary normalized: -(a*l2-b*l1)**2
sesquilinear normalized: (a*l2-b*l1)**2
SIGNED_SESQUILINEAR_DELTA_SQUARE_PASS
\`\`\`
No value of any particular local prime, height, Sha-group or BSD quotient enters this proof.

## 4. Limits of a new 2026 CM theorem

Calonge Fabregat's arXiv:2611.09192 Theorem 5.9 does prove a *derived Heegner* identity in the CM setting, but **Hypothesis 5.1(H5)** requires a nonzero second p-adic L-function coefficient. Lemma 5.2 then obtains finiteness of the p-primary Sha in that setting using **Rubin's CM main conjecture**; its Theorem 7.4 additionally assumes a nonzero height-null logarithm. None of these CM-specific inputs can be imported without proof to non-CM E=389a1.

It follows that the signed geometric identity (3) **closes the precise sign normalisation**, but **does not** close any of:
- true derived Euler/Heegner first-order nonvanishing;
- full Selmer rank or uniform p-primary Sha finiteness;
- the independent exact complex identity \(L''(E,1)/2=\Omega_E\,{\rm Reg}(E)\#\Sha(E/\mathbf Q)\).

## Sources
- Calonge Fabregat (2026), §§5.1 and 7.1–7.3: https://arxiv.org/abs/2611.09192
- Agboola–Castella (2021), https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.1174/
- Previous exact unsesquilinear adjugate formula: [enhanced strict regulator](bsd389_2026_12_04_ENHANCED_STRICT_REGULATOR_ADJUGATE_EXACT_SQUARE_AND_SHA_COUNTERMODEL.md)

**VERDICT:** SESQUILINEAR_SIGN_PASS; GEOMETRIC_ENHANCED_SQUARE_CLASS_PASS; TRUE_DERIVED_NONVANISHING_OPEN; UNIFORM_SHA_FINITE_OPEN; COMPLEX_BSD_EXACT_OPEN.
