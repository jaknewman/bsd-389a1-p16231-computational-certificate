#!/usr/bin/env python3
"""Independent rational interval certificate for BSD-normalized regulator, 389a1.
E: y^2+y = x^3+x^2-2x, generators P=(0,0), Q=(1,0), P+Q=(-2,-1).
Height H(P)=lim_{n->inf} log max(|num x(2^nP)|,|den x(2^nP)|)/4^n.
Use doubling map and resultant 389^2 for uniform height tail. Every
comparison is with Fraction; no float is used to prove an inequality.
"""
from fractions import Fraction as Q
from math import gcd

def det_bareiss(a):
 a=[row[:] for row in a]; n=len(a); prev=1; sign=1
 for k in range(n-1):
  if a[k][k]==0:
   for i in range(k+1,n):
    if a[i][k]:a[k],a[i]=a[i],a[k];sign=-sign;break
   else:return 0
  pivot=a[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    t=a[i][j]*pivot-a[i][k]*a[k][j]
    assert t%prev==0
    a[i][j]=t//prev
  for i in range(k+1,n):a[i][k]=0
  prev=pivot
 return sign*a[-1][-1]

f=[1,0,4,-2,3];g=[4,4,-8,1]
S=[[0]*7 for _ in range(7)]
for j in range(3):S[j][j:j+5]=f
for j in range(4):S[3+j][j:j+4]=g
assert det_bareiss(S)==389**2

def twice(A,B):
 A2=A*A;B2=B*B
 F=A2*A2+4*A2*B2-2*A*B*B2+3*B2*B2
 G=4*A2*A*B+4*A2*B2-8*A*B*B2+B2*B2
 d=gcd(F,G)
 assert d and 389**2%d==0
 A,B=F//d,G//d
 return (-A,-B) if B<0 else (A,B)

def atanh_log_bounds(z,terms=40):
 assert Q(0)<=z<=Q(1,3)
 t=z;z2=z*z;s=Q(0)
 for j in range(terms):
  s+=2*t/Q(2*j+1)
  t*=z2
 tail=2*t/(Q(2*terms+1)*(1-z2))
 return s,s+tail

LN2=atanh_log_bounds(Q(1,3))

def ln_big_bounds(m):
 assert m>=1
 if m==1:return Q(0),Q(0)
 k=m.bit_length()-1
 shift=max(0,k-170)
 top=m>>shift
 scale=2**(k-shift)
 u_lo=Q(top,scale)
 u_hi=Q(top+1,scale) if shift else u_lo
 assert 1<=u_lo<=u_hi<=2
 z_lo=(u_lo-1)/(u_lo+1)
 z_hi=(u_hi-1)/(u_hi+1)
 a=atanh_log_bounds(z_lo)[0]
 b=atanh_log_bounds(z_hi)[1]
 return k*LN2[0]+a,k*LN2[1]+b

# Uniform doubling bound: |h_x(2P)-4*h_x(P)|<13.
# Homogeneous duplication F>=(1/2)max(|A|,|B|)^4 and
# max(|F|,|G|)<=17 max(|A|,|B|)^4.
# For primitive (A,B), gcd(F,G) divides resultant 389^2.
# Thus 1/(2*389^2) <= exp(h_x(2P)-4h_x(P)) <= 17.
from math import factorial
assert sum((Q(13)**j/factorial(j) for j in range(16)),Q(0))>2*389**2
assert sum((Q(3)**j/factorial(j) for j in range(8)),Q(0))>17

N=10
def ht(seed):
 A,B=seed,1
 for j in range(N):
  A,B=twice(A,B)
 m=max(abs(A),abs(B))
 ll,uu=ln_big_bounds(m)
 eps=Q(13,3*4**N)
 return ll/4**N-eps,uu/4**N+eps,m.bit_length()

p=ht(0)
q=ht(1)
r=ht(-2)
htp=(p[0],p[1]);htq=(q[0],q[1]);htr=(r[0],r[1])
# P+Q=(-2,-1): 2 pairing(P,Q)=H(P+Q)-H(P)-H(Q).
ctlo=(htr[0]-htp[1]-htq[1])/2
cthi=(htr[1]-htp[0]-htq[0])/2
assert 0<ctlo<cthi
reglo=htp[0]*htq[0]-cthi*cthi
reghi=htp[1]*htq[1]-ctlo*ctlo
assert Q(15245,10**5)<reglo<reghi<Q(15247,10**5)
print('HOMOGENEOUS_DUPLICATION_RESULTANT_PASS',389**2)
for name,z in [('P',p),('Q',q),('PplusQ',r)]:
 print('CANONICAL_HEIGHT_INTERVAL',name,float(z[0]),float(z[1]),'bits',z[2])
print('CROSS_HEIGHT_INTERVAL',float(ctlo),float(cthi))
print('RANK_TWO_REGULATOR_INTERVAL',float(reglo),float(reghi))
print('REGULATOR_CERTIFIED_PASS 0.15245 < Reg < 0.15247')
print('NOTE: uses BSD-normalized height H=lim h_x/4^n; does not prove Sha finite or Xi rational')
