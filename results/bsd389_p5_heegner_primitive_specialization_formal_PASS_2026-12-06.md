# Reproduction log — p=5 first-layer primitive specialization

**Date:** 2026-12-06  
**Branch:** proof/bsd389-p5-primitive-specialization-2026-12-06  
**Base:** research/bsd389-selmer-gap-analytic-integrality-audit-2026-12-04

The two files in the prior conversation dossier and the new independent formal audit were executed:

- check.py: PASS
- verify.py: PASS
- bsd389_p5_heegner_primitive_specialization_formal.py: PASS

The new formal audit confirms:
- the vectors q, u, r and the quotient-line non-membership;
- [H_5:K]=4, [H_25:K]=20 and [H_25:K_1]=4;
- α mod 5 = 2 and α^{-2} mod 5 = 4;
- a_5−2=−5 for the lower-conductor trace;
- T^5∈5 Z_5[C_5], hence T^5=0 in F_5[C_5].

**Explicit limitation:** none of these scripts recomputes the Stage-XXVII point R, the exact relation [5]R=T^3Q_0+P_1+2P_2, or the 33-prime relation-space computation of Proposition 7.5. Those are external arithmetic inputs until their source data/scripts are obtained.
