"""Finite exact-arithmetic regressions for sector, overlap, path, and twist-cost estimates.
Not interacting 4D Haar simulation or evidence of a uniform continuum gap.
"""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import unittest
from test_action_budget import normal, aggregate, var, energy, matmul
from test_weak_coupling import I, unit, mul, conj, dist2

def forms(pi,p,f,z):
    inn=out=F(0)
    for i,j in product(range(len(pi)),repeat=2):
        e=pi[i]*p[i][j]*(f[i]-f[j])**2/2
        if z[i]==z[j]: inn+=e
        else: out+=e
    return inn,out
def expectation(pi,f,z):
    return [sum(pi[j]*f[j] for j in range(len(pi)) if z[j]==z[i])/sum(pi[j] for j in range(len(pi)) if z[j]==z[i]) for i in range(len(pi))]
def phase_energy(pi,edges,f):
    # edges: (u,v,sign,conditional probability) for Z2
    return sum(pi[u]*p*(f[u]-s*f[v])**2 for u,v,s,p in edges)/2
def overlap(r,j):
    return sum(min(r[i],r[(i-j)%len(r)]) for i in range(len(r)))

class MicroscopicCollective(unittest.TestCase):
    def test_relative_boundary_linear_scale(self):
        for n in (4,10,100):
            a=F(1,n); z=[0,0,1,1]; pi=[F(1,4)]*4
            p=[[F(0)]*4 for _ in range(4)]
            for i,j in ((0,1),(2,3)): p[i][j]=p[j][i]=a/2
            p[1][2]=p[2][1]=a/4
            for i in range(4): p[i][i]=1-sum(p[i])
            u=a; v=a/4; C=F(1,4)
            lower=1/(1/u+(1+2*C)/v)
            self.assertEqual(lower,a/7)
            for f in product((-2,0,3),repeat=4):
                ef=expectation(pi,f,z); qf=[f[i]-ef[i] for i in range(4)]
                inn,out=forms(pi,p,f,z)
                exitloss=sum(pi[i]*sum(p[i][j] for j in range(4) if z[i]!=z[j])*qf[i]**2 for i in range(4))
                self.assertLessEqual(exitloss,C*inn)
                self.assertGreaterEqual(inn+out,lower*var(pi,f))
    def test_two_linear_gaps_not_enough(self):
        for n in (4,10,100,1000):
            a=F(1,n); pi=[(1-a)/2,a/2,(1-a)/2,a/2]
            p=[[F(0)]*4 for _ in range(4)]
            for i,j in ((0,1),(2,3)): p[i][j]=a*a/(1-a); p[j][i]=a
            p[1][3]=p[3][1]=F(1,4)
            for i in range(4): p[i][i]=1-sum(p[i])
            self.assertTrue(all(p[i][i]>=F(1,2) for i in range(4)))
            self.assertTrue(all(pi[i]*p[i][j]==pi[j]*p[j][i] for i,j in product(range(4),repeat=2)))
            _,q,_=aggregate(pi,p,[0,0,1,1])
            self.assertEqual(q[0][1]+q[1][0],a/2)
            self.assertEqual(p[0][1]+p[1][0],a/(1-a))
            f=[1,0,-1,0]
            self.assertEqual(energy(pi,p,f),a*a)
            self.assertEqual(var(pi,f),1-a)
    def test_z2_orientation_overlap_exact(self):
        for i in range(1,20):
            r=[F(i,20),1-F(i,20)]
            self.assertEqual(abs(r[0]-r[1]),1-overlap(r,1))
    def test_z4_complex_orientation_overlap(self):
        for raw in product((1,2,5),repeat=4):
            r=[F(x,sum(raw)) for x in raw]
            re=r[0]-r[2]; im=r[1]-r[3]; o=overlap(r,1)
            # 1-|1+i|/2 >= 1/4, rational relaxation.
            self.assertLessEqual(re*re+im*im,(1-o/4)**2)
            self.assertEqual(o,overlap(r,3))
    def test_positive_mass_anchor(self):
        pi=[F(1,4),F(1,4),F(1,2)]; S=(0,1); p=F(1,2)
        for raw in product((-3,-1,0,2),repeat=3):
            h=list(map(abs,raw))
            self.assertLessEqual(sum(pi[i]*h[i]**2 for i in range(3)),(1+2/p)*var(pi,h)+(2/p)*sum(pi[i]*h[i]**2 for i in S))
    def test_frustrated_deterministic_triangle_and_congestion(self):
        # Symmetric triangle edge signs +,+,-; holding sign +.
        # Every row Fourier absolute mass is 1 (no row bound), but
        # clockwise triangle has holonomy -1 at every vertex.
        pi=[F(1,3)]*3
        signs={(0,1):1,(1,2):1,(2,0):-1}
        e=[]
        for (u,v),s in signs.items(): e.extend([(u,v,s,F(1,4)),(v,u,s,F(1,4))])
        e.extend((i,i,1,F(1,2)) for i in range(3))
        weights={(u,v,s):pi[u]*p for u,v,s,p in e}
        load=defaultdict(F)
        for u in range(3):
            for j in range(3):
                v=(u+j)%3; w=(v+1)%3
                load[v,w,signs[v,w]]+=pi[u]*3
        C=max(load[k]/weights[k] for k in load)
        self.assertEqual(C,36)
        self.assertTrue(all(sum(p for u,v,s,p in e if u==i)==1 for i in range(3)))
        for f in product(range(-3,4),repeat=3):
            d=phase_energy(pi,e,f)
            self.assertGreaterEqual(d,F(4,2*C)*sum(pi[i]*f[i]**2 for i in range(3)))
    def test_diamagnetic_amplitude(self):
        pi=[F(1,2)]*2
        e=[(0,0,1,F(1,2)),(1,1,1,F(1,2)),(0,1,-1,F(1,2)),(1,0,-1,F(1,2))]
        for f in product(range(-3,4),repeat=2):
            self.assertLessEqual(var(pi,list(map(abs,f))),phase_energy(pi,e,f))
    def test_markovization_path_comparison(self):
        j=[[F(16),F(4),F(2),F(4)],[F(4),F(8),F(1),F(2)],
           [F(2),F(1),F(10),F(5)],[F(4),F(2),F(5),F(32)]]
        pi,p=normal(j); z=[0,0,1,1]; mu,q,_=aggregate(pi,p,z)
        d=min(p[i][k]/p[j][k] for i,j,k in product(range(4),repeat=3) if z[i]==z[j])
        for l in (1,2,3,4):
            for labels in product(range(2),repeat=l+1):
                rows=[list(range(2*z_i,2*z_i+2)) for z_i in labels]
                actual=F(0)
                for xs in product(*rows):
                    prob=pi[xs[0]]
                    for i in range(l): prob*=p[xs[i]][xs[i+1]]
                    actual+=prob
                m=mu[labels[0]]
                for i in range(l): m*=q[labels[i]][labels[i+1]]
                self.assertGreaterEqual(actual,d**(l-1)*m)
                self.assertLessEqual(actual,m/d**(l-1))
    def test_temporal_symmetrized_cost_su2(self):
        # 54 rational quaternion unitary checks, no group integration.
        for axis,t,s,uax in product((1,2,3),(F(1,10),F(1,4),F(1,2)),(F(1,7),F(3,4)),(1,2,3)):
            D=unit(t,axis); U=unit(s,uax)
            av=(2-mul(D,U)[0]-mul(conj(D),U)[0])/2-(1-U[0])
            self.assertLessEqual(av,dist2(D,I)/2)
    def test_spatial_intermediate_twist_not_invariant(self):
        # On a flat plaquette A B C^-1 D^-1 with two cut links,
        # a noncentral intermediate cut multiplier can cost action.
        A=unit(F(1,3),1); B=unit(F(1,4),2); C=unit(F(1,5),3)
        D=mul(mul(A,B),conj(C))
        def deficit(c):
            return 1-mul(mul(mul(mul(c,A),B),conj(mul(c,C))),conj(D))[0]
        self.assertEqual(deficit(I),0)
        self.assertEqual(deficit(tuple(-i for i in I)),0)
        self.assertGreater(deficit(unit(F(1,2),1)),0)
    def test_symmetrized_spatial_commutator_identity(self):
        # Normalized real HS inner product on rational SU(2) quaternions.
        def sub(x,y): return tuple(a-b for a,b in zip(x,y))
        def dot(x,y): return sum(a*b for a,b in zip(x,y))
        def adj(c,x): return mul(mul(c,x),conj(c))
        def traceprod(x,d): return mul(x,conj(d))[0]
        for i,j,k,t in product((1,2,3),(1,2,3),(1,2,3),(F(1,8),F(1,2))):
            c=unit(t,i); X=unit(F(1,3),j); D=unit(F(1,5),k)
            actual=traceprod(X,D)-(traceprod(adj(c,X),D)+traceprod(adj(conj(c),X),D))/2
            self.assertEqual(actual,dot(sub(D,adj(c,D)),sub(X,adj(c,X)))/2)
    def test_weighted_twist_pushforward_overlap(self):
        # Two hidden path fibers with Z4 endpoint and signed bijections.
        # Full path densities are rational mock Boltzmann weights.
        for weights in ((10,1,2,1,1,4,8,3),(3,4,5,6,7,8,9,10)):
            total=sum(weights); law=[F(w,total) for w in weights]
            for sign in (1,-1):
                target=lambda i: (i//4)*4+(i%4+sign)%4
                good=[i for i in range(8) if law[target(i)]>=law[i]/3]
                endpoint=[sum(law[j] for j in range(8) if j%4==i) for i in range(4)]
                self.assertGreaterEqual(overlap(endpoint,sign),sum(law[i] for i in good)/3)
    def test_physical_to_microscopic_bernoulli(self):
        for n in (4,10,25,100):
            g=F(1,2*n)
            self.assertLessEqual(1-(1-g)**n,n*g)
            self.assertGreaterEqual(g,(1-(1-g)**n)/n)

if __name__=="__main__":
    unittest.main()
