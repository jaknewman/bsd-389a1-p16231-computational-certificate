# BSD 389a1 — A canonical adjugate formula for the enhanced anticyclotomic regulator, and a sharp Sha non-implication

**2026-12-04.** New unconditional algebraic computation tailored to the rank (2,1) quadratic base change over \(K=\mathbf Q(\sqrt{-11})\). Exact symbolic verification. It does NOT prove nonvanishing, full Selmer corank, finiteness of Sha, or complex BSD.


> **2026-12-04 sign-convention supplement (PROVED):** Equations giving
> \(-\Delta_p^2/I^2\) in this note are **ordinary ring-product** determinants of two degree-one anticyclotomic heights, not the sesquilinear Iwasawa/Bockstein product. The involution \(\iota(T)=(1+T)^{-1}-1\equiv -T\bmod T^2\) flips the determinant sign, so the **sesquilinear** geometric enhanced factor is \(+\Delta_p^2/I^2\). This correction is essential for an *exact* leading-term comparison, but implies neither \(\Delta_p\ne0\) nor Sha finiteness. See [the independent proof and CM-applicability audit](bsd389_2026_12_04_SESQUILINEAR_SIGN_CORRECTION_STRICT_REGULATOR_SQUARE.md).

## 1. Input and correct reference scope

\(E/\mathbf Q:y^2+y=x^3+x^2-2x\), with \(P_1=(0,0)\), \(P_2=(1,0)\); \(K=\mathbf Q(\sqrt{-11})\), \(S=(1/4,-1/2+\sqrt{-11}/8)\), and \(\sigma(P_i)=P_i\), \(\sigma(S)=-S\). The three points are independent and generate a finite-index \(\mathbf Z\)-sublattice of \(E(K)/E(K)_{\rm tors}\); denote the index by \(I\) (unknown, and not assumed equal to 1).

At a prime p that splits in K, assume the ordinary anticyclotomic Mazur–Tate p-adic height \(h_{\rm ac}\) exists. Its Galois sign law and the local elliptic logarithm \(\lambda:E(K)\otimes\mathbf Q_p\to\mathbf Q_p\) at the chosen \(\mathfrak p\mid p\) give the full geometric Mordell–Weil matrices:
\[
H=\begin{pmatrix}0&0&a\\0&0&b\\a&b&0\end{pmatrix},
\quad \ell=(\ell_1,\ell_2,\ell_S),\quad
a=h_{\rm ac}(P_1,S),\ b=h_{\rm ac}(P_2,S).
\]
Here \(\ell_1=\lambda(P_1)\ne0\), since a rational non-torsion point cannot have zero elliptic logarithm in \(E(\mathbf Q_p)\).

