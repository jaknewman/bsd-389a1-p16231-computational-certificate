# BSD 389a1 — 7 December 2026: one incoherent adjoint datum organizes all pair types

## 1. The three-prime and two-prime algebras are neighbors, not separate constructions

Fix \(S=\{q_0,q_1,q_2\}\). Define an incoherent quaternionic datum over \(\mathbf Q\) by its local algebras
\[
\mathbb B_{S,v}=
\begin{cases}
\text{the division quaternion algebra over }\mathbf Q_v,&v\in S,\\
M_2(\mathbf Q_v),&v\notin S,
\end{cases}
\]
including \(v=\infty\), where the algebra is split. The sum of local Brauer invariants is
\[
\sum_v\operatorname{inv}_v(\mathbb B_{S,v})
=3\cdot\frac12=\frac32\equiv\frac12\pmod{\mathbf Z}.
\]
Thus no global quaternion algebra has these localizations.

For each place \(v\), flip exactly the local invariant at \(v\). The resulting neighboring quaternion algebra \(B_S(v)\) is coherent. The neighbors relevant to the third-order pair decomposition are:
\[
\operatorname{Ram}B_S(\infty)=S\cup\{\infty\},
\qquad
\operatorname{Ram}B_S(q_i)=S\setminus\{q_i\}.
\]
Therefore:
- the definite three-prime algebra \(B_S\) is the neighbor at infinity;
- each indefinite two-prime algebra \(C_{S\setminus\{q_i\}}\) is the neighbor at the omitted finite prime \(q_i\).

This is exactly the neighboring-algebra construction for an incoherent quaternionic datum: changing one local invariant turns the incoherent collection into a global coherent quaternion algebra.

## 2. The adjoint ternary quadratic space is canonical

At every place put
\[
V_{S,v}=\mathbb B_{S,v}^{\,0}
=\{x:\operatorname{trd}(x)=0\},\qquad
Q_v(x)=-\operatorname{nrd}(x).
\]
This is a ternary quadratic space. Its even Clifford algebra is the corresponding quaternion algebra (up to the standard opposite-algebra convention), and its invariant bilinear form is the reduced-trace form on the adjoint representation.

The local Hasse invariant of \(V_{S,v}\) is the product of the quaternion Hasse invariant with \((-1,-1)_v\). Since the product of the latter Hilbert symbols over all places is \(+1\), the product of the Hasse invariants of the \(V_{S,v}\) is \(-1\). Hence the ternary spaces are themselves incoherent: there is no global rational ternary quadratic space with all these localizations.

The split real member is
\[
V_{S,\infty}\simeq\mathfrak{sl}_2(\mathbf R),
\]
with signature \((2,1)\). The neighboring real-flipped space is negative definite and is the trace-zero space of the Hamilton quaternion algebra. This is why the real place has two geometrically different realizations in Monroe's decomposition: the indefinite hyperbolic \(g_2\)-term and the compact angular dilogarithm.

## 3. Exact match with Monroe's coherent pair types

The pair decomposition in the third derivative now has a single organizing datum:

| Local flip | Coherent algebra | Pair geometry | Contribution |
|---|---|---|---|
| \(v=\infty\) | definite \(B_S\), ramified at \(q_0,q_1,q_2,\infty\) | compact CM pairs / three-prime Eichler order | \(6\prod_{q\in S}\ell_q\) |
| \(v=q_i\) | indefinite \(C_{S\setminus\{q_i\}}\), ramified at the other two finite primes | hyperbolic CM pairs | \(g_2\), with the corresponding finite squared-length weights |

For \(|S|=1\), the same rule gives the definite one-prime neighbor at infinity and the split-at-infinity neighbor after flipping the finite prime. Thus the \(|S|=1\) and \(|S|=3\) compact/indefinite cases are organized by the same local-invariant switch.

The already established three-prime centralizer realization supplies the moduli interpretation on the \(v=\infty\) neighbor. The two-prime indefinite algebras supply the hyperbolic realizations on the \(v=q_i\) neighbors.

