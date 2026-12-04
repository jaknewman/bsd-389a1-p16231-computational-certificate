# BSD 389a1 — Exact rank-two *geometric strict* anticyclotomic regulator from an exterior pairing

**4 December 2026. A new exact algebraic comparison and a sharpened research target.** The theorem concerns the two-dimensional **Mordell–Weil** subspace inside strict Selmer, not automatically the full strict Selmer (whose dimension may be larger when Sha has a divisible part). This note does **not** prove Sha-finiteness, p-adic derived-height nonvanishing, or complex BSD.

## 1. The source-checked higher-rank p-adic regulator is rank TWO, not the rank-three determinant

Adebisi Agboola–Francesc Castella, *On anticyclotomic variants of the p-adic Birch and Swinnerton-Dyer conjecture*, Journal de théorie des nombres de Bordeaux **33** (2021), 629–658, DOI 10.5802/jtnb.1174, Conjecture 1.1 (printed page 631), formulate the leading coefficient via the determinant of Mazur–Tate anticyclotomic heights on the **strict Selmer**, which has expected rank r-1=2 for our r=3 base-change case. Crucially, that conjecture **assumes #Sha(E/K) finite**. The paper proves one vanishing-order inequality and leading coefficient up to p-adic units under its additional hypotheses, **not** the exact complex BSD coefficient.

Reference: https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.1174/ (Conjecture 1.1 and main theorems).

The rank-three *full* anticyclotomic height determinant in the previous note vanishes identically, but that is **not the strict regulator** in Agboola–Castella. The following exact computation fixes this possible conceptual confusion.

## 2. A curve-specific theorem independent of Sha finiteness

Let \(E:y^2+y=x^3+x^2-2x\), \(K=\mathbf Q(\sqrt{-11})\), \(P_1=(0,0)\), \(P_2=(1,0)\), and \(S=(1/4,-1/2+\sqrt{-11}/8)\). The last point is anti-invariant under complex conjugation and is non-torsion, and the rank decomposition is
\[
W=E(K)\otimes_{\mathbf Z}\mathbf Q_p
 = W^+\oplus W^-,
\qquad W^+=\mathbf Q_pP_1\oplus\mathbf Q_pP_2,\quad W^-=\mathbf Q_pS.
\]

Fix a prime p≥5 **split in K** and a chosen place \(\mathfrak p\mid p\), where the anticyclotomic Mazur–Tate height pairing \(h_{\rm ac}:W\times W\to\mathbf Q_p\) exists. Its Galois character is anti-invariant, and the pairing is symmetric:
\[
h_{\rm ac}(P_i,P_j)=0,\qquad h_{\rm ac}(S,S)=0,\qquad
a=h_{\rm ac}(P_1,S),\ b=h_{\rm ac}(P_2,S).
\]
Write the actual local elliptic logarithms (any fixed nonzero common scaling)
\[
 \lambda(P_1)=\ell_1,\quad\lambda(P_2)=\ell_2,\quad
 \lambda(S)=\ell_S
\]
on \(E(K_{\mathfrak p})\), identified with \(E(\mathbf Q_p)\). The scalar \(\ell_1\ne0\) because P1 is non-torsion (the kernel of the elliptic p-adic logarithm on E(Qp) is torsion).

Define the **geometric strict space**
\[
W_{\rm str}^{\rm MW}:=\ker(\lambda:W\to\mathbf Q_p),
\]
of dimension exactly 2, regardless of \(\Sha\). A basis is
\[
U=P_2-\frac{\ell_2}{\ell_1}P_1,\quad
V=S-\frac{\ell_S}{\ell_1}P_1.
\]
Every coefficient is defined over \(\mathbf Q_p\). Neither vector is asserted to be in the *integral* \(\mathbf Z_p\)-strict lattice without adjustment of denominators; the present theorem is rational.

### Theorem — exact square and exterior-product identity

