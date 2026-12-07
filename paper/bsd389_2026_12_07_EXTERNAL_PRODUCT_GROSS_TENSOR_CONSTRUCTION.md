# BSD 389a1 — 2026-12-07 : external-product construction of the local quadratic tensor

## 1. Pull back the Mordell–Weil points to the modular curve

Let
\[
\pi:X=X_0(389)\longrightarrow E
\]
be the optimal modular parametrization of degree 40. For \(P\in E(K)\), put
\[
D_P=\pi^*((P)-(O))\in\operatorname{Pic}^0(X_K).
\]
The map \(P\mapsto D_P\) is a homomorphism from \(E(K)\) to \(\operatorname{Pic}^0(X_K)\). For \(P,R\in E(K)\), the exterior product
\[
D_P\boxtimes D_R\in \operatorname{CH}^2(X_K\times X_K)
\]
is bilinear in \(P,R\).

On a regular arithmetic model \(\mathcal X\) and its product \(\mathcal Y=\mathcal X\times_{\mathbb Z}\mathcal X\), choose compatible arithmetic extensions (including Green data at infinity) of these divisor classes. The exterior product then has codimension two. A codimension-one arithmetic correspondence on \(\mathcal Y\) can be intersected with it to give an arithmetic zero-cycle/degree.

## 2. Candidate tensor-valued Gross specialization

For a prime q and \(\gamma\), let \(\mathcal Z_{q,\gamma}\) denote the oriented formal branch of the special quasi-isogeny divisor determined by the one-prime Ribet specialization \(\phi_{q,\gamma}\). If this branch is realized as a codimension-one correspondence on the arithmetic product (or its formal completion, with a compatible refined intersection theory), define
\[
H_{q,\gamma}(P,R)
=
\operatorname{Int}_q\!\left(
\mathcal Z_{q,\gamma},D_P\boxtimes D_R
\right).
\]
If the correspondence is symmetric under interchange of the two factors, this is a symmetric bilinear form. Otherwise replace it by its transpose-symmetrization and keep the resulting factor of 2 explicit.

Its diagonal
\[
Q_{q,\gamma}(P)=H_{q,\gamma}(P,P)
\]
is quadratic:
\[
Q_{q,\gamma}(nP)=n^2Q_{q,\gamma}(P),\qquad
Q_{q,\gamma}(P+R)+Q_{q,\gamma}(P-R)=2Q_{q,\gamma}(P)+2Q_{q,\gamma}(R).
\]
Thus it supplies all six entries of a symmetric form on
\[
M=E(K)_{\rm free}=\mathbb ZP_1\oplus\mathbb ZP_2\oplus\mathbb ZS.
\]
For example,
\[
H_{q,\gamma}(P_i,P_j)
=\frac{Q_{q,\gamma}(P_i+P_j)-Q_{q,\gamma}(P_i)-Q_{q,\gamma}(P_j)}2.
\]
The required 2-integrality is part of the arithmetic model/normalization.

This construction is substantially more concrete than assigning a tensor abstractly: the quadratic law comes from the exterior product of the actual pulled-back divisor classes, and the local form comes from intersection with the oriented quasi-isogeny correspondence.

## 3. Geometric origin of 1600

On the generic fibre, \(\pi\) is finite of degree 40, so the projection formula gives
\[
\pi_*\pi^*D=40D
\]
for divisors D on E. On the product,
\[
(\pi\times\pi)_*
(\pi^*D_P\boxtimes\pi^*D_R)
=40^2(D_P\boxtimes D_R)
=1600(D_P\boxtimes D_R).
\]
This is an exact generic-fibre explanation of the square of the modular degree. It does not by itself identify an archimedean coefficient or prove an integral extension over every bad fibre.

## 4. What this would have to prove

The local forms \(H_{q,\gamma}\) obtained this way must be compared with the local canonical Néron–Tate forms on M. In particular, for distinct auxiliary primes, the comparison must yield
\[
\operatorname{MD}(H_{q_1,\gamma_1},H_{q_2,\gamma_2},H_{q_3,\gamma_3})
=\prod_{i=1}^3\ell_{q_i,\gamma_i}
\]
in Monroe's normalization. This is stronger than matching one Gross length: it matches the full six-entry form on M.

The same arithmetic correspondence must have an archimedean Green component whose prescribed second-order contribution is \(g_2(u_\gamma)\). The finite formal branches, the level-389 orientation, the integral closures, and this Green component must descend from one global arithmetic correspondence. This is the single global reciprocity comparison; it is not established by the construction's formal bilinearity.

## 5. Status

Established algebraically:
- \(P\mapsto D_P\) is additive;
- the exterior product \(D_P\boxtimes D_R\) is bilinear;
- intersection with a fixed codimension-one correspondence therefore gives a bilinear candidate;
- the degree-40 push-pull gives the exact generic-fibre factor \(1600\).

Still unproved:
- the oriented local quasi-isogeny branches glue/algebraize as the required arithmetic correspondence with level-389 structure;
- the resulting six-entry local forms equal the canonical local height forms;
- the archimedean Green component is exactly Monroe's \(g_2\) with the same rational normalization.

No BSD closure is claimed. The candidate identifies a geometric source for the missing tensor-valued lift, but its global descent and comparison are the theorem still to prove.
