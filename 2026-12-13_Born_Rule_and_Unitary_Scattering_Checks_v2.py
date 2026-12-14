"""Python 3, numpy, scipy, mpmath. Independent finite tests, not an all-window proof."""
from fractions import Fraction
from math import isqrt,log,sqrt,pi
import numpy as np
from scipy.special import loggamma,digamma
import mpmath as mp
N=4096
# Ordered factorizations for inverse and logarithm of the delay bank
unit=[0]*(N+1);unit[1]=1
word=unit[:];inv=unit[:];ell=[Fraction(0)]*(N+1)
for k in range(1,N.bit_length()):
    z=[0]*(N+1)
    for n,c in enumerate(word):
        if c:
            for m in range(2*n,N+1,n):z[m]+=c
    word=z
    for n,v in enumerate(word):
        if v:
            inv[n]+=(-1)**k*v
            ell[n]+=Fraction((-1)**(k+1)*v,k)
pp={}
for n in range(1,N+1):
    assert sum(inv[d] for d in range(1,n+1) if n%d==0)==(n==1)
    if n==1:continue
    p=next((i for i in range(2,isqrt(n)+1) if n%i==0),n)
    m=n;k=0
    while m%p==0:k+=1;m//=p
    assert ell[n]==(Fraction(1,k) if m==1 else 0)
    if m==1:pp[n]=p
print('exact checks through',N,'prime powers',len(pp))
print('sum of squared coefficients through 5',sum(log(p)**2/n for n,p in pp.items() if n<=5))
L=log(16);h=L/2
primes=[n for n,p in pp.items() if n==p and n<16]
def polephase(w):
    # complex sine integral: use only on test points
    return np.array([float(4*mp.quad(lambda a: mp.cosh(a/2)*mp.sin(t*a)/a,[0,L])) for t in w])
def S(w):
    phase=polephase(w)-w*log(pi)+2*loggamma(.25+.5j*w).imag
    out=np.exp(1j*phase)
    for p in primes:
        r=1/sqrt(p);z=np.exp(1j*w*log(p))
        out*=z*(1-r*z)/(r-z)
    return out
def mult(w):
    b=.5+1j*w
    pole=4*(np.sinh(b*L)/b).real
    arch=digamma(.25+.5j*w).real-log(pi)
    prime=0*w
    for p in primes:
        r=1/sqrt(p);z=np.exp(1j*w*log(p))
        prime+=log(p)*(1-(1-r*r)/abs(1-r*z)**2)
    return np.array([pole,arch,prime])
w=np.array([-.91,.0,.29,1.0,2.5,4.41,13.7,20.1])
step=1e-5
out=S(w)
err=max(abs(abs(out)-1))
der=np.angle(S(w+step)*S(w-step).conjugate())/(2*step)
de=max(abs(der-mult(w).sum(axis=0)))
print('unit modulus error',err,'phase derivative error',de)
assert err<1e-12 and de<2e-6
mp.mp.dps=45
lm=mp.log(16);hm=lm/2
def g(a):
    t=abs(a)/hm
    return ((4-6*t*t+3*t**3) if t<=1 else (2-t)**3 if t<2 else 0)/(6*hm)
def arc(a):
    if abs(a)<mp.mpf('1e-38'):return g(0)/2
    return (mp.exp(a/2)*g(a)-g(0))/mp.sinh(a)
pole=2*(mp.sinh(hm/4)/(hm/4))**4
ar=-(mp.log(4*mp.pi)+mp.euler)*g(0)-mp.quad(arc,[0,hm,lm])-g(0)*mp.log(mp.tanh(lm/2))
prime=-2*sum(mp.log(p)*g(mp.log(n))/mp.sqrt(n) for n,p in pp.items() if n<16)
direct=np.array([pole,ar,prime],dtype=float)
print('direct terms',direct,'sum',mp.nstr(pole+ar+prime,18))
for bound in [512,2048,8192]:
    dw=1/64
    w=np.arange(0,bound+dw/2,dw)
    weight=np.sinc(w*h/(2*pi))**4
    weight[[0,-1]]*=.5
    integ=(mult(w)*weight).sum(axis=1)*dw/pi
    print('Fourier bound',bound,'sum',integ.sum(),'max error per term',max(abs(integ-direct)))
assert max(abs(integ-direct))<1e-9
for l in [.01,.25,1,2,4,8]:
    beta=2*(np.arctanh(np.exp(-l/2))+np.arctan(np.exp(-l/2)))
    d=log(4*pi)+float(mp.euler)+pi/2+log(2)+2*sum(log(p)/sqrt(n) for n,p in pp.items() if log(n)<l)
    sigma=sqrt((d+2*np.sinh(l/2)-l)/beta)
    print('L',l,'tail gain',sigma,'safe scale',min(1,1/sigma))

# Sections 17 and 21. Reconstruct the field on actual disjoint diameter belts.
from math import exp,ceil
L=log(16); h=L/2
def pulse(x):
    return np.maximum(0,1-abs(x-h)/h)*np.exp(.7j*x)/h
def belts(p):
    a=log(p)
    idx=np.arange(ceil(L/a))
    cuts=sorted({0.,a,*[v-j*a for j in idx for v in (h,L) if 0<v-j*a<a]})
    result=0.
    for l,u in zip(cuts,cuts[1:]):
        for y in (l+u+(u-l)*np.array([-1,1])/sqrt(3))/2:
            x=y+a*idx
            R=np.exp(x)
            widths=2*np.diff(np.r_[0,R])
            fields=np.cumsum((pulse(x)/np.sqrt(2*R))[::-1])[::-1]
            result+=(u-l)/2*np.dot(widths,abs(fields)**2)
    return a*(2/(3*h)-result)
beltsum=sum(belts(p) for p in (2,3,5,7,11,13))
primecheck=-2*sum(log(p)*float(g(mp.log(n)))*np.cos(.7*log(n))/sqrt(n)
                  for n,p in pp.items() if n<16)
print('modulated direct and belts',primecheck,beltsum)
assert abs(beltsum-primecheck)<1e-12
for p in (2,3,5,7,11,13):
    M=np.array([[1.,0],[1/sqrt(p),sqrt(1-1/p)]])
    assert np.allclose(np.linalg.eigvalsh(M@M.T),1+np.array([-1,1])/sqrt(p))
    for chi in (0,.4,np.pi):
        amp=(1+np.exp(1j*chi))/(2*sqrt(p))
        assert abs(abs(amp)**2-np.cos(chi/2)**2/p)<1e-14
