# BSD 389a1 — A genuine integral Heegner determinant via Macias Castillo–Sano, and the exact cyclotomic/anticyclotomic height pencil over K=-11

**4 December 2026. Proven source-backed comparison and new curve-specific linear-algebra specialization.**
**DO NOT CLAIM** full Sha finiteness or classical rank-two BSD.

## 1. Context and precise source

Let
\[
E/\mathbf Q:y^2+y=x^3+x^2-2x,\quad
K=\mathbf Q(\sqrt{-11}).
\]
The independently established ranks are
\[
E(K)_{\mathbf Q}^{+}=\mathbf Q P_1\oplus\mathbf Q P_2,\qquad
E(K)_{\mathbf Q}^{-}=\mathbf Q S
\]
for \(P_1=(0,0)\), \(P_2=(1,0)\) and
\(S=(1/4,-1/2+\sqrt{-11}/8)\), so that
\(\sigma P_i=P_i\), \(\sigma S=-S\).
The full lattice index of the displayed points remains an uncomputed integer I and is NEVER set to 1.

**2026 theorem found and checked:** D. Macias Castillo and T. Sano, *On Selmer complexes, Stark systems and derived p-adic heights*, arXiv:2603.23978 (25 March 2026), Theorems **3.4, 3.9, 3.12, 4.2**, and Hypothesis **3.6**.
https://arxiv.org/abs/2603.23978

For p>=5 of good **ordinary** reduction, unramified in K, under Hypothesis 3.6
(i) residual G_K-image surjective,
(ii) E(K_v)[p]=0 for every v|N,
(iii) squarefree N,
(iv) p non-anomalous at every v|p,
Theorem 3.9 constructs a **canonical Lambda-basis**
\[
 {\mathfrak z}_{\infty}^{\rm Hg}\in
 \det_{\Lambda}^{-1}\widetilde R\Gamma_{\mathscr F}(K,\mathbb T),
 \qquad \Lambda=\mathbf Z_p[[\Gamma_{\rm ac}]],
\]
whose rational trivialization is the square of the norm-compatible big Heegner system \(y_\infty\otimes y_\infty\).
Theorem 3.4 gives the canonical determinant/Stark-system comparison and Theorem 3.12 determines finite-level Selmer Fitting ideals from the resulting canonical Stark system.

**Non-circular gain:** a primitive **integral determinant zeta class** in the anticyclotomic ordinary setting exists by a *published theorem*, even though \(y_0=0\) at the trivial character for our rank-three K. There is NO need to assume p-primary Sha finite to invoke the theorem, subject to all listed hypotheses.

**Critical distinction:** \({\mathfrak z}_{\infty}^{\rm Hg}\) is a Lambda-basis in a determinant line, not a proof that a derived Heegner point is nonzero at the anticipated first order. Its rational trivialization is only over \(Q(\Lambda)\); this trivialization **cannot automatically be specialized at the augmentation**, because the map may have zeros or poles there. Existence of a determinant basis by itself does not control the rank or p-power torsion in specialized Selmer cohomology. Theorem 4.2 compares *derived* Bertolini-Darmon and Nekovar heights, but does not prove a nonzero leading derived height for E/K.

Hypothesis audit for this curve: N=389 is squarefree; 389 splits in K (Heegner), and the residual image and multiplicative local p-torsion conditions are favorable outside finite exceptions. Ordinary, non-anomalous conditions are not known to hold for **all** sufficiently large p, and supersingular p are outside Theorem 3.9. Accordingly do not claim cofinite universal applicability.

## 2. A curve-specific theorem: the full height pencil has only two monomials

Fix a p for which the relevant cyclotomic and anticyclotomic canonical p-adic height pairings \(h_{\rm cyc}\) and \(h_{\rm ac}\) exist and are symmetric on \(E(K)\otimes\mathbf Q_p\), normalized by the corresponding Galois characters. Under the nontrivial \(\sigma\in \operatorname{Gal}(K/\mathbf Q)\), functoriality gives
\[
 h_{\rm cyc}(\sigma x,\sigma y)=h_{\rm cyc}(x,y),\qquad
 h_{\rm ac}(\sigma x,\sigma y)=-h_{\rm ac}(x,y).
\]
These properties follow since \(\sigma\) fixes the cyclotomic character direction but acts by \(-1\) on the anticyclotomic direction.

Define the (not asserted nonzero) p-adic coefficients
\[
 A=h_{\rm cyc}(P_1,P_1),\quad B=h_{\rm cyc}(P_1,P_2),\quad
 D=h_{\rm cyc}(P_2,P_2),\quad c=h_{\rm cyc}(S,S),
\]
\[
 a=h_{\rm ac}(P_1,S),\qquad b=h_{\rm ac}(P_2,S).
\]

