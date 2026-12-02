# BSD 389a1: independent exact-rational real period and regulator certificates; rank-two quotient window


> **2026-12-02 proof-strength correction.** Given the independently certified interval (9), for EACH fixed \(D\in[1,12988]\) one has the two-way equivalence
> \[
> \boxed{D\Xi_E\in\mathbf Z\iff\Xi_E=1.}
> \]
> The reverse implication is immediate; the forward one is the integer-sandwich argument. Therefore the proposed \(1600\Xi_E\in\mathbf Z\) condition is NOT an independently easier version of the exact complex analytic equality: at the attained interval precision it is ALREADY LOGICALLY EQUIVALENT to that equality. Degree 40 does not prove it. Even an equality \(\Xi_E=1\) does NOT prove Sha-finiteness. See [infinite supersingular obstruction and bounded-denominator equivalence](bsd389_INFINITE_supersingular_coverage_obstruction_and_rationality_equivalence_2026-12-02.md) for this audit.


**2026-12-02. Two new executed exact arithmetic certificates.** 
This closes the previously **uncertified period/regulator intervals** used for the rational-reconstruction test. It does NOT prove that the BSD quotient is rational, has bounded denominator, or that Sha is finite.

The three code dependencies, all Python standard library, are:

1. [Exact Néron real period via AGM](../verification/bsd389_real_period_agm_cert_2026_12_02.py).
2. [Exact rank-two Néron–Tate regulator via duplication and resultant](../verification/bsd389_real_regulator_resultant_cert_2026_12_02.py).
3. [Combined conditional rational-reconstruction gate](../verification/bsd389_full_archimedean_reconstruction_gate_2026_12_02.py), using the previously independently certified analytic coefficient [exact Mellin integral](../verification/bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py).

**Reproduce:**
~~~bash
python3 verification/bsd389_real_period_agm_cert_2026_12_02.py
python3 verification/bsd389_real_regulator_resultant_cert_2026_12_02.py
python3 verification/bsd389_full_archimedean_reconstruction_gate_2026_12_02.py
~~~

## A. Exact period proof, including the factor of two

For \(E:y^2+y=x^3+x^2-2x\), set \(Y=y+1/2\), so
\[
Y^2=P(x)=x^3+x^2-2x+1/4,\qquad
\omega_E=\frac{dx}{2Y}.
\]
The cubic discriminant is \(389/16>0\), hence the *minimal curve discriminant is \(+389\)*. There are THREE real roots \(e_3<e_2<e_1\) and TWO connected components of \(E(\mathbf R)\).

The full positive Néron real period for BSD (integral over BOTH components, consistent with the LMFDB period convention) is
\[
\boxed{\Omega_E
=2\int_{e_1}^{\infty}\frac{dx}{\sqrt{(x-e_1)(x-e_2)(x-e_3)}}
=\frac{2\pi}{\operatorname{AGM}(\sqrt{e_1-e_3},\sqrt{e_1-e_2})}.}\tag{1}
\]
The factor 2 is compulsory: using only the identity component would produce half the BSD real period.

The script isolates each root by 145 *exact rational* bisection steps on disjoint sign-change intervals \([-3,-2]\), \([0,1/2]\), \([3/4,1]\). It evaluates \(\pi\) from a rational Machin/arctangent enclosure, square roots by integer isqrt with outward endpoints, then applies 10 outward-enclosed AGM iterations. It proves using rational comparisons:
\[
\boxed{
4.9804<\Omega_E<4.9805.
}\tag{2}
\]
It also proves the much sharper exact rational window
\[
\boxed{
4.98042512171011014<\Omega_E<4.98042512171011016.
}\tag{3}
\]
No decimal value of LMFDB is used as an input.

## B. A uniform height-error theorem for this specific curve

For a coprime rational x-coordinate \(x=A/B\), duplication on this Weierstrass model is the homogeneous degree-four map
\[
x(2P)=F(A,B)/G(A,B),
\]
\[
F=A^4+4A^2B^2-2AB^3+3B^4,\qquad
G=4A^3B+4A^2B^2-8AB^3+B^4.
\tag{4}
\]
The exact 7-by-7 Sylvester determinant of \(F(t,1),G(t,1)\) computed independently by Bareiss elimination equals
\[
\boxed{\operatorname{Res}(F(t,1),G(t,1))=389^2=151321.}\tag{5}
\]
For \(\gcd(A,B)=1\), if a prime divides \(B\) it cannot divide \(F(A,B)\); if it does not divide \(B\), the Bézout resultant identity bounds its common valuation in \(F,G\). Therefore
\[
\gcd(F(A,B),G(A,B))\mid389^2.
\]

