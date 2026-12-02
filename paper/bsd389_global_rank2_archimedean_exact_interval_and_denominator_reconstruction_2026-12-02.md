# BSD 389a1 — a fully rational/integer-certified complex second leading coefficient and an exact denominator reconstruction theorem

**2026-12-02. Verified script run in the current research environment.** This note closes the **numerical interval certification for the complex coefficient** \(L''(E,1)/2\), without assuming BSD. The strong BSD identity and global \(\Sha\)-finiteness remain unproved. The derived conditional rational-reconstruction lemma is exact; its hypotheses about rational denominators and about certified real height/period intervals must not be inferred from LMFDB decimals or modular degree.

## 1. Analytic identity (independent of BSD)

Let \(E:y^2+y=x^3+x^2-2x\) (conductor 389), and its normalized newform
\(f(z)=\sum_{n\ge1}a_n e^{2\pi i n z}\). Since the analytic order is exactly 2, the modular transformation of the Fricke eigenform gives the exact Mellin identity, as in the [earlier archimedean note](bsd389_rank2_second_mellin_moment_bockstein_obstruction_and_Cassels_Tate_2026-12-02.md):
\[
\boxed{A_E:=L''(E,1)/2=\kappa\int_1^\infty f(iy/\sqrt{389})(\log y)^2\,dy},
\qquad \kappa=2\pi/\sqrt{389}.
\]
It is an analytic formula, **not** a BSD leading-term comparison.

## 2. A new fully exact arithmetic interval certificate

**Theorem (machine-checkable with Python standard library only).**
\[
\boxed{\frac{759278}{10^6}<\frac{L''(E,1)}2<
\frac{759354}{10^6}.}\tag{1}
\]
Equivalently, \(0.759278<A_E<0.759354\). The complete verification script is:
[bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py](../verification/bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py).

**Reproduction**
~~~shell
python3 verification/bsd389_archimedean_moment_exact_integer_interval_2026_12_02.py
~~~

**Actual verified output (decimals are only diagnostic; all inequalities use Fraction and outward integer intervals):**
~~~
EXACT_PANEL_CHECKPOINT 5000 of 19800
EXACT_PANEL_CHECKPOINT 10000 of 19800
EXACT_PANEL_CHECKPOINT 15000 of 19800
EXACT_MELLIN_ENCLOSURE 0.7592786630548258 0.7593536765035594
EXACT_MELLIN_COARSE_PASS 759278/1000000 < Lsecond/2 < 759354/1000000
CERTIFIED_INTERPOLATION 3.75e-05 TAIL_N 4.1920101759716416e-15 TAIL_Y 6.724362644194525e-09
~~~

**Proof/audit of all bounds:**

