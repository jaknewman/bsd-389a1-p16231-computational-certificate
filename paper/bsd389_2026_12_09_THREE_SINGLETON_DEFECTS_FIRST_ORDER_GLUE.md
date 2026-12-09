# BSD 389a1 — three singleton defects and the first-order arithmetic gluing

Date: 2026-12-09

## Purpose

This note refines the remaining global comparison problem. The three-prime (`1+1+1`) part of the third Whittaker jet need not be attacked by a single third-order local arithmetic Siegel–Weil theorem. It can be factored into three ordinary first-order arithmetic Siegel–Weil formulas, one on each coherent quaternionic neighbour. This is a genuine reduction. It does **not** yet identify the product of the three arithmetic determinant lines with the global Selmer/Néron–Tate determinant.

## 1. The four coherent quaternionic completions

Let S={q1,q2,q3} be a triple of distinct odd primes inert in K=Q(sqrt(-11)). Let B_S be the definite quaternion algebra ramified exactly at S and infinity. For i=1,2,3, let B_i be the indefinite quaternion algebra ramified exactly at S\{qi}; it is split at infinity. There is also the split algebra B_0=M_2(Q).

The incoherent finite/infinite pattern which is division at all qi and split at infinity has Brauer sum 3/2=1/2 mod Z. To obtain a coherent quaternion algebra while retaining split infinity, one must flip an odd number of the three finite invariants. The four possibilities are B_1,B_2,B_3,B_0.

Put V_i=B_i^0 direct-sum H, where H is a hyperbolic plane. Each V_i has dimension 5 and signature (3,2), hence its orthogonal Shimura variety has dimension 3. At qi, B_i is split; at qj for j≠i, B_i and B_S are both division.

The modular representation f⊗f remains on the split vertex B_0. No Jacquet–Langlands transfer of f to B_i is asserted or needed.

## 2. A common positive-definite rank-four coefficient

Let R_{S,gamma} be the right order attached to the isogeny-decorated pair gamma in the definite algebra B_S, and put
  L^0_{S,gamma}=R_{S,gamma} intersect B_S^0.
At every odd qi this is a rank-three integral lattice in B_S,qi^0.

Choose a hyperbolic basis e,f of H with (e,e)=(f,f)=0 and (e,f)=1, and set h=e+f, so (h,h)=2. Define the rank-four lattice
  M_gamma = L^0_{S,gamma} direct-sum Z h
inside B_S^0 direct-sum H, and let T_gamma be its Gram matrix.

Because B_S is definite, its trace-zero norm is definite; h has positive norm. Thus T_gamma is positive definite and nonsingular of rank 4. At each qi, the local special quasi-endomorphism space attached to the split coherent local space V_i,qi is the opposite-Hasse space
  V'_{i,qi} ~= B_S,qi^0 direct-sum H.
The tuple given by a basis of M_gamma is therefore a legitimate rank-four tuple in V'_{i,qi}.

## 3. The singleton difference-set calculation

Let mathbb V_i be the standard incoherent quadratic datum whose finite localizations are V_i,p and whose real localization is positive definite of dimension 5. This is incoherent because it differs from the coherent global V_i at infinity.

For T_gamma:

- At p not in S, B_i,p and B_S,p are both split, so T_gamma is represented.
- At qj in S with j≠i, B_i,qj=B_S,qj is division, so T_gamma is represented.
- At infinity, mathbb V_i,infinity is positive definite and T_gamma is positive definite, so it is represented.
- At qi, B_i,qi is split whereas the framing/special-quasi-endomorphism space V'_{i,qi} is division-trace-zero plus H. The rank-four T_gamma is represented in V'_{i,qi}, but not in V_i,qi. Indeed, if it were represented in both five-dimensional spaces, their one-dimensional orthogonal complements would have the same square class (the ambient discriminants agree); the two ambient spaces would then be isometric, contradicting their opposite local Hasse invariants.

Consequently
  Diff(T_gamma, mathbb V_i) = {qi}.

This is the key point: each coherent neighbour has exactly one finite defect, and the same positive-definite rank-four coefficient T_gamma is used for all three neighbours.

## 4. Known first-order arithmetic formula at each vertex

At qi, the coherent local five-dimensional space V_i,qi is split and admits a self-dual Z_qi-lattice (qi is odd). Its special quasi-endomorphism space is the opposite-Hasse space V'_{i,qi}. The local arithmetic Siegel–Weil theorem of Xuanyou Li, arXiv:2610.31173, Theorem 1.1.1, applies to the nonsingular four-tuple in V'_{i,qi}: the derived intersection of its four special divisors equals the derivative of the normalized local density.

Globally, Bruinier–Yang, JEMS 23 (2021), prove the arithmetic degree formula for positive-definite T when the corresponding top-degree special cycle has arithmetic dimension zero. Here the ambient signature is (3,2), the coefficient rank is 4, and Diff is the singleton {qi}; this is precisely the top-degree positive-definite case.

Thus for each i there is a known first-order arithmetic degree
  A_i(T_gamma) = deg_hat Z_{T_gamma}(V_i)
which equals the corresponding first derivative of the incoherent genus-four Eisenstein Fourier coefficient, with the theorem's explicit measure/volume normalization.

References:
- Xuanyou Li, arXiv:2610.31173, Theorem 1.1.1 and the singleton-difference-set formula, https://arxiv.org/abs/2610.31173
- Bruinier–Yang, https://doi.org/10.4171/JEMS/1040

## 5. Exact analytic factorization of the 1+1+1 stratum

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

## 6. What this does and does not close

Closed here:
1. The three finite defects can be separated into three singleton-defect coherent neighbours.
2. A single positive-definite rank-four coefficient T_gamma is represented in each local framing space and has difference set exactly {qi} for the corresponding incoherent datum.
3. Each local first derivative has an established derived-intersection realization; each global first derivative has the Bruinier–Yang arithmetic degree realization.
4. The 1+1+1 analytic coefficient is exactly the normalized product of these three first-order pieces.

Not closed:
- The integral gluing morphism from the tensor product of the three arithmetic determinant lines (with the nu_i and c_i normalizations) to the global Selmer determinant line of E/K.
- Compatibility of that morphism with the isogeny-decorated relative-trace maps Phi_gamma and their exact determinant defects.
- The archimedean second-jet stratum (the g_2 term) and the one-finite-zero cubic correction (the lambda(gamma) term). Their analytic values are explicit, but their common integral arithmetic realization is not yet constructed.
- The final f⊗f projection must still be shown to equal lambda_NT,U composed with delta_U, with scalar Reg_Q(E), and the rank-one twist factor must give the already established height normalization.

## 7. The actual remaining object

The correct target is now more precise than a generic “third-order arithmetic Siegel–Weil theorem”:

Construct a canonical integral morphism
  tensor_{i=1}^3 Det(RGamma_hat(Z_{T_gamma}(V_i)))  --->  Det(RGamma_f(K,T_p E))
with the explicit inverse local normalizations nu_i and c_i, together with the archimedean Green second-jet correction. It must be independent of the chosen coherent vertex and compatible with the pair-dependent relative-trace maps. After the f⊗f projection, it must induce the integral adjoint pairing on Gamma^2 U and hence the Néron–Tate scalar Reg_Q(E).

The determinant defects of the existing relative-trace maps are already explicit:
  |det Phi_gamma| = (389 d)^2 I_gamma/(121 m^4).
They are the available transition scalars, but the determinant-line cocycle and the global morphism have not yet been proved.

**Status:** substantial reduction of the three-prime stratum to established first-order arithmetic formulas; BSD is not closed.