# BSD 389a1 — quadratic descent reduction: the rank-three BSD problem over K is equivalent to rank-two BSD over Q

**Date:** 2026-12-06

## Theorem

Let \(E=389a1/\mathbf Q\), \(K=\mathbf Q(\sqrt{-11})\), and \(E^D=E^{-11}\). Let \(\phi:E^D\to E\) be the twisting isomorphism over \(K\). The following exact identities have been established:

1. \(L(E/K,s)=L(E,s)L(E^D,s)\), with analytic orders \(2\) and \(1\).
2. \(E(K)=E(\mathbf Q)+\phi(E^D(\mathbf Q))\) on the free Mordell–Weil groups; the index is exactly one.
3. \(\Omega_{E/K}^{BSD}=\frac12\Omega_E^{BSD}\Omega_{E^D}^{BSD}\), including the global discriminant factor \(|D_K|^{-1/2}\).
4. \(\operatorname{Reg}_K(E)=\operatorname{Reg}_{\mathbf Q}(E)\operatorname{Reg}_{\mathbf Q}(E^D)\), using the absolute field-invariant Néron–Tate height and orthogonality of the \(+1\) and \(-1\) eigenspaces.
5. \(L'''(E/K,1)/3!=(L''(E,1)/2!)L'(E^D,1)\).

Consequently, if \(B_F\) denotes the arithmetic BSD quotient \(\#\Sha(F)\prod_v c_v/\#E(F)_{\rm tors}^2\), the rank-three BSD formula over \(K\) is exactly compatible with
\[
B_K=2B_{\mathbf Q}(E)B_{\mathbf Q}(E^D).
\]

## Proof of the Sha-finiteness reduction

Let \(A=\operatorname{Res}_{K/\mathbf Q}E\). Shapiro's lemma identifies
\[
\Sha(A/\mathbf Q)\simeq\Sha(E/K).
\]
The explicit isogeny
\[
\Psi:E\times E^D\longrightarrow A
\]
has finite kernel \(E[2]\). An isogeny induces maps on Tate–Shafarevich groups with finite kernel and cokernel (controlled by the finite kernel group scheme and its local conditions). Hence
\[
\Sha(A/\mathbf Q)\text{ is finite}
\quad\Longleftrightarrow\quad
\Sha(E/\mathbf Q)\times\Sha(E^D/\mathbf Q)\text{ is finite}.
\]
The twist \(E^D/\mathbf Q\) has analytic rank one, so its Sha is finite by Gross–Zagier–Kolyvagin. Therefore
\[
\boxed{
\Sha(E/K)\text{ is finite}
\quad\Longleftrightarrow\quad
\Sha(E/\mathbf Q)\text{ is finite}.
}
\]
The rank-three problem over \(K\) introduces no additional global Sha-finiteness problem beyond the original rank-two curve \(389a1/\mathbf Q\).

## Strategic consequence

This bypasses the need to prove a new rank-three higher Gross–Zagier determinant formula merely to establish BSD over \(K\). The archimedean period and regulator are already reduced to the product of the rank-two \(E/\mathbf Q\) quantities and the rank-one twist quantities. The twist side is classical and unconditional.

The sole remaining global obstruction is the rank-two BSD/Sha statement for \(E=389a1/\mathbf Q\). Sage's explicit BSD tutorial still identifies this exact curve as an open case: its rank is two, and Kolyvagin–Kato Euler-system results do not prove global Sha finiteness here. This is not a missing period, local factor, or Mordell–Weil index.

The next theorem needed is therefore a genuinely rank-two global arithmetic result: a derived Euler-system / determinant-line comparison that controls the finite quotient of the rank-two Selmer group by \(E(\mathbf Q)\) and proves that only finitely many prime components can be nonzero. The p=5 primitive specialization is useful input to such a theorem, but by itself does not establish the required uniform statement over all primes.

## Repository sources

- Exact index-one proof: paper/bsd389_2026_12_06_RESTRICTION_OF_SCALARS_INDEX_ONE.md.
- Correct BSD period/regulator normalization: paper/bsd389_2026_12_06_RATIONAL_BSD_PERIOD_AND_REGULATOR_COMPARISON.md.
- Exact canonical archimedean projection: paper/bsd389_2026_12_06_CANONICAL_ORDER3_HOLOMORPHIC_PROJECTION.md.
- Sage documentation for the open rank-two 389a1 Sha-finiteness problem: https://doc.sagemath.org/html/en/thematic_tutorials/explicit_methods_in_number_theory/elliptic_curves.html.