**Important citation/hypothesis audit:** Agboola–Castella, *On anticyclotomic variants of the p-adic Birch and Swinnerton-Dyer conjecture*, Journal de théorie des nombres de Bordeaux 33 (2021), Conjecture 1.1, displayed in printed p. 631, involves the enhanced factor \(\log_\omega(y_{\mathfrak p})^2\,{\rm Reg}_{p}/t_M^2\), *but assumes finite Sha(E/K)*. Their Theorem 1.3, printed p. 632, ALSO assumes \(\#\Sha(E/K)[p^\infty]<\infty\). Neither result can be applied to prove that finiteness. What we prove below is the independent algebraic simplification of the geometric factor, not their conjecture.

Source: https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.1174/
For a different integral object, Macias Castillo–Sano, arXiv:2603.23978 (2026), Theorems 3.9/3.12, constructs a Heegner Stark determinant and relates its images to Selmer Fitting ideals under Hypothesis 3.6. It does NOT identify a specific low-degree Stark image as a unit.

## 2. THEOREM: a basis-free enhanced strict regulator equals one exterior square

Let \(\mathbf B\in{\rm GL}_3(\mathbf Q_p)\) be ANY change-of-basis matrix whose columns \(X_1,X_2,Y\) satisfy
\[
  \lambda(X_1)=\lambda(X_2)=0,\qquad \lambda(Y)=L\ne0.
\]
Let \(G=(h_{\rm ac}(X_i,X_j))_{1\le i,j\le2}\), the geometric strict 2-by-2 height matrix. Then
\[
\boxed{
  \frac{L^2\det G}{\det(\mathbf B)^2}
  =\ell\,{\rm adj}(H)\,\ell^{t}
  =-(\ell_1 b-\ell_2 a)^2
  =:-\Delta_p^2.
}\tag{1}
\]
This theorem is TRUE even though \(H\) is singular, and does not assume any nondegeneracy.

**Proof.** The adjugate identity
\[
 {\rm adj}(\mathbf B^tH\mathbf B)
 =\det(\mathbf B)^2\mathbf B^{-1}{\rm adj}(H)\mathbf B^{-t}
\]
is a polynomial identity, hence holds for singular H too. As \(\ell\mathbf B=(0,0,L)\), the lower-right cofactor of \(\mathbf B^tH\mathbf B\), which is precisely \(\det G\), yields
\[
 L^2\det G=\det(\mathbf B)^2\,\ell\,{\rm adj}(H)\,\ell^t.
\]
A direct computation gives
\[
 {\rm adj}(H)=\begin{pmatrix}-b^2&ab&0\\ab&-a^2&0\\0&0&0\end{pmatrix},
\quad
\ell\,{\rm adj}(H)\,\ell^t=-(\ell_1b-\ell_2a)^2.
\]
QED.

**Corollary (exact factor independent of the strict basis).** Let \(t_{\mathbf B}=\det(\mathbf B) I\) in the normalization of Agboola–Castella's rational Mordell–Weil basis. Then the purely GEOMETRIC enhanced factor satisfies
\[
 \boxed{
 \frac{\lambda(Y)^2\det G}{t_{\mathbf B}^{\,2}}
 =-\frac{\Delta_p^2}{I^2}.
 }\tag{2}
\]
Equation (2) is **pure algebra**, and is valid for rational bases \(X_1,X_2,Y\); invoking the actual arithmetic p-adic BSD formula and its integral Selmer basis additionally requires the hypotheses of that conjecture, including Sha finiteness. Do not equate (2) to an analytic p-adic \(L\)-derivative without an independent reciprocity theorem.

A particularly convenient basis is
\[
X_1=P_2-(\ell_2/\ell_1)P_1,\quad
X_2=S-(\ell_S/\ell_1)P_1,\quad Y=P_1,
\]
for which \(\det\mathbf B=1\) and
\[
G=\begin{pmatrix}
0&b-(\ell_2/\ell_1)a\\
b-(\ell_2/\ell_1)a&-2(\ell_S/\ell_1)a
\end{pmatrix}.
\]
Thus the formula may also be checked without any adjugate machinery.

**Exterior form:** with \(\Theta_E=P_1\wedge P_2\), \(h_S(P)=h_{\rm ac}(P,S)\), one has
\(\Delta_p=(\lambda|_{W^+}\wedge h_S)(\Theta_E)\).
The cross scalar is invariant up to the expected sign under change of saturated MW basis.

## 3. A formal no-go: \(\Delta_p\ne0\) does not imply Sha[p^\infty] is finite

This is a *formal Selmer-compatible* linear algebra model, not an actual elliptic curve with infinite Sha. Fix any odd prime p and define
\[
 V=V_{\rm MW}\oplus U,\quad
 V_{\rm MW}=\mathbf Q_p e_1\oplus\mathbf Q_p e_2\oplus\mathbf Q_p e_3,\quad
 U=\mathbf Q_p f_1\oplus\mathbf Q_p f_2.
\]
Give \(e_1,e_2,f_1,f_2\) plus Galois sign and \(e_3\) minus sign; set
\[
 \lambda(e_1)=1,\quad\lambda(e_2)=\lambda(e_3)=
 \lambda(f_1)=\lambda(f_2)=0.
\]
Let the anti-invariant symmetric height pair only \(e_2\) and \(e_3\):
\[
 h_{\rm ac}(e_2,e_3)=h_{\rm ac}(e_3,e_2)=1,
 \quad h_{\rm ac}(x,y)=0
 \text{ on all remaining basis pairs.}
\]
Then the MW coefficients are \(\ell_1=1,\ell_2=0,a=0,b=1\), hence \(\boxed{\Delta_p=1}\). The geometric strict plane spanned by \(e_2,e_3\) has height matrix \(\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\) and determinant \(-1\), i.e. *maximally nondegenerate*.

Nevertheless \(\dim V=5\), and \(\ker\lambda=\mathbf Q_p e_2\oplus\mathbf Q_p e_3\oplus U\) has dimension 4 and its full height pairing is degenerate on \(U\). The two extra plus directions model \(t_p=2\), an **even**, hence parity-compatible, positive p-divisible Sha corank. All elementary Galois-sign and height constraints coexist with \(\Delta_p\ne0\).

Thus even independently proving \(\Delta_p\ne0\) for every split ordinary p would **not by itself** rule out extra Selmer directions or establish any p-Sha finiteness. A theorem-level comparison with the **actual derived Euler/Stark class and its full Selmer complex** remains indispensable.

## 4. Research decision

Equation (2) is useful: it eliminates *all arbitrary geometric strict-basis and local-complement normalizations*, identifying an exact square that the p-adic leading term conjecture would involve. It is not a new unconditional comparison between analytic and arithmetic leading terms.

**Proof program that could genuinely break the deadlock:** construct an independently nonzero *true derived Euler-system class* in the correct low degree and show its image generates the **true** rank-three Stark Fitting ideal (or its rank-two Kurihara counterpart) without assuming its nonvanishing, a Selmer-rank bound, or Sha finiteness. Then separately give an independent archimedean reciprocity. A proof only for ordinary split p leaves supersingular and inert p untouched.

The exact interval \(0.9999230069151<\Xi_E<1.0000761857286\) supplies numerical evidence, not the missing rational-integral comparison. The integer-denominator test for D<=12988 is logically equivalent to \(\Xi_E=1\), as already audited.

**STATUS:** ENHANCED_STRICT_ADJUGATE_SQUARE_THEOREM_PROVED; FORMAL_EXTRA_SELmer_COUNTERMODEL_PROVED; TRUE_DERIVED_CLASS_LOW_DEGREE_UNIT_OPEN; GLOBAL_SHA_FINITE_OPEN; COMPLEX_BSD_EXACT_OPEN.
