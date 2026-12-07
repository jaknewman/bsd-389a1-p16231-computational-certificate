# BSD 389a1 — 2026-12-07 : congruence defect of the f-projector and the factor 1600

## 1. Exact congruence modulus

Let
\[
L=S_2(\Gamma_0(389),\mathbb Z)
\]
be the integral q-expansion lattice, let f be the normalized rational newform attached to 389a1, and let e_f be the rational Petersson-orthogonal projector onto Qf. Put
\[
L_f=\mathbb Z f,\qquad
C_f=L/(L_f+(L\cap f^\perp)).
\]
The map induced by e_f gives
\[
C_f\simeq e_f(L)/L_f.
\]
Indeed, its kernel consists exactly of those x in L for which e_f(x) lies in L_f; then x-e_f(x) is integral and lies in f^perp.

The modular degree of 389a1 is m_E=40 (LMFDB). Agashe–Ribet–Stein, Theorem 2.2, gives m_E | r_E and
\[
v_\ell(r_E)=v_\ell(m_E)\quad\text{whenever }v_\ell(N)\leq1.
\]
Since N=389 is squarefree, r_E=m_E=40. Thus the congruence defect C_f has order 40; as e_f(L)/L_f is a finite subgroup of Q/Z, it is cyclic, so its exponent is also 40. Consequently 40 is the exact denominator needed for the rational f-projector on this integral lattice.

## 2. Product projector

On the product lattice L tensor L, the f tensor f projector is e_f tensor e_f. Since the denominator of e_f is exactly 40, the denominator of e_f tensor e_f is exactly
\[
40^2=1600.
\]
This gives a concrete arithmetic source for the normalization 1600 that appeared in the archimedean ratio criterion. It is not an arbitrary numerical choice: it is the square of the modular/congruence degree of the optimal 389a1 quotient.

## 3. What this does and does not prove

This calculation closes the *linear-algebraic Hecke denominator* of the f tensor f projection. It does not by itself prove that Monroe's global third-order Heegner kernel is an integral class before projection, nor that its arithmetic Deligne/Green degree is integral. Therefore it does not yet prove
\[
1600\,\Xi_E\in\mathbb Z.
\]

The precise remaining implication is now sharply formulated: construct the global arithmetic/motivic class in the unsplit integral Hecke lattice and show that its rational f tensor f component is the class whose normalized comparison coefficient is Xi_E. The single projection then contributes exactly the factor 1600. Crucial caveat: an Arakelov degree with a Green metric is generally real, not an integer. Thus integrality of the underlying Deligne line does NOT imply 1600 Xi_E is an integer. That conclusion requires the additional archimedean reciprocity statement identifying the normalized Green realization with the rational coefficient in the integral motivic lattice. Do not apply the projector independently to three separate inputs unless the resulting extra powers are explicitly included; the factor 1600 here is for one f tensor f projection on the product motive/complex.

This is a genuine exact denominator result, not a BSD proof. The archimedean reciprocity and Selmer comparison remain to be established.


## 4. Integral coefficient lemma

Because C_f is cyclic of order 40 inside Q/Z, one has
\[
e_f(L)=\frac1{40}\mathbb Z f.
\]
Consequently
\[
(e_f\otimes e_f)(L\otimes L)
=\frac1{1600}\mathbb Z(f\otimes f).
\]
Thus, for any genuinely integral class z in the unsplit product lattice L tensor L, if
\[
(e_f\otimes e_f)(z)=\Xi(z)\,f\otimes f,
\]
then
\[
1600\,\Xi(z)\in\mathbb Z.
\]
This is an exact lattice lemma. It is the precise algebraic mechanism that could turn the numerical interval for Xi_E into equality, provided the global arithmetic zeta class has an integral realization z in this lattice and its archimedean realization is proved to have coefficient Xi_E.

For the previously established interval
\[
0.9999230069151<\Xi_E<1.0000761857286,
\]
one gets
\[
1599.87681106416<1600\Xi_E<1600.12189716576.
\]
If the required integral-class comparison proves 1600 Xi_E is an integer, it must equal 1600, hence Xi_E=1.

## 5. Integral derived Hecke specialization

The correct way to avoid prematurely applying a nonintegral projector is to retain the full Hecke lattice. Let T be the integral Hecke algebra and lambda_f:T -> Z the eigencharacter. For any perfect integral complex C on the product with its T tensor T action, define
\[
C_{ff}^{\mathrm{der}}
=C\otimes^{\mathbf L}_{T\otimes T,\lambda_f\otimes\lambda_f}\mathbb Z.
\]
This derived specialization is canonical; unlike the ordinary rational projector, it retains the Tor/congruence information. After tensoring with Q, under the generic semisimplicity hypothesis, it selects the f tensor f eigensystem. Its determinant line is the natural integral target for a derived zeta class.

The intended global object is therefore a primitive class in the unsplit integral arithmetic/motivic complex C, whose image in the f tensor f realization is obtained by this derived specialization. The exact lattice lemma above then supplies the denominator 1600. What remains unproved is the existence/primitivity of that global class and the equality of its archimedean regulator coefficient with the computed Xi_E. This is one global reciprocity comparison, not a further local computation.

## 6. Important distinction

The implication 1600 Xi_E in Z follows from an integral *class coefficient* in L tensor L, not from the integrality of an Arakelov degree. Green metrics generally contribute real numbers. The archimedean regulator must be shown to equal the same rational coefficient selected by the integral motivic class. No such identification is claimed here.
