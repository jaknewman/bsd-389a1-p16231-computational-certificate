# BSD 389a1 — canonical cuspidal pairing and the exact cutoff obstruction

> **Update 2026-12-06.** The exact analytic identity for a *canonical cusp-corrected Hecke regularization* is now proved in paper/bsd389_2026_12_06_CANONICAL_RANKIN_HECKE_REGULARIZATION.md. The earlier finite exponential cutoff \(e^{-n/X_0}\) with fitted nuisance terms is still not proved equivalent to that canonical finite part. The arithmetic higher Gross–Zagier determinant comparison remains open. Sections below concerning the old cutoff obstruction remain valid for that particular cutoff; the old statement that the analytic Rankin/Hecke projection itself is still open is superseded.

**Date:** 2026-12-06  
**Scope:** the archimedean third-order kernel for \(E=389a1\) and \(K=\mathbb Q(\sqrt{-11})\). This is an audit and correction of the earlier draft of this note. It does **not** claim that Monroe's coefficientwise regularization, or Conjecture 17.4(a), has been proved.

## 1. The source's actual status

Monroe v15, §16.2, applies the coefficientwise smoothing \(e^{-n/X_0}\) to the divergent archimedean \(n\)-sum, with \(X=200000\) and \(X_0=X/10,X/20\). It then fits and removes nuisance terms of Eisenstein type jointly with the modular-symbol projection. Section 16.4 reports a finite-cutoff numerical comparison. Section 19.5 states that the remaining proof of Conjecture 17.4(a) is the exact analytic regularization, not a limit checked numerically.

Therefore:
- the ratio \(0.999\pm0.007\) is numerical evidence, not an exact identity;
- the two finite values \(X_0=X/10,X/20\) are stability checks, not a proof of an \(X_0\to\infty\) limit;
- the fitted nuisance terms have not, in the manuscript, been proved to be the complete exact polar part of the cutoff;
- a cusp-first regularization is a valid canonical alternative, but its equality with the particular coefficientwise procedure is an additional theorem.

This distinction is essential. The earlier version of this note overstated the status by identifying a canonical cusp pairing with the coefficientwise regularization and by asserting an unfolded product formula without deriving it from the exact normalization in §11.2. Those claims are withdrawn here.

## 2. What is already canonical

Let \(F_\varepsilon(z)\) denote the full weight-two automorphic family built from the theta series \(\Theta_K\) and the weight-one Eisenstein family \(E_\chi(z,\varepsilon)\), with the exact normalizations of Monroe v15, §§11.2 and 16. For the normalized newform \(f=f_{389a1}\), define
\[
\mathcal R_f(\varepsilon)
=
\int_{\Gamma_0(4279)\backslash\mathbb H}
F_\varepsilon(z)\,\overline{f(z)}\,y^2\,\frac{dx\,dy}{y^2},
\]
with the Petersson measure and oldform embedding fixed as in the source.

This integral is well-defined wherever \(F_\varepsilon\) has moderate growth: \(f\) decays exponentially at every cusp. If \(\eta_R\) is a smooth automorphic cutoff equal to one on the compact core and zero sufficiently far out in each cusp, then
\[
\mathcal R_{f,R}(\varepsilon)
=
\langle \eta_R F_\varepsilon,f\rangle
\longrightarrow
\mathcal R_f(\varepsilon)
\]
locally uniformly in \(\varepsilon\), together with its first three derivatives. Indeed, the omitted cusp tails are bounded by a polynomial in the cusp height times the exponential decay of \(f\).

Thus there is a canonical, modularly invariant cusp-first value. It is independent of the smooth cusp-cutoff profile. This fact alone does **not** identify it with the coefficientwise \(e^{-n/X_0}\) procedure: the latter is imposed at one Fourier cusp and is not automorphic for finite \(X_0\).

## 3. Exact spectral separation available at level 389

The minimal model is
\[
E:\quad y^2+y=x^3+x^2-2x.
\]
Over \(\mathbb F_2\), both \(x=0\) and \(x=1\) give two affine points, and there is the point at infinity. Hence
\[
\#E(\mathbb F_2)=5,\qquad
a_2(E)=2+1-5=-2.
\]
The weight-two Eisenstein eigensystem at prime level \(389\) has
\[
T_2\text{-eigenvalue }1+2=3.
\]
There is therefore an exact spectral gap
\[
a_2(f)-3=-5.
\]

