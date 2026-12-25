"""Exact rational checks for the collar-removal defect and local-energy gates.
Finite algebraic calibrations only; no interacting continuum simulation.
"""
from fractions import Fraction as F
from itertools import product
from test_weak_coupling import I, mul, conj, unit, trace
import unittest

def psd2(a,b,c):
    return a>=0 and b>=0 and a*b>=c*c
def variance(weights,values):
    z=sum(weights); e=sum(w*x for w,x in zip(weights,values))/z
    return sum(w*(x-e)**2 for w,x in zip(weights,values))/z
def condvar_joint(law,f,key):
    groups={}
    for x,w in law.items():
        k=key(x); groups.setdefault(k,[]).append((w,f(x)))
    return sum(sum(w for w,_ in vals)*variance([w for w,_ in vals],[y for _,y in vals])
               for vals in groups.values())

class CollarRemoval(unittest.TestCase):
    def test_noncommuting_defect_bridge(self):
        for aroot,B,c in product((F(1,2),F(1,3),F(1,4)),(F(1,3),F(1,4)),(F(1,8),F(-1,10))):
            A=aroot**2; d=F(1,2)
            self.assertTrue(psd2(B,d-A,c))  # L >= A Q
            self.assertTrue(psd2(1-B,1-d,-c))  # L <= I, P positive
            m=1/(1/A+(1+1/aroot)**2/B)
            self.assertTrue(psd2(B-m,d-m,c))
            self.assertGreater(m,0)
            self.assertNotEqual(c,0)  # not block diagonal
    def test_diagonal_only_is_not_enough(self):
        # P rank-one projection onto (1,1)/sqrt(2); both compressions
        # have norm 1/2, while full norm is 1. Fine defect fails.
        self.assertTrue(psd2(F(1,2),F(1,2),F(1,2)))
        self.assertFalse(psd2(F(1,2),F(1,2)-F(1,100),-F(1,2)))
    def test_prediction_vs_elapsed_contraction(self):
        # Symmetric binary chain with flip probability 1/n at a=1/n².
        # Not SU2; exact algebraic illustration of the adjacent-label issue.
        for n in (4,8,16,32,100):
            r=1-F(2,n); b=n*n
            gamma=r # next label exact
            self.assertLessEqual(1-gamma**2,2*(1-r))
            self.assertGreaterEqual(gamma,1-F(2,n))
            self.assertLessEqual(r**b,1/(1+b*F(2,n)))
        self.assertGreater(1-F(2,100),F(97,100))
    def test_plaquette_local_action_36_cases(self):
        k=F(1,8); K=F(2); sqrt2K=F(2)
        for n,l,axis in product((1,3,10),(1,2,3,4),(1,2,3)):
            beta=F(n*n); t=F(1,8*n)
            c=[unit(F(1,3),1),unit(F(-1,4),2),unit(F(1,5),3)]
            c.append(mul(mul(c[0],c[1]),conj(c[2])))
            # Non-flat but good center background.
            c[3]=mul(c[3],unit(t,axis))
            V0=1-trace(c)
            self.assertLessEqual(beta*V0,K)
            x=c[:]
            for i in range(l): x[i]=mul(c[i],unit((-1)**i*t,1+(i+axis)%3))
            diff=beta*abs((1-trace(x))-V0)
            self.assertLessEqual(diff,2*k*l*sqrt2K+2*k*k*l*l)
            self.assertLessEqual(diff,12*k*l*sqrt2K+48*k*k*l)
    def test_relative_posterior_variance_gate(self):
        # Good exterior 0,1 densities relative to uniform lambda bounded
        # between 1/L and L. Bad exterior 2 allowed arbitrary positive tilt.
        ph=[F(9,20),F(9,20),F(1,10)]
        nus=[[F(2,3),F(1,3)],[F(1,3),F(2,3)],[F(1,100),F(99,100)]]
        mu=[sum(ph[h]*nus[h][x] for h in range(3)) for x in range(2)]
        eps=max(ph[2]*nus[2][x]/mu[x] for x in range(2))
        L=F(3,2)
        for h in (0,1):
            for x in range(2): self.assertTrue(1/L<=2*nus[h][x]<=L)
        self.assertLess(eps,1)
        for f in ((0,1),(-10,3),(2,2)):
            loss=sum(ph[h]*variance(nus[h],f) for h in range(3))
            self.assertGreaterEqual(loss,(1-eps)/L**2*variance(mu,f))
        pg=ph[0]+ph[1]
        for x in range(2): self.assertLessEqual(mu[x],pg*L/(1-eps)*F(1,2))
    def test_small_bad_probability_is_not_posterior(self):
        for n in (10,50,100,1000):
            eps=F(1,n); eta=eps**2
            good=[1-eta,eta]; bad=[eta,1-eta]
            mu=[(1-eps)*good[x]+eps*bad[x] for x in range(2)]
            post_bad=eps*bad[1]/mu[1]
            loss=(1-eps)*variance(good,[0,1])+eps*variance(bad,[0,1])
            self.assertGreater(post_bad,1-F(2,n))
            self.assertLessEqual(loss/variance(mu,[0,1]),F(2,n))
    def test_exact_label_heatbath_comparison(self):
        # Two fine variables with labels {0,1} that aggregate two of three
        # fine points. Positive rational law, no lumpability assumed.
        xs=list(product(range(3),repeat=2))
        ws={x:F(1+(x[0]+2*x[1])%5) for x in xs}
        z=sum(ws.values()); law={x:w/z for x,w in ws.items()}
        def label(a): return int(a==2)
        for coefs in product((-1,0,2),repeat=4):
            def f(x): return F(coefs[2*label(x[0])+label(x[1])])
            for i in (0,1):
                other=1-i
                fine=condvar_joint(law,f,lambda x:x[other])
                coarse=condvar_joint(law,f,lambda x:label(x[other]))
                self.assertGreaterEqual(coarse,fine)
    def test_variance_projection_gate_arithmetic(self):
        for s,d in product((F(1,4),F(1,2),F(3,4)),(F(1,3),F(1,2),F(2,3))):
            A=d*(1-s*s)/2
            self.assertGreater(A,0)
            self.assertLessEqual(A,F(1,2))
        # Exact coarse/physical Dirichlet energies for a finite positive
        # Markov kernel whose label compression does not commute with it.
        P=[[F(3,4),F(1,8),F(1,8)],
           [F(1,8),F(1,2),F(3,8)],
           [F(1,8),F(3,8),F(1,2)]]
        h=[F(1),F(1),F(-2)]; ph=[sum(a*b for a,b in zip(row,h)) for row in P]
        pi=[F(1,3)]*3
        energy=sum(w*x*(x-y) for w,x,y in zip(pi,h,ph))
        label_P=[[F(3,4),F(1,4)],[F(1,2),F(1,2)]]
        # Derived from joint P by grouping states 0 and 1, re-evaluate exact row.
        pc01=(P[0][2]+P[1][2])/2
        label_P[0]=[1-pc01,pc01]
        hc=[F(1),F(-2)]; pc_h=[sum(a*b for a,b in zip(row,hc)) for row in label_P]
        self.assertEqual(energy,sum(w*x*(x-y) for w,x,y in zip([F(2,3),F(1,3)],hc,pc_h)))
        self.assertNotEqual(ph[0],ph[1])

if __name__=="__main__": unittest.main()
