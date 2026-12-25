"""Exact rational checks of conditioned Z2 plaquette strips and scalar budgets.

Finite analogues only: no continuum or compact non-Abelian simulation.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import unittest

def strip(s, times, seed=0):
    """Two free links per slice of a spatial plaquette, other factors fixed.
    w(-1)=s**2, half spatial weights at open endpoints. Extra one-link
    exterior-field tilts are allowed, so need not be sign symmetric.
    """
    for x in product((0,1),repeat=2*times):
        exponent=0
        for t in range(times):
            spatial=(x[2*t]^x[2*t+1]) != ((t+seed)%2)
            tilt=(x[2*t] != ((t//2+seed)%2))
            exponent+=(int(spatial)+int(tilt))*(1 if t in (0,times-1) else 2)
        for t in range(times-1):
            exponent+=2*sum(x[2*t+i]!=x[2*t+2+i] for i in (0,1))
        yield x,s**exponent

def joint(law,A,B,fixed=()):
    out=[[F(0) for _ in range(2**len(B))] for _ in range(2**len(A))]
    def idx(x,positions):
        k=0
        for i in positions: k=2*k+x[i]
        return k
    for x,w in law:
        if all(x[i]==v for i,v in fixed):
            out[idx(x,A)][idx(x,B)]+=w
    z=sum(map(sum,out))
    return [[v/z for v in row] for row in out]

def psd(M):
    """Exact Schur elimination for real symmetric positive semidefiniteness."""
    A=[r[:] for r in M]
    while A:
        v=A[0][0]
        if v<0: return False
        if v==0:
            if any(A[0][1:]): return False
            A=[r[1:] for r in A[1:]]
        else:
            A=[[A[i][j]-A[i][0]*A[0][j]/v for j in range(1,len(A))]
               for i in range(1,len(A))]
    return True

def correlation_bound(J,r):
    p=[sum(row) for row in J]
    q=[sum(col) for col in zip(*J)]
    # Cov(E[f|B]) <= r^2 Cov(f); constants cancel identically.
    M=[[(r*r*(p[i]*(i==j)-p[i]*p[j])
         -sum(J[i][k]*J[j][k]/q[k] for k in range(len(q)))+p[i]*p[j])
        for j in range(len(p))] for i in range(len(p))]
    return psd(M)

def eta(alpha,d):
    return alpha**d/(1-alpha)

class Multiscale(unittest.TestCase):
    def test_slab_endpoint_24_cases(self):
        for s,t,seed in product((F(19,20),F(9,10),F(17,20)),(2,3,4,5),range(2)):
            alpha=3*(1-s*s)/(1+s*s)
            self.assertLess(eta(alpha,1),1)
            law=list(strip(s,t,seed))
            J=joint(law,(0,1),(2*t-2,2*t-1))
            self.assertTrue(correlation_bound(J,min(F(1),eta(alpha,t-1))))
    def test_history_screening_24_cases(self):
        for s,t,u,seed in product((F(19,20),F(9,10),F(17,20)),(3,4),(0,1),range(2)):
            alpha=3*(1-s*s)/(1+s*s)
            law=list(strip(s,t,seed))
            # Condition on the other link of X_0. Reveal its subsequent history.
            J=joint(law,(0,),tuple(range(3,2*t,2)),((1,u),))
            self.assertTrue(correlation_bound(J,min(F(1),eta(alpha,1))))
    def test_projection_angles_12_cases(self):
        for s,t,seed in product((F(19,20),F(9,10),F(17,20)),(3,4),range(2)):
            a=3*(1-s*s)/(1+s*s)
            J=joint(list(strip(s,t,seed)),(2,),(3,))
            self.assertTrue(correlation_bound(J,min(F(1),eta(a,1))))
    def test_decimation_tv_18_cases(self):
        for s,t,seed in product((F(19,20),F(9,10),F(17,20)),(3,4,5),range(2)):
            alpha=3*(1-s*s)/(1+s*s)
            # Integrate all middle and opposite links; pair of retained endpoint
            # variables has original graph separation t-1.
            J=joint(list(strip(s,t,seed)),(0,),(2*t-2,))
            col0=J[0][0]/(J[0][0]+J[1][0])
            col1=J[0][1]/(J[0][1]+J[1][1])
            self.assertLessEqual(abs(col0-col1),eta(alpha,t-1))
    def test_nontrivial_exact_covariance_guard(self):
        J=[[F(3,8),F(1,8)],[F(1,8),F(3,8)]]
        self.assertTrue(correlation_bound(J,F(1,2)))
        self.assertFalse(correlation_bound(J,F(49,100)))
    def test_geometric_budget(self):
        for th in (F(1,2),F(1,3),F(3,4)):
            for n in range(1,20):
                self.assertLessEqual(sum(th**k for k in range(1,n+1)),th/(1-th))
                for i in range(n):
                    self.assertLessEqual(sum(th**abs(i-j) for j in range(n) if i!=j),2*th/(1-th))
    def test_history_accumulation_obstruction(self):
        # Fair X, noisy independent observations with correct probability 3/4.
        # For X in +/-1, majority decoder residual E[(X-decoder)^2]=4*error.
        def error(n): return sum(F(comb(n,k))*F(3,4)**k*F(1,4)**(n-k)
                                   for k in range((n+1)//2))
        self.assertEqual(error(1),F(1,4))
        self.assertGreater(error(3),error(9))
        self.assertLess(4*error(101),F(1,100))
    def test_recursive_budget(self):
        q=F(2,3); es=[F(1,2)**k/12 for k in range(1,20)]
        b=q
        for e in es: b=max(b,q)+e
        self.assertEqual(b,q+sum(es))
        self.assertLess(b,F(3,4))

if __name__=="__main__": unittest.main()