By Galois signs:
\[
 H_{\rm cyc}=\begin{pmatrix}A&B&0\\B&D&0\\0&0&c\end{pmatrix},
 \qquad
 H_{\rm ac}=\begin{pmatrix}0&0&a\\0&0&b\\a&b&0\end{pmatrix}.
\]
Thus for independent formal variables u,v the full **two-variable p-adic height pencil** satisfies the **EXACT identity**
\[
\boxed{\det(uH_{\rm cyc}+vH_{\rm ac})
=u^3c(AD-B^2)
-u v^2(Da^2-2Bab+Ab^2).}\tag{1}
\]
Proof: expand the determinant of
\(\begin{psmallmatrix}uA&uB&va\\uB&uD&vb\\va&vb&uc\end{psmallmatrix}\);
no analytic assumptions or BSD input are used.

In particular,
\[
 \det H_{\rm ac}=0\quad\text{identically},\qquad
 \det H_{\rm cyc}=c(AD-B^2).
\]
The radical of the anticyclotomic height on the explicit 3-dimensional MW space has dimension at least one; if \((a,b)\neq(0,0)\), it is precisely the line spanned by \(bP_1-aP_2\). If \(a=b=0\), the entire MW space is radical.

The full Mordell–Weil lattice regulator normalization divides both determinants by \(I^2\); the existence and size of I are NOT assumed from the formula.

**Originality/scope:** Formula (1) is an elementary exact specialization of the known general Galois-parity principle to this concrete rank \(2+1\) curve. Its contents are fully proved; it is **not** a new general Gross–Zagier formula.

## 3. Why the first anticyclotomic Bockstein cannot close BSD here

For odd p, quadratic descent of the p-adic Selmer group over K gives Galois eigenspace dimensions
\[
 \dim_{\mathbf Q_p}{\rm Sel}(K,V_pE)^+=2+t_p,\qquad
 \dim_{\mathbf Q_p}{\rm Sel}(K,V_pE)^-=1,
\]
where \(t_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]\) and where the analytic-rank-one twist has finite Sha by Gross–Zagier–Kolyvagin. Thus the plus-minus dimensions are unequal **regardless of the unknown value of \(t_p\)**. Under the standard Bockstein/height compatibility hypotheses, the first anticyclotomic Bockstein height is forced to be degenerate even on the full rational Selmer group: it only pairs opposite eigenspaces.

This is why the relevant object is a *higher derived Bockstein/height*, precisely the type treated in Section 4 of Macias Castillo–Sano and by Bertolini–Darmon. The existence of the determinant basis from Theorem 3.9 does not establish nondegeneracy of that derived pairing.

**A warning on order-of-vanishing claims:** The order of an *anticyclotomic p-adic L-function* cannot be deduced from a naive 3x3 square-matrix toy complex unless one independently proves a perfect two-term minimal presentation, derived base-change and identification of the first Bockstein. Greenberg local conditions change the relevant Euler characteristic; do not identify an abstract \(T\)-adic determinant order with the analytic rank 3 without proof.

## 4. The actually promising next bridge

The purely anticyclotomic height determinant is structurally zero. The cyclotomic determinant, by contrast, factors:
\[
 \det H_{\rm cyc}
 = \det H_{\rm cyc}|_{\langle P_1,P_2\rangle}
     \;h_{\rm cyc}(S,S).
\]
The mixed coefficient \( - (Da^2-2Bab+Ab^2) \) of \(uv^2\) is a second, *derived* candidate that need not vanish by parity. Neither its nonvanishing nor its relation to the exact complex leading coefficient is proved here.

The logically sound research program is now to compare the **published integral Heegner determinant** and its **higher Bockstein** to this explicit mixed height polynomial, then seek a separate, *archimedean* reciprocity and an all-prime rational normalization. This would require new theorem-level work. It does not follow from determinant-line formalism alone.

**VERDICT:** Integral Heegner determinant generator at admissible ordinary p — THEOREM UNDER EXPLICIT PUBLISHED HYPOTHESES. Exact 2-variable MW height pencil and AC degeneracy — PROVED. Derived nonvanishing, all-prime control, finiteness of Sha(E/Q), exact complex BSD equality — OPEN.

### References
- Macias Castillo–Sano 2026: https://arxiv.org/abs/2603.23978
- Bertolini–Darmon, *Derived p-adic heights* (1995), on the parity-forced AC degeneracy and derived regulators.
- Prior K=-11 exact MW lattice and Sha odd-primary descent:
  [bsd389_2026_12_04_Kminus11_EXPLICIT_RANK3_BASECHANGE_and_HIGHER_GROSS_ZAGIER_BOUNDARY.md](bsd389_2026_12_04_Kminus11_EXPLICIT_RANK3_BASECHANGE_and_HIGHER_GROSS_ZAGIER_BOUNDARY.md)
- Previous global exact real analytic interval:
  [bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md)
