"""Part XIII. Run with Python 3 and python-flint, with assertions enabled."""
from flint import arb, acb, ctx
ctx.prec = 160
masses = "0.51099895 105.6583755 1776.93 2.16 4.70 93.5 1273 4183 172570".split()
logs = [arb(m).log() for m in masses]

def species(s):
    return sum((-s * ell).exp() for ell in logs)

def increment(a, b, depth=0):
    if depth > 35:
        raise ArithmeticError("boundary not resolved")
    box = acb(a.real.union(b.real), a.imag.union(b.imag))
    value = species(box)
    if not value.contains(0):
        ratio = species(b) / species(a)
        if ratio.real > 0:
            return ratio.arg()
    mid = (a+b)/2
    return increment(a, mid, depth+1) + increment(mid, b, depth+1)

def count(left, right, bottom="0", top="30"):
    corners = [acb(arb(x), arb(y)) for x,y in
               [(left,bottom),(right,bottom),(right,top),(left,top)]]
    angle = sum(increment(corners[i-1],corners[i]) for i in range(4))
    result = (angle/(2*arb.pi())).unique_fmpz()
    if result is None:
        raise ArithmeticError("winding number unresolved")
    print(left,right,bottom,top,result)
    return int(result)

if __name__ == "__main__":
    cases = [("-1","2",61),("-0.2245","0.4175",61),("-1","-0.2235",1),
             ("0.4165","2",1),("0.45","0.55",0),("0.4","0.6",2),("0.3","0.7",4)]
    for left,right,expected in cases:
        if count(left,right) != expected:
            raise ArithmeticError("unexpected number of zeros")
    print("Part XIII: all seven counts verified")

"""Part XIV. Rigorous scalar bounds via python-flint, 192 bits."""
from flint import arb, ctx
ctx.prec = 192
pi = arb.pi()
ratio = (arb(3)/2)**8 * (-5*pi).exp()
tail = 256*(-3*pi).exp()/(1-ratio)
variance = arb(81)/8*pi*tail
slope = 8*pi*tail
constant = 2 + 4*pi*(3/(10*pi)).exp()
if not (variance < arb("0.66") and slope < 1 and constant < 16):
    raise ArithmeticError("scalar bound failed")
print("variance / y, slope correction, moment constant",variance,slope,constant)
for X in (4,10,20,50,100,1000):
    q = 3*X**2/(10*pi)
    threshold = constant*q*q.log()/4
    k = int(float(threshold))+1
    if not k-1 < threshold < k:
        raise ArithmeticError("unresolved rounding")
    print(X,k,threshold)
