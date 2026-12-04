# BSD 389a1 — A universal exact K2 no-go: EVERY unramified symbol of TWO rational cusp modular units is a constant symbol

**4 December 2026. Proven entirely algebraically, independently of BSD, Sha and the analytic rank.** This closes a larger elementary motivic construction than the earlier pushforward-of-one-unit family, but **does not** prove the rank-two complex leading term. The exact argument is the tame symbol formula plus the rank-one unit group and the elementary Steinberg relation \(\{a,-a\}=0\).

## Setup: complete rational modular unit group

Let \(X=X_0(389)\), \(F=\mathbf Q(X)\), and let
\[
 H(z)=\left(\frac{\eta(z)}{\eta(389z)}\right)^6\in F^\times,
 \qquad \operatorname{div}H=97([0]-[\infty]).
\]
By the prime-level rational cuspidal class-group theorem, **every** rational cusp modular unit is
\[
 u=cH^m,\quad c\in\mathbf Q^\times,\;m\in\mathbf Z.
\]
Let a second be \(v=dH^n\), \(d\in\mathbf Q^\times\), \(n\in\mathbf Z\). They may be arbitrary nonzero units: there is no norm-one assumption or reference to the optimal quotient.

## THEOREM: unramified pair symbols are constant, hence have ZERO real regulator

**Theorem.** Assume the Milnor symbol
\[
 \{u,v\}\in K_2^M(F)
\]
has trivial tame residue at either one of the two cusps (equivalently, both). Then
\[
\boxed{\{u,v\}=\{c,d\}\quad\text{in }K_2^M(F).}\tag{1}
\]
In particular its real Beilinson regulator on the compact complex modular curve is **zero**. The conclusion applies to EVERY pair of rational modular units on X; it is not restricted to those of norm one along the degree-40 quotient E.

**Proof.** At the cusp infinity, \(v_\infty(H)=-97\). The tame symbol formula
\[
\partial_\infty\{f,g\}
 =(-1)^{v_\infty(f)v_\infty(g)}
   \left.\frac{f^{v_\infty(g)}}{g^{v_\infty(f)}}\right|_\infty
\]
gives, with \(q:=c^n/d^m\in\mathbf Q^\times\),
\[
 \partial_\infty\{u,v\}
 =(-1)^{97^2mn}q^{-97}
 =(-1)^{mn}q^{-97}.\tag{2}
\]
Triviality of the tame residue forces
\[
 q^{97}=(-1)^{mn}.
\]
Because 97 is odd and q is rational, the ONLY solution is
\[
 \boxed{q=(-1)^{mn}.}\tag{3}
\]
The tame symbol at the opposite cusp, \(v_0(H)=+97\), gives the same condition.

Expand using Milnor bilinearity and skew-symmetry:
\[
\begin{aligned}
 \{u,v\}
 &=\{cH^m,dH^n\}\\
 &=\{c,d\}+n\{c,H\}+m\{H,d\}+mn\{H,H\}\\
 &=\{c,d\}+\{c^n/d^m,H\}+mn\{H,H\}\\
 &=\{c,d\}+mn\big(\{-1,H\}+\{H,H\}\big).
\end{aligned}
\]
Here the notation is additive; equality of the final line follows from (3) and \(\{-1,H\}\) being 2-torsion. By the standard Steinberg consequence
\[
 \{H,-H\}=0
 \quad\text{and}\quad
 \{-1,H\}+\{H,H\}=\{-H,H\}=0,
\]
the additional term vanishes EXACTLY and (1) follows.

For a **constant** symbol \(\{c,d\}\) on \(X(\mathbf C)\), \(d\log c=d\log d=0\). Its real regulator one-form
\[
 \log|c|\,d\arg d-\log|d|\,d\arg c
\]
is identically zero. Hence the real Beilinson regulator of \(\{u,v\}\) on \(X(\mathbf C)\) vanishes. QED.

**Caution:** Merely asking that u and v have no zeros/poles away from the cusps does not ensure the SYMBOL has trivial tame residues at the cusps; the hypothesis must not be dropped. We have given the precise if-and-only-if condition (3) for that property.

## What this rules out, and what it does NOT rule out

The rank-two central coefficient of E=389a1 satisfies independently
\[
 A_E:=L''(E,1)/2\in(0.759278,0.759354),
\]
hence \(A_E>0\). No regulator of an **unramified two-modular-unit Milnor K2 class**, on this very X0(389), can equal A_E after multiplication by any finite period factor: its real regulator is identically ZERO.

This is an independently proved *structural* obstruction to a seemingly natural explicit modular Beilinson symbol. It strengthens the previous result that \(\operatorname{Cor}_{X/E}\{V,\phi^\ast g\}=0\) for any rational elliptic function g.

Crucially it does NOT exclude:
- rational functions on X that are not cuspidal modular units;
- higher Chow or motivic elements with a substantially different ramification/weight;
- arithmetic Néron biextension heights on the two actual rational points;
- a higher-rank Gross–Zagier style theorem comparing the central **second** complex derivative with the Néron–Tate determinant.

**THE FINAL COMPARISON IS STILL OPEN:**
\[
 \frac{L''(E,1)}{2}\overset{?}{=}
 \Omega_E\,{\rm Reg}(E).
\]
The missing ingredient is *not* this K2 symbol. Independent rational/integral descent of the rank-two leading period is still absent.

## Sources
- Previously proved complete unit group, order of cuspidal divisor and norm-one classification: [prior modular-unit proof](bsd389_2026_12_04_COMPLETE_NORM_ONE_MODULAR_UNIT_CLASSIFICATION_AND_K2_TRANSFER_NO_GO_FOR_COMPLEX_BSD.md)
- Milnor K2 tame symbols and Steinberg relations: https://stacks.math.columbia.edu/tag/0EAY
- Beilinson regulator orientation: https://perso.ens-lyon.fr/francois.brunault/recherche/index.html

**STATUS:** ALL_UNRAMIFIED_CUSP_MODULAR_UNIT_PAIR_K2_ARE_CONSTANT_PROVED; THEIR_REAL_REGULATORS_ZERO_PROVED; TRUE_ARCHIMEDEAN_RANK2_HEIGHT_COMPARISON_OPEN; EXACT_COMPLEX_BSD_OPEN.
