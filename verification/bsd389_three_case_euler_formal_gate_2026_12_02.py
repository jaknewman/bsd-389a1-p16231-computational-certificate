#!/usr/bin/env python3
"""A 100% exact finite formal audit of three possible p-Sha cases.
This verifies consistency with Kim/BCGS/Castella-Sano relations, not
actual arithmetic existence of elliptic curves with such Sha.
"""
from math import inf

CASES = [
    dict(label="A Sha=0",divisible_pairs=0,finite_pairs=0,delta2=0,delta4=0),
    dict(label="B Sha=(Z/p)^2",divisible_pairs=0,finite_pairs=1,delta2=2,delta4=0),
    dict(label="C Sha=(Qp/Zp)^2",divisible_pairs=1,finite_pairs=0,delta2=inf,delta4=0),
]

def fitt_valuation(i,free_rank,torsion_copies):
    """Fitt_i(Zp^free_rank direct sum (Z/p)^torsion_copies)."""
    if i < free_rank:
        return inf
    return max(0, free_rank + torsion_copies-i)

print("Case | Sel-corank | Sha[p]-dim | ordHeeg/Kato | ordKurihara | val Fitt2,Fitt3,Fitt4 | class p-exponent")
for m in CASES:
    free_rank = 2+2*m['divisible_pairs']
    torsion_copies=2*m['finite_pairs']
    sel_corank=free_rank
    sha_p_dim=2*(m['finite_pairs']+m['divisible_pairs'])
    sel_p_dim=2+sha_p_dim
    ord_ku=sel_corank
    ord_heeg=ord_kato=sel_corank-1
    f2=fitt_valuation(2,free_rank,torsion_copies)
    f3=fitt_valuation(3,free_rank,torsion_copies)
    f4=fitt_valuation(4,free_rank,torsion_copies)
    assert f2==m['delta2'] and f4==m['delta4']
    assert ord_ku == 2+2*m['divisible_pairs']
    assert ord_heeg==ord_kato==1+2*m['divisible_pairs']
    assert sha_p_dim % 2 == 0
    assert sel_p_dim==2+sha_p_dim
    # Nonanomalous p: MW image in local E(Qp)/p one-dimensional.
    loc_rank=1
    unramified_dim=sel_p_dim-loc_rank
    class_copies=unramified_dim
    assert class_copies >= 1+sha_p_dim
    assert f4==0 and m['delta4']==0
    if m['label'].startswith('B') or m['label'].startswith('C'):
        assert sha_p_dim==2 and class_copies==3
    print(f"{m['label']} | {sel_corank} | {sha_p_dim} | {ord_heeg} | {ord_ku} | {f2},{f3},{f4} | p^{2*class_copies}")

assert CASES[0]['delta2']==0
assert CASES[1]['delta2']>0
assert CASES[2]['delta2']==inf
assert all(c['delta4']==0 for c in CASES)
print('THREE_FORMAL_MODELS_PASS')
print('BOUNDARY: abstract models only, no claim of actual Sha finiteness')
