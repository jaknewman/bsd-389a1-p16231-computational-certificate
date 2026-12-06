# BSD 389a1 — exact factor-two audit of the first three-prime term

**Date:** 2026-12-06  
**Source:** Monroe v15, Proposition 17.2, Theorem 18.4(iii), and §18.3.

## 1. Exact data at the first coefficient

Take
\[
N=389,\quad |D|=11,\quad m=5447,\quad n=154,\quad
S=\{2,7,11\},\quad d=154.
\]
Then
\[
m|D|-nN=5447\cdot11-154\cdot389=11,
\qquad n/d=1.
\]
The norm form on \(\mathcal O_K\), \(K=\mathbf Q(\sqrt{-11})\), is
\[
N\!\left(\frac{x+y\sqrt{-11}}2\right)=\frac{x^2+11y^2}{4},
\quad x\equiv y\pmod2.
\]
It gives
\[
r(1)=1,\qquad r(11)=1
\]
when \(r(t)\) counts norm-\(t\) elements modulo \(\{\pm1\}\): for norm \(1\), the only classes are represented by \(\pm1\); for norm \(11\), by \(\pm\sqrt{-11}\).

Since \(11\mid n\), \(\delta(n)=2\). Theorem 18.4(iii) therefore gives the exact count
\[
\boxed{
\#\{\gamma\in R_S/\{\pm1\}:
\operatorname{nrd}(\gamma)=5447,\ \operatorname{ind}(\gamma)=154\}
=2r(11)r(1)=2.
}
\tag{1}
\]

The local weights in Proposition 17.2 are
\[
\ell_2=2\log2,\qquad
\ell_7=2\log7,\qquad
\ell_{11}=\log11.
\]
Put \(L=\ell_2\ell_7\ell_{11}\). Numerically,
\[
3L=77.6228702332\ldots,\qquad
6L=155.2457404664\ldots,\qquad
12L=310.4914809329\ldots.
\]

## 2. The internal factor-two conflict

The three relevant statements in v15 are:

1. **Proposition 17.2:** the third-order contribution *of a pair* for \(|S|=3\) is printed as \(6L\).
2. **Theorem 18.4(iii):** the number of classes \(\gamma\in R_S/\{\pm1\}\) at \((m,n)=(5447,154)\) is exactly \(2\).
3. **§18.3:** at \(m=5447\), there are “two pairs, each contributing \(3L\),” hence the total is \(6L=155.25\); the stated \(0.58\%\) proportion is computed from this total.

If the “pair” in Proposition 17.2 is each of the two classes counted in (1), its formula gives total \(2\cdot6L=12L\), not \(6L\). The exact count and the explicit coefficient example therefore disagree by a factor of \(2\).

This is not a rounding issue: all three values above are exact multiples of the same logarithmic product.

## 3. What can and cannot be concluded

The coefficient \(6=3!\) is the raw Leibniz coefficient when three vanishing local factors have first derivatives \(\ell_2,\ell_7,\ell_{11}\):
\[
\left.\frac{d^3}{ds^3}(F_2(s)F_7(s)F_{11}(s))\right|_{s=0}
=6F_2'(0)F_7'(0)F_{11}'(0).
\]
But this alone does not determine whether the global Heegner-pair sum uses ordered pairs, unordered pairs, or a half-weighted symmetrization.

There are exactly two consistent repairs at the level of the displayed data:

- keep the §18.3 total \(6L\) and assign \(3L\) to each of the two classes counted by Theorem 18.4; or
- keep \(6L\) as an ordered-pair weight, but insert an explicit factor \(1/2\) when passing to the symmetric Hecke-pairing sum.

Alternatively, if Proposition 17.2 is intended literally per class in \(R_S/\{\pm1\}\), then §18.3 must be corrected to total \(12L\) and its percentage doubled to \(1.16\%\).

The manuscript does not state the orientation/automorphism convention needed to choose among these possibilities. The discrepancy must be resolved from the original kernel and the exact definition of the pair-sum, not by choosing the numerically preferred value.

## 4. Why this is a genuine BSD blocker

Conjecture 17.4(a) requires the exact normalization of the kernel and its coefficientwise regularization. A factor \(2\) in the first nonzero \(|S|=3\) coefficient changes the f-isotypic third derivative and therefore the constant in the proposed arithmetic comparison. It cannot be absorbed silently into the period, regulator, or a fitted cusp correction.

The correct next derivation is to start from the normalized local Euler factors in the original kernel, keep the full ordered correspondence, and then pass explicitly to the quotient by pair reversal. The resulting coefficient must be compared with (1) and the §18.3 example. Until that is done, the three-prime contribution is not normalized well enough to enter a proof of Conjecture 17.4(a).

**Status:** exact inconsistency isolated; no choice of correction is asserted as proved.
