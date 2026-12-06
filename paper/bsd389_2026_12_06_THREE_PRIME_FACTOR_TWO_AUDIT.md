# BSD 389a1 — exact normalization audit of the first three-prime term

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
when \(r(t)\) counts norm-\(t\) elements modulo \(\{\pm1\}\): for norm \(1\), the class is represented by \(\pm1\); for norm \(11\), by \(\pm\sqrt{-11}\).

Since \(11\mid n\), \(\delta(n)=2\). Theorem 18.4(iii) therefore gives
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
\ell_{11}=v_{11}(n)\log11=\log11.
\]
Put \(L=\ell_2\ell_7\ell_{11}\). Numerically,
\[
L=12.9371450389\ldots,\quad
6L=77.6228702332\ldots,\quad
12L=155.2457404664\ldots.
\]

## 2. The apparent factor-two discrepancy is resolved

Proposition 17.2 gives the third-order contribution **per pair**
\[
6L=6(2\log2)(2\log7)(\log11).
\]
Section 18.3 says that there are two pairs, each contributing
\[
3(2\log2)(2\log7)(2\log11).
\]
These expressions are identical, because
\[
3(2\log2)(2\log7)(2\log11)
=6(2\log2)(2\log7)(\log11)
=6L.
\]
The extra factor \(2\) inside the page-36 display is already accounted for by its writing \(2\log11\), whereas the local convention in Proposition 17.2 defines \(\ell_{11}=\log11\). It must not be inserted a second time.

Using the exact pair count (1), the aggregate is
\[
2\cdot6L=12L=155.2457404664\ldots,
\]
which is precisely the value \(155.25\) reported in §18.3. The stated \(0.58\%\) proportion is therefore consistent with the exact count and the local normalization.

## 3. Leibniz coefficient

The coefficient \(6=3!\) is also the raw Leibniz coefficient when three vanishing local factors have first derivatives \(\ell_2,\ell_7,\ell_{11}\):
\[
\left.\frac{d^3}{ds^3}
(F_2(s)F_7(s)F_{11}(s))\right|_{s=0}
=6F_2'(0)F_7'(0)F_{11}'(0).
\]
The ramified factor at \(11\) has first derivative \(\log11\), not \(2\log11\). With this convention, Proposition 17.2, Theorem 18.4, and the explicit §18.3 example agree.

## 4. Status

**Closed:** the first \(|S|=3\) coefficient at \((m,n,S)=(5447,154,\{2,7,11\})\) has no factor-two inconsistency. The exact pair count is \(2\); the per-pair weight is \(6\ell_2\ell_7\ell_{11}\); the aggregate is \(155.2457\ldots\).

This check does not solve the global moduli interpretation in Question 17.5, nor the coefficientwise analytic regularization in Conjecture 17.4(a). It removes one possible normalization objection and confirms that the ramified-\(11\) convention must be preserved exactly.