On formal weight-two coefficient sequences \(a=(a_m)_{m\ge1}\), use
\[
(T_2a)_m=a_{2m}+2\,\mathbf 1_{2\mid m}\,a_{m/2}.
\]
The first-order divergence stated in Monroe v15, §16.2,
\[
-\frac{11}{389}\,\sigma_1(m)\log X,
\]
is an exact Eisenstein eigenvector: \(T_2\sigma_1=3\sigma_1\). It is annihilated by \(T_2-3\), while \(T_2-3\) acts on \(f\) by \(-5\).

More generally, consider the formal Eisenstein coefficient family
\[
A_m(u)=\sum_{d\mid m}d^{\,1-u}(m/d)^u.
\]
For \(m=2^r m_0\) with \(m_0\) odd, the divisor sum is multiplicative in \(m\), and its local factor is
\[
A_{2^r}(u)=\sum_{a=0}^{r}2^{a(1-u)}2^{(r-a)u}.
\]
This geometric sum satisfies
\[
A_{2^{r+1}}(u)+2A_{2^{r-1}}(u)
=\bigl(2^u+2^{1-u}\bigr)A_{2^r}(u)
\quad(r\ge1),
\]
with the same relation at \(r=0\) interpreted by \(A_2(u)=2^u+2^{1-u}\). Multiplicativity then gives the formal Hecke relation
\[
T_2 A(u)=\bigl(2^u+2^{1-u}\bigr)A(u).
\]
Differentiating \(j\) times at \(u=0\) shows
\[
(T_2-3)^{j+1}A^{(j)}(0)=0.
\]
In particular, the fourth power kills all jets of this one-parameter Eisenstein family through order three. The \(j\)-th derivative has coefficients
\[
A_m^{(j)}(0)
=
\sum_{d\mid m}d\bigl(\log(m/d)-\log d\bigr)^j.
\]

### 3.1 The full mixed divisor-log family is a two-parameter Eisenstein jet

The one-parameter family above captures only one logarithmic direction. The complete mixed divisor-log basis is generated by the two-parameter formal coefficient family
\[
\mathcal E_m(k,s)
=
\sum_{d\mid m}d^{\,k-1-s}(m/d)^s.
\]
At \((k,s)=(2,0)\), this is \(\sigma_1(m)\), and
\[
\left.
\partial_k^a\partial_s^b\mathcal E_m(k,s)
\right|_{(2,0)}
=
\sum_{d\mid m}d(\log d)^a
\bigl(\log(m/d)-\log d\bigr)^b.
\]
Since \(\log(m/d)=(\log(m/d)-\log d)+\log d\), these jets span every mixed divisor-log sum
\[
\sum_{d\mid m}d(\log d)^a(\log(m/d))^b
\]
of total order at most three.

The correct Hecke relation is itself parameter-dependent. Define the weight-\(k\) coefficient operator
\[
(T_\ell^{(k)}a)_m
=
a_{\ell m}+\ell^{k-1}\mathbf1_{\ell\mid m}a_{m/\ell}.
\]
A direct local-factor calculation gives
\[
\boxed{\quad
T_\ell^{(k)}\mathcal E(k,s)
=
\bigl(\ell^s+\ell^{k-1-s}\bigr)\mathcal E(k,s)
\quad(\ell\nmid389).
\quad}
\]
Thus the mixed logarithmic nuisance terms are not ordinary generalized eigenvectors for the *frozen* weight-two Hecke operator. They are jets of an Eisenstein family for which the Hecke operator itself varies with \(k\). Differentiating the displayed identity produces the exact triangular relations, including the local boundary terms in §3.

This is the appropriate finite-dimensional nuisance module:
\[
\mathcal J_{\mathrm{Eis}}^{(3)}
=
\operatorname{span}
\left\{
\left.\partial_k^a\partial_s^b\mathcal E(k,s)\right|_{(2,0)}
:\ a+b\le3
\right\}.
\]
It has at most ten generators. The fixed operator \(P_{f,3}\) from §3 is useful for the one-parameter slice, but it is not the correct annihilator for the full mixed jet module. The weight-derivative terms of \(T_\ell^{(k)}\) must be retained.

Let \(e_f\) be the primitive idempotent of the exact Hecke algebra on the \(+\)-modular-symbol space of level \(389\), acting as identity on the \(f\)-eigensystem and zero on the other cuspidal eigensystems. Such an idempotent exists by semisimplicity and multiplicity one. The operator
\[
\boxed{\quad
P_{f,3}:=\frac1{625}\,e_f(T_2-3)^4
\quad}
\]
acts as identity on \(f\), since \((-5)^4=625\), and kills every other cuspidal eigensystem. It also kills every generalized Eisenstein vector known to lie in the \(T_2=3\) jet space of order at most three.

