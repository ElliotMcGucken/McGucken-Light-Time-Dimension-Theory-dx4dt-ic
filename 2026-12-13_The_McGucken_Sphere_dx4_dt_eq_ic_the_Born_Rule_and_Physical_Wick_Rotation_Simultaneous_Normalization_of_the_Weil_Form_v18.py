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
