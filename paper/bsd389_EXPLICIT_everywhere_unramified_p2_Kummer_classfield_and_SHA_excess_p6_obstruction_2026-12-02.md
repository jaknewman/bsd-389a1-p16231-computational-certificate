# BSD 389a1 — explicit everywhere-unramified degree-p² Kummer extensions and a p^6 class-number obstruction to Sha[p]

**2 December 2026. A constructive global class-field corollary of the rank-two Mordell–Weil lattice, Sah's lemma and Néron local conditions.** Applies to ALL good, non-anomalous primes with residual GL2 surjectivity, ORDINARY OR SUPERSINGULAR. It is not a proof of global Sha finiteness or exact complex BSD and makes NO unproved class-number upper-bound claim. The underlying class group/Selmer philosophy is already in Prasad–Shekhar and Dainobu; the contribution here is a uniform, explicit 389a1-specific field construction plus an excess-classfield criterion.

## 1. The input curve and p-adic local kernel

Let E/Q: y²+y=x³+x²−2x, with the exact saturated rank-two Mordell–Weil basis
\[
 P_1=(0,0),\qquad P_2=(1,0),\qquad E(\mathbb Q)_{\rm tors}=0.
\]
Let p>=5, p!=389 be a prime satisfying
\[
 \rho_{E,p}(G_\mathbb Q)=GL_2(\mathbb F_p),
 \qquad p\nmid N_p:=\#E(\mathbb F_p).
\]
The condition p∤N_p is the standard sufficient NON-ANOMALOUS hypothesis; supersingular primes p>=5 automatically satisfy it since then a_p=0 and N_p=p+1.

The exact reduction sequence at good p gives E(Q_p)/p E(Q_p)≅Fp (one-dimensional); the pro-p formal group has rank 1 and E(Fp) has order N_p prime to p. Thus the natural rational-point Kummer map
\[
 \lambda_p:\ E(\mathbb Q)/pE(\mathbb Q)\cong\mathbb F_p^2
 \longrightarrow E(\mathbb Q_p)/pE(\mathbb Q_p)\cong\mathbb F_p
\]
has a nonzero kernel
\[
 \boxed{W_p:=\ker\lambda_p,\quad w_p:=\dim_{\mathbb F_p}W_p\in\{1,2\}.}\tag{1}
\]
This construction is independent of Sha and all Selmer computations.

## 2. EXPLICIT FINITE RECIPE using the exact rational group law modulo p²

Fix the usual formal group parameter t=-x/y near the identity on the minimal Weierstrass model and the corresponding formal logarithm log_E(t)=t+O(t²).
For each i, since [N_p]P_i reduces to O mod p, its t-coordinate lies in pZ_p. Define
\[
 \boxed{
 \lambda_i=
 (N_p\bmod p)^{-1}
 \left(\frac{t([N_p]P_i)}p\bmod p\right)\in\mathbb F_p.
 }\tag{2}
\]
The expression t/p mod p is determined by the group law and rational arithmetic **mod p²**, since t∈pZ_p, log_E(t)/p≡t/p mod p. Formula (2) is the local Kummer coordinate of P_i in E(Qp)/p, up to a common invertible choice of basis.

If (lambda_1,lambda_2) ≠ (0,0), choose the explicit nonzero class
\[
 \boxed{P_p=\lambda_2 P_1-\lambda_1P_2\ \bmod pE(\mathbb Q).}\tag{3}
\]
If both lambda_i vanish, choose P_p=P1. In either case
\[
 \boxed{
 P_p\notin pE(\mathbb Q),\qquad P_p\in pE(\mathbb Q_p).
 }\tag{4}
\]
Represent lambda_i by any integers in 0..p−1 to make the Q-rational point P_p literal. This is a finite, algorithmic construction. No fixed modulus or fixed P works uniformly: the coefficient pair can change with p, correctly mirroring the need for p-varying arithmetic objects.

## 3. THEOREM: nontrivial p² extension of the *full p-division field*, unramified EVERYWHERE

Let V=E[p]≅Fp², F=Q(E[p]) and G=GL2(Fp). Choose R_p∈E(Qbar) satisfying pR_p=P_p and define L_p=F(R_p).

**Theorem 3.1.**
\[
 \boxed{
 \operatorname{Gal}(L_p/F)\cong V,\quad
 [L_p:F]=p^2,\quad L_p/F\text{ is everywhere unramified}.
 }\tag{5}
\]
Moreover L_p/Q is Galois and the conjugation action on Gal(L_p/F) is the natural standard G-action on V.

