# BSD 389a1 — three singleton defects and the first-order arithmetic gluing

Date: 2026-12-09

## Purpose

This note refines the remaining global comparison problem. The three-prime (`1+1+1`) part of the third Whittaker jet need not be attacked by a single third-order local arithmetic Siegel–Weil theorem. It can be factored into three ordinary first-order arithmetic Siegel–Weil formulas, one on each coherent quaternionic neighbour. This is a genuine reduction. It does **not** yet identify the product of the three arithmetic determinant lines with the global Selmer/Néron–Tate determinant.

## 1. The four coherent quaternionic completions

Let S={q1,q2,q3} be a triple of distinct finite ramification places occurring in Monroe's |S|=3 stratum: odd q≠11 are inert in K=Q(sqrt(-11)), the ramified place 11 is allowed under the corrected Section 19 condition, and 2 can also occur. Let B_S be the definite quaternion algebra ramified exactly at S and infinity. For i=1,2,3, let B_i be the indefinite quaternion algebra ramified exactly at S\{qi}; it is split at infinity. There is also the split algebra B_0=M_2(Q).

The incoherent finite/infinite pattern which is division at all qi and split at infinity has Brauer sum 3/2=1/2 mod Z. To obtain a coherent quaternion algebra while retaining split infinity, one must flip an odd number of the three finite invariants. The four possibilities are B_1,B_2,B_3,B_0.

Put V_i=B_i^0 direct-sum H, where H is a hyperbolic plane. Each V_i has dimension 5 and signature (3,2), hence its orthogonal Shimura variety has dimension 3. At qi, B_i is split; at qj for j≠i, B_i and B_S are both division.

The modular representation f⊗f remains on the split vertex B_0. No Jacquet–Langlands transfer of f to B_i is asserted or needed.

## 2.1 Exact Gram matrix of the pair lattice and its multiplicity

Fix omega=(1+sqrt(-11))/2, so omega^2=omega-3, and write
  B_S=K+Kj,  j^2=-D,  D=389d,  ja=bar(a)j,
  gamma=alpha+beta j,  A=N_K(alpha),  B=N_K(beta),  m=A+DB.
For a,b in O_K, put
  x_{b,a}=bar(gamma) b gamma a.
A direct quaternion multiplication gives
  x_{b,a}=(A b+DB bar(b))a + C(b-bar(b))bar(a)j,
  C=bar(alpha) beta,  N_K(C)=AB.
Since Nrd(u+vj)=N_K(u)+D N_K(v), and
  Tr_K(b^2)+N_K(b-bar(b))=2N_K(b),
one obtains the exact norm identity
  Nrd(x_{b,a})=m^2 N_K(a)N_K(b).

Polarizing in the ordered basis
  (x_{1,1}, x_{1,omega}, x_{omega,1}, x_{omega,omega})
gives the Gram matrix
  T_gamma = m * [
    [2m, m, m, -(5A-6DB)],
    [m, 6m, 6A-5DB, 3m],
    [m, 6A-5DB, 6m, 3m],
    [-(5A-6DB), 3m, 3m, 18m]
  ].
In particular, T_gamma depends only on A and DB, not on the phases of alpha or beta. Since
  11A=11m-389n,   11DB=389n,
the Gram matrix is determined by (m,n,d), and d is determined by the three-prime vanishing set S(n). Thus every gamma counted by Theorem 18.4 for fixed (m,n,S) gives the same ordered Gram matrix.

Equivalently, if X=(z_00,z_01,z_10,z_11) is viewed as a 2-by-2 matrix in K tensor K, and
  q_0 = N_K tensor N_K,   Delta(X)=z_00 z_11-z_01 z_10,
then the quadratic form itself has the exact decomposition
  Nrd(mu_gamma(X))
    = m^2 q_0(X) + (m(778n-11m)/2) Delta(X).
Here the polarization of q_0 has Gram matrix (1/2)(G_K tensor G_K), with
  G_K = [[2,1],[1,6]]
in the basis (1,omega). The polarization of Delta has matrix
  J_Delta = [[0,0,0,1],[0,0,-1,0],[0,-1,0,0],[1,0,0,0]].
Thus the pair lattice is a one-parameter deformation of the tensor-product norm by the Segre determinant. The coefficient can be half-integral; nevertheless the sum is integral on O_K tensor O_K because it is exactly the reduced norm transported by mu_gamma to the integral lattice Lambda_gamma.

The norm-one torus
  T_K^1 x T_K^1 = (Res^1_{K/Q} G_m)^2
acts rationally on K tensor K by (u,v)(b tensor a)=ub tensor va. It preserves both q_0 and Delta, hence the decorated quadratic structure (the integral lattice is preserved by its integral stabilizer). The two Segre rulings are exactly the two ordered K-actions. This identifies the reductive symmetry carried by the pair decoration; it is the structure that an enhanced local special-cycle moduli problem must retain.

Its determinant is
  det(T_gamma)=D^2 I_gamma^2,
where
  I_gamma=121m^2AB.
This agrees with the discriminant of R_S and the exact index of Lambda_gamma.

The ordered basis carries more than the Gram matrix: via
  mu_gamma: O_K tensor O_K -> Lambda_gamma,
  b tensor a |-> bar(gamma)b gamma a,
it carries the canonical Segre quadric of decomposable tensors
  z_00 z_11 - z_01 z_10 = 0,
with its two rulings recording the two ordered CM embeddings. The correct Fourier datum for the pair problem is therefore the **Segre-decorated quadratic lattice** (Lambda_gamma,T_gamma), not the undecorated rank-four Gram matrix alone. For fixed (m,n,S), the pair count in Theorem 18.4 is exactly the multiplicity of this decorated lattice on the quaternionic side. Identifying this decorated multiplicity with the corresponding derived special-cycle orbit is now a sharply defined local-global matching problem.

### Exact odd-prime test case S={7,13,19}

The Kronecker symbols are
  chi_{-11}(7)=chi_{-11}(13)=chi_{-11}(19)=-1,
  chi_{-11}(3)=+1.
Take
  d=n=7*13*19=1729,  L=3,
  m=(L+389d)/11=61144,
  M=11m-389n=3.
Then S(n)={7,13,19}, 11 does not divide n, and Theorem 18.4 gives exactly
  delta(n) r(M) r(n/d) = 1*2*1 = 2
definite pairs modulo sign. Here N(a')=3 and N(b')=1.

For these data A=3/11, B=1/11, D=672581. The common Gram matrix of the two pair lattices is
  [[7477177472, 3738588736, 3738588736, 22431348984],
   [3738588736, 22431532416, -18692760248, 11215766208],
   [3738588736, -18692760248, 22431532416, 11215766208],
   [22431348984, 11215766208, 11215766208, 67294597248]].
Its leading principal minors are positive, and
  det(T_gamma)=2^12*3^2*7^2*13^2*19^2*389^2*7643^4
              = D^2 I_gamma^2,
  I_gamma=3m^2=11215766208.
