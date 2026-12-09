# BSD 389a1 — the four-place Hasse-flip cube and derived arithmetic descent

Date: 2026-12-09

## 1. The finite/archimedean defect set is one four-place object

Fix the primitive triple S={q1,q2,q3} of finite inert primes in K=Q(sqrt(-11)), and add the real place. Let
  R = {q1,q2,q3,infinity}.
Start with the incoherent quaternionic datum B_empty,v which is division at each qi and split at every other place, including infinity. Its total Brauer invariant is
  sum_v inv_v(B_empty,v) = 3/2 = 1/2 mod Z,
so it is not the localization of a global quaternion algebra.

For each subset J of R, flip the local invariant at precisely the places in J. The resulting local datum has
  sum_v inv_v(B_J,v) = (3+|J|)/2 mod Z.
Therefore:
  B_J is coherent (comes from a global quaternion algebra) iff |J| is odd;
  B_J is incoherent iff |J| is even.

This is the Boolean four-cube of local Hasse flips. It is not a metaphor: each vertex is a specified collection of local quaternion algebras, and each edge changes exactly one local Brauer invariant.

## 2. The eight coherent vertices

For odd J, the global ramification set is
  Ram(B_J) = (S minus (J intersect S)) union {infinity if infinity is in J}.

The vertices most directly used in the rank-two comparison are:

| J | Global algebra | Real form |
|---|---|---|
| {q1} | B_1, ramified at q2,q3 | indefinite |
| {q2} | B_2, ramified at q1,q3 | indefinite |
| {q3} | B_3, ramified at q1,q2 | indefinite |
| {infinity} | B_S, ramified at q1,q2,q3,infinity | definite |
| {q1,q2,q3} | M_2(Q) | split |
| {infinity,q1,q2} | definite algebra ramified at q3,infinity | definite |
| {infinity,q1,q3} | definite algebra ramified at q2,infinity | definite |
| {infinity,q2,q3} | definite algebra ramified at q1,infinity | definite |

For each coherent vertex put
  W_J = (B_J, Nrd) orthogonal-sum <1>.
If infinity is not in J, B_J is split over R, its norm form has signature (2,2), and W_J has signature (3,2). If infinity is in J, B_J is definite over R, its norm form is positive definite, and W_J has signature (5,0). At the finite RZ places q_i, the local space W_{S,q_i} is isometric to the special quasi-endomorphism space B_{S,q_i}^0 orthogonal-sum H; this is the local isometry verified in §3.

The split vertex J=S is the SO(2,2) source X_0(389) x X_0(389), embedded as the stabilizer of a positive line in the split SO(3,2) Shimura variety. The three singleton vertices J={qi} are the coherent neighbours with one finite defect removed. The vertex J={infinity} is the compact inner group I_S=GSpin(W_S) that simultaneously uniformizes all three local RZ legs.

## 3. Why the same compact inner group appears at all three primes

Let B_S=(a,b) be the definite quaternion algebra ramified at S and infinity. Its norm form is
  Nrd_B = <1,-a,-b,ab>.
The positive-definite five-space
  W_S = (B_S,Nrd_B) orthogonal-sum <1>
has even Clifford algebra
  C^+(W_S) ~= M_2(B_S).

At qi, the special quasi-endomorphism space for the split coherent neighbour W_{qi} has the opposite-Hasse local form. In diagonal notation it is
  W'_{qi} = <a,b,-ab,1,-1>,
whereas
  W_S,qi = <1,-a,-b,ab,1>.
Both have the same square determinant and the same Hasse invariant
  (a,b)_qi (-1,-1)_qi.
Hence W_S,qi ~= W'_{qi} for every qi in S.

Thus the three basic quasi-isogeny groups J_{b_i} are all identified with the localizations of one global group I_S=GSpin(W_S), up to the standard central similitude convention. The three RZ legs are not three unrelated inner forms: they are three local realizations of one compact-at-infinity global inner form.

## 4. The cube explains the derivative partitions

The third derivative of a product of local Whittaker factors decomposes by partitions of 3:
  3, 2+1, 1+1+1.

The four-place cube gives a geometric organization of these strata:

- 1+1+1: the three finite edges q1,q2,q3 are all used once. This is the primitive triple term already computed exactly for S={7,13,19}.
- 2+1: one finite edge carries a second-order local deformation/contact and another edge contributes a simple first jet. These are the two-parameter Gross sectors.
- 3: one local edge contributes its full third jet. The one-finite-place terms contain the lambda_q and compact angular corrections.
- The infinity edge carries the archimedean Green/Deligne jet. Its second coefficient is the exact trilogarithmic g2(u), and its normalization is coupled to the finite edge terms by the product rule.