\[
 \boxed{
 \det\left(h_{\rm ac}|_{W_{\rm str}^{\rm MW}}\right)_{U,V}
 =-\left(b-\frac{\ell_2}{\ell_1}a\right)^2
 =-\frac{\Delta_p^2}{\ell_1^2},
 \qquad
 \Delta_p:=\ell_1 b-\ell_2 a .
 }
 \tag{1}
\]
Moreover, if \(\Theta_E=P_1\wedge P_2\) is the independent primitive global Mordell–Weil determinant and \(h_S(P)=h_{\rm ac}(P,S)\), then
\[
 \boxed{\Delta_p=(\lambda|_{W^+}\wedge h_S)(\Theta_E).} \tag{2}
\]
Thus
\[
 \boxed{
 h_{\rm ac}|_{W_{\rm str}^{\rm MW}}\ \text{nondegenerate}
 \quad\Longleftrightarrow\quad
 \Delta_p\ne0
 \quad\Longleftrightarrow\quad
 (\ell_1,\ell_2)\text{ and }(a,b)\text{ are linearly independent}.
 }\tag{3}
\]

**Proof.** The Galois sign rule gives the symmetric full-MW height matrix
\[
 H=\begin{pmatrix}0&0&a\\0&0&b\\a&b&0\end{pmatrix}.
\]
Relative to U and V the Gram matrix is exactly
\[
 G_{\rm str}=
 \begin{pmatrix}
  0 & b-\frac{\ell_2}{\ell_1}a\\
  b-\frac{\ell_2}{\ell_1}a & -2\frac{\ell_S}{\ell_1}a
 \end{pmatrix}.
\]
Its determinant is the negative of the square of the off-diagonal entry, proving (1). Equation (2) is the definition of the exterior product of the two linear forms, and (3) follows. No Euler system conjecture, Sha-finiteness, or BSD formula is used. QED.

**Canonical features.** The *zero/nonzero status* of \(\Delta_p\) is invariant under any unimodular change of the basis P1,P2 (the wedge determinant changes only by a unit sign), choice of sign of S, and common rescaling of \(\lambda\). Changing the explicit basis U,V scales its displayed Gram determinant by a square, as required for a determinant of a bilinear form. Full lattice indices (including the unknown index of \(P_1,P_2,S\) in E(K)) must be kept for any *integral* regulator formula.

## 3. What is really gained; what is not

The earlier *rank-three* determinant had a forced zero for anticyclotomic parity. Equation (1) shows the correct **geometric strict rank-two** determinant has no such forced zero. It gives one scalar target \(\Delta_p\) that is not formally implied by the nonzero local logarithm \(\ell_1\) or the separate existence of the pairing \(h_{\rm ac}\). It links the p-adic geometric pairing directly to the **already constructed global** rank-two MW determinant \(\Theta_E\).

Do **NOT** infer from \(\Delta_p\ne0\) that full compact strict Selmer has rank 2. If \(t_p=\mathrm{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]>0\), its strict rationalized Selmer can contain extra directions, and a nondegenerate pairing on the 2-dimensional geometric subspace does not rule those out.

Consequently, neither this nondegeneracy (even if independently proven for p) nor the Agboola–Castella first-term formula (which assumes Sha-finiteness) *alone* gives a proof of p-Sha finiteness.

For a valid inference to actual Sha, it remains necessary to prove, independently of Sha and for the **true** Stark/Kurihara Euler class, (a) the exact expected first augmentation order/degree and (b) its **integral comparison** to the full Selmer determinant, including extra Selmer directions. All-prime support and the **complex** leading term remain separate obligations.

## 4. Verification

The polynomial identity was independently checked with exact symbolic algebra (SymPy):
\[
 H=\begin{psmallmatrix}0&0&a\\0&0&b\\a&b&0\end{psmallmatrix},\quad
 U=(-\ell_2/\ell_1,1,0)^t,\quad
 V=(-\ell_S/\ell_1,0,1)^t.
\]
The output was
\[
\det([U,V]^tH[U,V])
=-\frac{(a\ell_2-b\ell_1)^2}{\ell_1^2}
\]
and its difference from the claimed expression was identically zero. This uses no numerical computation at individual primes.

**PROOF STATUS:** EXACT_MW_STRICT_EXTERIOR_SQUARE_IDENTITY_PASS; TRUE_DELTA_NONVANISHING_OPEN; GLOBAL_SHA_FINITE_OPEN; ARCHIMEDEAN_EXACT_BSD_OPEN.