**Proof.**
(i) The class of P_p is nonzero in E(Q)/p. The global Kummer map E(Q)/p→H¹(Q,V) is injective.
(ii) By the central scalar s=2I∈G, the Sah lemma gives H¹(G,V)=0. Inflation–restriction therefore shows the Kummer class remains nonzero upon restriction to G_F.
(iii) Under G_F the action on V is trivial, hence the restricted class is a homomorphism G_F→V. Its image is a nonzero G-stable Fp-subspace of V. Since the standard GL2(Fp)-module V is irreducible, the image is ALL V, proving the degree.
(iv) At primes l≠p, the local class is trivial on inertia: at good l, multiplication by p is surjective on E(Q_l^{ur}); at the single bad l=389, E has split multiplicative type I_1, component number c_389=1, and p∤c_389. The connected reduction over the algebraic closure of F_l is p-divisible and the formal pro-l group is p-divisible. Thus local Kummer classes vanish over the maximal unramified extension at all l≠p.
(v) At p, by (4) there exists S_p∈E(Qp) with pS_p=P_p. The p-division point R_p differs locally from S_p by a p-torsion point, already defined over F. Thus L_p/F is in fact locally trivial at every prime above p (hence unramified). No other finite ramification is possible. F contains μ_p by the Weil pairing and is totally imaginary, so no real-place condition remains. QED.

By global Artin reciprocity the ordinary class group Cl(F) surjects Gal(L_p/F)≅E[p]. Therefore
\[
 \boxed{
 E[p]\ \text{is a nonzero G-quotient of } \operatorname{Cl}(F)/p,\qquad
 p^2\mid h(F).
 }\tag{6}
\]
This is a **constructive** version of the established Prasad–Shekhar/Dainobu rank-two class-group phenomenon. It is an actual arithmetic global extension, not the mere statement that some group has a quotient.

## 4. COMPLETE MW-local-kernel degree p^(2w_p)

Apply Theorem 3.1 to a basis of W_p (whose dimension w_p may be 1 or 2), and take the compositum of the resulting p-division fields. The same full-Galois-image proof for several independent Kummer classes, using H¹(G,V)=0 and End_G(V)=Fp, shows
\[
 \boxed{
 \operatorname{Gal}(L_p^{\rm MW}/F)\cong V^{\,w_p},\qquad
 [L_p^{\rm MW}:F]=p^{2w_p},
 }\tag{7}
\]
and the whole extension is unramified everywhere. Its Galois module quotient of the ordinary class group is canonically determined by W_p up to choice of basis.

**Dichotomy.**
- If lambda_p on E(Q)/p is nonzero, then w_p=1 and this construction gives an unramified p² extension.
- If BOTH rational generators are p-divisible over Qp, then w_p=2 and it gives an unramified p⁴ extension.

In either case, \(v_p h(F)\ge2w_p\), without assuming Sha finite.

## 5. CANONICAL residual class-group obstruction accommodating Sha[p]

Let S=Sel_p(E/Q), T=E(Q)/p≅Fp², \(W=W_p=\ker(T→E(Qp)/p)\) and let
\[
 U=\ker\bigl(S\xrightarrow{\mathrm{loc}_p}
 E(\mathbb Q_p)/pE(\mathbb Q_p)\bigr).
\]
The image of U in H¹(F,V) is unramified at EVERY finite place, so (Sah+class field theory) gives an injection
\[
  \iota:U\hookrightarrow
   D_p:=\mathrm{Hom}_{\mathbb F_p[G]}(\mathrm{Cl}(F)/p,V).
\]
The restriction of iota to W embeds the exactly constructed Kummer classfield line (or plane) \(K_p^{\rm MW}=\iota(W)\subset D_p\).

A direct snake-lemma argument applied to 0→T→S→Sha[p]→0 gives a CANONICAL exact sequence:
\[
\boxed{
 0\to W\to U\to\Sha(E/\mathbb Q)[p]
 \longrightarrow \frac{\mathrm{loc}_p(S)}{\mathrm{loc}_p(T)}
 \to0.
}\tag{8}
\]
Here loc_p(S) and loc_p(T) are subspaces of the 1-dimensional local Kummer target, not of unrestricted H¹(Qp,V).

If the local image of the RATIONAL POINTS is nonzero, i.e. lambda_p is surjective and w_p=1, the last cokernel vanishes, and (8) yields the particularly sharp independent obstruction:
\[
 \boxed{
   \Sha(E/\mathbb Q)[p]
   \ \hookrightarrow\
   D_p/K_p^{\rm MW}
   =
   \frac{\mathrm{Hom}_G(\mathrm{Cl}(F)/p,V)}
        {\mathrm{span}_{\mathbb F_p}(\text{explicit unramified Kummer field }L_p)}.
 }\tag{9}
\]
This injection is CANONICAL for the chosen p and MW lattice, without assuming Sha finite. Thus nonzero Sha[p] must create additional unramified G-characters BESIDES the explicitly constructed one.

