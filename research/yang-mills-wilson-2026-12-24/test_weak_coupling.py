"""Exact-rational SU(2) algebra and finite certificate regressions.

The sampled two-point variables are a discrete calibration of Wilson weights,
not Haar integration, continuum scaling evidence, or a numerical proof.
"""
from fractions import Fraction as F
from itertools import product
import unittest

I=(F(1),F(0),F(0),F(0))

def mul(q,r):
    a,b,c,d=q; e,f,g,h=r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def conj(q): return (q[0],-q[1],-q[2],-q[3])
def norm2(q): return sum(x*x for x in q)
def dist2(q,r): return sum((a-b)**2 for a,b in zip(q,r))
def unit(t,axis=1):
    t=F(t); s=1+t*t
    x=[(1-t*t)/s,F(0),F(0),F(0)]
    x[axis]=2*t/s
    return tuple(x)
def trace(links,signs=(1,1,-1,-1)):
    q=I
    for x,s in zip(links,signs):
        q=mul(q,x if s==1 else conj(x))
    return q[0]                 # normalized real trace in SU(2)
def replace(xs,i,x):
    out=list(xs); out[i]=x; return out
def exp_neg_interval(x):
    assert 0<=x<=1
    term=F(1); total=term
    for k in range(1,13):
        term*=(-x)/k
        total+=term
        if k==11: lo=total
    return lo,total             # 11th lower, 12th upper (alternating terms)

def corr2_upper_2x2(intervals):
    a,b,c,d=intervals
    lo=a[0]*d[0]-b[1]*c[1]
    hi=a[1]*d[1]-b[0]*c[0]
    det=max(abs(lo),abs(hi))
    al,bl,cl,dl=(x[0] for x in intervals)
    return det**2/((al+bl)*(cl+dl)*(al+cl)*(bl+dl))

