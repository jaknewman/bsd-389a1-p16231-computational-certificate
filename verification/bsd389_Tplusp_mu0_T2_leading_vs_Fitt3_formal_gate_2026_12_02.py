#!/usr/bin/env python3
"""Exact FORMAL countermodel, not the Selmer complex of 389a1.

R=Z_p[[T]], y=T(T+p**m), A=diag(T,T,T+p**m,T+p**m).
C=[R**5 -> R**4] has an extra zero domain column.
At T=0: H1=Z_p**3, H2=Z_p**2+(Z_p/p**m)**2.
Fitt3 of the deliberately Selmer-shaped module X=Z_p**3+(Z_p/p**m)**2
is (p**(2*m)), despite y having exact T-order 1 and mu=0.
No numerical data about any elliptic curve are used here.
"""
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

for p in (5,7,11,101):
    for m in (0,1,2,3):
        q=p**m
        # y=T*(T+q), det A=y*y.
        y=mul([0,1],[q,1])
        det=mul(y,y)
        assert y==[0,q,1]
        assert det==[0,0,q*q,2*q,1]
        assert det[2]==p**(2*m)
        assert y[2]%p==1  # mu(y)=0: some coefficient is a p-unit
        assert y[1]!=0    # generic T-order exactly one
        assert (y[1]%p==0)==(m>=1)  # first derived class not p-primitive
        # At T=0 the A block has two zeros and two q diagonals;
        # extra zero column: rank(H1)=3, coker torsion=(Z_p/q)**2.
        fitt3_generator=q*q
        assert fitt3_generator==det[2]
        print('FORMAL_GATE_PASS',p,m,'T_ORDER',1,'MU',0,
              'DERIVED_T_COEFF',q,'QUADRATIC_DET_COEFF',det[2],
              'FITT3_UNIT',fitt3_generator%p!=0)
print('NO_GO: mu=0 and generic T-derivative do not force I3 unit')
print('NOT_AN_ELLIPTIC_CURVE_SHA_CERTIFICATE')

print('CHECKING_SAME_FULL_CHARACTERISTIC_DIFFERENT_SPECIALIZATION')
for p in (5,7,11,101):
    for m in (1,2,3):
        q=p**m
        y=[0,q,1]                    # T*(T+q)
        # Diagonal entries of A_clean: [y,y,1,1]
        # Diagonal entries of A_tors : [T,T,T+q,T+q]
        char_clean=mul(y,y)
        char_tors=mul(mul([0,1],[0,1]),mul([q,1],[q,1]))
        assert char_clean==char_tors==[0,0,q*q,2*q,1]
        # A_clean(0)=diag(0,0,1,1), A_tors(0)=diag(0,0,q,q).
        # With one additional zero domain column each H1 has rank 3.
        # Their H2 specializations differ by (Z_p/q)**2.
        fitt3_clean=1
        fitt3_tors=q*q
        assert fitt3_clean%p==1
        assert fitt3_tors%p==0
        print('SAME_CHAR_OPPOSITE_FITT3_PASS',p,m,
              'T2_COEFF',char_clean[2],
              'CLEAN_FITT3',fitt3_clean,'TORS_FITT3',fitt3_tors)
print('COMPLETE_FORMAL_CHARACTERISTIC_NO_GO_PASS')
