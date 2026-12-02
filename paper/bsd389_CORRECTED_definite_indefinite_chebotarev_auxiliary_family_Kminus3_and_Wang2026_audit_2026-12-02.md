# BSD 389a1: coherent definite-to-indefinite level-raising families over K=Q(sqrt(-3)), and exact audit of a March 2026 rank-two BSD claim

**2026-12-02. Rigorous new prime-uniform Chebotarev/Ribet preflight theorem and an independent audit of incompatible hypotheses in an unreviewed rank-two preprint. This is NOT a proof of global Sha finiteness or strong BSD.**

## 1. Fixed field with the correct parity, independently proved analytic rank and no new Mordell–Weil points

Let E/Q be 389a1: y²+y=x³+x²−2x, conductor N=389, w(E)=+1 and proved analytic/algebraic rank 2.

Set K=Q(sqrt(-3)), with fundamental discriminant D=-3 and associated quadratic character chi=chi_{-3}. Since 389≡2 mod 3,
\[
  \chi(389)=-1,\qquad \chi(-1)=-1,\qquad
  w(E^D)=w(E)\chi(-389)=+1,
\]
and
\[
  \boxed{w(E/K)=w(E)w(E^D)=+1.}
\]

The repository's exact rational interval certificate
[twist -3 L-value](bsd389_twist_minus3_rational_nonvanishing_scope_2026-12-01.md)
establishes
\[
 \boxed{9/2<L(E^{-3},1)<23/5.}
\]
Thus
\[
  \operatorname{ord}_{s=1}L(E/K,s)=2,
  \qquad L(E/K,s)=L(E,s)L(E^{-3},s).
\]
Gross–Zagier–Kolyvagin's rank-zero consequence for the twist gives rank E^{-3}(Q)=0 and Sha(E^{-3}/Q) finite. A prior global torsion argument using the good split places 7,19 proves E(K)=E(Q) exactly, not only equality of ranks:
[earlier precise K=-3 theorem](bsd389_Kminus3_exact_MW_and_odd_Sha_Selmer_Fitting_descent_2026-12-02.md).

The bad prime 389 is INERT in K. The quaternion algebra ramified exactly at {389, infinity} is a **definite** quaternion algebra, and this is the correct base parity for a definite anticyclotomic strategy. Do NOT impose "all bad primes split in K" simultaneously with definite root number +1.

## 2. THEOREM: a uniform Chebotarev family of *correct* level-raising primes at every admissible p

Fix an odd rational prime p>=5, p≠389, such that the mod-p Galois representation
\[
  \rho_{E,p}:G_{\mathbb Q}\twoheadrightarrow GL_2(\mathbb F_p)
\]
is surjective. No assumption on Sha is made; ordinarity and splitting of p in K are not needed for this group-theoretic theorem.

**Theorem 2.1 (Chebotarev auxiliary family, exact density).** There exist infinitely many rational primes q different from p,3,389 such that
\[
\boxed{
  \chi_{-3}(q)=-1,\quad
  q\equiv-1\pmod p,\quad
  a_q(E)\equiv0\pmod p.
}\tag{1}
\]
Their natural density among all primes is EXACTLY
\[
  \boxed{\delta_p=\frac{1}{2(p-1)^2}.}\tag{2}
\]
For each q, the usual weight-two level-raising congruence is satisfied:
\[
  a_q(E)\equiv\pm(q+1)\equiv0\pmod p.
\]

**Proof.**
The Weil pairing gives Q(zeta_p) inside Q(E[p]). Since rho is surjective, Gal(Q(E[p])/Q)=GL2(Fp), whose abelianization for p>=5 is determinant. Therefore any quadratic subfield of Q(E[p]) is inside Q(zeta_p). Its UNIQUE quadratic subfield is Q(sqrt{(-1)^((p-1)/2)p}), which is not the fixed field K=Q(sqrt(-3)) for p>=5. Thus
\[
  K\cap\mathbb Q(E[p])=\mathbb Q,\qquad
  \operatorname{Gal}(K(E[p])/\mathbb Q)
  \simeq GL_2(\mathbb F_p)\times C_2.
\]
Let s=diag(1,-1) in GL2(Fp) and let tau be the nontrivial element of Gal(K/Q). The conjugacy class of (s,tau) has cardinality |GL2(Fp)|/(p-1)^2, because the centralizer of the semisimple matrix s is the split torus of size (p-1)^2.

