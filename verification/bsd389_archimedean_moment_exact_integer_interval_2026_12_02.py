#!/usr/bin/env python3
"""Exact-integer interval certificate for L''(389a1,1)/2.
No floating point at any stage. Constants pi, sqrt, exp, log enclosed
using rational convergent/alternating series; q integrals of piecewise-linear
log^2 are exact; a_n from finite-point counts and Hecke recurrences.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
S=10**30

def floorq(q): return q.numerator*S//q.denominator
def ceilq(q): return -((-q.numerator*S)//q.denominator)
class I:
 __slots__=('l','u')
 def __init__(self,l,u): self.l=l;self.u=u;assert l<=u
 @staticmethod
 def rat(x):
  x=Q(x)
  return I(floorq(x),ceilq(x))
 def __add__(a,b):
  b=asI(b);return I(a.l+b.l,a.u+b.u)
 __radd__=__add__
 def __neg__(a):return I(-a.u,-a.l)
 def __sub__(a,b):return a+-asI(b)
 def __mul__(a,b):
  b=asI(b);p=[a.l*b.l,a.l*b.u,a.u*b.l,a.u*b.u]
  return I(min(p)//S,-((-max(p))//S))
 __rmul__=__mul__
 def __pow__(a,n):
  assert n>=0
  r=I.rat(1)
  while n:
   if n&1:r=r*a
   a=a*a;n//=2
  return r
 def __truediv__(a,b):
  b=Q(b);assert b>0
  return I((a.l*b.denominator)//b.numerator,-((-a.u*b.denominator)//b.numerator))
 def str(self):return f'[{Q(self.l,S)},{Q(self.u,S)}]'
def asI(x):return x if isinstance(x,I) else I.rat(x)

def atan_recip(q,m):
 s=sum((Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(m)),Q(0))
 e=Q(1,(2*m+1)*q**(2*m+1))
 return (s,s+e) if m%2==0 else (s-e,s)

lo5,hi5=atan_recip(5,35);lo239,hi239=atan_recip(239,8)
pi_lo=16*lo5-4*hi239;pi_hi=16*hi5-4*lo239
z=isqrt(389*10**60);sqrt_lo=Q(z,10**30);sqrt_hi=Q(z+1,10**30)
klo=2*pi_lo/sqrt_hi;khi=2*pi_hi/sqrt_lo
assert Q(3,10)<klo<khi<Q(1,3)
kI=I(floorq(klo),ceilq(khi))

# For 0<=x<1, an alternating Taylor partial sum of odd degree is below
# exp(-x), and the preceding even degree sum is above it.
def exp_neg_bounds(x):
 assert 0<=x<1
 t=Q(1);s=t;up=None
 for j in range(1,26):
  t*=-x/j;s+=t
  if j==24:up=s
 assert s<=up
 return s,up
q0=I(floorq(exp_neg_bounds(khi)[0]),ceilq(exp_neg_bounds(klo)[1]))
h=Q(1,200)
qstep=I(floorq(exp_neg_bounds(khi*h)[0]),ceilq(exp_neg_bounds(klo*h)[1]))

# log y = k log 2 + 2 sum_{j>=0} z^{2j+1}/(2j+1),
# where 2^k <= y < 2^(k+1), z=(y/2^k -1)/(y/2^k+1) <= 1/3.
# After 25 terms, the positive tail is < 10^-23 uniformly.
def atanh_log(z):
 assert 0<=z<=Q(1,3)
 t=I.rat(z); z2=t*t; sm=I.rat(0)
 for j in range(25):
  sm=sm+t/Q(2*j+1)
  t=t*z2
 return (sm*2)+I(0,10**7)  # 10^7/S = 10^-23
ln2=atanh_log(Q(1,3))
def log_rat(numer,denom=200):
 if numer==denom:return I.rat(0)
 k=0
 while numer>=denom*2**(k+1):k+=1
 t=denom*2**k
 z=Q(numer-t,numer+t)
 return (ln2*k)+atanh_log(z)

M=100
primes=[]
for j in range(2,M+1):
 if all(j%p for p in primes if p*p<=j):primes.append(j)
def count(p):return 1+sum((y*y+y-x*x*x-x*x+2*x)%p==0 for x in range(p) for y in range(p))
ap={p:p+1-count(p) for p in primes}
def an(n):
 a=1;rem=n
 for p in primes:
  if rem==1:break
  if rem%p:continue
  e=0
  while rem%p==0:e+=1;rem//=p
  a0,a1=1,ap[p]
  for _ in range(2,e+1):a0,a1=a1,ap[p]*a1-p*a0
  a*=a1
 assert rem==1
 return a
coeff=[an(n) for n in range(1,M+1)]
c1=[I.rat(Q(a,n)) for n,a in enumerate(coeff,1)]
c2=[I.rat(Q(a,n*n)) for n,a in enumerate(coeff,1)]
def sums(q):
 pp=q;v1=I.rat(0);v2=I.rat(0)
 for a,b in zip(c1,c2):
  v1=v1+a*pp;v2=v2+b*pp;pp=pp*q
 return v1,v2

k_inv=I(floorq(1/khi),ceilq(1/klo))
yden=200; num=200
q=q0;v1,v2=sums(q);g=I.rat(0);total=I.rat(0)
for j in range((100-1)*200):
 qnew=q*qstep;w1,w2=sums(qnew)
 lognew=log_rat(num+1,yden);gnew=lognew*lognew
 # Integral of exponential against linear interpolant on [a,a+h].
 # 1/k · 1/h is evaluated as k_inv*200 with interval arithmetic.
 cur=g*(v1-w1)+(gnew-g)*(k_inv*200)*(v2-w2-kI*h*w1)
 total=total+cur
 num+=1;g=gnew;q=qnew;v1,v2=w1,w2
 if (j+1)%5000==0:print('EXACT_PANEL_CHECKPOINT',j+1,'of',19800,flush=True)

# Error bound of log² piecewise-linear interpolation:
# sup |g''|<=2 on [1,inf), hence <= h²/4 pointwise; |a_n|<=2n;
# k sum |a_n| integral_1^inf exp(-k n y)dy <= 2q/(1-q) <6.
# Consequently |error|< 3*h²/2.
interpolation=Q(3,2)*h*h
# Using k>3/10, exp(-k)<3/4, and log² y <= (y-1)².
tailn=Q(4,1)*Q(3,4)**(M+1)/(Q(3,10)**2*(M+1)**2*(1-Q(3,4)))
Y=100;u=Q(3,4)**Y
taily=2*u/(1-u)**2*((Y-1)**2+2*(Y-1)*Q(10,3)+2*Q(100,9))
err=interpolation+tailn+taily
L=Q(total.l,S)-err;U=Q(total.u,S)+err
assert Q(759278,1000000)<L<U<Q(759354,1000000),(float(L),float(U))
print('EXACT_MELLIN_ENCLOSURE',float(L),float(U))
print('EXACT_MELLIN_COARSE_PASS 759278/1000000 < Lsecond/2 < 759354/1000000')
print('CERTIFIED_INTERPOLATION',float(interpolation),'TAIL_N',float(tailn),'TAIL_Y',float(taily))
