"""The McGucken Sphere dx4/dt=ic, the Born Rule, and Physical Wick Rotation:
Simultaneous Normalization of the Weil Form. Version 4, Sections 27-31.
Additional local checks. Published finite-height verification is an external input.
"""
from flint import arb as Real,ctx
if not __debug__: raise RuntimeError('Assertions must be enabled')
ctx.prec=192
def primeshifts(D, cells):
    # Rational upper weights and certified integer shift bounds.
    stop=int(float(D.exp()))+1
    assert Real(stop-1)<D.exp()<stop
    shifts=[]
    for n in range(2,stop):
        p=next(i for i in range(2,n+1) if n%i==0)
        l=n
        while l%p==0:l//=p
        if l!=1: continue
        a=Real(n).log()
        w=Real(p).log()/Real(n).sqrt()
        j=int(float(cells*a/D))
        assert j<cells*a/D<j+1
        b=int(float(w*10**8))+1
        assert b-1<w*10**8<b
        shifts.append((n,j,b))
    return shifts
def rows(v,shifts):
    k=len(v)
    a=[0]*k
    for _,j,b in shifts:
        for i in range(k-j):
            a[i]+=b*max(v[i+j],v[i+j+1] if i+j+1<k else 0)
            a[i+j]+=b*max(v[i],v[i-1] if i else 0)
    return a
