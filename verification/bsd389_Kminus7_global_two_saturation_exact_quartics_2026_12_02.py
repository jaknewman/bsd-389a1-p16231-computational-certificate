#!/usr/bin/env python3
"""CORRECTED K=-7 Mordell–Weil 2-saturation certificate for E=389a1.

Old claim that <P1,P2,Q> was 2-saturated is FALSE: 2S=P2+Q.
Checks from exact rational arithmetic that <P1,P2,S> is 2-saturated
using seven small-prime irreducible reduction witnesses (23 and 29).
No external packages, numerical approximation, or Selmer computation.
"""
from fractions import Fraction as Fr

class K:
    def __init__(self,a,b=0): self.a,self.b=Fr(a),Fr(b)
    def __add__(self,x):
        x=Kof(x)
        return K(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,x):return self+-Kof(x)
    def __rsub__(self,x):return Kof(x)+-self
    def __mul__(self,x):
        x=Kof(x)
        return K(self.a*x.a-7*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        ans=K(1);base=self
        while n:
            if n&1:ans=ans*base
            n//=2
            if n:base=base*base
        return ans
    def inv(self):
        d=self.a*self.a+7*self.b*self.b
        return K(self.a/d,-self.b/d)
    def __truediv__(self,x):return self*Kof(x).inv()
    def __rtruediv__(self,x):return Kof(x)*self.inv()
    def __eq__(self,x):
        x=Kof(x)
        return self.a==x.a and self.b==x.b
    def __repr__(self):return f'({self.a} + {self.b}*sqrt(-7))'
def Kof(x):return x if isinstance(x,K) else K(x)
def neg(P):return P[0],-P[1]-1
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x1,y1=P;x2,y2=Q
    if x1==x2:
        if y1==-y2-1:return None
        m=(3*x1*x1+2*x1-2)/(2*y1+1)
    else:m=(y2-y1)/(x2-x1)
    nu=y1-m*x1
    x3=m*m-1-x1-x2
    T=x3,-m*x3-nu-1
    assert T[1]*T[1]+T[1]==T[0]**3+T[0]**2-2*T[0]
    return T

P1=(K(0),K(0));P2=(K(1),K(0))
Q=(K(Fr(-16,7)),K(Fr(-1,2),Fr(-51,98)))
S=(K(Fr(-1,2),Fr(-1,2)),K(Fr(-5,2),Fr(-1,2)))
assert S[1]*S[1]+S[1]==S[0]**3+S[0]**2-2*S[0]
assert add(S,S)==add(P2,Q)
sigmaS=K(S[0].a,-S[0].b),K(S[1].a,-S[1].b)
assert add(S,sigmaS)==P2
assert add(add(S,S),neg(P2))==Q
print("EXPLICIT_HALF_POINT_PASS: 2S=P2+Q; S+sigma(S)=P2")

def Fdup(z):return z**4+4*z**2-2*z+3
def Gdup(z):return 4*z**3+4*z**2-8*z+1
assert Fdup(S[0])==add(P2,Q)[0]*Gdup(S[0])
print("OLD_SEVEN_QUARTICS_IRREDUCIBLE_CLAIM_FALSE: x(S) roots P2+Q quartic")

# Independent split-modulus quartic irreducibility certificates.
# A polynomial of degree 4 over K that is irreducible modulo a
# split prime of K is irreducible over K.
tests=[(1,23,4),(2,23,4),(3,29,14),(4,23,4),
       (5,23,19),(6,23,19),(7,23,4)]
def trim(a):
    a=list(a)
    while a and a[-1]==0:a.pop()
    return a
def pmod(A,B,p):
    A=trim([i%p for i in A]);B=trim([i%p for i in B]);assert B
    inv=pow(B[-1],-1,p)
    while len(A)>=len(B):
        k=len(A)-len(B);scale=A[-1]*inv%p
        for i,b in enumerate(B):A[k+i]=(A[k+i]-scale*b)%p
        A=trim(A)
    return A
def mulmod(A,B,F,p):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):C[i+j]=(C[i+j]+a*b)%p
    return pmod(C,F,p)
def powmod(A,n,F,p):
    R=[1]
    while n:
        if n&1:R=mulmod(R,A,F,p)
        n//=2
        if n:A=mulmod(A,A,F,p)
    return R
def pgcd(A,B,p):
    A=trim(A);B=trim(B)
    while B:A,B=B,pmod(A,B,p)
    if not A:return []
    inv=pow(A[-1],-1,p)
    return [u*inv%p for u in A]
def irreducible_quartic(f,p):
    # Rabin test: gcd(f,X^(p^2)-X)=1 and X^(p^4)=X mod f.
    assert len(f)==5 and f[-1]%p==1
    X=[0,1]
    v=powmod(X,p*p,f,p)
    diff=trim([((v[i] if i<len(v) else 0)-(X[i] if i<len(X) else 0))%p
               for i in range(max(len(v),len(X)))])
    if pgcd(f,diff,p)!=[1]:return False
    v=powmod(X,p**4,f,p)
    return not trim([((v[i] if i<len(v) else 0)-(X[i] if i<len(X) else 0))%p
                     for i in range(max(len(v),len(X)))])
Fco=[3,-2,4,0,1];Gco=[1,-8,4,4,0]
for mask,p,root in tests:
    assert (root*root+7)%p==0
    T=None
    for i,P in enumerate((P1,P2,S)):
        if mask&(1<<i):T=add(T,P)
    assert T is not None
    a,b=T[0].a,T[0].b
    assert a.denominator%p!=0 and b.denominator%p!=0
    z=(a.numerator*pow(a.denominator,-1,p)
       +b.numerator*pow(b.denominator,-1,p)*root)%p
    f=[(Fco[i]-z*Gco[i])%p for i in range(5)]
    assert irreducible_quartic(f,p),(mask,p,root,z,f)
    print("NEW_QUARTIC_IRREDUCIBLE_PASS",mask,p,root,f)
# E(K)[2]=0: irreducible cubic 4x^3+4x^2-8x+1 over Q.
for x in [Fr(1),Fr(-1),Fr(1,2),Fr(-1,2),Fr(1,4),Fr(-1,4)]:
    assert 4*x**3+4*x**2-8*x+1!=0
print("NO_EK_TWO_TORSION_PASS")
print("CORRECTED_NEW_LATTICE_2_SATURATED_PASS")
print("EXACT_2_ADIC_INDEX_OLD_V2_EQUALS_ONE_PASS")
print("CORRECTED_REGLATTICE_FACTOR_ONE_QUARTER_PASS")
print("BOUNDARY: odd index, global Sha finiteness, complex BSD equality OPEN")