## 4. The third-order coefficient is the Leibniz expansion of the incoherent local product

Let \(W_{T,v}(s)\) denote the local Whittaker factor for a coefficient \(T\) and a section attached to \(V_{S,v}\). The global incoherent coefficient is the product
\[
W_T(s)=\prod_v W_{T,v}(s).
\]
At each of the three vanishing finite places, the normalized first derivative is the Gross length:
\[
W_{T,q}'(0)=\ell_q.
\]
If the three factors vanish simply, their contribution to the third derivative is exactly
\[
\left.\frac{d^3}{ds^3}
\prod_{q\in S}W_{T,q}(s)\right|_{s=0}
=3!\prod_{q\in S}\ell_q
=6\prod_{q\in S}\ell_q.
\]
This is Monroe's definite \(|S|=3\) term, including its factor \(6\), without inserting that factor by hand.

When derivatives fall more than once at a single finite place, the local second/third moments give the squared Gross-length weights. At infinity, the third derivative of the archimedean Whittaker factor contains \(6g_2\) and the lower-order \(g_0\)-correction; on the compact neighbor it gives the angular dilogarithm. Thus the local formulas in the pair decomposition are exactly the types of terms expected from the product-rule expansion of one incoherent local coefficient.

The exact identification of Monroe's normalized local factors with the Whittaker sections of this adjoint ternary datum is still to be proved. The derivative product rule itself is formal.

## 5. The single global construction suggested by this organization

The appropriate object is not a product of ordinary Chow cycles on \(X_0(389)^2\). It is a **derived arithmetic theta/relative-trace kernel for the incoherent adjoint ternary datum** \(V_S=\{V_{S,v}\}\), with:
1. the split modular \(f\otimes f\) projector retained on the source;
2. the coherent neighbors \(B_S(\infty)\) and \(B_S(q_i)\) used only for the corresponding CM-pair realizations;
3. finite local Whittaker derivatives equal to the Gross lengths and their higher moments;
4. real local realization equal to the \(g_2\)/compact dilogarithm terms;
5. a global arithmetic height realization on the Mordell–Weil determinant line.

The local Jacquet–Langlands obstruction is respected: this construction does **not** transfer the unramified representation \(f\) directly to the division algebras. The automorphic \(f\otimes f\) remains on the split modular source; the neighboring quaternionic curves are the geometric local realizations of the incoherent adjoint datum.

The desired higher arithmetic Siegel–Weil identity would then identify the third derivative of this incoherent kernel with
\[
\det H_{\mathrm{NT}}(E(K))
\]
in the BSD normalization. Under the already established \((2,1)\) character decomposition, this is equivalent to the rank-two determinant comparison on \(E(\mathbf Q)\) times the rank-one Gross–Zagier factor for \(E^{-11}\).

## 6. What this closes and what it does not

**Closed:** the three-prime definite and two-prime indefinite quaternion algebras are the coherent neighbors of one explicitly defined incoherent local quaternionic datum; their trace-zero spaces form the corresponding incoherent adjoint ternary datum; the factor \(6\prod\ell_q\) is exactly the third-order Leibniz term.

**Still open:** construct the derived arithmetic theta/relative-trace class for this incoherent datum and prove that its finite and archimedean realizations assemble to the Néron–Tate determinant. The neighbor construction organizes the missing theorem but is not itself that theorem.

## References

- B. H. Gross, *Incoherent definite spaces and Shimura varieties* (2018), especially §§1–4: neighboring quaternion algebras \(B(v)\), trace-zero ternary spaces, Hasse invariants, and incoherence. https://people.math.harvard.edu/~gross/preprints/incoherent.pdf
- S. M. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p=5*, Version 15, §§16–18. https://doi.org/10.5281/ZENODO.24812054
- Existing project note: \`bsd389_2026_12_07_TRIPLE_PRIME_RIBET_CENTRALIZER_REALIZATION.md\`.