Over each of F_7,F_13,F_19 the rank of T_gamma is exactly 2 (not 3): every 3-by-3 minor vanishes modulo q, while the leading 2-by-2 minor is a unit. Equivalently, the local Smith valuations are (0,0,1,1), since v_q(det T_gamma)=2. Since the genus is 4 and the ambient SO space has signature (3,2), this is the n-2 case in Bruinier–Yang's zero-dimensionality criterion. Thus the positive-definite top-degree special cycle is finite at each of the three odd defect primes.

The per-pair triple term is exactly
  6(2 log 7)(2 log 13)(2 log 19)
    =48 log 7 log 13 log 19.
The two pairs give
  96 log 7 log 13 log 19.
This is a concrete coefficient for which all three singleton arithmetic Siegel–Weil formulas are available at odd residue characteristic; the prime 2 is a non-defect place in each of the three formulas.

## 3. A common positive-definite rank-four coefficient

Let Lambda_gamma be the rank-four integral lattice in B_S generated by the relative-trace products
  bar(gamma) iota(b) gamma iota(a),
with index I_gamma=[R_S:Lambda_gamma], as in the pair-dependent relative-trace construction. Give B_S its reduced-norm quadratic form. Since B_S is definite, this rank-four form is positive definite; let T_gamma be the Gram matrix of a Z-basis of Lambda_gamma.

Choose a hyperbolic basis e,f of H with (e,e)=(f,f)=0 and (e,f)=1, and put h=e+f. In the convention Q(x)=(x,x)/2, Q(h)=1. The rational orthogonal decomposition
  B_S = Q·1 orthogonal-sum B_S^0
therefore gives an isometric embedding of the reduced-norm space B_S into B_S^0 orthogonal-sum H by
  a+x_0 |--> x_0+a h.
Consequently Lambda_gamma, with its reduced-norm Gram matrix T_gamma, is a rank-four tuple in B_S^0 orthogonal-sum H.

At each qi the local special quasi-endomorphism space attached to the split coherent local space V_i,qi is the opposite-Hasse space
  V'_{i,qi} ~= B_S,qi^0 orthogonal-sum H.
Thus the same rank-four tuple T_gamma is represented in V'_{i,qi}. Its lattice, not merely its rational span, retains the pair-dependent index I_gamma.

## 4. The singleton difference-set calculation

Let mathbb V_i be the standard incoherent quadratic datum whose finite localizations are V_i,p and whose real localization is positive definite of dimension 5. This is incoherent because it differs from the coherent global V_i at infinity.

For T_gamma:

- At p not in S, B_i,p and B_S,p are both split, so T_gamma is represented.
- At qj in S with j≠i, B_i,qj=B_S,qj is division, so the reduced-norm space B_S,qj embeds in B_i,qj^0 orthogonal-sum H, and T_gamma is represented.
- At infinity, mathbb V_i,infinity is positive definite and T_gamma is positive definite, so it is represented.
- At qi, B_i,qi is split whereas the framing/special-quasi-endomorphism space V'_{i,qi} is division-trace-zero plus H. The reduced-norm four-space B_S,qi is represented in V'_{i,qi}, but not in V_i,qi. Indeed, if it were represented in both five-dimensional spaces, their one-dimensional orthogonal complements would have the same square class (the ambient discriminants agree); the two ambient spaces would then be isometric, contradicting their opposite local Hasse invariants.

Consequently
  Diff(T_gamma, mathbb V_i) = {qi}.

This is the key point: each coherent neighbour has exactly one finite defect, and the same positive-definite rank-four coefficient T_gamma is used for all three neighbours.

## 5. Known first-order arithmetic formula at each vertex

At qi≠2, the coherent local five-dimensional space V_i,qi is split and admits a self-dual Z_qi-lattice. Its special quasi-endomorphism space is the opposite-Hasse space V'_{i,qi}. The local arithmetic Siegel–Weil theorem of Xuanyou Li, arXiv:2610.31173, Theorem 1.1.1, applies to the nonsingular four-tuple in V'_{i,qi}: the derived intersection of its four special divisors equals the derivative of the normalized local density.

Globally, Bruinier–Yang, JEMS 23 (2021), prove the arithmetic degree formula for positive-definite T in the top-degree case with a singleton finite difference place q_i, subject to q_i≠2. Thus for q_i≠2 the arithmetic degree
  A_i(T_gamma) = deg_hat Z_{T_gamma}(V_i)
is the corresponding first derivative of the incoherent genus-four Eisenstein Fourier coefficient, with the theorem's explicit measure/volume normalization.

