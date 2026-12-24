"""Exact rational algebra/control regressions; not proofs of continuum or gauge dynamics."""
from fractions import Fraction as Q
import unittest

def matvec(A, h):
    return [sum(a*b for a,b in zip(row,h)) for row in A]

def transpose(A):
    return [list(row) for row in zip(*A)]

def sqnorm(x):
    return sum(t*t for t in x)

def two_sided(A,h,r):
    return (all(v>0 for v in h)
            and all(a>=0 for row in A for a in row)
            and all(x<=r*y for x,y in zip(matvec(A,h),h))
            and all(x<=r*y for x,y in zip(matvec(transpose(A),h),h)))

class PriorityTests(unittest.TestCase):
    def test_geometric_band_bound(self):
        # exp(-τ E)=2^-k with k=1,2,3; a=2 log 2, τ=1.
        mass=[Q(1,7),Q(2,7),Q(4,7)]
        for n in range(1,30):
            F=sum(w*Q(1,2**(k*n)) for k,w in enumerate(mass,1))
            self.assertLessEqual(mass[0]*Q(1,4**n),F)
        # A slow positive-mass component eventually violates faster rate.
        q=Q(1,8)
        self.assertGreater(mass[0]*Q(1,2**12),q**12)
    def test_open_endpoint(self):
        q=Q(1,4)
        for n in range(15):
            self.assertEqual(q**n,Q(1,4**n)) # atom at threshold allowed
        # q*exp(τ b)<1 for b=log 2
        self.assertEqual(q*2,Q(1,2))
    def test_fourier_constants(self):
        for M in (Q(0),Q(1),Q(41,7)):
            self.assertLessEqual(3*M/16+M/8,M/2)
            self.assertLessEqual(3*M/16+M/4,M/2)
        self.assertEqual(3*Q(1,16)+Q(1,8),Q(5,16))
        self.assertEqual(3*Q(1,16)+Q(1,4),Q(7,16))
    def test_two_sided_weighted(self):
        A=[[Q(1,10),Q(1,5)],[Q(1,5),Q(3,10)]]
        h=[Q(1),Q(2)]
        r=Q(1,2)
        self.assertTrue(two_sided(A,h,r))
        for x in [[Q(a,3),Q(b,5)] for a in range(-8,9) for b in range(-8,9)]:
            self.assertLessEqual(sqnorm(matvec(A,x)),r*r*sqnorm(x))
    def test_row_only_not_hilbert_bound(self):
        d=4
        r=Q(3,4)
        A=[[r]+[Q(0)]*(d-1) for _ in range(d)]
        h=[Q(1)]*d
        self.assertTrue(all(x<=r for x in matvec(A,h)))
        self.assertFalse(two_sided(A,h,r))
        self.assertGreater(sqnorm(matvec(A,[Q(1),Q(0),Q(0),Q(0)])),1)
    def test_operator_margin(self):
        r,eta=Q(3,4),Q(1,8)
        beta=r+eta
        self.assertEqual(beta,Q(7,8))
        k=next(k for k in range(1,100) if beta**k<=Q(1,2))
        self.assertEqual(k,6)
        for n in range(20):
            self.assertLessEqual(beta**(k*(n+1)),Q(1,2)*beta**(k*n))
    def test_slow_spectral_component(self):
        # One first-step decay is not a uniform moment ratio.
        F=lambda n: Q(99,100)*Q(1,4)**n+Q(1,100)*Q(9,10)**n
        self.assertLess(F(1),F(0)/2)
        self.assertGreater(F(11),F(10)/2)
    def test_excitation_tail(self):
        atoms=[(Q(2),Q(1,2)),(Q(4),Q(1,4)),(Q(100),Q(1,4))]
        c=sum(w for _,w in atoms)
        K=sum(e*w for e,w in atoms)
        M=2*K/c+1
        band=sum(w for e,w in atoms if 2<=e<=M)
        self.assertGreaterEqual(band,c/2)
        self.assertLess(sum(w for e,w in atoms if e>M),c/2)
    def test_error_floor(self):
        q,delta=Q(3,4),Q(1,8)
        F=delta/(1-q)
        self.assertEqual(F,q*F+delta)
        self.assertGreater(F,0)

if __name__=="__main__":
    unittest.main()
