"""Check a feedback-dependent second pilot with the loss ports kept explicitly."""
from math import sqrt,comb
def split(n,eta):
    return [sqrt(comb(n,k)*eta**k*(1-eta)**(n-k)) for k in range(n+1)]
def record(eta):
    # First pilot has one photon. If it survives, send two more.
    out={}
    for k,amp in enumerate(split(1,eta)):
        for j,psi in enumerate(split(2*k,eta)):
            out[(k,1-k,j,2*k-j)]=amp*psi
    assert abs(sum(x*x for x in out.values())-1)<1e-12
    return out
eta1,eta2=.75,.96
x,y=record(eta1),record(eta2)
z=sqrt(eta1*eta2)+sqrt((1-eta1)*(1-eta2))
overlap=sum(a*y[i] for i,a in x.items())
assert abs(overlap-sqrt((1-eta1)*(1-eta2))-sqrt(eta1*eta2)*z**2)<1e-12
budget=sqrt((1+2*eta1)*(1+2*eta2))
assert 1-overlap<=(1-z)*budget
print('overlap',round(overlap,10),'deficit bound',round((1-z)*budget,10))