class WeakCoupling(unittest.TestCase):
    def test_mixed_difference_72_cases(self):
        base=[unit(F(1,3),i) for i in (1,2,3,1)]
        for i in range(4):
            for j in range(i+1,4):
                for a,b in product((F(-1,5),F(1,7),F(2,3)),(F(-2,7),F(1,9))):
                    x=mul(base[i],unit(a,(i+1)%3+1))
                    y=mul(unit(b,(j+2)%3+1),base[j])
                    u=replace(base,i,x); v=replace(base,j,y)
                    uv=replace(u,j,y)
                    for signs in ((1,1,-1,-1),(-1,1,-1,1)):
                        mixed=trace(uv,signs)-trace(u,signs)-trace(v,signs)+trace(base,signs)
                        self.assertLessEqual(mixed*mixed,dist2(x,base[i])*dist2(y,base[j]))
                        self.assertEqual(norm2(x),1)
    def test_anchored_remainder(self):
        base=[unit(F(i+1,9),i%3+1) for i in range(4)]
        ts=[F(1,100),F(-2,100),F(3,100),F(-4,100)]
        x=[mul(q,unit(t,(i+1)%3+1)) for i,(q,t) in enumerate(zip(base,ts))]
        radii=[2*abs(t) for t in ts]
        for signs in ((1,1,-1,-1),(-1,1,1,-1),(1,-1,1,-1)):
            residual=trace(x,signs)-trace(base,signs)-sum(
                trace(replace(base,i,x[i]),signs)-trace(base,signs) for i in range(4))
            self.assertLessEqual(abs(residual),sum(radii[i]*radii[j] for i in range(4) for j in range(i+1,4)))
        for i in range(4):
            self.assertLessEqual(dist2(x[i],base[i]),radii[i]**2)
    def test_weak_chart_two_point_24_cases(self):
        # Each sample variable has diameter <=1/(4*n) at beta=n^2.
        # Two spatial plaquette slots are free; remaining slots fixed.
        # Add one temporal-to-identity factor for each free coordinate.
        alpha=F(7,32); eta=alpha/(1-alpha)
        for n,axis,sign in product((1,2,10,100), (1,2,3),(-1,1)):
            beta=F(n*n); t=F(1,8*n)
            u=unit(t,1); v=unit(sign*t,axis)
            self.assertLessEqual(dist2(u,I),F(1,4*n)**2)
            intervals=[]
            for x,y in product((I,u),(I,v)):
                action=beta*(1-trace([x,y,I,I])+1-x[0]+1-y[0])
                intervals.append(exp_neg_interval(action))
            self.assertLessEqual(corr2_upper_2x2(intervals),eta**2)
    def test_chart_budget(self):
        alpha=F(14)*F(1,8)**2
        self.assertEqual(alpha,F(7,32))
        self.assertEqual(alpha/(1-alpha),F(7,25))
        for b in (1,2,8,32,100):
            self.assertLessEqual(alpha**b/(1-alpha),F(7,25))
    def test_quadratic_pivot_128_steps(self):
        q0=F(3,4); d=F(1,4); g=q0-d; K=F(1,4)
        q=q0; S=F(0)
        # n<=128: squares are telescopically dominated; linear sum is not required.
        for j in range(1,129):
            e=K/(j+1); S+=e*e; new=q0+S/g
            self.assertGreaterEqual(new-q,0)
            self.assertGreaterEqual(new-d,0)
            self.assertGreaterEqual((new-q)*(new-d),e*e)
            self.assertLessEqual(S,K*K*(1-F(1,j+1)))
            self.assertLess(new,F(7,8))
            q=new
        # Equality threshold and failed determinant guard.
        self.assertLess((F(1,2)-F(1,2))*(F(1,2)-F(1,4)),F(1,10)**2)
    def test_entire_previous_subspace_budget(self):
        alpha=F(7,32)
        for j in range(1,24):
            # Hypothetical separated supports: ell_jk=j+abs(j-k).
            bounds=[alpha**(j+abs(j-k))/(1-alpha) for k in range(j)]
            self.assertLessEqual(sum(a*a for a in bounds),alpha**(2*j+2)/((1-alpha)**2*(1-alpha**2)))
        # Adjacent-scale separation alone does not force e_j ->0.
        self.assertEqual(alpha/(1-alpha),F(7,25))
    def test_strictly_positive_mixture_obstruction(self):
        for eps in (F(1,4),F(1,16),F(1,1000)):
            law={}
            for z,x,y in product((-1,1),repeat=3):
                law[z,x,y]=F(1,2)*(1-eps if x==z else eps)*(1-eps if y==z else eps)
            self.assertTrue(all(w>0 for w in law.values()))
            self.assertEqual(sum(law.values()),1)
            self.assertEqual(sum(w*x*y for (z,x,y),w in law.items()),(1-2*eps)**2)
            for z in (-1,1):
                p=[[2*law[z,x,y] for y in (-1,1)] for x in (-1,1)]
                self.assertEqual(p[0][0]*p[1][1],p[0][1]*p[1][0])
        self.assertGreater((1-2*F(1,1000))**2,F(99,100))
    def test_flat_su2_periodic_holonomy(self):
        for L in (3,4,7):
            # Constant x-direction links, other directions and time identity.
            g=unit(F(1,2),1)
            self.assertEqual(mul(g,conj(g)),I)
            for mu in range(4):
                for nu in range(mu+1,4):
                    a=g if mu==0 else I
                    b=g if nu==0 else I
                    self.assertEqual(trace([a,b,a,b]),1)
            w=I
            for _ in range(L): w=mul(w,g)
            self.assertNotEqual(w[0],1)
            self.assertEqual(norm2(w),1)
            h=unit(F(2,3),2)
            self.assertEqual(mul(mul(h,w),conj(h))[0],w[0])
    def test_relative_bad_variance_budget(self):
        q_fine=F(7,25); q_coarse=F(3,4); eps=F(1,8)
        q=max(q_fine,q_coarse)+(1-q_fine)*eps
        self.assertEqual(q,F(21,25))
        self.assertLess(q,1)
        # Not equivalent to rare probability: a centered function supported on
        # a rare label carries all its variance there.
        p=F(1,1000)
        weights=[(p/2,1),(p/2,-1),(1-p,0)]
        self.assertEqual(sum(w*x*x for w,x in weights if x),sum(w*x*x for w,x in weights))

if __name__=="__main__": unittest.main()
