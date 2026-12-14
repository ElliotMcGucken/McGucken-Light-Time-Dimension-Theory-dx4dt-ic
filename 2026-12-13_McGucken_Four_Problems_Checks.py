"""Run with Python 3 and python-flint. Arb ball arithmetic, no table of zeros."""
import flint
from flint import arb, acb, ctx
from math import isqrt
from fractions import Fraction
ctx.prec=640
print("python-flint",flint.__version__, "bits",ctx.prec)
pi=arb.pi()
C=(4*pi).log()+arb.const_euler()
for t in [14,15]:
    s=acb(arb(1)/2,t)
    y=(-s*pi.log()/2).exp()*(s/2).gamma()*s.zeta()
    assert y.imag.contains(0)
    print("Completed zeta without polynomial, t =",t, y.real.str(12))
    assert (y.real<0 if t==14 else y.real>0)
r=arb(1)/8
# Lower bound on B'(1/8)
eta=8*(r/2).sinh()-C-(r/2).tanh().log()-r*(r/2).exp()/2
print("Short window coefficient exceeds",eta.str(14))
assert eta > arb(9)/100
# Pulse evaluation via two algebraically different methods for the finite primes.
# log(I+N) in the truncated Dirichlet algebra
N=3000
word=[0]*(N+1);word[1]=1
logb=[Fraction(0)]*(N+1)
for k in range(1,N.bit_length()):
    nxt=[0]*(N+1)
    for d,v in enumerate(word):
        if v:
            for n in range(2*d,N+1,d):nxt[n]+=v
    word=nxt
    for i,v in enumerate(word):
        if v:logb[i]+=Fraction((-1)**(k+1)*v,k)
rec={}
for n in range(2,N+1):
    d=next((d for d in range(2,isqrt(n)+1) if n%d==0),n)
    a=n;j=0
    while a%d==0:a//=d;j+=1
    assert logb[n]==(Fraction(1,j) if a==1 else 0)
    if a==1:rec[n]=(arb(n).log(),arb(d).log()/arb(n).sqrt())
print("Exact convolution checks",N,"prime powers",len(rec))
assert arb(N).log()>8
print("Actual below exp(8)",sum(a<8 for a,w in rec.values()))
q=arb(1)/4
def B(t):
    if t==0:return arb(0)
    assert t<=8
    tail=acb((-2*t).exp()).lerch_phi(2,q).real*(-t/2).exp()
    val=16*((t/2).cosh()-1)-(C+pi/2+arb(2).log())*t+(arb(2).zeta(q)-tail)/2
    for a,w in rec.values():
        if a<t:val-=2*w*(t-a)
        else:assert a>t
    return val
def certify(count,h):
    b=[B(h*i) for i in range(count+1)]
    c=[b[1]]+[(b[i+1]+b[i-1]-2*b[i])/2 for i in range(1,count)]
    # LDL* decomposition of the real symmetric Toeplitz Gram matrix.
    L=[];D=[]
    for i in range(count):
        row=[]
        for j in range(i):
            row.append((c[i-j]-sum(row[k]*D[k]*L[j][k] for k in range(j)))/D[j])
        pivot=c[0]-sum(row[k]**2*D[k] for k in range(i))
        assert pivot>0,(i,pivot)
        D.append(pivot);L.append(row)
    print("extent",(h*count).str(3),"cells",count,"first and last pivots",D[0].str(12),D[-1].str(12),flush=True)
for n in (8,16,32,64,128,256):certify(n,arb(8)/n)