Chebotarev gives density
\[
\frac{|GL_2(F_p)|/(p-1)^2}{2|GL_2(F_p)|}
 =\frac{1}{2(p-1)^2}>0
\]
of rational q unramified in the compositum with Frobenius class (s,tau). At such q, q is inert in K, and the mod-p Frobenius trace and determinant are 0 and -1. By the modular Galois representation identities a_q≡tr(rho(Frob_q)) and q≡det(rho(Frob_q)) mod p, equation (1) follows. The finitely many bad or ramified q do not alter the density. QED.

**Corollary 2.2 (Ribet).** Under the standard irreducibility/semistability hypotheses for level raising, each q from (1) satisfies the numerical condition for a q-new weight-two modular eigenform g of level 389q congruent to f_E modulo a prime over p. In the p-adic analytic/Iwasawa implementation, whether additional prescribed local signs are possible and which Euler system applies are SEPARATE theorem hypotheses; this result does not assume them.

## 3. Exact change of root number upon level raising

Let g be any weight-two newform of trivial nebentype and level 389q with q as in (1). Because 389 and q are BOTH inert in K,
\[
 \chi_{-3}(389q)=(-1)(-1)=+1.
\]
The root-number identity for the quadratic base change of a self-dual weight-two form is
\[
  w(g/K)=w(g)^2\,\chi_{-3}(-389q)
        =-\,\chi_{-3}(389q).
\]
Hence
\[
  \boxed{w(g/K)=-1.}\tag{3}
\]
Thus the level-raised auxiliary form has **indefinite** Heegner parity, while the original curve E/K has **definite** parity (+1). This is the arithmetically coherent definite-to-indefinite transition at a single inert auxiliary q.

In particular, the functional equation FORCES
\[
  \boxed{L(g/K,1)=0.}\tag{4}
\]
To exploit Heegner points on the indefinite side one must use nonvanishing of suitable CENTRAL DERIVATIVES (or a suitable family of Heegner/Kolyvagin classes), not assert a nonzero central value L(g/K,1).

## 4. A genuinely positive-density family of *ordinary split-p* inputs for the CORRECT base field

E is non-CM because its rational j-invariant is nonintegral. By the theorem of Serre, the set of good supersingular rational primes has natural density ZERO. By the quadratic Dirichlet/Chebotarev theorem, primes split in K=Q(sqrt(-3)) have density exactly 1/2, characterized for p>3 by p≡1 mod3. By Serre open image, rho_{E,p} is surjective for all sufficiently large p.

Therefore the set
\[
 \mathcal P=\{p\ge5:\ p\equiv1\bmod3,\
       E\text{ good ordinary at }p,\
       \rho_{E,p}\text{ surjective}\}
\]
has natural density EXACTLY
\[
  \boxed{\operatorname{dens}\mathcal P=1/2.}\tag{5}
\]
For EVERY p in this density-one-half set, the same FIXED K has proven rank-two analytic and algebraic setting and the auxiliary family in §2 exists with positive q-density.

The set is infinite, and no new computational p-specific Sha checks are needed. This is a genuine prime-uniform, fully constructive *theoretical* preflight for a definite-to-indefinite level-raising research program. Density one-half is NOT cofinite; the other infinite prime classes (inert/supersingular) still require treatment for global Sha finiteness.

## 5. SOURCE AUDIT: three incompatible steps in a March 2026 claimed proof of rank-two Sha finiteness

Xiong Wang, *The Birch and Swinnerton-Dyer Conjecture for Analytic Rank Two: A Complete Proof via Definite Anticyclotomic Iwasawa Theory*, ResearchGate, uploaded March 2026:
https://www.researchgate.net/publication/401385931_The_Birch_and_Swinnerton-Dyer_Conjecture_for_Analytic_Rank_Two_A_Complete_Proof_via_Definite_Anticyclotomic_Iwasawa_Theory

The text **claims** full Sha finiteness for analytic rank 2. The following exact checks show it cannot, AS WRITTEN, supply the missing theorem for E=389a1:

