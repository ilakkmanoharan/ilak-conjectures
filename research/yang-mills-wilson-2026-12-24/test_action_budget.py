"""Exact arithmetic finite checks of the action-budget comparison and reconstruction gates.
Not continuum simulations, full Haar quadratures, or proofs of uniform coarse mixing.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
import unittest
from test_weak_coupling import unit, mul, conj

def normal(j):
    m=[sum(row) for row in j]; t=sum(m)
    return [x/t for x in m], [[j[i][k]/m[i] for k in range(len(m))] for i in range(len(m))]
def aggregate(pi,p,labels):
    n=max(labels)+1
    mu=[sum(pi[i] for i in range(len(pi)) if labels[i]==z) for z in range(n)]
    q=[[sum(pi[i]*p[i][j] for i in range(len(pi)) for j in range(len(pi))
            if labels[i]==z and labels[j]==w)/mu[z] for w in range(n)] for z in range(n)]
    e=[[q[labels[i]][labels[j]]*pi[j]/mu[labels[j]] for j in range(len(pi))] for i in range(len(pi))]
    return mu,q,e
def var(pi,f):
    a=sum(x*y for x,y in zip(pi,f))
    return sum(x*(y-a)**2 for x,y in zip(pi,f))
def energy(pi,p,f):
    return sum(pi[i]*p[i][j]*(f[i]-f[j])**2 for i in range(len(pi)) for j in range(len(pi)))/2
def matmul(p,q):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*q)] for row in p]
def dot(w,v):
    return sum(x*y for x,y in zip(w,v))
def e_bounds(x,n=24):
    # Positive arguments only; geometric majorant of Taylor tail.
    assert x>=0 and x<n+2
    e=sum(x**k/F(factorial(k)) for k in range(n+1))
    tail=x**(n+1)/F(factorial(n+1))/(1-x/F(n+2))
    return e,e+tail
def gap2(q):
    return q[0][1]+q[1][0]

class ActionBudget(unittest.TestCase):
    def setUp(self):
        # Symmetric positive endpoint *joint* weights with nonconstant endpoint tilts.
        # Arbitrary finite algebra model, NOT a Wilson ground-state computation.
        self.j=[[F(16),F(4),F(2),F(4)],[F(4),F(8),F(1),F(2)],
                [F(2),F(1),F(10),F(5)],[F(4),F(2),F(5),F(32)]]
        self.pi,self.p=normal(self.j); self.z=[0,0,1,1]
        self.delta=min(self.p[i][k]/self.p[j][k] for i,j,k in product(range(4),repeat=3) if self.z[i]==self.z[j])
        self.theta=self.delta**2
    def test_actual_su2_temporal_action_variation(self):
        # Rational unit quaternions, scalar ReTr/2. 36 noncommutative cases:
        # uniform trace Lipschitz bound via exact squared quaternion distance.
        for beta,axis,j in product((1,4,16),(1,2,3),(1,2,3,4)):
            x=unit(F(j,10),axis); x1=mul(x,unit(F(1,100*beta),1+axis%3))
            y=unit(F(3,7),1+(axis+1)%3)
            t0=mul(x,conj(y))[0]; t1=mul(x1,conj(y))[0]
            dist2=sum((u-v)**2 for u,v in zip(x,x1))
            self.assertLessEqual((t0-t1)**2,dist2)
            self.assertLessEqual(beta**2*dist2,F(1,50)**2)
    def test_kernel_tilt_normalization(self):
        # Pointwise row ratios with arbitrary positive column tilt.
        k=[[F(2),F(3),F(4)],[F(3),F(2),F(5)]]
        for w in ([1,1,1],[1,500,2],[100,1,4]):
            r=[[a*b for a,b in zip(row,w)] for row in k]
            p=[[a/sum(row) for a in row] for row in r]
            self.assertTrue(all(p[0][j]>=F(4,9)*p[1][j] and p[1][j]>=F(4,9)*p[0][j] for j in range(3)))
    def test_row_comparison_survives_composition(self):
        p=self.p
        for _ in range(5):
            self.assertTrue(all(p[i][k]>=self.delta*p[j][k] for i,j,k in product(range(4),repeat=3) if self.z[i]==self.z[j]))
            p=matmul(p,self.p)
    def test_two_sided_kernel_minorization(self):
        p=self.p
        for _ in range(4):
            _,_,e=aggregate(self.pi,p,self.z)
            self.assertTrue(all(p[i][j]>=self.theta*e[i][j] for i,j in product(range(4),repeat=2)))
            r=[[(p[i][j]-self.theta*e[i][j])/(1-self.theta) for j in range(4)] for i in range(4)]
            self.assertTrue(all(sum(row)==1 for row in r))
            self.assertTrue(all(dot(self.pi,[r[i][j] for i in range(4)])==self.pi[j] for j in range(4)))
            p=matmul(p,self.p)
    def test_posterior_retention_and_energy(self):
        mu,q,e=aggregate(self.pi,self.p,self.z)
        for f in product((-1,0,2),repeat=4):
            fine=sum(mu[z]*var([self.pi[i]/mu[z] for i in range(4) if self.z[i]==z],[f[i] for i in range(4) if self.z[i]==z]) for z in range(2))
            post=F(0)
            for z,y in product(range(2),range(4)):
                idx=[i for i in range(4) if self.z[i]==z]
                w=[self.pi[i]*self.p[i][y] for i in idx]; mass=sum(w)
                post+=mass*var([a/mass for a in w],[f[i] for i in idx])
            self.assertGreaterEqual(post,self.delta*fine)
            self.assertGreaterEqual(energy(self.pi,self.p,f),self.theta*energy(self.pi,e,f))
            self.assertGreaterEqual(energy(self.pi,self.p,f),self.theta*gap2(q)*var(self.pi,f))
    def test_refinement_does_not_resolve_slow_collective_modes(self):
        # Independent binary slow label and fresh fine bit. Within-label loss=1,
        # true full gap -> 0. Coarse bottleneck is exactly the slow flip.
        for n in (10,100,1000):
            q=[[1-F(1,n),F(1,n)],[F(1,n),1-F(1,n)]]
            p=[[q[i//2][j//2]/2 for j in range(4)] for i in range(4)]
            pi=[F(1,4)]*4; f=[-1,-1,1,1]
            self.assertEqual(energy(pi,p,f),F(2,n))
            self.assertEqual(var(pi,f),1)
    def test_center_character_row_test(self):
        # Two quotient states, uniform Z2 orientation; exact symmetric kernels.
        q=[[F(3,4),F(1,4)],[F(1,4),F(3,4)]]
        h=[[F(1,3),F(-1,2)],[F(-1,2),F(2,3)]]
        row=max(sum(q[i][j]*abs(h[i][j]) for j in range(2)) for i in range(2))
        for f in product(range(-4,5),repeat=2):
            out=[sum(q[i][j]*h[i][j]*f[j] for j in range(2)) for i in range(2)]
            self.assertLessEqual(sum(v*v for v in out),row**2*sum(v*v for v in f))
    def test_microscopic_scaling(self):
        for n in (3,10,25,100):
            x=F(1,2*n); b=n
            # (1-x)^b <= 1/(1+bx), a weaker rational form of exp(-bx).
            self.assertLessEqual((1-x)**b,1/(1+b*x))
    def test_boundary_buffer_ratio(self):
        # Orthogonal excited components in 2D; M entries arbitrary rational.
        for l,r in product((F(-1,10),F(1,5)),repeat=2):
            M=[[F(1,2),F(1,3)],[F(-1,4),F(1,5)]]
            den=1+l*r*F(1,2)
            value=(M[0][0]+r*M[0][1]+l*M[1][0]+l*r*M[1][1])/den
            norm_upper=sum(abs(x) for row in M for x in row)
            bound=norm_upper*(abs(l)+abs(r)+2*abs(l*r))/(1-abs(l*r))
            self.assertLessEqual(abs(value-M[0][0]),bound)
    def test_gram_shift_and_infinite_energy_diagnostic(self):
        # Exact finite spectral model with x=e^(-E) values 1/2 and 1/4.
        v=[(F(1),F(2)),(F(3),F(-1)),(F(-2),F(1))]
        for c in product((-1,0,2),repeat=3):
            a=sum(c[i]*v[i][0]*F(1,2)**i for i in range(3))
            b=sum(c[i]*v[i][1]*F(1,4)**i for i in range(3))
            self.assertLessEqual((a/2)**2+(b/4)**2,F(1,4)*(a*a+b*b))
        # mass at spectral coordinate x_n -> 0: norm persists, all positive moments vanish.
        for n in (10,100,1000):
            self.assertEqual(F(1,n)**0,1)
            self.assertLessEqual(F(1,n)**3,F(1,n))
    def test_phase_variance_diagnostic(self):
        w=[F(1,4),F(3,4)]; means=[F(1),F(3)]
        connected=[F(1,8),F(1,16)]; combined=sum(w[i]*(means[i]**2+connected[i]) for i in range(2))-dot(w,means)**2
        self.assertEqual(combined,var(w,means)+dot(w,connected))
        self.assertGreaterEqual(combined,var(w,means))

if __name__=='__main__':
    unittest.main()