If lambda_p is zero, w_p=2, the last term of (8) has dimension <=1, so at least dim Sha[p]−1 independent extra class-group characters would be needed. The elementary always-valid bound
\(\dim\Sha[p]\le c_p-1\), where \(c_p=\dim D_p\), follows from dim U≥dim S−1, regardless of w_p.

## 6. NEW universal p^6 class-number obstruction to any nontrivial Sha[p]

By the unconditional p-parity theorem for E rank 2 and the alternating Cassels–Tate pairing (valid without Sha finiteness), the Fp-dimension of Sha(E/Q)[p] is EVEN. If it is nonzero, it is at least TWO.

Since dim U≥dim S−1, one has
\[
  \dim_{\mathbb F_p}D_p\ge\dim U
  \ge 1+\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p]
  \ge3.
\]
The standard G-representation V is simple with End_G(V)=Fp. Consequently three linearly independent G-equivariant maps Cl(F)/p→V jointly induce a SURJECTION
\[
   \mathrm{Cl}(F)/p\twoheadrightarrow V^3.
\]
(This is a standard semisimple-*quotient* argument: the image in V³ is a G-submodule of a semisimple G-module; any proper image lies in the kernel of a nonzero G-linear map V³→V, contradicting independence.)

Therefore the following is a PROVED necessary arithmetic consequence of Sha[p]≠0:
\[
\boxed{
 \Sha(E/\mathbb Q)[p]\ne0
 \quad\Longrightarrow\quad
 \mathrm{Cl}(\mathbb Q(E[p]))/p\twoheadrightarrow E[p]^3
 \quad\Longrightarrow\quad
 \boxed{p^6\mid h(\mathbb Q(E[p])).}
}\tag{10}
\]

In contrapositive:
\[
\boxed{
 p^6\nmid h\bigl(\mathbb Q(E[p])\bigr)
 \quad\Longrightarrow\quad \Sha(E/\mathbb Q)[p^\infty]=0.
}\tag{11}
\]

This is an independently expressible NUMERICAL class-number criterion, strictly weaker than computing the exact G-isotypic multiplicity but still difficult to establish uniformly because the p-division fields have growing degree and class numbers.

More generally if d=dim_Fp Sha[p]=2s, then the class group has a quotient \(E[p]^{1+2s}\) and
\[
 v_p h(F)\ge2+4s=2+2d.
\]
This statement is **not** an estimate of \(\#\Sha[p^\infty]\) from p-adic valuations of h(F); it controls only the mod-p dimension d and needs the hypothesis that Sha[p] is nonzero.

## 7. Genuine remaining global arithmetic and archimedean gaps

The theorem CONSTRUCTS an explicit nontrivial unramified classfield L_p for every large good non-anomalous p. It does NOT prove that the *extra class-group quotient* beyond the known rank-two rational point contribution is absent, nor that p^6 fails to divide h(F) for all sufficiently large p.

Indeed, showing nonexistence of such extra unramified V-quotients uniformly would be a substantial NEW class-number theorem for non-CM division fields, at least as hard as the missing prime-uniform Sha problem in our present route. No such theorem has been established here.

Even a proof that all sufficiently large p satisfy (11), together with finite exceptional p-control, would only settle Sha finiteness. The EXACT complex BSD comparison
L''(E,1)/2 = Omega_E Reg(E) #Sha(E/Q)
would remain a separate motivic/archimedean theorem.

**No full BSD result is claimed.** The new result closes a *constructive classfield-existence* subproblem and gives a sharp explicit obstruction to any hypothetical Sha[p] nonzero, while identifying the missing **upper** class-number bound.

## Sources and relation to project records

- Prasad–Shekhar, *Relating Tate-Shafarevich group of an elliptic curve with class group*, Pacific J. Math. 312 (2021), 203–219: https://arxiv.org/abs/1912.12928.
- Dainobu, *Ideal class groups of division fields of elliptic curves and everywhere unramified rational points*, J. Number Theory (2024): https://www.sciencedirect.com/science/article/pii/S0022314X24001434 .
- Prior [sharp independent ordinary class-group criterion for 389a1](bsd389_SHARP_unramified_division_field_classgroup_SHA_parity_vanishing_2026-12-02.md).
- Prior [true Kummer–Chebotarev two Kurihara primes](bsd389_UNIFORM_KUMMER_CHEBOTAREV_TWO_KURIHARA_PRIMES_EXACT_SHA_KERNEL_2026-12-02.md).
- Unconditional Dokchitser–Dokchitser p-parity and Cassels–Tate alternating pairing on odd-primary Sha.
- Formal group parameter, local reduction and global Kummer sequence: Silverman, *The Arithmetic of Elliptic Curves*.