The cube therefore puts the finite Gross filtrations and the archimedean Green complex in a single combinatorial object. In particular, the g2 term is not an unrelated correction to be appended after the finite calculation: it is the real-place edge contribution in the same Hasse-flip diagram.

## 5. The proposed derived totalization

For every vertex J, let C_J be the corresponding (coherent or incoherent) RZ/arithmetic cycle complex. For every edge J -> J union {v}, let F_{J,v} be the specialization/Green correspondence changing the local invariant at v. At finite v=qi the correspondence is to be built from the rank-eight integral spin bimodule M_S and the local RZ intersection complex; at v=infinity it is the Deligne Green complex with the g2 jet.

The proposed global object is the homotopy totalization of this four-cube:
  C_cube = Tot( J |-> C_J,  J -> J union {v} |-> F_{J,v} ).

The chain-level candidate is explicit. Write C_J for the perfect complex at vertex J, and F_{J,v}:C_J -> C_{J union {v}} for the degree-zero edge chain map. Then set
  Tot(C_cube) = direct_sum_{J subset R} C_J[-|J|],
with total differential
  d = d_int + sum_{v notin J} (-1)^{#{u in J:u<v}} F_{J,v}.
The necessary coherence relation on every square face is
  F_{J union {v},w} o F_{J,v} ~= F_{J union {w},v} o F_{J,w},
with the specified homotopy; the analogous higher coherence is required on each 3- and 4-face. These are precisely the composition laws that the local isogeny groupoid and the rank-eight bimodule must provide.

The determinant functor then gives
  det Tot(C_cube) = tensor_{J subset R} det(C_J)^{(-1)^{|J|}}.
The third arithmetic jet is the total-weight-three part of the filtered totalization: local filtration degrees 3, 2+1, and 1+1+1 give the three Leibniz strata. The infinity edge has its own two-step Green filtration whose second graded piece is g_2; it is not treated as an ordinary finite RZ edge.

The finite groupoid action has a canonical source. At each qi, the Rapoport–Zink space carries the action of its quasi-isogeny group J_{b_i}(Q_qi). The local isometries W_{S,qi} ~= W'_{qi} identify the diagonal image of the single global group I_S(Q) inside the product of these three quasi-isogeny groups. Hence I_S(Q) acts diagonally on the restricted product of the three local RZ groupoids. Its quotient is the common adelic correspondence groupoid; an integral global stack whose derived category realizes this quotient is still to be constructed. The full CM/isogeny groupoid is the integral correspondence category of this action; the endomorphism order at the base object is R_S. Its fixed (m,n,S) pieces are Fourier/degree components, while the full category carries composition. This is the correct source of the centralizer action used by the spin bimodule.

The cubical differential is the alternating sum of the four edge maps. Its third graded determinant is expected to contain exactly the 3, 2+1 and 1+1+1 strata, with no arbitrary choice of coherent neighbour. The f tensor f projector remains on the split J=S source; the common inner group I_S controls the three finite uniformizations.

The desired final map is then
  det(e_{f tensor f} C_cube)  --->  det_{Z_p} C_f(E/Q,T_pE),
with the integral Q_D^vee contraction on the rank-one anti-invariant free factor and the exact archimedean Green normalization. Its f tensor f pairing must be lambda_NT,U composed with delta_U, with scalar Reg_Q(E).

## 6. What is proved and what is still conjectural

Proved:
1. The Brauer parity formula and the complete four-place vertex table.
2. The three singleton coherent neighbours B_i, the compact vertex B_S, and the split SO(2,2) source.
3. The finite local isometries W_S,qi ~= W'_{qi}, so the same I_S uniformizes all three RZ legs.
4. The rank-eight Ribet bimodule is the integral spin module for C^+(W_S) ~= M_2(B_S), with centralizer R_S.
5. The pair-dependent relative-trace determinant and the primitive all-odd 1+1+1 coefficient.
6. The exact archimedean function g2(u) and the exact local Gross jet weights.

There is a useful scalar-normalization shortcut. The Hecke-equivariant pairing on Sym^2 U is unique up to one scalar, since the E-isotypic Sym^2 representation is irreducible. The primitive coefficient S={7,13,19}, (m,n)=(61144,1729), has nonzero pair-side arithmetic degree 96 log(7)log(13)log(19), and all three defect primes are odd. If the derived cube's f tensor f projection of this coefficient is nonzero, it determines the single scalar c_E; no separate dyadic singleton arithmetic-degree formula is then needed to normalize the rank-two pairing. The nonvanishing of that projected coefficient is part of the missing Hecke-equivariant correspondence, not assumed here.

A Hecke-nonzero variant of the same all-odd coefficient avoids the accidental vanishing at L=3. Keep S={7,13,19}, n=d=1729, but take the split prime L=47. Since 47 splits in K and r(47)=2,
  M=11m-389n=47,  m=(47+389*1729)/11=61148,
and the pair count is again exactly 2. Now
  m=2^2*15287,
  a_2(E)=-2,  a_{15287}(E)=92,
so
  a_m(E)=a_{2^2}(E)a_{15287}(E)
        =(a_2^2-2)a_{15287}=2*92=184 != 0.
The pair-lattice index and relative-trace determinant are
  I_gamma=47m^2=175736661488,
  |det Phi_gamma|=47(389*1729)^2/(121*61148^2)
                =21261164473367/452428426384.
Their valuations at 7,13,19 are again (2,2,2), so the local 1+1+1 contribution remains
  96 log 7 log 13 log 19.
Thus this variant has the same clean odd local arithmetic and a nonzero standard Hecke eigenvalue at the norm m. If the derived bimodule identifies the norm-m action with T_m on the f-line, this removes the elementary Hecke-eigenvalue obstruction to a nonzero f-projection; the identification itself remains part of the derived correspondence.

A stronger Hecke-nonzero test uses the split prime L=113. Keep S={7,13,19}, n=d=1729. Since
  113 = Norm_K((21+sqrt(-11))/2),  r(113)=2,
we obtain
  M=113,  m=(113+389*1729)/11=61154,
and again exactly two pair classes. The pair-lattice index and relative-trace determinant are
  I_gamma=113*61154^2=422598723908,
  |det Phi_gamma|=113(389*1729)^2/(121*61154^2)
                =51117267776393/452517217636.
Their valuations at 7,13,19 are (2,2,2), and the arithmetic 1+1+1 coefficient is still 96 log 7 log 13 log 19.

Now m=2*30577, with
  a_2(E)=-2,  a_30577(E)=96,
so the standard Hecke eigenvalue is a_m=-192. The adjoint local Hecke traces are
  a_2^2-2=2,  a_30577^2-30577=-21361,
both nonzero. The normalized adjoint Satake coefficients are likewise nonzero:
  a_2^2/2-1=1,  a_30577^2/30577-1=-21361/30577.
Thus this coefficient avoids an accidental Hecke zero in both the standard and adjoint channels. If the derived bimodule identifies the pair's norm/index correspondence with these local Hecke actions, its f tensor f/adjoint projection is not killed by the unramified Hecke eigenvalues. The global correspondence and its period remain to be proved.

Also closed algebraically: R_S is an Eichler order of squarefree level 389 and is hereditary. The rank-eight spin bimodule M_S is a finite torsion-free left R_S-module, hence projective. Therefore tensoring a right R_S-complex with M_S introduces no higher Tor; once the pair-groupoid action exists, the derived Morita transfer is perfect and exact.

For the target BSD formula over Q, the integral Mordell–Weil decomposition has index one and Sha(E/Q)[2^infinity]=0 is already certified. The twist's 2-primary Sha is an extra issue only if one wants the full BSD formula over K; the direct rank-two determinant target over Q does not require a separate twist-Sha comparison.

Literature boundary: Du's 2026 arithmetic theta-product/doubling theorem at arbitrary level supplies an exact ordinary two-theta arithmetic product identity, including Green and common-component corrections. Its explicit scalar height formula, however, is stated on a Jacobi newform line attached to a weight-two newform of root number -1. The target newform 389a1 has root number +1 and analytic rank 2, so that scalar theorem does not provide the required rank-two L''(E,1) comparison. It is a model for the two-dimensional faces of this cube, not a proof of the third-jet determinant theorem.

There is an exact reason the ordinary arithmetic theta lift cannot solve the target. For E=389a1, the root number is +1 and L'(E,1)=0. Du's Theorem 1.6 is a first-derivative height formula on a Jacobi newform line with root number -1; moreover Corollary 9.32 states that when L'(G,1)=0, the height radical is the entire preimage of that line. Thus the ordinary Mordell–Weil theta lift of the 389a1 line vanishes and cannot see its rank-two subgroup. The object required here is genuinely a **second derived arithmetic theta lift** for the root-number +1 form: its real regulator must be L''(E,1)/2, while the K=Q(sqrt(-11)) direction is contracted by Q_D^vee. The four-place cube is the proposed geometric model for this derived, rather than ordinary, lift.

Still to construct:
- The edge correspondences F_{J,v} as actual integral derived correspondences, with their composition laws and signs.
- The derived cubical totalization and its perfectness/integral determinant line.
- The Hecke-equivariant f tensor f projection of this totalization and its comparison with the Bloch–Kato Selmer determinant.

This is a concrete formulation of the single global recollement theorem. It does not claim the cubical derived correspondences or BSD are already proved.