- For each prime \(p\le100\), the program exhaustively counts \(E(\mathbf F_p)\) by checking the Weierstrass congruence in integers. It obtains \(a_p=p+1-\#E(\mathbf F_p)\), then all \(a_n\) for \(n\le100\) using the Hecke recurrence. Since \(389>100\), there is no bad prime within the truncated range.
- \(\pi\) lies in rigorous rational intervals derived from the Machin identity \(16\arctan(1/5)-4\arctan(1/239)\) and alternating-series remainders; \(\sqrt{389}\) lies between the integer-floor isqrt rational bounds with denominator \(10^{30}\). Thus \(\kappa\) is rationally enclosed and, in particular, \(3/10<\kappa<1/3\).
- Exponentials \(e^{-x}\), with \(0<x<1\), are enclosed by odd/even Taylor truncations (degrees 25 and 24). The values \(e^{-\kappa y}\) on the grid arise by interval multiplication from the two enclosed exponentials \(e^{-\kappa}\), \(e^{-\kappa/200}\).
- On the mesh \(1,1+1/200,\dots,100\), each \(\log y\) is enclosed by applying
  \[
  \log y=k\log2+2\sum_{j\ge0}\frac{z^{2j+1}}{2j+1},
  \quad z=\frac{y/2^k-1}{y/2^k+1}\in[0,1/3].
  \]
  The remainder after 25 terms is positive and less than \(10^{-23}\), bounded explicitly by a geometric series. All operations use outward-rounded **integers** on the exact scale \(10^{30}\), not hardware floating-point approximations.
- Write \(g(y)=(\log y)^2\). Since \(g''(y)=2(1-\log y)/y^2\), we have \(|g''(y)|\le2\) for \(y\ge1\). On intervals of width \(h=1/200\), the linear interpolation error is at most \(h^2/4\). Using \(|a_n|\le2n\) and \(e^{-\kappa}<3/4\), the **full** weighted integral interpolation error is less than
  \[
  \boxed{\varepsilon_{\rm interp}=\tfrac32h^2=0.0000375.}
  \]
- For each \(n\), the exponential integral against the linear interpolant is evaluated analytically and then enclosed using integer interval arithmetic. Writing \(S_j(y)=\sum_{n=1}^{100} a_ne^{-\kappa ny}/n^j\), the formula for a mesh interval \([a,b]\), \(b-a=h\), is
  \[
  g(a)(S_1(a)-S_1(b))
  +\frac{g(b)-g(a)}{\kappa h}
  \big(S_2(a)-S_2(b)-\kappa hS_1(b)\big).
  \]
- The full \(n>100\) remainder is bounded independently by
  \[
  \varepsilon_n\le \frac{4(3/4)^{101}}{(3/10)^2\,101^2(1-3/4)}
  <4.193\times10^{-15}.
  \]
  This follows from \((\log y)^2\le(y-1)^2\), \(|a_n|\le2n\), and \(\int_1^\infty e^{-xy}(y-1)^2dy=2e^{-x}/x^3\).
- The \(y>100\) tail over all coefficients is bounded by the geometric series:
  \[
  \varepsilon_y\le\frac{2(3/4)^{100}}{(1-(3/4)^{100})^2}
  \left(99^2+2\cdot99\cdot\frac{10}{3}+\frac{200}{9}\right)
  <6.725\times10^{-9}.
  \]
- All interval endpoints and the final comparison in (1) are computed with exact \`fractions.Fraction\` and outward integer operations. The concluding \`assert\` is an exact rational comparison.

This is a **rigorous finite coefficient certificate**, distinct from the LMFDB approximate special value \(0.759316500288426770\ldots\), which is consistent with the new independent enclosure.

## 3. Exact denominator reconstruction theorem

Define
\[
\Xi_E=\frac{L''(E,1)/2}{\Omega_E\,\operatorname{Reg}(E)}.
\]
Let \(D\in\mathbf Z_{>0}\). If both
\[
D\Xi_E\in\mathbf Z \tag{2}
\]
and
\[
1-\frac1D<\Xi_E<1+\frac1D \tag{3}
\]
are **independently proved**, then \(\Xi_E=1\): the integer \(D\Xi_E\) lies strictly between \(D-1\) and \(D+1\).

This exact implication allows one to replace a direct comparison of transcendental expressions by **(i) rationality with a controlled denominator** and **(ii) certified coarse analytic intervals**, potentially a more accessible arithmetic object.

### Fully exact arithmetic check for a speculative bound D=1600

The certified new coefficient enclosure (1) and the **as-yet-uncertified** broad intervals
\[
4.9804<\Omega_E<4.9805,\qquad
0.15245<\operatorname{Reg}(E)<0.15247
\tag{4}
\]
would together imply, by ordinary *exact rational* interval arithmetic,
\[
\frac{759278/10^6}{(49805/10^4)(15247/10^5)}
<\Xi_E<
\frac{759354/10^6}{(49804/10^4)(15245/10^5)}.
\]
Numerically these endpoints are approximately
\[
0.9998698472280894<\Xi_E<1.000121196638873,
\]
hence condition (3) would hold **for every integer D from 1 through 7683**, including 1600.

The broad intervals in (4) are supported by the LMFDB published **approximations**, not yet by an independent rigorous period/height interval certificate in this branch. Their certification is a concrete, separate small task; (1) is already certified.

**Most importantly, condition (2) is completely OPEN.** The modular degree \(40\), the rank-two exterior-power factor \(40^2=1600\), and the modular projector **DO NOT IMPLY** \(1600\Xi_E\in\mathbf Z\). This would require an independently proved motivic/height arithmetic rationality-plus-denominator theorem, not mere numerics or an assumed BSD formula. Picking \(D=1600\) is only a speculative test of a potential denominator bound; no such bound has been proved.

Even a proof of \(\Xi_E=1\) using (2)–(4) would **not by itself** show that \(\Sha(E/\mathbf Q)\) is finite. Thus global Sha support/control remains a separate objective.

## 4. Structural obstruction and appropriate next work

Source checks: Castella–Sano (Jan 2026), [refined Kurihara/Kolyvagin conjectures, Theorems A and B](https://arxiv.org/html/2601.14504), supplies strong fixed-prime Selmer/Kurihara comparisons for good ordinary or supersingular primes under its hypotheses. Macias Castillo–Sano (Mar 2026), [Theorem 3.4 and Corollary 3.5](https://arxiv.org/html/2603.23978), identifies Selmer-complex determinants with Stark systems under its hypotheses, but the existence of an abstract determinant basis is not an independently normalized derived zeta comparison. Neither gives (2) globally, nor produces the missing period/height rationality from the projector degree 40.

The genuinely new progress in this note is therefore **a fully exact archimedean coefficient enclosure**, including all transcendental approximation errors. It narrows the analytic problem to a specific arithmetic denominator/integral comparison condition; it does not pretend that the latter is solved or that Sha is finite.

**Next genuinely decisive arithmetic obligation:** independently construct a rational global determinant element whose \(p\)-adic specializations map to the real Selmer Fitting ideals uniformly, and prove its *complex* specialization produces the quotient \(\Xi_E\) with an explicit bounded denominator, without assuming Sha finiteness. The exact numerical test of any proposed bound is already ready.