# Part XV. Exact integer checks, standard library.
from math import factorial, comb, prod
from fractions import Fraction
def check_part_xv():
    def primes(n):
        return [p for p in range(2,n+1) if all(p%d for d in range(2,p))]
    def mu(n):
        factors=[p for p in primes(n) if n%p==0]
        return 0 if prod(factors)!=n else (-1)**len(factors)
    def rank(matrix):
        # Matrix entries in Q.
        rows=[list(map(Fraction,row)) for row in matrix]
        r=0
        for j in range(len(rows[0])):
            i=next((i for i in range(r,len(rows)) if rows[i][j]),None)
            if i is None: continue
            rows[r],rows[i]=rows[i],rows[r]
            for i in range(r+1,len(rows)):
                q=rows[i][j]/rows[r][j]
                rows[i]=[x-q*y for x,y in zip(rows[i],rows[r])]
            r+=1
        return r
    # Two local blocks, with distinct coordinates at each of A,B,C.
    entries=[(0,0,0),(1,1,0),(2,2,1),(3,2,2)]
    ranks=[]
    for j in range(3):
        matrix=[[0]*12 for _ in range((4,3,3)[j])]
        for v in entries:
            u,w=v[:j]+v[j+1:]
            matrix[v[j]][3*u+w]=1
        ranks.append(rank(matrix))
    if ranks!=[4,3,3] or prod(ranks)<=2**5: raise ArithmeticError(ranks)
    det={-1:1,0:1}
    for n in range(1,65):
        for j in range(n+1):
            if prod(n-i for i in range(j))!=comb(n,j)*factorial(j): raise ArithmeticError(n)
        det[n]=det[n-1]*factorial(n)
        val=prod(Fraction(det[m]*det[m-2],det[m-1]**2)**mu(n//m)
                 for m in range(1,n+1) if n%m==0)
        factors=[p for p in primes(n) if n%p==0]
        if val!=(factors[0] if len(factors)==1 else 1): raise ArithmeticError(n)
    # Formal series -X d/dX log[(1+5X+5X^2)/(1-X)] with sign
    # reversed to convert d/dX into -d/ds divided by log 5.
    coeff=[1,6,11]
    c1=coeff[1]
    c2=2*coeff[2]-coeff[1]**2
    if (c1,c2)!=(6,-14): raise ArithmeticError(c2)
    print('Part XV passed. Cut ranks',ranks,'Divisor tests 1..64. Local coefficients',c1,c2)
if __name__=='__main__':
    check_part_xv()

# Part XVI. Sufficient thresholds from the absolutely convergent half-plane.
def check_part_xvi():
    from flint import acb_series, arb, acb, ctx
    ctx.prec=192
    pi=arb.pi()
    def ratio(s):
        z=acb_series([s,1],prec=2).zeta()
        return z[1]/z[0]
    def threshold(h):
        M=5*h/2
        t=M+M*M/(16*arb(2).log())
        k=int(float(t))+1
        if not (k-1<t<k): raise ArithmeticError(t)
        return k
    for x in [10,100,1000,10**13,10**20,10**50,10**100]:
        h=arb(10)/3-pi.log()/2+(((arb(3)/2)**2+arb(x)**2).sqrt()/2).log()/2-ratio(acb(1.5)).real
        print("band",x,threshold(h))
        if x<=1000:
            s=acb(1.5,x)
            a=(1/s+1/(s-1)-pi.log()/2+(s/2).digamma()/2+ratio(s)).real
            print("point",x,a,threshold(a))
if __name__=='__main__':
    check_part_xvi()

"""Part XVII. Run with Python 3 and python-flint. No zero list input."""
def shell_certificates():
    from flint import ctx,arb
    from math import isqrt
    ctx.prec=160
    T=arb(3)*10**12
    b=arb(4)/10**11
    d=b/32
    eta=(arb(1)/arb('3.74'))**32
    if not (d*T*(-d/2).exp()>arb("3.74")): raise ArithmeticError
    for M,num,den in [(50000000,5533,500),(10000000,14,1),(1000000,16,1)]:
        L=arb(num)/den
        J=M*num//den
        if not J*den==num*M: raise ArithmeticError
        upper=(L+2*b).exp()
        N=int(float(upper))
        if not (N<upper<N+1): raise ArithmeticError
        prime=bytearray([1])*(N+1)
        for p in range(2,isqrt(N)+1):
            if prime[p]: prime[p*p::p]=bytes((N-p*p)//p+1)
        mass=arb(0); count=0; near=0
        for p in range(2,N+1):
            if not prime[p]: continue
            a=arb(p).log()
            n=p; k=1
            while n<=N:
                count+=1
                z=M*k*a
                j=round(float(z))
                delta=abs(z-j)
                if not delta<arb(1)/2: raise ArithmeticError((n,'nearest'))
                if delta<2*b*M:
                    mass+=2*a/arb(n).sqrt()
                    near+=1
                elif not delta>2*b*M: raise ArithmeticError((n,'overlap'))
                k+=1; n*=p
        gap=(1/(2*b)).log()-4*b*M/(1-2*b*M)*(1+arb(M).log())
        d0=(8*arb.pi()).log()+arb.const_euler()+arb.pi()/2
        margin=gap-d0-mass
        tail=3*eta*(J+1)*(L/2).exp()*3*T.log()/T
        bound=margin*b/2048-tail
        if not (gap>22 and d0<6 and mass<9 and tail<arb('1e-15') and bound>arb('1e-13')): raise ArithmeticError
        print('L, M, J, N, prime powers, hits',num,den,M,J,N,count,near)
        print('mass, gap, margin, tail, bound',mass,gap,margin,tail,bound)
if __name__=='__main__':
    shell_certificates()

# Additional 224-bit cross-check of all rounded table entries. Run without -O.
from flint import arb,ctx
ctx.prec=224
from math import isqrt
def test(num,den,M,N,hits,count,limits):
    L=arb(num)/den
    b=arb(4)/10**11
    T=arb(3)*10**12
    assert arb(N).log()<L+2*b<arb(N+1).log()
    # Smallest prime factor sieve, recovering p^k by checking its radical.
    from array import array
    spf=array("I",[0])*(N+1)
    for j in range(2,isqrt(N)+1):
        if spf[j]==0:
            for m in range(j*j,N+1,j):
                if not spf[m]: spf[m]=j
    total=0; near=0; cost=arb(0)
    for n in range(2,N+1):
        p=spf[n] or n
        m=n
        while m%p==0: m//=p
        if m!=1: continue
        total+=1
        t=M*arb(n).log()
        j=(t+arb('0.5')).floor().unique_fmpz()
        assert j is not None
        if abs(t-j)>2*b*M:continue
        assert abs(t-j)<2*b*M
        cost+=2*arb(p).log()/arb(n).sqrt()
        near+=1
    assert (total,near)==(count,hits)
    gap=-(2*b).log()-4*b*M/(1-2*b*M)*(1+arb(M).log())
    margin=gap-cost-(8*arb.pi()).log()-arb.const_euler()-arb.pi()/2
    tail=9*(arb('3.74')**(-32))*(M*num//den+1)*(L/2).exp()*T.log()/T
    c,g,a,e,f=map(arb,limits.split())
    assert cost<c and gap>g and margin>a and tail<e and (b*margin/2048-tail)*10**13>f
    print(num,den,M,total,near,'pass')
test(5533,500,50000000,63959,49,6503,'8.100 23.098 9.627 5.62e-18 1.880')
test(14,1,10000000,1202604,150,93371,'6.606 23.221 11.244 6.17e-18 2.196')
test(16,1,1000000,8886110,101,595877,'1.867 23.246 16.007 1.92e-18 3.126')