This gives an exact replacement for numerical least-squares removal **for the one-parameter jet subspace just described**. It does not automatically remove every mixed divisor-log nuisance term in Monroe's §16.2. In fact, for
\[
B_{1,0}(m)=\sum_{d\mid m}d\log d,
\]
a direct exact calculation gives
\[
\bigl((T_2-3)^4B_{1,0}\bigr)(1)=-22\log2\ne0.
\]
Thus the full mixed nuisance family is not automatically killed by this fourth-power operator. More precisely, for any prime \(\ell\nmid389\), write \(m=\ell^r u\) with \((u,\ell)=1\). Exact divisor splitting gives
\[
\begin{aligned}
(T_\ell-(1+\ell))B_{1,0}(m)
&=\ell^{r+1}\log\ell\,\sigma_1(u),\\
(T_\ell-(1+\ell))B_{0,1}(m)
&=\log\ell\,\sigma_1(u),
\end{aligned}
\]
where
\[
B_{1,0}(m)=\sum_{d\mid m}d\log d,\qquad
B_{0,1}(m)=\sum_{d\mid m}d\log(m/d).
\]
For the local factors \(S_r=\sum_{j=0}^r j\ell^j\) and \(C_r=\sum_{j=0}^r(r-j)\ell^j\), the two defects are exactly
\[
S_{r+1}+\ell S_{r-1}-(1+\ell)S_r=\ell^{r+1},\qquad
C_{r+1}+\ell C_{r-1}-(1+\ell)C_r=1.
\]
At \(r=0\), the same formulas hold with the absent lower-index term set to zero. The defect is therefore a prime-by-prime boundary term depending on \(v_\ell(m)\); repeated applications generate further boundary-supported sequences. This explains why the simple generalized-eigenvector argument does not close the mixed family. The Hecke-jet separator is a genuine partial reduction, not yet a complete cutoff projector.

## 4. The precise theorem now isolated

Write \(c_m(X,\varepsilon)\) for the complete coefficient obtained by applying the termwise holomorphic-projection integral to the full pair contribution, including
\[
r(11m+389n)\,
\sigma(n,\varepsilon)\,
W_\infty\!\left(\frac{389n}{11m},\varepsilon\right)
e^{-n/X}.
\]
The theta coefficient \(r(11m+389n)\) must remain present; the local Dirichlet series \(\sum_n\sigma(n,\varepsilon)n^{-z}\) alone is not the complete pair coefficient.

The exact cutoff comparison would follow from the following statement, through derivative order three:
\[
\tag{H}
c(X,\varepsilon)
=
c^{\mathrm{can}}(\varepsilon)
+
\sum_{\nu}b_\nu(X,\varepsilon)\,E_\nu
+
R_X(\varepsilon),
\]
where:
1. every \(E_\nu\) lies in the two-parameter Eisenstein jet module \(\mathcal J_{\mathrm{Eis}}^{(3)}\) above, or in the explicitly computed local cusp-constant modules attached to the four cusps of \(\Gamma_0(4279)\);
2. the scalar coefficients \(b_\nu(X,\varepsilon)\) are the exact Mellin/scattering residues of those cusp constant terms, not fitted parameters;
3. the remainder tends to zero after the exact cuspidal projection, uniformly in the full Hecke index \(m\), not merely for a fixed finite range \(m\le M\).

The exact cutoff comparison must be established **coefficient by coefficient**, as Monroe v15, §16.4, explicitly warns that the projected finite, mixed, and archimedean pieces are not individually modular and that any geometric statement must be made about the coefficients \(m\) themselves.

The required statement is therefore the following, through derivative order three. For every \(m\ge1\),
\[
\tag{H_m}
c_m(X,\varepsilon)
=
c_m^{\mathrm{reg}}(\varepsilon)
+
\sum_{\nu}b_{\nu,m}(X,\varepsilon)\,J_{\nu,m}
+
R_{m,X}(\varepsilon),
\]
where:
1. the complete theta factor \(r(11m+389n)\) is retained in the definition of \(c_m(X,\varepsilon)\);
2. the nuisance coefficient sequences \(J_{\nu,m}\) are the exact two-parameter Eisenstein jets \(\mathcal J_{\mathrm{Eis}}^{(3)}\), together with any additional explicitly computed local cusp-constant terms;
3. the scalar coefficients \(b_{\nu,m}(X,\varepsilon)\) are computed from the exact constant terms/scattering data at all four cusps of \(\Gamma_0(4279)\), not fitted;
4. the remainder tends to zero uniformly in \(m\) in a topology strong enough to preserve the weight-two modular relations.

