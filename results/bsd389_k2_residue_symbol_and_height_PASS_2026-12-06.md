# Verification log — K2 norm-kernel symbol and residue-height regulator

**Date:** 2026-12-06  
**Branch:** research/bsd389-archimedean-mellin-2026-12-06

## Exact algebraic checks executed

The independent rational/SymPy verifier logic was executed successfully:

- \(2P=(3,5)\) on \(E:y^2+y=x^3+x^2-2x\).
- \(P+Q+2P+S=O\) for \(P=(0,0)\), \(Q=(1,0)\), \(S=(-14/25,91/125)\).
- The line \(y=0\) factors into the intersections \(x=0,1,-2\).
- The line \(5y-6x-7=0\) has exact intersection polynomial
  \[
  -\frac{(x-3)(x+2)(25x+14)}{25},
  \]
  giving \(2P,S,(-2,-1)\).
- Eta quotient degree arithmetic: \(\deg H=97\), \(\deg V=194\).
- Riemann–Hurwitz total ramification \(62\) and unramified preimage lower bound \(196>194\).
- Norm-one exponent: \(3\deg\phi=120\), so the exact Fricke/norm argument gives \(\operatorname{Norm}_\phi(V)=1\).

## Mathematical conclusions

1. The eta/Fricke argument proves \(\operatorname{Norm}_\phi(V)=1\), without assuming the unverified sign of \(\operatorname{Norm}_\phi(H)\).
2. The symbol \(\kappa_4=\{V,\phi^*w_4\}\) has at least two nontrivial tame residues, hence is nonzero in \(K_2^M(\mathbf Q(X_0(389)))\), while its corestriction to \(\mathbf Q(E)\) is zero.
3. A family of such norm-kernel symbols has tame residues whose absolute Weil heights recover the Néron–Tate quadratic form:
   \[
   \lim_{n\to\infty}\frac{h(V(x_{n,T}))}{n^2}
   =\frac{194}{40}\widehat h_E(T)
   =\frac{97}{40}\bigl(2\widehat h_E(T)\bigr).
   \]
   Polarization recovers the rank-two Néron–Tate regulator.

## Explicit scope limit

The height limit is a functorial degree-ratio identity; it is not an equality with \(L''(E,1)\). The symbol is ramified and does not itself define an unramified \(K_2(X)\) Beilinson-regulator class. The missing result remains the secondary/relative regulator reciprocity comparing the residue-height determinant with the third-order Gross–Zagier pairing. No global BSD or Sha-finiteness claim is made.
