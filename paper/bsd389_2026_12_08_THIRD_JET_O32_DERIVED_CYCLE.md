# BSD 389a1 — 8 December 2026: third-jet factorization and the O(3,2) derived-cycle candidate

## Purpose and status

This note makes a new structural reduction of the missing global comparison. It proves the exact third-order Taylor identities behind the pair and three-prime coefficients, and identifies a natural dimension-three orthogonal Shimura geometry for a derived-cycle realization.

It does **not** construct the derived arithmetic cycle or prove BSD. The geometric realization stated below is a precise research target, not a theorem.

## 1. The incoherent adjoint datum and its coherent neighbors

For a triple \(S=\{q_1,q_2,q_3\}\) of distinct finite inert primes, let \(\mathbb B_{S,v}\) be the local quaternion algebra which is division at the three \(q_i\) and split at every other place, including infinity. Its Brauer invariant sum is
\[
\sum_v\operatorname{inv}_v(\mathbb B_{S,v})
=3\cdot\frac12=\frac12\pmod{\mathbb Z},
\]
so the datum is incoherent.

Let
\[
V_{S,v}=\mathbb B_{S,v}^{\,0},\qquad Q_v(x)=-\operatorname{nrd}(x).
\]
The product of the ternary Hasse invariants is \(-1\), as for the incoherent quaternion datum.

Let \(H\) be a split hyperbolic plane and put
\[
W_{S,v}=V_{S,v}\oplus H.
\]
At infinity, \(V_{S,\infty}\) has signature \((2,1)\), hence
\[
\operatorname{sig}(W_{S,\infty})=(3,2).
\]
Adding the split hyperbolic plane does not change the global incoherence sign: its local Hasse invariant is \(1\), and the extra Hilbert-symbol factors have product \(1\) by Hilbert reciprocity.

For each \(q_i\), flip the quaternion invariant at \(q_i\). The coherent neighbor is a global quaternion algebra \(B_{S,q_i}\) ramified exactly at \(S\setminus\{q_i\}\), split at infinity. Thus
\[
W_{S,q_i}=B_{S,q_i}^{\,0}\oplus H
\]
is a rational quadratic space of dimension \(5\) and signature \((3,2)\). Its orthogonal Shimura variety has complex dimension \(3\). The three varieties, one for each coherent neighbor, form the natural coherent-neighbor family. The isogeny-decorated transition correspondences between them still have to be constructed; only then does this family become the required groupoid.

This construction does not transfer the weight-two representation of \(E\) to a division quaternion algebra. The \(f\otimes f\) projection must remain on the split modular source; the coherent neighbors are geometric local models only.

## 2. Exact third-jet identity for Monroe's pair coefficient

For a decorated pair \(\gamma\), write
\[
G_\gamma=g_0(u_\gamma),\qquad
A_\gamma(s)=g(u_\gamma,s)
=G_\gamma+g_2(u_\gamma)s^2+O(s^4).
\]
The evenness follows from the Kummer-period involution. The exact period is
\[
\Gamma(1+s)\Gamma(1-s)A_\gamma(s)
=
\Pi_{u_\gamma}(s),
\]
where
\[
\Pi_u(s)=\int_0^1
\left(\frac{t(u+t)}{u(1-t)}\right)^s\frac{dt}{u+t}.
\]

Let
\[
C_\gamma=\gamma_{\!E}^{\,2}+\zeta(2)+\lambda(\gamma)
\]
with \(\lambda(\gamma)\) the exact finite local profile from the pair ideal. Define the normalized *formal third jet*
\[
D_\gamma(s)
=s\exp\!\left(\frac{C_\gamma}{2}s^2\right)
=s+\frac{C_\gamma}{2}s^3+O(s^5).
\]
This jet is determined by the universal gamma normalization and the pairwise ideal valuations; it contains no \(L\)-value.