If (H_m) is proved, then the coefficientwise finite part \(c_m^{\mathrm{reg}}(\varepsilon)\) is canonical. The resulting sequence must then be shown to satisfy the exact modular relations of the holomorphic projection; only after that step may one take its \(f_{389a1}\)-isotypic component. A finite linear functional annihilating the explicit nuisance module can be used as a final extraction tool, but it cannot replace (H_m).

The first-order part of (H_m) is known: its divergent term is \(-\frac{11}{389}\sigma_1(m)\log X\), an Eisenstein coefficient. The complete mixed divisor-log family is now identified algebraically with the two-parameter jet module \(\mathcal J_{\mathrm{Eis}}^{(3)}\). The exact local Hecke boundary formulas explain why a fixed-weight projector did not remove it. What remains is to compute the scalar polar coefficients from the four cusp constant terms, identify the additional \(X^rK(m)\log^i m\) terms in the same or an explicitly enlarged cusp-constant module, and prove the uniform coefficientwise remainder.
## 5. Why the old cusp-truncation argument does not prove (H)

The cusp-first pairing is an integral over the modular quotient and is controlled by exponential decay of \(f\). The coefficientwise cutoff is a non-automorphic Fourier truncation at one cusp. Standard adjointness of holomorphic projection applies to the full automorphic family, not automatically to the non-automorphic truncated family.

Consequently, dominated convergence for \(\langle F_\varepsilon,f\rangle\) does not by itself prove convergence of the modular-symbol projection of \(c_m(X,\varepsilon)\). The missing step is exactly the Hecke-jet/polar-part statement (H), or an equivalent exact comparison of the coefficient cutoff with the modular cusp truncation.

## 6. Status and next proof obligation

**Established here:**
- a canonical cusp-first pairing exists and is independent of modular cusp-cutoff profile;
- the first-order cutoff divergence is exactly Eisenstein and is annihilated by \(T_2-3\);
- the level-389 spectral gap is exactly \(a_2(f)=-2\) versus \(1+2=3\);
- the explicit operator \(P_{f,3}\) isolates \(f\) and kills third-order generalized Eisenstein jets.

**Now closed for the canonical regularization:**
- the exact Rankin normalization and central scalar are derived from GZ Proposition (1.2) and Monroe §11.2;
- the two traced cusp jets are corrected against GZ Proposition (6.8), and the degree-three cusp correction is uniquely solvable;
- the Hecke-trick holomorphic projection of the complete theta-weighted family gives the exact third-derivative f-component.

**Still open for the original numerical cutoff:**
- prove that the particular finite exponential cutoff (e^{-n/X_0}) and its fitted nuisance subtraction converge coefficientwise to the canonical Hecke finite part. This is not needed if the canonical regularization replaces the cutoff in the definition.

The exact cusp constants and the Hecke-trick projection are now recorded in the canonical Rankin/Hecke note. The only analytic task left, if one insists on retaining Monroe's numerical implementation unchanged, is the coefficientwise proof that its fitted cutoff converges to that canonical finite part.

The arithmetic BSD comparison remains separate; no global BSD or global finiteness of \(\Sha\) is claimed by this note.

## 7. The geometric endpoint is a higher Gross–Zagier identity, not a new period

Monroe v15, §9.3, explicitly rules out the two tempting shortcuts considered there: products of derived Heegner divisors have trivial Albanese image, and the standard higher-Chow regulator route naturally concerns a non-central value rather than the central leading term. The paper's conclusion is that no new archimedean metric enters: the real metric remains the Néron–Tate pairing on \(E(\mathbb Q)\). Its open geometric problem is to interpret the third derivative of the kernel in a way analogous to the higher Gross–Zagier formulas over function fields.

Even after the canonical analytic theorem is established, the final arithmetic comparison is not automatic. One must still prove that the geometrically regularized third-order kernel has the determinant-line realization dictated by the Néron–Tate regulator (with the already-fixed period, isogeny, torsion, and Tamagawa normalizations). This is the higher Gross–Zagier/determinant comparison; it is not supplied by the existence of the cusp-first integral or by the numerical projection.

The source itself identifies the determinant conjecture with the BSD leading-term formula in its rank-two setting. Therefore no global BSD or global finiteness of \(\Sha\) follows from the analytic regularization alone.

## References

- S. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, version 15, 3 December 2026, §§11.2, 16.1–16.4, 17–19.
- The local Mellin and trilogarithm identities are recorded in the accompanying archimedean Mellin note; they do not establish (H).