The dyadic case is not left without local arithmetic information. Monroe §12.1–12.2 gives Gross's deformation filtration for every inert p, including p=2: if v_p(n)=2m-1, the CM branch has intersection length m, and
  sigma_p'(0)=2m log p,
  sigma_p'''(0)=2m(4m^2-3)(log p)^3.
The layer weights are w_1(k)=2 and w_3(k)=2(12k^2-12k+1), for 1≤k≤m. At p=2, K_2/Q_2 is unramified, so this is the relevant Gross deformation problem. What is not yet supplied by this local calculation is the corresponding global top-degree arithmetic-degree formula on V_i when Diff={2}; Bruinier–Yang's stated finite-place theorem excludes p=2.

At the ramified prime 11, Monroe §12.3 and §19.1 give the ramified CM branch and the corrected local factor
  sigma_11(s)=11^(v s)-chi(n')11^(-v s).
It vanishes exactly when chi(n')=+1; the two definite-pair branches account for the two exponential terms.

References:
- Xuanyou Li, arXiv:2610.31173, Theorem 1.1.1, https://arxiv.org/abs/2610.31173
- Bruinier–Yang, https://doi.org/10.4171/JEMS/1040
- Monroe v15, §§12.1–12.3 and 19.1.

## 6. Exact analytic factorization of the 1+1+1 stratum

Write d_i=W'_{T_gamma,qi}(0) for the unique vanishing local Whittaker derivative in the i-th coherent-neighbour datum, and
  nu_i = product_{v != qi} W^{(i)}_{T_gamma,v}(0)
for the product of its nonzero local factors. With the same local measures and sections throughout,
  A_i(T_gamma) = c_i d_i nu_i,
where c_i is the known global normalization in the first-order formula.

Hence the product of the three singleton formulas isolates the three local first jets:
  product_i d_i = product_i [A_i(T_gamma)/(c_i nu_i)].

The three-place part of the third derivative is
  E^{[3]}_{T_gamma,S}
    = 6 (product_i d_i) product_{v outside S} W^{ref}_{T_gamma,v}(0),
with the reference local sections fixed once and for all. Substituting the previous identity expresses this coefficient as a normalized product of three ordinary arithmetic degrees on the three coherent neighbours.

This is not a claim that the three degrees are already a single arithmetic intersection on one Shimura variety. It is a precise factorization of the analytic coefficient into three first-order arithmetic pieces.

### Exact finite-cycle criterion and the nonprimitive boundary

For an odd inert q in S, write
  v_q(n)=2m_q-1,   v_q(M)=2r_q,   M=11m-389n,
with 0≤r_q≤m_q−1. Then
  v_q(m)=2r_q
because 11m=M+389n has summands of valuations 2r_q and 2m_q−1.

The exact Gram matrix from §2.1 is
  T_gamma = m * [
    [2m, m, m, -(5A-6R)],
    [m, 6m, 6A-5R, 3m],
    [m, 6A-5R, 6m, 3m],
    [-(5A-6R), 3m, 3m, 18m]
  ],   A=N(alpha), R=389dN(beta).
If r_q=0, then m and A are q-adic units and R is divisible by q. Thus
  T_gamma mod q = A^2 C,
  C = [[2,1,1,-5],
       [1,6,6,3],
       [1,6,6,3],
       [-5,3,3,18]].
Every 3-by-3 minor of C is identically zero, while its leading 2-by-2 minor is 11. Hence rank_Fq(T_gamma)=2 for every odd inert q≠11. Bruinier–Yang/Soylu's criterion allows ranks n-1, n-2, or n-3 (with the stated technical hypothesis); here n=4 and rank 2 is exactly n-2. Therefore the ordinary positive-definite top-degree special cycle is finite for every odd defect prime in the primitive sector r_q=0.

If r_q>0, the original Gram matrix is divisible by q^(4r_q), so its reduction has rank 0. Dividing the tuple by q^(2r_q) produces a primitive tuple with Gram q^(-4r_q)T_gamma and rank 2 modulo q, but this is a different Fourier coefficient; it does not by itself prove finiteness or the arithmetic degree formula for the original nonprimitive coefficient. Those higher quasi-canonical layers must be retained by the refined Segre-decorated local cycle or by a separate nonprimitive local intersection formula. We do not count this as closed.

For the global scalar test, however, one can choose a single triple S of odd inert primes and a coefficient with r_q=0 at every q in S. The explicit S={7,13,19} example below does exactly this. Then all three singleton arithmetic formulas are available at odd residue characteristic; q=2 is a non-defect place in each formula, so no dyadic derivative theorem is needed for this scalar test. This removes the dyadic issue from the chosen coefficient, but not from a uniform construction over all Fourier coefficients.

### The three basic inner forms are one and the same global group

For each i, let V_i be the coherent global five-dimensional quadratic space of signature (3,2) with finite localizations B_i,p^0 orthogonal-sum H, and let mathbb V_i be the incoherent datum with these finite localizations and positive-definite real component. Since Diff(T_gamma,mathbb V_i)={q_i}, the neighboring global quadratic space
  W_i := V_i^(q_i)
is obtained by flipping the Hasse invariant at q_i and taking the positive-definite real component.

At q_i, W_i,q_i is the opposite-Hasse framing space B_S,q_i^0 orthogonal-sum H. At q_j for j≠i, B_i is already division at q_j, so V_i,qj=B_S,qj^0 orthogonal-sum H. At p outside S all the quaternion algebras are split. At infinity W_i is positive definite. Hence, for every place v,
  W_i,v ~= W_j,v   for all i,j.
By Hasse–Minkowski, the three rational quadratic spaces W_i are isometric. Denote their common isometry class by W_S; it is positive definite of dimension five.

Now apply the basic Rapoport–Zink uniformization. For the Shimura variety attached to V_i at q_i, Li's uniformization identifies the basic inner form I_i by
  I_i(Q_qi) ~= J_{b_i},   I_i(A_f^{q_i}) ~= SO(V_i)(A_f^{q_i}),
  I_i^ad(R) compact.
Its adjoint quadratic space is exactly W_i. Since W_i~=W_S for all i, the three basic inner forms are all the same compact global group
  I_S^ad = SO(W_S)
(up to the usual inner conjugacy; the GSpin central lift is fixed by the common similitude character).

In fact the common positive-definite neighbor has an explicit global model:
  W_S ~= (B_S, Nrd) orthogonal-sum <1>.
To verify the finite local isometry, write B=(a,b), with
  Nrd_B = <1,-a,-b,ab>,
  (-Nrd)|_{B^0} = <a,b,-ab>.
Then
  W_S,p = <1,-a,-b,ab,1>,
  V'_p = <a,b,-ab,1,-1>.
Both have square determinant a^2 b^2 and the same Hasse invariant
  (a,b)_p (-1,-1)_p.
Thus they are isometric over every finite Q_p. At infinity B_S is definite, so Nrd_B and <1> are positive definite, exactly the required real neighbor. This proves the claimed common space without an unspecified Hasse-Minkowski choice.

With the standard Clifford convention, the even Clifford algebra of W_S has Brauer class [B_S], hence
  C^+(W_S) ~= M_2(B_S).
Therefore Spin(W_S) is the compact-at-infinity quaternionic inner form of Sp_4 attached to B_S. The distinguished line <1> has stabilizer SO(B_S); its spin cover is
  Spin(B_S) ~= SL_1(B_S) x SL_1(B_S).
The two ordered K-actions in the Segre decoration are maximal norm-one tori in these two factors. Thus the pair object is a torus-decorated point of the common SO_5 inner form, not merely a numerical tuple.

This is the crucial gluing fact: the three singleton-defect Rapoport–Zink uniformizations do not have three unrelated global indexing groups. They are three local legs, at q1,q2,q3, of one and the same definite global inner form I_S. The prime-to-q_i adelic factors in the three uniformizations are the corresponding prime-to-q_i parts of I_S.

Consequently there is a canonical common adelic quotient set
  I_S(Q)\I_S(A_f)/K_S
after choosing compatible compact opens, and the three local derived intersection complexes can be placed over this same class set. More precisely, the natural multi-place object is the diagonal quotient
  R_S^(3) = I_S(Q)\[
       M_{q1} x M_{q2} x M_{q3} x I_S(A_f^S)/K^S
  ],
where I_S(Q_qi) acts on M_qi through its Rapoport–Zink quasi-isogeny action. Its three local derived special-cycle complexes have a canonical external product and a determinant line. This is the common finite adelic carrier for the 1+1+1 stratum; it is not an ordinary Shimura variety over Spec Z, but a multi-local uniformization stack.

The pair tuple is now global without a further embedding choice. In the explicit model W_S=(B_S,Nrd) orthogonal-sum <1>, include B_S as the first summand and put
  x_gamma=(bar(gamma) iota(b) gamma iota(a))_{b,a in {1,omega}} in W_S^4.
Its Gram matrix is exactly T_gamma. The stabilizer of the distinguished last line is SO(B_S), whose spin cover is SL_1(B_S) x SL_1(B_S); the two ordered K-actions in the Segre decoration are maximal norm-one tori in the two factors. Thus the same rational decorated tuple is seen by all three local RZ legs, not merely by three unrelated local isometries. Monroe's Theorem 18.4 gives the exact number of such quaternionic pair structures for fixed (m,n,S).

### The pair groupoid is a torus-decorated CM set inside the common inner form

Under W_S=(B_S,Nrd) orthogonal-sum <1>, the stabilizer of the distinguished scalar line is SO(B_S). Its spin cover is
  Spin(B_S) = SL_1(B_S) x SL_1(B_S).
The two embeddings
  iota: O_K -> R_S,     iota_gamma(a)=gamma^(-1)iota(a)gamma
therefore define an ordered pair of maximal norm-one tori
  T_K^1 x T_K^1 -> SL_1(B_S) x SL_1(B_S).
Since K is imaginary quadratic, this torus is anisotropic at infinity. Its level-structured Shimura set is finite.

The isogeny-decorated pair attached to gamma is exactly a point of this torus-decorated moduli problem: the two torus actions are the two ordered Segre rulings, and gamma is the intertwining isogeny. Conversely, Skolem–Noether says that an ordered pair of optimal K-embeddings is intertwined by a K^×-torsor of conjugating elements. The integral isogeny/ideal decoration and its prescribed norm and index select the relevant element; the remaining automorphisms of the CM order are O_K^×={±1}. Thus the pair set is not an arbitrary labeling: it is the finite moduli set of ordered CM-torus embeddings together with the prescribed integral isogeny.

For fixed (m,n,S), its cardinality is the exact Monroe count
  #P_{m,n,S}=delta(n) r(11m-389n) r(n/d).
For S={7,13,19}, this is 2. The two pair structures have the same underlying rank-four Gram matrix T_gamma but are distinct ordered Segre decorations. This explains why the unrefined orthogonal Fourier coefficient, which remembers only T_gamma, is insufficient by itself: the arithmetic cycle needed here is the torus/Segre-refined cycle on this finite CM set.

At each q_i, the same rational pair tuple x_gamma is viewed in the framing space W_S,q_i. The refined local deformation problem retains both O_K-actions and the intertwining isogeny; its local intersection multiplicity is the Gross quasi-canonical length. Taking the external derived product over q1,q2,q3 and then the diagonal I_S(Q)-quotient gives the finite 1+1+1 arithmetic object. The remaining geometric verification is that this refined deformation functor is represented by the corresponding closed derived substack of the Rapoport–Zink space and that its forgetful map to the unrefined special cycle has exactly the above pair multiplicity.

## 7. What this does and does not close

Closed here:
1. The three-place defect pattern is separated into three singleton-defect coherent neighbours.
2. The same positive-definite rank-four coefficient T_gamma, built from the relative-trace lattice Lambda_gamma, is represented in each local framing space and has difference set exactly {qi} for the corresponding incoherent datum.
3. At every odd qi, the local GSpin first-derivative formula applies; for qi≠2 the global Bruinier–Yang degree formula applies as well.
4. The dyadic inert local factor is explicitly realized by Gross's lifting filtration, including its first and third moments; the ramified 11 factor is explicitly corrected and its CM branch is described.
5. The 1+1+1 analytic coefficient is the normalized product of the three isolated local first jets.

Not closed:
- The global top-degree arithmetic-degree formula at the dyadic singleton place qi=2, or a rigorous reduction of that local contribution to the already known X_0(N)/unitary local formula.
- The integral gluing morphism from the tensor product of the three arithmetic determinant lines (with the nu_i and c_i normalizations) to the global Selmer determinant line of E/K.
- Compatibility of that morphism with the isogeny-decorated relative-trace maps Phi_gamma and their exact determinant defects; the identification of T_gamma's full Fourier orbit with Monroe's decorated-pair multiplicity also has to be proved.
- The archimedean second-jet stratum (the g_2 term) and the one-finite-zero cubic correction (the lambda(gamma) term). Their analytic values and local layer weights are explicit, but their common integral arithmetic realization is not yet constructed.
- The final f⊗f projection must still be shown to equal lambda_NT,U composed with delta_U, with scalar Reg_Q(E), and the rank-one twist factor must give the already established height normalization.

## 8. A single integral object glues the finite lattice defects

The local relative-trace defects are not unrelated indices. They are the primary components of one global finite module:
  C_gamma = R_S/Lambda_gamma,
coming from the exact sequence
  0 --> Lambda_gamma --> R_S --> C_gamma --> 0.

Since Lambda_gamma has full rank four, C_gamma is finite and
  |C_gamma| = I_gamma = product_p |C_{gamma,p}|,
where C_{gamma,p} is its p-primary component. The determinant functor gives the canonical rational-line identity
  det(R_S) = det(Lambda_gamma) tensor det(C_gamma).
Thus all finite local lattice defects glue integrally before any f-projection; one does not need to choose unrelated local generators at the different q_i.

The already established relative-trace formula becomes
  |det Phi_gamma| = ((389 d)^2/(121 m^4)) |C_gamma|.
It is an exact determinant identity, not a conjectural height formula. The local Gross filtration at an inert q refines C_{gamma,q} by its quasi-canonical layers; its first and third weighted moments are
  sum_{k=1}^{m_q} w_1(k)=2m_q,
  sum_{k=1}^{m_q} w_3(k)=2m_q(4m_q^2-3).
The remaining local identification is to prove that the branch filtration used in the derived intersection is the same filtered localization of C_gamma (not merely that their total indices agree). Monroe's two-parameter sector profile supplies the finer branch data needed for this comparison.

### Exact coordinate determinant and the local sector parameter

There is a useful closed form for the index I_gamma. Write B_S=K+Kj, j^2=-389d, ja=bar(a)j, and gamma=alpha+beta j with m=N(alpha)+389d N(beta). Let
  mu_gamma: O_K tensor O_K --> B_S,
  b tensor a |--> gamma^(-1) b gamma a.
In the bases (1,omega) tensor (1,omega) and (1,omega,j,omega j), where omega=(1+sqrt(-11))/2, a direct 4-by-4 determinant calculation gives
  det(mu_gamma) = -11 N(alpha)N(beta)/m^2.
Since bar(gamma)b gamma a = m mu_gamma(b tensor a), the lattice Lambda_gamma has covolume 11 m^2 N(alpha)N(beta) relative to O_K+O_Kj. The latter order has index 11 in R_S. Therefore
  I_gamma = 121 m^2 N(alpha)N(beta).

Using Monroe's norm coordinates N(a')=11N(alpha)=11m-389n and N(b')=11N(beta)=n/d, this becomes the exact identity
  I_gamma = m^2 n(11m-389n)/d.
Substitution in the already proved relative-trace determinant yields
  |det Phi_gamma| = 389^2 d n(11m-389n)/(121 m^2).

For an inert q in S with q≠11, put v=v_q(n) (odd) and a=v_q(11m-389n) (even, since this is a norm from the unramified quadratic K_q). The two summands in
  11m = (11m-389n)+389n
have valuations a and v, of opposite parity; hence v_q(m)=min(a,v), and
  v_q(det Phi_gamma)=1+|a-v|.

If a=0, this is v+1=2m_q, exactly the first Gross moment. More generally, in Monroe's §14.2 normal form write a=2r with r≤m_q−1, v=2m_q−1, c=r and k=m_q−1−r. Then
  v_q(det Phi_gamma)=2(m_q−r)=2(k+1).
This is twice the intersection of the K-canonical lift with the level-zero branch. Monroe's exact Gross-length decomposition is
  m_q=(k+1)+c,
where the remaining c layers are the higher quasi-canonical levels. Thus the relative-trace determinant identifies the level-zero relative-position contribution, while the full filtered local module must retain the additional c layers and their weights. This is precisely the extra information carried by the centered two-parameter profile of §§13–14; a bare determinant or total index cannot replace that profile. The ramified place 11 is governed separately by the corrected two-branch factor of §19.1.

The same valuations recover the full local branch parameters, not only the determinant. At an inert q in S, set
  m_q=(v_q(n)+1)/2,   r_q=v_q(11m-389n)/2.
In the §14.2 sector r_q≤m_q−1, Monroe's parameters are
  c_q=r_q,   k_q=m_q−1−r_q,
so that
  m_q=(k_q+1)+c_q,
and the exact determinant valuation is 2(k_q+1). The centered profile of §13.2 is a function of these same branch levels and their walls. Thus the global pair invariants (m,n), through M=11m−389n and Phi_gamma, determine both the level-zero relative-position contribution and the higher quasi-canonical depth. In the complementary local type, the corresponding Gross–Keating invariants are read from the relevant §13.3 case; no new prime-by-prime parameter is introduced.

As an exact check on the first three-prime coefficient (m,n,d)=(5447,154,154), one has M=11, I_gamma=11m^2 and
  |det Phi_gamma| = 389^2 * 154^2/(11 * 5447^2).
Its valuations at 2, 7, 11 are respectively 2, 2, 1, exactly the local first-jet multiplicities of the two inert factors and the corrected ramified-11 branch for this pair.

### All-odd primitive test coefficient (no dyadic or ramified-11 defect)

A cleaner scalar-test coefficient is
  S={7,13,19},  d=n=1729,  M=11m-389n=3,
  m=(3+389*1729)/11=61144.
All three primes are inert in K, and each occurs to exponent one. Hence r_q=0 and m_q=1 for q in S. Since 3 splits in K,
  r(3)=2,  r(1)=1,  delta(n)=1,
so Monroe's exact pair count is
  #P_{m,n,S}=r(3)r(1)=2.

For this coefficient,
  I_gamma=m^2 n M/d=3m^2,
and
  |det Phi_gamma|=3*389^2*d^2/(121*m^2)
                =1357095604683/452369237056.
Its q-adic valuations are
  (v_7,v_13,v_19)(det Phi_gamma)=(2,2,2),
exactly the three local first-jet multiplicities ell_q/log q=2.

The primitive Gram matrix reduces to (3/11)^2 C modulo each q, with C the rank-two matrix in the previous criterion. Thus the local top-degree cycle is finite at all three odd defect places. Li's local derived-intersection formula and Bruinier–Yang's singleton-defect arithmetic degree formula apply at q=7,13,19. The underlying Gross deformation length is m_q=1; with Monroe's arithmetic normalization the corresponding first jet is ell_q=2 log q.

Because m_q=1 at all three defect primes, each local Gross deformation length is exactly one. The corresponding finite local derived intersection has length one and is therefore reduced. For this particular coefficient, the Segre/isogeny decoration introduces no further local thickening: the global refined 1+1+1 cycle is the finite reduced CM-pair stack with the two classes counted above, and each class contributes one local point at each q_i. This closes the representability/finite-length issue for this primitive test coefficient; it does not close the higher quasi-canonical sectors with m_q>1.

Consequently the pair-side 1+1+1 coefficient is exactly
  2 pairs * 6*(2 log 7)*(2 log 13)*(2 log 19)
   =96 log 7 log 13 log 19.
This coefficient uses no q=2 derivative and no ramified-11 branch. It is the clean primitive test for the Hecke/determinant scalar, once the derived bimodule comparison is established.

This constructs the **finite lattice determinant line** canonically. It does not yet construct the map from that line to the Selmer determinant: the latter also requires the archimedean Green 2-jet and the integral f⊗f correspondence.

## 9. The exact integrality criterion for the final comparison

The remaining morphism must land in the BSD determinant line with its integral lattice, not merely in its rationalization. Under the established restriction-of-scalars normalization,
  det(H_K^BSD) = 8 Reg_Q(E) * hhat_{E^{-11}}(Q_D).
On the rank-two invariant factor, the required projection is
  lambda_NT,U composed with delta_U : (Gamma^2 U) tensor (Gamma^2 U) --> (det U)^2,
with scalar Reg_Q(E); the anti-invariant rank-one factor contributes 2 hhat_{E^{-11}}(Q_D).

The modular-symbol projector has exact denominator 40 on the f-line, hence denominator 40^2=1600 on f tensor f. Therefore the proposed integral determinant-line morphism, if constructed with the finite lattice line above and the archimedean Green 2-jet, implies
  1600 Xi_E is an integer.

The already rigorous interval is
  0.9999230069151 < Xi_E < 1.0000761857286,
so
  1599.87681106416 < 1600 Xi_E < 1600.12189716576.
The only possible integer is 1600. Thus the exact integral morphism would force Xi_E=1, and the rank-three BSD equality would follow with the stated height normalization.

This is a conditional implication, not a proof of the morphism. It identifies exactly what the final construction must deliver and why the factor 1600 is decisive.

## 10. The full-rank adjoint tensor avoids the rank-one obstruction

The pair-dependent map Phi_gamma supplies a natural rank-three tensor, not a prime-indexed vector. It maps B_S^0 to sl(K), so define
  Q_gamma(x,y) = -Tr_K(Phi_gamma(x) Phi_gamma(y)).
It is symmetric and nondegenerate, with Gram determinant equal to the determinant of the invariant adjoint trace form multiplied by (det Phi_gamma)^2.

Separately, on the modular rank-two lattice U=E(Q)_free, the divided-power identification is
  Gamma^2 U ~= sl(U) tensor det(U),
under which -tr(XY) corresponds exactly to delta_U. One must not identify K with U by an arbitrary basis: the missing f tensor f correspondence is precisely the required Hecke-equivariant integral bridge from sl(K) to sl(U) tensor det(U).

Let omega_gamma^(3) denote the complete third-jet weight of the pair: the pure one-place third derivatives, the archimedean second-jet/one-finite-first-jet terms, and the three-place 1+1+1 terms. Each of these coefficients is now explicit from the local Gross profiles, the corrected 11-branch, and the closed polylogarithmic g_2.

The natural arithmetic candidate is therefore the full-rank tensor sum
  Q_pair = sum_{decorated CM pairs gamma} omega_gamma^(3) Q_gamma,
first defined on the pair-dependent adjoint coefficient spaces. The still-missing derived isogeny-groupoid correspondence must transport this tensor to the split modular source and apply e_f tensor e_f; call the resulting tensor Q_ar. The sum is interpreted by the canonical arithmetic regularization, not by an arbitrary cutoff. This construction is pair-dependent and tensor-valued, so it avoids the proved impossibility of a universal fixed rank-one vector v_q for each prime.

If that derived correspondence makes Q_ar integral and Hecke-equivariant on Gamma^2 U, irreducibility of Sym^2 forces
  Q_ar = c_E delta_U
for one scalar c_E. The required arithmetic comparison is exactly c_E=Reg_Q(E). This reduces the matrix comparison to one scalar, but the canonical derived cycle/regularization proving that Q_ar is an integral arithmetic class is still not constructed.

## 11. The rank-eight Ribet bimodule is the integral spin module

The common quadratic space has
  C^+(W_S) ~= M_2(B_S).
Its unique simple left module over Q has dimension 8. The rank-eight Ribet bimodule M_S is precisely an integral lattice in this simple module: the left Eichler order O_0 and right maximal order S generate O_0 tensor S^op, whose rational algebra is M_2(B_S^op) ~= M_2(B_S); the commutant is the quaternion order R_S.

At every split prime p outside S and 389, the three orders O_{0,p}, S_p, and R_{S,p} are all M_2(Z_p). The double-centralizer decomposition gives
  M_{S,p} ~= Z_p^2 tensor Z_p^2 tensor Z_p^2
as a module for the three commuting matrix algebras (O_{0,p}, S_p, R_{S,p}). The first two rank-two factors are the two split Hecke factors; the third is the centralizer action on the isogeny/pair decoration. This is the local algebraic source of the f tensor f -> R_S-adjoint channel. The global map from this local triple tensor model to the pair-dependent relative-trace space sl(K), and then to sl(U), is still the Hecke-equivariant comparison to construct.

Thus M_S is not merely an auxiliary lattice. It is the integral spin module for the common GSpin_5 inner form, with R_S acting through the commutant, O_0 acting on the split side, and S acting on the second quaternionic factor. This gives the correct algebraic framework for the derived transfer. The fixed (m,n,S) RZ piece is a graded summand and is not by itself an R_S-module. The full Segre-decorated pair groupoid, with composition correspondences across all isogeny degrees, must first be realized as a derived (O_0,S)-bimodule N_S^{der}. The two commuting O_0 and S actions give the two split GL_2 Hecke actions at every p outside S and 389, on which e_f tensor e_f is defined. At p in S, S_p is division and the corresponding factor is supplied by the derived RZ leg, not by ordinary local Jacquet–Langlands.

Geometrically, the split source is the Shimura variety for SO(2,2), namely X_0(389) x X_0(389), embedded as the stabilizer of a positive line in the split SO(3,2) Shimura variety. It has two split GL_2 Hecke factors. Away from S and 389, the right order S_p is also split and its Hecke algebra identifies with the second split factor; at infinity the weight-two discrete series has its usual definite-quaternionic Jacquet–Langlands member. At q_i in S, however, S_qi is division while the source factors are unramified principal series, so the local RZ leg must replace ordinary Jacquet–Langlands. The rank-eight bimodule provides the integral lattice kernel for specializing this split SO(2,2) data to the inner SO(B_S) stabilizer of the line in W_S; its derived extension across the three RZ legs is the part still to be proved. Molina's specialization theorem identifies the bimodule attached to a superspecial abelian surface with O_0-action, and its centralizer R_S records the optimal embedding/isogeny decoration. Thus the source of the derived transfer is concretely the product of modular curves, not an abstract Hecke module.

There is no independent projectivity obstruction once the R_S-action is constructed. R_S is an Eichler order of squarefree level 389: it is maximal at every p not dividing 389, and at 389 it is a split Eichler order of level 389. Hence R_S is hereditary. The rank-eight lattice M_S is a finitely generated torsion-free left R_S-module through the centralizer action, so it is projective. Consequently
  - tensor^L_{R_S} M_S = - tensor_{R_S} M_S
on bounded complexes of right R_S-modules; no hidden Tor term can alter the determinant.

Moreover, any bounded complex of finite-length right R_S-modules has projective dimension at most one termwise and is perfect. Thus the remaining algebraic issue is sharply localized: construct the right R_S-action on the full Segre-decorated RZ groupoid and prove that its composition law agrees with the ideal/Picard action in Molina's theorem. Perfectness and exactness of the subsequent tensor functor then follow from heredity.

Molina's Theorem 4.6 gives the exact integral tensor functor on the level of locally free bimodules: if Lambda=End_S^{O_0}(M_S), then locally free rank-one right Lambda-modules I correspond to bimodules I tensor_Lambda M_S. This is the established Morita-type mechanism needed here, not an invented transfer. What remains is its derived extension from locally free modules to the three-leg RZ intersection complex and the proof that the resulting f-isotypic determinant is the Selmer determinant.

## 12. The derived split-to-inner correspondence

At every odd inert q in S, both pi_{f,q} and pi_{f^{-11},q} are unramified principal series: q is prime to conductor 389 and chi_{-11} is unramified at q. The standard global endoscopic lifting to an inner form GU_D(2) described in the literature assumes that the two source GL_2 forms partition the finite ramification of D; at a place where D is ramified, at least one source factor is Steinberg/discrete series. That hypothesis fails at every q in S. Therefore the ordinary Yoshida/Jacquet–Langlands construction is not the desired bridge. This rules out that shortcut, not every possible derived correspondence.

The split source is the SO(2,2) Shimura variety X_0(389) x X_0(389), and its two commuting Hecke actions are carried by O_0 and S at primes outside S and 389. The rank-eight spin bimodule M_S is the integral kernel which relates this split source to the common inner SO(B_S) stabilizer. The three local RZ legs must supply the missing derived correction at q_i, where S_qi is division and ordinary local Jacquet–Langlands cannot transfer the unramified principal series.

For a fixed coefficient (m,n,S), let P_{m,n,S} be the finite set of isogeny-decorated CM pairs and let C_{q_i,gamma} be the perfect local RZ intersection complex retaining both O_K-actions and the intertwining isogeny gamma. The fixed graded piece is
  N_{S,m,n}^{RZ} =
    direct_sum_{gamma in P_{m,n,S}}
      (C_{q1,gamma} boxtimes^L C_{q2,gamma} boxtimes^L C_{q3,gamma}).
Its proposed 1+1+1 numerical weight is
  6 * sum_{gamma in P_{m,n,S}} product_{q in S} ell_q,
where ell_q=2m_q log q in the inert sector. This is a product of local arithmetic degrees, not yet the arithmetic degree of a global derived intersection. The Segre decoration is retained in the direct-sum index; this is not the unrefined Fourier coefficient which forgets the pair and sums over every tuple with Gram matrix T_gamma.

The notation boxtimes^L here can only mean an external product over the product of the three local formal bases. It must not be interpreted as a derived tensor product over Z or as a complex on one arithmetic base: the three factors are supported in distinct residue characteristics. Section 15 proves the resulting support obstruction and states the required determinant-level replacement.

The full direct sum over all admissible (m,n,S), with composition correspondences between the isogeny decorations, is the candidate derived (O_0,S)-bimodule N_S^{der}. A fixed graded piece N_{S,m,n}^{RZ} is not asserted to be stable under R_S. The derived extension of Molina's bimodule equivalence must be applied to the full groupoid, not coefficient-by-coefficient:
  R Hom_{O_0,S}(M_S,N_S^{der})
is the corresponding right R_S-complex, while the inverse functor on locally free modules is I tensor_{R_S} M_S. The derived version must prove perfectness, retain the Gross filtration, and commute with the two split Hecke actions.

The remaining map is therefore not an ordinary automorphic lift. It is the integral derived comparison from this Segre-decorated (O_0,S)-bimodule to the f tensor f modular motive and then to the Kummer/Selmer determinant. The explicit local RZ complexes, the spin bimodule, and the graded pair multiplicities specify its source; the Selmer determinant and the archimedean Green/Deligne factor specify its target. The construction and quasi-isomorphism are still unproved.

## 13. The 2-primary audit and the direct rank-two target

The restriction-of-scalars lattice ambiguity is already closed for this curve:
  [E(K):E(Q)+phi(E^{-11}(Q))]=1.
The standard regulator and period normalizations are also exact:
  Reg_K^BSD(E)=8 Reg_Q(E) Reg_Q(E^{-11}),
  Omega_{E/K}^BSD=(1/2) Omega_E^BSD Omega_{E^{-11}}^BSD.
Thus no unknown Mordell–Weil index or regulator power of 2 remains.

There is an exact 2-descent certificate for the target curve E/Q:
  dim_F2 Sel_2(E/Q)=2=rank E(Q),
  Sha(E/Q)[2^infinity]=0.
The committed user-run Sage certificate records two independent 2-Selmer computations (PARI and mwrank), both dimension 2, matching the proven rank 2. Hence the entire 2-primary subgroup of Sha(E/Q) is zero.

The rank-one twist term is not yet certified at 2. In the project's integral model
  E^{-11}: y_D^2+y_D=x_D^3-11x_D^2-242x_D-333,
the generator is Q_D=(-11/4,117/8); after x_LMFDB=x_D-4 this is the generator (-27/4,117/8) on 47069h1. I have added the matching Sage gate at verification/bsd389_twist_minus11_sha2_simon.py, but it has not been run; no PASS is asserted.

This distinction matters for the route, not for the target. Monroe v15 §18.4–18.5 warns that the *full rank-three BSD quotient over K* is only compared up to a power of 2 unless the twist's 2-primary Sha is handled. But our target is the rank-two BSD formula for E/Q. The direct determinant-line descent to E/Q can bypass a separate BSD comparison for the twist: it must contract the free rank-one factor by Q_D^vee at the derived level and land directly in the E/Q Selmer determinant. The known Sha(E/Q)[2^infinity]=0 then supplies the target's 2-primary input. The twist gate is needed only if one additionally wants to assert the full BSD formula over K.

## 15. Support obstruction: the three local RZ complexes do not tensor over Z

For distinct rational primes p and q, let A be a finite p-primary abelian group and B a finite q-primary abelian group. Since their orders are coprime,
  A tensor_Z B = 0,
and, more strongly,
  Tor_i^Z(A,B)=0 for every i≥0.
Indeed, localization at p kills B and localization at q kills A; the derived tensor product has empty support. The same statement applies to bounded perfect complexes whose cohomology is supported at the corresponding distinct residue characteristics.

Consequently, if C_{q_i,gamma} is the local Rapoport–Zink intersection complex with p-primary arithmetic cohomology, then
  C_{q_1,gamma} tensor_Z^L C_{q_2,gamma} tensor_Z^L C_{q_3,gamma}
is acyclic for pairwise distinct q_i. It cannot be the global arithmetic complex whose degree is the product of the three local degrees.

An external product over
  Spf Z_{q_1} x Spf Z_{q_2} x Spf Z_{q_3}
is a legitimate object on a product of local bases, but it does not by itself descend to an arithmetic model over Spec Z and does not map to the Selmer determinant. This is the precise distinction between the local product of Whittaker derivatives and a global arithmetic intersection.

There is a canonical determinant-level packaging which avoids this vanishing, but one must distinguish two numerical operations. Suppose each local derived intersection C_{q_i,gamma} is perfect with finite cohomology, as required for its local Euler characteristic. Regard its finite-cohomology truncation as an object of D^b(FinAb), hence as a perfect complex over Z. Form the **direct sum**
  C_{fin,gamma} := direct_sum_{q in S} C_{q,gamma},
not the derived tensor product. Its determinant satisfies the Knudsen–Mumford identity
  det_Z(C_{fin,gamma}) ~= tensor_{q in S} det_Z(C_{q,gamma}).
The torsion covolume of this direct sum is the product of the local torsion covolumes; after taking logarithms, this gives the **sum** of the local lengths times log(q), not the product of the arithmetic degrees ell_q.

The analytic 1+1+1 coefficient requires the product ell_{q_1} ell_{q_2} ell_{q_3}. This is obtained only by tensoring the three local arithmetic degree functionals
  deg_{q_i}: det_Z(C_{q_i,gamma}) --> R,
whose values on the canonical local determinant sections are ell_{q_i}. Their tensor product is a multilinear functional on the tensor product of determinant lines and has value product_i ell_{q_i}. This is a valid line-level construction once the local determinant sections and degree maps are fixed; it is **not** the determinant covolume of C_fin and is not yet a geometric global intersection or a map to the Selmer determinant.

The correct gluing must therefore occur at determinant/adelic level, not by tensoring the three torsion complexes over Z. One needs:
1. the three local determinant lines with their canonical local sections (the local arithmetic degrees);
2. a global adelic determinant functor which combines these local lines with the archimedean Deligne/Green line;
3. a chain-level comparison from that adelic line to det C_f(E/Q,T_pE), compatible with the rank-eight Ribet bimodule and the f tensor f projector.

This is compatible with the existing exact finite quotient C_gamma=R_S/Lambda_gamma: the finite quotient glues the *lattice indices*, but it does not identify the local RZ complexes with a global complex. The two constructions must meet through the still-missing derived adelic comparison.

**Consequence for §12:** N_{S,m,n}^{RZ} is at present only a product-base external object together with a numerical weight. Its asserted global derived (O_0,S)-bimodule structure is not established until a determinant-level descent is constructed. No global arithmetic degree is claimed from the external product alone.

## 17. The Selmer determinant has a canonical global gluing triangle

The target determinant is not an ad hoc tensor product. Fix a prime p and a finite set Sigma containing p, 389, and the three auxiliary primes. Let T=T_pE and choose the Bloch–Kato local-condition complexes C_f(Q_v,T). In the standard Selmer-complex convention put
  C_f(Q,T) = Cone( RGamma(G_{Q,Sigma},T)
                    direct_sum_v C_f(Q_v,T)
                    --> direct_sum_v RGamma(Q_v,T) )[-1].
The defining distinguished triangle gives the canonical determinant identity
  det C_f(Q,T) ~= det RGamma(G_{Q,Sigma},T)
       tensor (tensor_v det C_f(Q_v,T))
       tensor (tensor_v det RGamma(Q_v,T))^{-1}.
This is the exact global determinant gluing law; it is functorial in morphisms of local-condition complexes and compatible with the Poitou–Tate duality structure.

It identifies the precise slots into which the local RZ constructions must map. For each q_i, the derived cycle/relative-trace construction must produce a morphism to the corresponding local-condition determinant ratio
  det C_f(Q_{q_i},T) tensor det RGamma(Q_{q_i},T)^{-1},
after p-adic étale realization and the f tensor f projector. The archimedean Green/Deligne realization must supply the real comparison factor. The global Galois complex supplies the remaining common factor.

The three local degree functionals then combine by tensor product of determinant **lines**, while the Selmer complex itself is assembled by the mapping-cone triangle above. No derived tensor product of distinct-prime torsion complexes is used. This cleanly separates the two categorical operations and removes the ambiguity in the previous formulation.

What remains unproved is the comparison morphism from the Segre-decorated RZ/Morita object to these local Bloch–Kato determinant ratios, with compatibility under the two Hecke actions and the real Green realization. If that map exists with the calculated local sections, the Selmer triangle supplies the global target and there is no further abstract “gluing of determinant lines” to invent.

## 19. Scope audit of the new arithmetic Siegel–Weil input

Xuanyou Li's Theorem 1.1.1 is a genuine local theorem for every odd residue characteristic and a nonsingular tuple of length m−1 in the opposite-Hasse special-endomorphism space. It therefore supplies the local derived-intersection identity at each odd q_i in our rank-five, four-vector setting. The same paper's semi-global Theorem 1.1.2 explicitly assumes a totally real field F with [F:Q]>1; it does not supply the global arithmetic degree formula over Q. Its local theorem also assumes p≠2. These scope conditions are explicit in the paper's statement and introduction.

Accordingly, in this project Li's theorem is used only for the odd-prime local RZ legs. The global comparison over Q must come from the separate global determinant/Selmer construction of §17–18, and any q_i=2 term must be treated by a genuinely dyadic input or excluded by a proved reorganization of the coefficient. Neither the local theorem nor the semi-global theorem is silently promoted to the missing global rank-two BSD comparison.

Reference: Xuanyou Li, arXiv:2610.31173, Theorems 1.1.1–1.1.2 and lines 131–159 of the introduction.

## 20. The one remaining global theorem

This is equivalently the **second derived arithmetic theta lift** on the root-number +1 newform line: the ordinary Mordell–Weil theta lift vanishes because L'(E,1)=0, so the desired class is the next nonzero derived term, with real regulator L''(E,1)/2. The four-place Hasse-flip cube is the proposed chain-level realization of that second derived lift.

The target is the **primitive integral rank-two derived zeta element over Q**, not a separate full BSD formula for the twist. Let N_S^{der} be the full Segre-decorated RZ groupoid complex, with its commuting (O_0,S)-actions and composition correspondences; its fixed (m,n,S) graded piece is N_{S,m,n}^{RZ} of §12. Let M_S be the rank-eight Ribet spin bimodule.

Construct the chain-level Hecke-equivariant integral (O_0,S)-bimodule structure on N_S^{der}, and a canonical derived contraction by the integral dual generator Q_D^vee of the rank-one factor in
  E(K)_free = E(Q)_free direct-sum Z Q_D.
The resulting class must be
  z_E^(2) in det_{Z_p} C_f(E/Q,T_pE)
for every p, compatibly under change of p, and must satisfy:

1. **Primitivity:** z_E^(2) is primitive in the integral Bloch–Kato determinant lattice at every p. This is the arithmetic statement which controls the finite Selmer quotient and Sha(E/Q)[p^infinity].
2. **Hecke/adjoint identification:** after e_f tensor e_f, the induced pairing on Gamma^2 U is exactly lambda_NT,U composed with delta_U, with scalar Reg_Q(E).
3. **Archimedean realization:** the real regulator of z_E^(2) is L''(E,1)/(2 Omega_E^BSD), with the exact Tamagawa and torsion normalizations. The rank-one factor L'(E^{-11},1) is used only through the established Gross–Zagier formula to normalize the contraction by Q_D^vee; no separate twist-Sha comparison is part of this rank-two target.
4. **Integrality:** the correspondence absorbs the exact finite defect
     |det Phi_gamma|=(389d)^2 I_gamma/(121m^4)
   and the modular projector denominator 40^2=1600.

If this integral morphism is proved, then 1600 Xi_E is an integer. The rigorous interval
  0.9999230069151 < Xi_E < 1.0000761857286
forces 1600 Xi_E=1600 and hence Xi_E=1.

The finite/archimedean organization of this target is now made explicit by the four-place Hasse-flip cube
  paper/bsd389_2026_12_09_FOUR_PLACE_HASSE_FLIP_CUBE.md.
It supplies the 16-vertex coherence diagram, the totalization formula, and the precise location of the finite RZ edges and the real Green edge. The rank-eight spin bimodule is the integral kernel at the coherent vertices; the hereditary-order argument removes projectivity/Tor as a separate obstruction. The remaining theorem is the derived extension of these edge correspondences and its Selmer determinant quasi-isomorphism.

**Status:** the common global inner form, the global pair tuple, the finite CM-pair moduli, the exact relative-trace determinant, the primitive odd 1+1+1 local arithmetic, the index-one Mordell–Weil descent, and Sha(E/Q)[2^infinity]=0 are established. The derived Ribet-bimodule extension to the rank-two Selmer determinant, including the archimedean Green comparison and primitivity at every p, is not yet proved. This is the single remaining global theorem for BSD of 389a1/Q.


## 21. The comparison is now a precise family of local determinant morphisms

For each coefficient prime p and each auxiliary place q_i, denote by
  D_{q_i,p}^{RZ}
the determinant line of the p-adic realization of the Segre-decorated local RZ intersection complex. For p≠q_i this is the étale realization; for p=q_i it must be constructed through the crystalline/prismatic realization on the integral RZ model. Let
  L_{q_i,p}^{BK}
  := det C_f(Q_{q_i},T_pE) tensor det RGamma(Q_{q_i},T_pE)^{-1}
be the local determinant factor in the Selmer triangle of §17.

The missing local comparison is a family of integral morphisms
  rho_{q_i,p}: D_{q_i,p}^{RZ} --> L_{q_i,p}^{BK},
for every i and every p, satisfying:
- compatibility with the two commuting Hecke actions from O_0 and S;
- compatibility with the pair-composition correspondences and the rational frame cocycle of §10;
- preservation of the integral lattice defect I_gamma and the Gross filtration;
- compatibility under change of coefficient prime p, including the crystalline/étale comparison when p=q_i;
- primitivity on the f tensor f isotypic determinant after contraction by Q_D^vee.

Tensoring the three determinant-line maps rho_{q_i,p}, adjoining the archimedean Green/Deligne map, and applying the Selmer determinant triangle gives the required global comparison map. This is the exact chain of constructions; no tensor product of distinct-prime torsion complexes is involved.

The odd-prime local arithmetic Siegel–Weil input is available from Li's Theorem 1.1.1 for p≠2, while the almost-self-dual weighted-cycle formula of He–Zhang–Zhu is available for p>3. Neither theorem constructs rho_{q_i,p}: they identify local intersection numbers with local density derivatives, not the p-adic étale/crystalline realization of the Ribet-bimodule CM correspondence with the Bloch–Kato local-condition determinant. The higher-order number-field comparison is likewise not supplied by the function-field shtuka theorem: Feng–Yun–Zhang's r-leg construction is over function fields, and their paper explicitly says that no analogue of the r>1 shtuka spaces is presently known over number fields.

Thus the single remaining theorem is no longer an unspecified global gluing assertion. It is the construction of this compatible family rho_{q_i,p}, together with its archimedean realization and proof of primitivity. If it is established, the Selmer determinant triangle performs the global assembly canonically.

