# BSD 389a1 — corrected left-hand finite term for the definite triple

Date: 2026-12-11

## Scope

This note corrects the determinant bookkeeping for the explicit definite pair
with
\[
S=\{7,13,19\},\quad d=n=1729,\quad m=61154,
\]
\[
a'=10+\omega,\quad b'=1,\quad
\gamma=-(a'+b'j)/\sqrt{-11}.
\]

The correction is important: this is a **definite three-prime pair**. Its third-order contribution is the product of three one-prime Gross lengths. It is not an indefinite pair carrying the archimedean \(g_2\)-Green term, and its local legs are not the rank-three He–Zhu intersection complexes at a single prime.

## 1. The actual three-prime coefficient

For a vanishing inert prime \(q\in S\), Monroe defines
\[
m_q=\frac{v_q(n)+1}{2},\qquad
\ell_q=2m_q\log q.
\]
Here \(v_7(n)=v_{13}(n)=v_{19}(n)=1\), so
\[
m_7=m_{13}=m_{19}=1,
\qquad
\ell_7=2\log7,\quad
\ell_{13}=2\log13,\quad
\ell_{19}=2\log19.
\]

The exact \(|S|=3\) term in the definite-pair formula is
\[
6\prod_{q\in S}\ell_q.
\]
Consequently the contribution of this pair is
\[
\boxed{48\log7\log13\log19.}
\]
There is no separate \(g_2\)-term in this \(|S|=3\) contribution. The \(g_2\)-Green term belongs to the indefinite-pair sector; the compact definite sector with \(|S|=1\) has its own angular dilogarithm term. See Monroe v15, §§16.5–17.2.

## 2. Exact finite determinant already present in the relative-trace complex

For the same \(\gamma\), the saturated relative-trace complex is
\[
K_\gamma^{\mathrm{lin}}=
[L^\sharp\xrightarrow{\Phi_\gamma}\mathfrak{sl}_2(\mathbb Z)]
\]
in degrees 0 and 1. In the integral bases fixed in the companion note, its matrix is
\[
N=
\begin{pmatrix}
-61154&1284121&1223080\\
305657&-16508190&-16201855\\
122308&-1223080&-1100998
\end{pmatrix}.
\]
Exact Smith reduction gives
\[
\operatorname{SNF}(N)=
\operatorname{diag}(1,672581,152003306),
\]
where
\[
672581=7\cdot13\cdot19\cdot389,
\]
\[
152003306=2\cdot7\cdot13\cdot19\cdot113\cdot389.
\]

Thus for each \(q\in\{7,13,19\}\),
\[
H^1(K_\gamma^{\mathrm{lin}})_{(q)}
\simeq (\mathbb Z/q\mathbb Z)^2,
\qquad
\operatorname{length}_{\mathbb Z_q}
H^1(K_\gamma^{\mathrm{lin}}\otimes\mathbb Z_q)=2.
\]
In particular,
\[
\log\#H^1(K_\gamma^{\mathrm{lin}})_{(q)}
=2\log q
=\ell_q.
\]
This is an exact match of the local determinant valuation with the normalized Gross length at all three vanishing primes.

The global finite determinant ideal of this complex is
\[
\boxed{
\mathfrak a_\gamma^{\mathrm{lin}}
=2\cdot7^2\cdot13^2\cdot19^2\cdot113\cdot389^2\,\mathbb Z.
}
\]
In particular, its three \(S\)-components already have exactly the valuations required by the three Gross legs. No additional factors \(q^{2(q-2)}\) are required for this definite-triple term.

## 3. Correct determinant/degree functional

The local determinant degrees of \(K_\gamma^{\mathrm{lin}}\) at the three primes are exactly
\[
\deg_q^{\mathrm{Gross}}(K_\gamma^{\mathrm{lin}})
:=\log\#H^1(K_\gamma^{\mathrm{lin}})_{(q)}
=\ell_q.
\]
Their symmetric third external product is therefore
\[
\boxed{
\mathfrak G^{(3)}_\gamma
=3!\prod_{q\in S}
\deg_q^{\mathrm{Gross}}(K_\gamma^{\mathrm{lin}})
=48\log7\log13\log19.
}
\]
This realizes the exact per-pair coefficient from one global \(\gamma\), rather than choosing three unrelated local lengths.

For this definite-triple summand, the archimedean third-order factor is the identity (norm 1): the third-order term is already the product above. This does not remove the archimedean \(g_2\) contribution from the separate indefinite-pair summands in the full kernel.

## 4. Correction to the previous He–Zhu insertion

The He–Zhu theorem concerns the derived intersection of three special divisors attached to a rank-three lattice in the product of two Drinfeld spaces at one fixed ramified prime. Its Euler characteristic is a different local invariant. It is not the one-prime Gross length \(\ell_q\) appearing in Monroe's definite \(|S|=3\) formula.

Therefore the earlier proposal to append
\[
T_q=[\mathbb Z\xrightarrow{q^{2(q-2)}}\mathbb Z]
\]
and to attach the \(g_2\)-metric to this same definite triple was a category/sector mismatch. Those additions are withdrawn for this summand. The He–Zhu complexes may be relevant to other local intersection problems, but they do not supply these three Gross legs.

## 5. Exact status

**Closed for this explicit definite pair, at determinant and degree level:**
- the global relative-trace perfect complex;
- its exact Smith form and finite determinant ideal;
- the three local lengths, each equal to the corresponding Gross length;
- the exact third-order coefficient \(48\log7\log13\log19\);
- the absence of an additional \(g_2\)-term in this definite-triple summand.

**Not claimed:** the Smith-form calculation alone does not produce a quasi-isomorphism from the relative-trace complex to a geometric totalization of the integral Morita/path complexes. It proves the exact determinant valuations, not a chain-level geometric identification. No Poincaré/Selmer comparison is addressed here.

## References

- S. M. Monroe, *Explicit Kolyvagin classes and the anticyclotomic Selmer module of the rank-two curve 389a1 at p = 5*, v15 (3 Dec 2026), §§16.5–17.2. In particular, §17.2 gives \(\ell_q=2m_q\log q\) and the \(|S|=3\) term \(6\prod_{q\in S}\ell_q\); §16.5 places \(g_2\) in the indefinite-pair sector.
- Q. He and B. Zhu, *Kudla–Rapoport conjecture for the product of Drinfeld spaces*, arXiv:2612.03101, Theorem 1.2.1: local derived intersections of rank-three special-cycle lattices on the product of Drinfeld spaces.