**(A) Internal contradiction in parameter (P2).** The paper's Phase 0 requires simultaneously w(E/K)=+1 and ALL primes dividing N to split in K, with K imaginary and discriminant coprime to N. But for ANY weight-two newform of trivial central character and squarefree conductor N,
\[
 w(E/K)=\chi_D(-N)=-\chi_D(N)=-1
\]
when every prime dividing N splits. Thus no K can satisfy its (P2) for 389a1. The accompanying demand L(E^D,1)≠0 also fails for our E, since w(E)=+1 and w(E^D)=χ_D(-N)=-1 forces the twisted central L-value to be zero.

**(B) Algebraically contradictory level-raising parameter (P3).** The paper simultaneously requires q≡−1 mod p, a Ribet level-raising congruence at q, and that the Frobenius eigenvalue ratio α/β NOT equal q^{±1}. But if a_q≡±(q+1) mod p and αβ=q, then {α,β}={±1,±q}, hence α/β∈{q,q^{-1}}. In the q≡−1 case, a_q≡0, the eigenvalues are {1,−1}, and the ratio equals −1=q^{±1}. Thus the exclusion in its P3 directly negates the necessary level-raising criterion. Our §2 corrects this and proves there are infinitely many proper q.

**(C) Wrong parity after a single inert q.** With all old bad primes split and new q inert, the paper states w(g/K)=−1. The correct formula instead yields w(g/K)=+1, the opposite. In the corrected BASE field K=Q(sqrt(-3)), where 389 is inert, adding a new inert q gives w(g/K)=−1 as shown in (3). The paper also invokes nonzero L(g/K,1) while discussing an indefinite sign −1 setting; the functional equation forbids this.

These are fatal to the **present proof chain**, not a claim that the author's general research programme can never be repaired. The proof of the actual BSD conjecture cannot cite this manuscript as settled, nor infer global Sha finiteness from a claimed single-p corank equality.

**(D) Independent ALL-PRIME gap.** Even proving corank_{Z_p} Sel_{p∞}(E/Q)=2 at ONE good p (or for a density-one-half family) shows only that Sha(E/Q)[p∞] is finite at those p, not that Sha(E/Q) is a globally finite group. Prime-uniform nonzero-annihilator/Fitting comparison remains necessary, including every supersingular prime family. The asserted “Kato rank <= analytic rank” for arbitrary analytic rank 2 should also not be imported without checking the actual Kato theorem; classical rank-0 implications are not by themselves a uniform higher-rank Selmer bound.

## 6. What remains to close FULL BSD after this correction

This note makes the **auxiliary field and auxiliary prime construction rigorous** and prime-uniform over a positive-density set of ordinary p. It does NOT prove:
- an actual integral derived Euler/Kato/Kolyvagin class has the required mod-p primitive Selmer image for all sufficiently large p;
- a fixed nonzero rationally descended global integer lies in the true Fitting ideals uniformly across p (including supersingular primes);
- the exact archimedean BSD comparison L''(E,1)/2 = Omega_E Reg(E) #Sha(E).

Any next proof must attach a genuine source-checked Euler-system/Kolyvagin-Fitting comparison to §2 **WITHOUT** assuming Sha finiteness, and must extend to all primes or establish a separate uniform finite-support theorem. The above corrections enable that approach; they do not prove the conjecture.

## References

- Prior established -3 twist and rational points: [K=-3 MW/nonvanishing descent](bsd389_Kminus3_exact_MW_and_odd_Sha_Selmer_Fitting_descent_2026-12-02.md).
- Prior exact complex Mellin/period/regulator interval: [archimedean certificate](bsd389_independent_rational_real_period_regulator_and_Xi_reconstruction_2026-12-02.md).
- Source being audited (P2/P3 in Phase 0, Step I.1–2 and Section 16): https://www.researchgate.net/publication/401385931_The_Birch_and_Swinnerton-Dyer_Conjecture_for_Analytic_Rank_Two_A_Complete_Proof_via_Definite_Anticyclotomic_Iwasawa_Theory
- Elkies/Serre supersingular distribution: https://www.numdam.org/item/AST_1991__198-199-200__127_0/
- Serre large-mod-p image: classic open image theorem for non-CM elliptic curves.
- Ribet level raising congruence: a_q(f)≡±(q+1) mod p, ordinary weight-two trivial nebentype setting.