For \(M=\max(|A|,|B|)\), the weighted AM–GM inequality \(2|A||B|^3\le(A^4+3B^4)/2\) gives
\[
F(A,B)\ge\tfrac12M^4,
\]
while the coefficient sums give \(\max(|F|,|G|)\le17M^4\).
Thus the **reduced** naïve logarithmic x-height \(h_x(P)=\log\max(|A|,|B|)\) satisfies
\[
-\log(2\cdot389^2)\le h_x(2P)-4h_x(P)\le\log17.
\]
Both absolute values are less than 13, using exact rational lower bounds for \(e^{13}\) and \(e^3\). Summing the resulting geometric tail gives for each \(n\ge0\):
\[
\boxed{
\left|H(P)-\frac{h_x(2^nP)}{4^n}\right|
\le\frac{13}{3\,4^n},
}\tag{6}
\]
where \(H(P)=\lim_{n\to\infty}4^{-n}h_x(2^nP)\) is the standard height convention used for the published BSD regulator of 389a1.

This error estimate is *uniform in P*, not a numerical heuristic, and does not use Sha or BSD.

## C. Exact regulator certificate from ten doublings of the actual generators

For the established saturated rank-two Mordell–Weil basis
\[
P=(0,0),\qquad Q=(1,0),\qquad P+Q=(-2,-1),
\]
the script iterates (4) exactly 10 times for each x-coordinate; intermediate integers have up to 1,392,900 bits, but all arithmetic is exact. It encloses \(\log M\) by extracting a rational leading mantissa and applying a positive \(\operatorname{atanh}\) series with rational remainder. No floating-point number is used to prove an inequality.

The independently executed enclosures are (rounded display endpoints only):
\[
\begin{aligned}
0.3269966299&<H(P)<0.3270048951,\\
0.4767074147&<H(Q)<0.4767156799,\\
0.9207534694&<H(P+Q)<0.9207617347.
\end{aligned}
\]
The Néron–Tate bilinear pairing is
\[
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}2.
\]
Therefore the regulator in the LMFDB/BSD normalization is
\[
\boxed{
\operatorname{Reg}(E)
=H(P)H(Q)-B(P,Q)^2.
}\tag{7}
\]
Exact endpoint arithmetic certifies:
\[
\boxed{
0.1524560923844<\operatorname{Reg}(E)<0.1524641863095.
}\tag{8}
\]
In particular, the previously informal coarse interval
\(0.15245<\operatorname{Reg}(E)<0.15247\)
is now *proved*. As always, this assumes the established saturated MW generator certificate (not re-proved by this height script).

## D. Combination with the previously proved second Mellin-moment window

The existing independent exact integral certificate yields
\[
\frac{759278}{10^6}<\frac{L''(E,1)}2<
\frac{759354}{10^6}.
\]
Together with (3), (8), and positivity:
\[
\boxed{
0.9999230069151<\Xi_E
:=\frac{L''(E,1)}{2\Omega_E\operatorname{Reg}(E)}
<1.0000761857286.
}\tag{9}
\]
The displayed decimals are outward truncations of rigorously computed **rational** inequalities; the Python code itself performs the checks with exact Fraction endpoints.

**Exact rational-reconstruction theorem for the new window.** For any integer \(D\) with \(1\le D\le12988\),
\[
\boxed{
D\Xi_E\in\mathbf Z \quad\Longrightarrow\quad\Xi_E=1.
}\tag{10}
\]
Indeed \(1-1/D<\Xi_E<1+1/D\) holds throughout this stated range by exact rational comparisons. The endpoint \(D=12988\) is the largest integer satisfying the test for the *present* three interval bounds; at \(D=12989\) the lower inequality fails.

**MAJOR UNPROVED INPUT:** No theorem constructed here establishes \(\Xi_E\in\mathbf Q\) or \(D\Xi_E\in\mathbf Z\) for any specified \(D\). In particular degree 40 and exterior-square factor 1600 do **not** show \(1600\Xi_E\in\mathbf Z\). The conditional theorem (10) is not BSD and does not imply Sha-finiteness.

## E. What is conclusively closed and what is not

- **Closed computationally and rigorously:** the full BSD-normalized real period, the rank-two canonical-height regulator to explicit rational intervals, and the combined strong analytic quotient window. This removes numerical accuracy/normalization as a blocker for *testing a proposed arithmetic rationality theorem*.
- **Not closed:** a non-circular global rational/motivic comparison that forces an explicit denominator for \(\Xi_E\); the prime-uniform integral Selmer comparison proving finite Sha; the resulting exact equality of the complex leading term.
- **Research priority:** do NOT spend more time improving real decimals. Construct the actual rational motivic element / derived Kato–Selmer determinant comparison with a proof of rational descent and primitivity. Both the numeric equality and algebraic rank-two MW lattice are already certified.

### Sources / dependencies
- [LMFDB: 389a1](https://www.lmfdb.org/EllipticCurve/Q/389a1/), used to check normalization only (degree 40; minimal discriminant +389; real period; full MW generators; regulator).
- [Prior exact second Mellin-moment certificate](bsd389_global_rank2_archimedean_exact_interval_and_denominator_reconstruction_2026-12-02.md).
- [Prior global diagonal Fitting obstruction](bsd389_global_diagonal_Fitt_intersection_exact_criterion_2026-11-01.md).