The product rule gives
\[
\begin{aligned}
(A_\gamma D_\gamma)'''(0)
&=A_\gamma(0)D_\gamma'''(0)
  +3A_\gamma''(0)D_\gamma'(0)\\
&=3C_\gamma G_\gamma+6g_2(u_\gamma).
\end{aligned}
\]
Therefore
\[
\boxed{
(A_\gamma D_\gamma)'''(0)
=
6g_2(u_\gamma)
+3\bigl(\gamma_{\!E}^{\,2}+\zeta(2)+\lambda(\gamma)\bigr)
g_0(u_\gamma).
}
\]
This is exactly the per-pair third-order coefficient. In particular, the archimedean second jet and the finite second-moment profile are not independent correction terms: they are the two Leibniz contributions to one normalized third jet.

## 3. Exact support rule for the three-prime terms

For each inert prime \(q\), let its normalized simple local factor have first jet
\[
F_q(s)=\ell_qs+O(s^3),\qquad \ell_q=2m_q\log q.
\]
For a set \(S\) of distinct such primes,
\[
F_S(s)=\prod_{q\in S}F_q(s).
\]
If \(|S|=3\), then
\[
\boxed{
F_S'''(0)=6\prod_{q\in S}\ell_q.
}
\]
If \(|S|\ge5\), then \(F_S(s)=O(s^5)\), so \(F_S'''(0)=0\).

Thus the third jet has exactly the two support types seen in the pair expansion:
- a single pair stratum, where one simple zero is combined with a second-order archimedean/local correction;
- a three-prime stratum, where three simple local zeros contribute \(3!=6\).

There is no third-order contribution from five or more distinct simple local zeros. This is a formal consequence of Taylor order, not an additional prime-by-prime computation.

## 4. The derived arithmetic object now required

The natural candidate is a *third derived arithmetic theta class* on the coherent-neighbor family, with its isogeny-decorated transition correspondences
\[
\{\mathscr X_{S,q_1},\mathscr X_{S,q_2},\mathscr X_{S,q_3}\},
\qquad \dim \mathscr X_{S,q_i}=3,
\]
with the following prescribed realizations:

1. **Finite first jets:** at \(q_i\), a derived local special-cycle class whose determinant section has first coefficient \(\ell_{q_i}\).
2. **Finite second moments:** the local determinant metric/jet must recover the summands of \(\lambda(\gamma)\), including the split, inert, and \(11\)-adic terms.
3. **Archimedean second jet:** its Green realization must be \(g_2(u_\gamma)\), with \(u_\gamma=389n/(11m)\) and the exact trilogarithmic expression already derived.
4. **Pairwise integral coefficient:** the lattice and multiplicity must be the relative-trace lattice \(\Lambda_\gamma\), with its exact index \(I_\gamma\) and determinant defect; the isogeny decoration must be retained.
5. **Hecke projection:** after projection from the split modular source, its arithmetic determinant pairing must land in \((\det U)^{\otimes2}\) as \(c_E\delta_U\), with \(c_E=\operatorname{Reg}_{\mathbb Q}(E)\).
6. **Finite global determinant:** the same class must account for the complete Selmer/Tamagawa/torsion factor, including the full Tate–Shafarevich contribution.

The first four items specify the local and archimedean third jet. The last two are the genuinely global arithmetic comparison.

## 5. Relation to established arithmetic Siegel–Weil theorems

For a quadratic space of signature \((m,2)\), Bruinier–Yang prove arithmetic-degree formulas for top-degree special cycles and the central *first derivative* of an incoherent Siegel Eisenstein series in the stated cases. Taking \(m=3\) gives the correct dimension-three orthogonal geometry, but their first-derivative theorem does not automatically give the third-order derived intersection required here. A higher-order arithmetic Siegel–Weil/derived-intersection theorem is needed.

Likewise, arithmetic theta lifts on modular curves give a rank-one height/first-derivative formula, but that result does not by itself provide the rank-two \(L''(E,1)\) determinant comparison. The relevant modularity conjecture in the higher-cycle setting must not be silently treated as proved.

## 6. Exact conclusion

**Proved in this note:** the pair coefficient is exactly one third-jet product; the three-prime coefficient is exactly the product of three first jets; the vanishing for five or more simple local factors follows from order of vanishing; and the incoherent adjoint datum has coherent dimension-three neighbors of signature \((3,2)\).

**Not proved:** the existence of the derived arithmetic theta class on the coherent-neighbor family, the construction of its transition correspondences and canonical gluing, its Hecke-equivariant integral realization, or the equality of its arithmetic determinant with the Néron–Tate determinant.

The next proof is therefore sharply formulated: construct that third derived class and prove its arithmetic degree/determinant identity independently of \(L(E,s)\). This is the only route opened here; no local prime list or numerical interval can substitute for it.
