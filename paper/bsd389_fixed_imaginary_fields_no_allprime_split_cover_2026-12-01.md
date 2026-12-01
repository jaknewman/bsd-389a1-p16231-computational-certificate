# Finite imaginary quadratic auxiliaries cannot cover all primes — exact audit (2026-12-01)

## Proven no-go theorem

Let \(K_1,\dots,K_r\) be *any finite collection of imaginary quadratic fields* with fundamental discriminants \(D_1,\dots,D_r<0\). Then infinitely many rational primes are inert in all the \(K_i\) simultaneously.

**Proof.** Let \(M=\operatorname{lcm}(|D_1|,\dots,|D_r|)\). Dirichlet's theorem supplies infinitely many primes \(p\equiv -1\pmod M\). Such primes are unramified in all \(K_i\). Every associated primitive quadratic Dirichlet character \(\chi_{D_i}\) is odd: \(\chi_{D_i}(-1)=-1\). Hence \(\chi_{D_i}(p)=-1\) for all \(i\): all these primes are inert. QED.

In particular, for \(K=\mathbf Q(\sqrt{-3})\) every prime \(p>3\) splits precisely if \(p\equiv1\pmod3\). All \(p\equiv2\pmod3\) are inert.

## Direct consequence for the rank-two Castella–Hsieh route

The 2022 Castella–Hsieh theorem A/B on generalised Kato classes requires (among additional hypotheses) that **\(p\) splits in \(K\)** and that \(p>3\) is ordinary for \(E\). Thus **no finite fixed family of imaginary quadratic auxiliary fields can cover all rational primes via this theorem alone**.

This does not say all primes need this theorem; it rules out claiming complete all-prime Sha control by repeating this particular split-at-p theorem for finitely many fields.

Citation: F. Castella and M.-L. Hsieh, "On the nonvanishing of generalised Kato classes for elliptic curves of rank 2", Forum of Mathematics, Sigma (2022), §1.2 and §6. https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-the-nonvanishing-of-generalised-kato-classes-for-elliptic-curves-of-rank-2/72ED842AB428A7ED619B1B84287A6864/

## Positive reduction for K = Q(sqrt(-3))

The prior branch certifies \(9/2<L(E^{-3},1)<23/5\). Also \(389\equiv2\pmod3\) is inert in \(K\), so \(N^-=389\), a product of an odd number of inert primes, and \(h_K=1\). For any good ordinary prime \(p>3\) split in \(K\), with irreducible residual representation and the other hypotheses of Castella–Hsieh met, their §6 (via Vatsal / Chida–Hsieh) states the existence of ring class characters \(\chi\) with \(L(E/K,\chi,1)\neq0\). **The auxiliary twisted central-value nonvanishing is not the outstanding computation**.

The actual theorem B condition remains:

\[
\operatorname{ord}_{T=0}\Theta_{f/K}(T)=2.
\]

Under all its prerequisites this implies nonvanishing of the generalised Kato class and hence *finiteness* of the relevant \(p\)-primary Sha. It does NOT prove that Sha[p^\infty]=0, does NOT treat inert primes under the same theorem, does NOT ensure only finitely many p contribute, and does NOT prove the exact complex BSD formula.

## Final status

The twist nonvanishing certificate is independent and useful for admissibility. The fixed-K all-prime program is rigorously excluded by the theorem above. To prove complete BSD for 389a1 still requires a genuine prime-uniform integral Selmer bound (or an independent mechanism controlling all p), and an independent exact archimedean leading-term comparison. No BSD completion is claimed.