def schur():
    shifts=primeshifts(Real(27)/5,400)
    v=[10**10]*400
    for _ in range(25):
        a=rows(v,shifts)
        s=max(a)
        v=[1+10**10*r//s for r in a]
    assert min(v)>0
    a=rows(v,shifts)
    b=max((x+y-1)//y for x,y in zip(a,v))
    print('number of prime powers, upper row bound times 1e8',len(shifts),b)
    assert len(shifts)==61 and b==1692188124<1695000000
    assert len(primeshifts(Real(26)/5,400))==56
schur()
def certificate(L,D,M,N,d,B,P,r0,q,C,exponent):
    T=3*10**12
    assert L+4*(M+N)*d<D
    assert (d/2).exp()**2/(d*T)**2<q
    assert d*d/160>r0 and d<1
    d0=(4*Real.pi()).log()+Real.const_euler()+Real.pi()/2+Real(2).log()
    y=Real(B)/2
    x=Real(1)/4
    A=sum(1/(j+x)-(j+x)/((j+x)**2+y*y) for j in range(3))+(1+(y/(3+x))**2).log()/2-d0
    assert d0<6
    ratio=Real(1).exp()*D*B/(4*M)
    assert ratio<(Real('0.925') if M==40 else Real('0.979'))
    assert A>(Real('1.69') if M==40 else Real('17.11'))
    leak=B*D/Real.pi()*ratio**(4*M)
    pole=2*D*(D/2).exp()*(Real(1).exp()*D/(8*M))**(4*M)
    assert leak<Real('0.0001') and pole<Real('0.0001')
    assert A-P-(A+6)*leak-pole>Real('0.1')
    assert 3*Real(M+N)/M*(1+q)<C
    # Ratio of tail budget to retained lower bound.
    cost=Real(C)**M*q**N
    assert cost.log()/Real(10).log()<(-1558 if M==40 else -40348621333)
    assert 9*L*(L/2).exp()*T*Real(T).log()<10**18
    assert cost<1
    assert 3*L*(L/2).exp()*3*T*Real(T).log()*cost < r0**(2*M)/100
    assert r0**(2*M)/25>Real(10)**(-exponent)
    print('L',float(L),'D',float(D),'arch lower',float(A),'moment ratio',float(ratio),
          'tail factor log10',float(cost.log()/Real(10).log()),'exponent',exponent)
s2,s3=primeshifts(Real(34)/25,400)
assert [s2[0],s3[0]]==[2,3] and s2[2]+s3[2]<113000000
assert Real(34)/25<2*Real(2).log() and Real(3).log()<Real('1.3')
certificate(Real('1.3'),Real('1.36'),40,100,Real('0.0001'),40,Real('1.13'),Real('1e-11'),Real('1e-16'),11,883)
certificate(Real('5.2'),Real('5.4'),750000000,43*750000000,Real('1.5e-12'),200000000,Real('16.95'),Real('1e-26'),Real(1)/20,140,39000000003)

# Earlier verification suite, unchanged.
"""The McGucken Sphere dx4/dt=ic, the Born Rule, and Physical Wick Rotation: Simultaneous Normalization of the Weil Form
Run python (without -O), python-flint 0.9.0, numpy. No zero tables.
"""
import numpy as np
from flint import arb as R,arb_mat as Mat,arb_series as S,ctx
if not __debug__: raise RuntimeError("disable optimized mode")
import sys
n=72 if "--repeat" in sys.argv else 64
ctx.prec=256 if n==72 else 192
ctx.cap=n
m,k=512,416
a=R(2).log()
d=a/k
L=m*d
d0=(4*R.pi()).log()+R.const_euler()+R.pi()/2+a
v=(-d).exp()
beta=((1+v)/(1-v)).log()+2*v.atan()
G=beta+d*(d/2).exp()/(d.exp()-(-d).exp())-d0-a/R(2).sqrt()-d*d
print("window",L,"fine lower bound",G,flush=True)
c=R('3.27')
assert L<R('0.9') and L<R(3).log() and G>c
# First half of a cell, s=(1+u)/4. Last coordinate is log(2s).
s=S([R(1)/4,R(1)/4])
def primitive(j):
    t=(s+j)*d*(1 if j>=0 else -1)
    w=(-t/2).exp()
    b=4*(1/w-w)-d0+((1+w)/(1-w)).log()+2*w.atan()
    if j==0: b+=(2*s).log()
    return [b[i]*(1 if j>=0 else -1)/2 for i in range(n)]+[R(-1)/2 if j==0 else R(0)]
F=[primitive(j) for j in range(-m,m)]
err=R(0,R(400)*R(2)**(-n))
V=Mat([[b-a+(err if i==0 else 0) for i,(a,b) in enumerate(zip(l,r))] for l,r in zip(F,F[1:])])
# Enclose analytic remainder via a varying constant in each integrand.
# For products use an independent integrated absolute-error enclosure below.
def moment(j):return R(0) if j%2 else R(1)/(j+1)
def logmoment(j):
    from math import comb
    return sum((-1)**(j-i+1)*comb(j,i)*2**i*R(1)/(i+1)**2 for i in range(j+1))
mu=[moment(j) for j in range(n)]+[R(-1)]
H=Mat([[moment(i+j) if max(i,j)<n else (R(2) if min(i,j)==n else logmoment(min(i,j))) for j in range(n+1)] for i in range(n+1)])
mean=(V*Mat([[x] for x in mu])).entries()
assert all(sum(abs(V[j,i]) for i in range(n+1))<100 for j in range(2*m-1))
D=V*H*V.transpose()
# 2*100*err+err^2 for pointwise Taylor remainders integrated in expectation
unc=R(0,R(81000)*R(2)**(-n))
A=Mat(m,m);B=Mat(m,m)
offset=m-1
for gap in range(m):
    lo=offset-gap
    total=sum(D[z+gap,z] for z in range(lo,lo+m))
    value=(mean[offset+gap]+mean[offset-gap])/2
    if gap==k:value-=a/R(2).sqrt()
    for i in range(m-gap):
        j=i+gap
        A[i,j]=A[j,i]=value
        B[i,j]=B[j,i]=total+m*unc
        if j+1<m:
            lo-=1
            total+=D[lo+gap,lo]-D[lo+m+gap,lo+m]
B=Mat(m,m,[(B[i,j]+B[m-1-i,m-1-j])/2 for i in range(m) for j in range(m)])
# prime shift preserves cells, so remove it before forming variance
A0=Mat(m,m,[A[i,j]+(a/R(2).sqrt() if abs(i-j)==k else 0) for i in range(m) for j in range(m)])
B=B-A0*A0
eps=R('0.00001')
I=Mat(m,m,[int(i==j) for i in range(m) for j in range(m)])
Q=A-eps*I-B/(c-eps)
# Float provides a candidate congruence only. Arb verifies strict positivity.
q=np.array([[float(x.mid()) for x in row] for row in Q.tolist()])
print('candidate minimum',np.linalg.eigvalsh(q)[0],flush=True)
T=Mat(np.linalg.inv(np.linalg.cholesky(q)).tolist())
E=T*Q*T.transpose()-I
bound=max(sum(abs(E[i,j]) for j in range(m)) for i in range(m))
print('certified congruence error upper bound',bound.upper(),flush=True)
assert bound<R(1)/2
print('PASS: W(f) >=',eps,'* norm(f)^2 for every test in the window')

# Prior phase and diameter checks from Sections 13 and 21.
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

# Chapter 32. These small regression checks supplement the all-input proofs.
def check_synthesis():
    from fractions import Fraction as F
    from math import gcd,log,exp,prod
    from flint import acb,arb,ctx
    ctx.prec=192
    for p in [2,3,5,7,11,13,17]:
        for f in [1,2]:
            q=p**f
            r=1/arb(q).sqrt()
            for diff in [0,1,2]:
                for j in range(-12,13):
                    z=acb(12,j)/acb(12,-j)
                    b=z**(-diff)*(arb(q).sqrt()-z)/(arb(q).sqrt()*z-1)
                    a=(r-z)/(1-r*z)
                    assert abs(z*a.conjugate()+z**(1+diff)*b)<arb('1e-40')
        for j in range(-8,9):
            for k in range(-8,9):
                R,S=F(p)**j,F(p)**k
                diam=(2*min(R,S))**2/(4*R*S)
                balls=min(R,S)**2/(R*S)
                assert diam==balls==F(p)**(-abs(j-k))
        for j in range(1,7):
            ds=log(p**j)
            assert abs(exp(-2*ds/4)-p**(-j/2))<1e-14
            assert abs(exp(-ds)-p**(-j))<1e-14
        # d_j=sqrt(lam) e_common+sqrt(1-lam) e_j, neighbour overlap lam.
        lam=F(3,7)
        u=F(1,p)
        weight=[(1-u)*u**j for j in range(60)]
        ratio=sum(lam*w for w in weight)+lam*u**60
        change=sum(2*(1-lam)*w for w in weight)+2*(1-lam)*u**60
        assert change==2*(1-ratio) and u**60<F(1,10**18)
    def factor(n):
        vals={}
        for p in range(2,n+1):
            while n%p==0:
                vals[p]=vals.get(p,0)+1
                n//=p
        return vals
    fac={n:factor(n) for n in range(1,182)}
    for m,x in fac.items():
        for n,y in fac.items():
            local=prod(F(p)**-abs(x.get(p,0)-y.get(p,0)) for p in set(x)|set(y))
            assert local==F(gcd(m,n)**2,m*n)
            assert (local==F(min(m,n)**2,m*n))==(max(m,n)%min(m,n)==0)
    for D,P in [(arb('1.36'),arb('1.13')),(arb('5.4'),arb('16.95'))]:
        vals=primeshifts(D,400)
        lower=2*sum(arb(next(iter(factor(n)))).log()/arb(n).sqrt()*(1-arb(n).log()/D) for n,_,_ in vals)
        assert 0<lower<P
        print('Chapter 32: width, necessary prime budget, chosen bound',float(D),float(lower),float(P))
    print('PASS: Chapter 32, including 32761 ordered pairs')
check_synthesis()

# Chapter 33: The McGucken Sphere dx4/dt=ic, information and prime factorization
def check_information():
    from math import log2,log,cos,pi,sqrt,gcd,exp,prod
    from fractions import Fraction as Q
    from flint import arb,ctx
    ctx.prec=192
    entropy=[]
    for k in range(6):
        p=2.0**(-k)
        assert -log2(p)==k
        entropy.append(round(-p*log2(p)-(1-p)*log2(1-p) if k else 0,4))
    assert entropy==[0,1,.8113,.5436,.3373,.2006]
    print("Chapter 33: binary entropies in bits",entropy)
    def fac(x):
        ans={}
        for p in range(2,x+1):
            while x%p==0:
                ans[p]=1+ans.get(p,0)
                x//=p
        return ans
    f={n:fac(n) for n in range(1,513)}
    for n in f:
        I=arb(n).log()
        assert abs(I-sum(e*arb(p).log() for p,e in f[n].items()))<arb('1e-48')
        inverted=arb(0)
        for d in range(1,n+1):
            if n%d==0 and all(e==1 for e in f[d].values()):
                inverted+=(-1)**len(f[d])*arb(n//d).log()
        target=arb(next(iter(f[n]))).log() if len(f[n])==1 else arb(0)
        assert abs(inverted-target)<arb('1e-48')
        assert abs(arb(n).sqrt().log()*2-I)<arb('1e-48')
        for m in range(1,n+1):
            assert Q(1,m)*Q(m,n)==Q(1,n)
    print('PASS: information inversion through 512 and all intermediate integer apertures')
    for p in (2,3,5,7,11,181):
        r=1/arb(p).sqrt()
        tail=2*r**161/(1-r)
        for j in range(25):
            theta=arb.pi()*j/12
            density=(1-r*r)/(1-2*r*theta.cos()+r*r)
            partial=1+2*sum(r**k*(k*theta).cos() for k in range(1,161))
            assert abs(partial-density)<tail+arb('1e-46')
    for m in range(1,65):
        for n in range(1,65):
            shifts=[(f[n].get(p,0)-f[m].get(p,0))*arb(p).log() for p in set(f[n])|set(f[m])]
            common=(-abs(sum(shifts,arb(0)))/2).exp()
            independent=(-sum(map(abs,shifts),arb(0))/2).exp()
            assert abs(common-min(m,n)/arb(m*n).sqrt())<arb('1e-48')
            assert abs(independent-gcd(m,n)/arb(m*n).sqrt())<arb('1e-48')
    print('PASS: 150 circle evaluations and 4096 joint-moment pairs')
    print('Bright-port probabilities at 2 and 3',.5+1/sqrt(6),.5+1/(2*sqrt(6)))
check_information()


# Part III. The interval certificate uses the previous primeshifts and rows functions.
def part_three():
    from flint import arb as R, ctx
    ctx.prec=192
    L,D=R('5.49'),R('5.6')
    d=R('1e-12')
    T=3*10**12
    M=1550000000
    N=16*M
    B=1080000000
    assert L+4*(M+N)*d<D
    S=primeshifts(D,600)
    v=[10**10]*600
    for _ in range(25):
        a=rows(v,S)
        s=max(a)
        v=[1+10**10*r//s for r in a]
    a=rows(v,S)
    b=max((x+y-1)//y for x,y in zip(a,v))
    print(len(primeshifts(L,600)),len(S),b)
    assert b==1863256281 and min(v)>0
    e=R(1).exp()
    pi=R.pi()
    d0=(4*pi).log()+R.const_euler()+pi/2+R(2).log()
    y=R(B)/2
    x=R(1)/4
    A=sum(1/(j+x)-(j+x)/((j+x)**2+y*y) for j in range(3))+(1+(y/(3+x))**2).log()/2-d0
    u=R(".3")
    r=D*B*u.sinh()/(4*M*u)
    leak=B*D/pi*(2/(1-(-u).exp()))**2*(4*M*u*(r-1)).exp()
    pole=2*D*(D/2).exp()*(e*D/(8*M))**(4*M)
    print('A, ratio',A,r)
    assert A>R('18.8') and r<R(".991") and leak<R('.0001') and pole<R('.0001')
    assert A-R('18.64')-(A+6)*leak-pole>R('.15')
    q=R('.064')
    assert R(3).sin()>0 and R('3.2').sin()>-R('.1')
    assert -R(4).sin()<R('.76') and R(3).sin()<R('.76')
    assert R('.76')**2/R('3.2')**2+R('1e-20')<q
    assert (1+R('1e-20'))/16<q and d.exp()/9<2*q
    assert 51*(1+q)<55
    J=2745000000000
    assert abs(L/(2*d)-J)<R('1e-35')
    loss=2*R(40).log()+4*(e*(J+2*M)/(2*M)).log()
    decay=-R(55).log()-16*q.log()
    print('loss and decay per M',loss,decay)
    assert loss<39 and decay>39.5
    assert 18*L*(L/2).exp()*T*R(T).log()<10**18
    assert R(10**18).log()+R(100).log()<R('.5')*M
    assert 39*M+R(10).log()<26300000000*R(10).log()
    print('PASS Part III')
part_three()


# Part IV. The interval certificate uses the previous primeshifts and rows functions.
def part_four():
    from flint import arb as R, ctx
    ctx.prec=192
    L,D=R('5.533'),R('5.63')
    d=R('8.8e-13')
    T=3*10**12
    M=1720000000
    N=15*M
    B=1200000000
    assert L+4*(M+N)*d<D
    S=primeshifts(D,1000)
    v=[10**10]*1000
    for _ in range(25):
        a=rows(v,S)
        s=max(a)
        v=[1+10**10*r//s for r in a]
    a=rows(v,S)
    b=max((x+y-1)//y for x,y in zip(a,v))
    print(len(primeshifts(L,1000)),len(S),b)
    assert b==1885880521 and min(v)>0
    e=R(1).exp()
    pi=R.pi()
    d0=(4*pi).log()+R.const_euler()+pi/2+R(2).log()
    y=R(B)/2
    x=R(1)/4
    A=sum(1/(j+x)-(j+x)/((j+x)**2+y*y) for j in range(3))+(1+(y/(3+x))**2).log()/2-d0
    u=R(".3")
    r=D*B*u.sinh()/(4*M*u)
    leak=B*D/pi*(2/(1-(-u).exp()))**2*(4*M*u*(r-1)).exp()
    pole=2*D*(D/2).exp()*(e*D/(8*M))**(4*M)
    print('A, ratio',A,r)
    assert A>R('18.90') and r<R(".997") and leak<R('.0001') and pole<R('.0001')
    assert A-R('18.86')-(A+6)*leak-pole>R('.03')
    assert len(primeshifts(L,1000))==69 and len(S)==75
    q=R('.05')
    # monotone sine on [2.64,4.5], endpoints bound its absolute value
    assert R('2.64').sin()<R('.49') and pi<R('3.15')
    for j in range(264,450):
        a,b=R(j)/100,R(j+1)/100
        assert (max(abs(a.sin()),abs(b.sin()))**2+R('1e-20'))/(a*a)<q
    assert (1+R('1e-20'))/R('4.5')**2<q and d.exp()/R("2.64")**2<3*q
    assert 48*(1+q)<51
    J=3143750000000
    assert abs(L/(2*d)-J)<R('1e-35')
    loss=2*R(40).log()+4*(e*(J+2*M)/(2*M)).log()
    decay=-R(51).log()-15*q.log()
    print('loss and decay per M',loss,decay)
    assert loss<39 and decay>40
    assert 27*L*(L/2).exp()*T*R(T).log()<10**18
    assert R(10**18).log()+R(100).log()<R('.5')*M
    assert 39*M+R(100).log()<29200000000*R(10).log()
    print('PASS Part IV')
part_four()


# Part V. Independent finite-dimensional tests. No projection error claim.
def folded9():
    from flint import arb as R, arb_mat as Mat, ctx
    ctx.prec=256
    for length in ['0.6','1','2.5','5']:
        a=R(length)
        m=16
        delta=a/m
        ds=2*m
        pp=[]
        stop=int(float((2*a).exp()))+1
        assert stop-1<(2*a).exp()<stop
        marked=set()
        for p in range(2,stop):
            if p in marked:continue
            marked.update(range(2*p,stop,p))
            n=p
            while n<stop:
                pp.append((R(n).log(),R(p).log()/R(n).sqrt()))
                n*=p
        pi=R.pi()
        d0=(8*pi).log()+pi/2+R.const_euler()
        def S(j):
            if j==0:return pi**2/4+2*R.const_catalan()
            z=(-j*delta/2).exp()
            v=z
            y=z**4
            t=R(0)
            for l in range(2500):
                t+=4*v/(4*l+1)**2
                v*=y
            assert 4*v/(1-y)<R('1e-74')
            return t+R(0,'1e-74')
        s=[S(j) for j in range(ds+1)]
        def ramp(t):
            if t<0:return R(0)
            assert t>0
            return t
        c=4*(delta/4).sinh()
        w=[]
        for j in range(ds):
            z=2*(delta*j/2).cosh()*c**2
            if j==0:z+=2*(s[0]-s[1])-delta*d0
            else:z-=s[j-1]-2*s[j]+s[j+1]
            for logn,weight in pp:
                for sign in (-1,1):
                    z-=weight*ramp(delta-abs(j*delta+sign*logn))
            w.append(z)
        A=Mat([[w[abs(i-j)] for j in range(m)] for i in range(m)])
        H=Mat([[w[i+j+1] for j in range(m)] for i in range(m)])
        p=Mat([[c*((2*i+1)*delta/4).exp()] for i in range(m)])
        q=Mat([[c*(-(2*i+1)*delta/4).exp()] for i in range(m)])
        def pivots(B):
            B=Mat(B)
            for i in range(m):
                assert B[i,i]>0
                for j in range(i+1,m):
                    r=B[j,i]/B[i,i]
                    for k in range(i+1,m):
                        B[j,k]=B[j,k]-r*B[i,k]
        def val(B,u):return (u.transpose()*B.solve(u))[0,0]
        pivots(A)
        bound=R('.995')
        pivots(A*bound+H)
        pivots(A*bound-H)
        b=val(A,p)
        chi=(val(A+H,p+q)+val(A-H,p-q))/2
        print('a',length,'prime powers',len(pp),'rank one',float(b),'gain',float(chi),'alpha',float(1/chi))
        assert b>40
        assert len(pp)=={"0.6":2,"1":5,"2.5":47,"5":2532}[length]
        lower,glow={"0.6":(42,326),"1":(132,741),"2.5":(1343,2889),"5":(11481,43605)}[length]
        assert lower<b<lower+1 and glow<chi<glow+1
    print("PASS Part V, 32-dimensional tests only")
folded9()


# Part VI. Bounds for the local registration law and two-site obstruction.
def verify_registration():
    from flint import arb as Real, ctx
    ctx.prec = 256
    pi = Real.pi()
    diagonal = (8*pi).log() + pi/2 + Real.const_euler()
    def sign_function(a):
        return (3*a).exp()-a.exp()-1
    assert sign_function(Real('.2811')) < 0 < sign_function(Real('.2813'))
    def edge(a):
        z = (-a/2).exp()
        return z.atanh()+z.atan()+4*(a/2).sinh()
    for width, lower in [('.2813','.039'), ('.305','.00039')]:
        L = Real(width)
        margin = 2*edge(L/2)-diagonal
        assert margin > Real(lower)
        print('midpoint margin', width, margin)
    assert edge(Real('.024'))+edge(Real('.2813'))-diagonal-Real('.1') > Real('.00039')
    assert 2*(Real('.305')/2).cosh()-(-Real('.305')/2).exp()/(1-(-2*Real('.305')).exp()) < 1
    assert 2*edge(Real('.31')/2)-diagonal < 0
    cells = 64
    h = Real(1)/100
    assert cells*h < Real(2).log()
    def angular_sum(j):
        if j == 0:
            return pi**2/4 + 2*Real.const_catalan()
        z = (-j*h/2).exp()
        step = z**4
        power = z
        total = Real(0)
        for index in range(10000):
            total += 4*power/(4*index+1)**2
            power *= step
        assert 4*power/(1-step) < Real('1e-80')
        return total + Real(0,'1e-80')
    values = [angular_sum(j) for j in range(cells+1)]
    c = 4*(h/4).sinh()
    diag = 2*c**2+2*(values[0]-values[1])-diagonal*h
    comparison = cells*diag
    for j in range(1,cells):
        off = 2*c**2*(j*h/2).cosh()-values[j-1]+2*values[j]-values[j+1]
        comparison -= 2*(cells-j)*abs(off)
    print('comparison on 64 cells:',comparison)
    assert -Real('.023257') < comparison < -Real('.023255')
    print('PASS Part VI')
verify_registration()
