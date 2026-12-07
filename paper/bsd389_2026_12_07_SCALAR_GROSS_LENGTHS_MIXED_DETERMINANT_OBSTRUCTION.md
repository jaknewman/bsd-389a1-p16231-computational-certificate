# BSD 389a1 — 2026-12-07 : scalar Gross lengths do not determine the mixed regulator

## 1. The divided-square determinant is a target, not a construction

Let M be a free rank-three lattice and D = det(M). The universal quadratic map
\[
\gamma_2:M\longrightarrow\Gamma^2(M),\qquad \gamma_2(nP)=n^2\gamma_2(P)
\]
gives a canonical integral map
\[
\delta_M:\Gamma^2(M)^{\otimes 3}\longrightarrow D^{\otimes 2}
\]
with
\[
\delta_M(\gamma_2(P_1)\otimes\gamma_2(P_2)\otimes\gamma_2(P_3))
=(P_1\wedge P_2\wedge P_3)^{\otimes2}.
\]
For a symmetric bilinear form H on M, its determinant tensor belongs to
\((D^\vee)^{\otimes2}\), and pairing it with \(\delta_M\) gives the Gram determinant
\[
\det(H(P_i,P_j)).
\]
This is a universal algebraic encoding of a determinant that is already defined. It does not construct an arithmetic pairing from Heegner or Ribet data.

## 2. Exact counterexample: individual scalar determinants do not determine a mixed determinant

For symmetric 3-by-3 matrices define
\[
\operatorname{MD}(A,B,C)=\frac16[t_1t_2t_3]\det(t_1A+t_2B+t_3C).
\]
Take
\[
A=B=I_3,\qquad
C_0=I_3,\qquad
C_1=\begin{pmatrix}1&1&0\\1&2&0\\0&0&1\end{pmatrix}.
\]
All four matrices are positive-definite integral matrices of determinant 1. Yet
\[
\operatorname{MD}(I_3,I_3,C_0)=1,
\qquad
\operatorname{MD}(I_3,I_3,C_1)=\frac{\operatorname{tr}(C_1)}3=\frac43.
\]
Indeed, with \(s=t_1+t_2\),
\[
\det(sI_3+t_3C_1)=s^3+\operatorname{tr}(C_1)s^2t_3+\cdots
=s^3+4s^2t_3+\cdots,
\]
so the coefficient of \(t_1t_2t_3\) is 8 and the mixed determinant is 8/6.

Therefore even the stronger hypothetical information
\[
\det H_{q_1}=\det H_{q_2}=\det H_{q_3}=1
\]
does not determine \(\operatorname{MD}(H_{q_1},H_{q_2},H_{q_3})\). Three scalar Gross lengths cannot determine the mixed determinant tensor merely by matching their product to local determinants.

## 3. The exact data required on the Mordell–Weil lattice

Use the established integral basis
\[
M=E(K)_{\rm free}=\mathbb ZP_1\oplus\mathbb ZP_2\oplus\mathbb ZS.
\]
A symmetric bilinear form \(H_q\in\operatorname{Sym}^2(M^\vee)\) has six independent entries. Equivalently, it is determined by the six diagonal quadratic evaluations
\[
Q_q(P_1),\ Q_q(P_2),\ Q_q(S),\
Q_q(P_1+P_2),\ Q_q(P_1+S),\ Q_q(P_2+S),
\]
where \(Q_q(P)=H_q(P,P)\). Its off-diagonal entries are recovered by
\[
H_q(P_i,P_j)=\frac{Q_q(P_i+P_j)-Q_q(P_i)-Q_q(P_j)}2.
\]
For an integral lift, the numerator must have the appropriate evenness; this parity is part of the integral comparison, not something to suppress.

Thus a meaningful Gross–Ribet lift must be a quadratic function
\[
Q_{q,\gamma}:M\longrightarrow R_q
\]
(or an equivalent tensor-valued construction), satisfying
\[
Q_{q,\gamma}(nP)=n^2Q_{q,\gamma}(P),\qquad
Q_{q,\gamma}(P+R)+Q_{q,\gamma}(P-R)
=2Q_{q,\gamma}(P)+2Q_{q,\gamma}(R),
\]
with the required integral polarization. The six evaluations above then define the full local form \(H_{q,\gamma}\). A single Gross lifting length \(\ell_{q,\gamma}\) is only one scalar and is not this form.

## 4. The one comparison theorem, now in its necessary tensor-valued form

The local canonical height forms \(H_q\) are available from the local canonical metrics on the Poincaré biextension; their sum is the global Néron–Tate form. This fact alone is not the desired theorem, because using those forms would make the regulator identity tautological.

The required non-circular construction is a map from the derived Gross–Ribet specialization to the full local quadratic form on the same lattice:
\[
\text{derived Gross--Ribet specialization at }(q,\gamma)
\longrightarrow
Q_{q,\gamma}\in\operatorname{Quad}(M),
\]
compatible with polarization, the integral Mordell--Weil lattice, and the level-389 \(f\)-orientation. It must then satisfy, for distinct auxiliary primes,
\[
\operatorname{MD}(H_{q_1,\gamma_1},H_{q_2,\gamma_2},H_{q_3,\gamma_3})
=\prod_{i=1}^3\ell_{q_i,\gamma_i}
\]
in Monroe's normalization. This equality is a target theorem, not a consequence of the scalar lengths.

The archimedean realization must be part of the same global construction and yield the prescribed \(g_2(u_\gamma)\) contribution. The integral Hecke comparison must still identify its \(f\otimes f\) coefficient with the modular lattice, where the previously established candidate denominator is 1600.

## 5. Status

Closed:
- the universal divided-square determinant map and its correct quadratic scaling;
- the exact obstruction showing scalar local determinants/lengths do not determine mixed determinants;
- the six-value criterion for a local rank-three quadratic form.

Not closed:
- construction of the tensor-valued Gross–Ribet lift from the derived Heegner data;
- its equality with local canonical height forms and its common archimedean normalization.

These are not additional independent projects. They are the precise local and archimedean faces of the single global arithmetic comparison required for the BSD conclusion. No BSD equality is claimed here.
