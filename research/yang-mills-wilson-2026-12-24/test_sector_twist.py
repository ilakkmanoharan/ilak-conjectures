"""Exact finite calibration for YM-53B.7d, not a Wilson continuum simulation."""
from fractions import Fraction as F
from itertools import product
import unittest
from test_weak_coupling import I, unit, mul, conj, dist2
from test_action_budget import normal, aggregate, var
from test_microscopic_collective import forms, expectation

def neg(q): return tuple(-x for x in q)
def adj(c,q): return mul(mul(c,q),conj(c))
def V(q): return 1-q[0]
def trace(q): return q[0]
def sub(q,r): return tuple(a-b for a,b in zip(q,r))
Q8=[tuple(F(s) if i==j else F(0) for i in range(4))
    for j,s in product(range(4),(-1,1))]

class SectorTwist(unittest.TestCase):
    def test_exact_independent_endpoint_twirl(self):
        # Q8 is a finite exact twirling subgroup for the defining SU(2) rep.
        for i,j,k,sgn in product((1,2,3),(1,2,3),(1,2,3),(-1,1)):
            c=unit(F(2,5),i); c=c if sgn==1 else conj(c)
            X=unit(F(1,3),j); D=unit(F(1,5),k)
            s=F(0)
            for g,h in product(Q8,repeat=2):
                Xg=mul(mul(g,X),conj(h))
                Dg=mul(mul(g,D),conj(h))
                s+=trace(mul(adj(c,Xg),conj(Dg)))
            self.assertEqual(s/64,trace(c)**2*trace(mul(X,conj(D))))
    def test_flat_twirl_mean_nonzero(self):
        c=unit(F(1,2),1); D=unit(F(1,3),2); X=D
        cost=sum(V(mul(adj(c,mul(mul(g,X),conj(h))),conj(mul(mul(g,D),conj(h)))))
                 for g,h in product(Q8,repeat=2))/64
        self.assertEqual(cost,1-trace(c)**2)
        self.assertGreater(cost,0)
    def test_tree_alignment_exact_spatial_cancellation(self):
        for i,j,k,t in product((1,2,3),(1,2,3),(1,2,3),(F(1,3),F(2,3))):
            c=unit(t,i); D=unit(F(1,5),j); X=unit(F(2,5),k)
            Mw=unit(F(1,7),k); Mv=mul(D,Mw)
            Cv=adj(Mv,c); Cw=adj(Mw,c)
            U=mul(X,conj(D))
            changed=mul(mul(mul(Cv,X),conj(Cw)),conj(D))
            self.assertEqual(changed,adj(Cv,U))
            self.assertEqual(V(changed),V(U))
            self.assertEqual(mul(Cv,D),mul(D,Cw))
    def test_non_tree_holonomy_defect_and_trace(self):
        for i,j,k in product((1,2,3),repeat=3):
            c=unit(F(1,2),i); D=unit(F(1,4),j); X=unit(F(3,5),k)
            Mv=unit(F(1,3),j); Mw=unit(F(2,7),k)
            Cv=adj(Mv,c); Cw=adj(Mw,c); H=mul(mul(conj(Mv),D),Mw)
            Hc=adj(D,Cw); E=mul(conj(Hc),Cv); U=mul(X,conj(D))
            changed=mul(mul(mul(Cv,X),conj(Cw)),conj(D))
            self.assertEqual(dist2(Cv,Hc),dist2(mul(c,H),mul(H,c)))
            self.assertEqual(trace(changed),trace(mul(E,U)))
            self.assertEqual(dist2(E,I),dist2(Cv,Hc))
    def test_conditional_inverse_and_center_endpoint(self):
        for c,M,x in product((I,neg(I),unit(F(1,3),2)),
                              (I,unit(F(2,5),1)),Q8):
            C=adj(M,c); changed=mul(C,x)
            self.assertEqual(mul(conj(C),changed),x)
            if c in (I,neg(I)): self.assertEqual(C,c)
    def test_defect_bound_exact_squared_cross_term(self):
        for i,j,t,s in product((1,2,3),(1,2,3),(F(1,3),F(2,5)),(F(1,5),F(3,4))):
            E=unit(t,i); U=unit(s,j)
            delta2=dist2(E,I)
            corr=V(mul(E,U))-V(U)-delta2/2
            self.assertEqual(V(E),delta2/2)
            self.assertLessEqual(corr*corr,2*delta2*V(U))
            self.assertLessEqual(V(mul(E,U))-V(U),delta2+V(U))
    def test_temporal_tree_frame_trace(self):
        for i,j,k in product((1,2,3),repeat=3):
            C=adj(unit(F(1,3),i),unit(F(2,5),j))
            Cp=adj(unit(F(1,7),j),unit(F(3,5),k))
            x=unit(F(1,5),i); y=unit(F(4,5),j)
            new=mul(mul(C,x),conj(mul(Cp,y)))
            E=mul(conj(Cp),C); U=mul(x,conj(y))
            self.assertEqual(trace(new),trace(mul(E,U)))
            self.assertEqual(dist2(E,I),dist2(C,Cp))
    def test_sector_relative_return_and_exact_energy(self):
        j=[[F(16),F(4),F(2),F(4)],[F(4),F(8),F(1),F(2)],
           [F(2),F(1),F(10),F(5)],[F(4),F(2),F(5),F(32)]]
        pi,p=normal(j); z=[0,0,1,1]; mu,q,_=aggregate(pi,p,z)
        d=min(p[i][k]/p[j][k] for i,j,k in product(range(4),repeat=3) if z[i]==z[j])
        C=max((1-q[s][s])/(d**3*q[s][s]) for s in range(2))
        for i,k in product(range(4),repeat=2):
            self.assertGreaterEqual(p[i][k],d*d*q[z[i]][z[k]]*pi[k]/mu[z[k]])
        for f in product((-3,0,2),repeat=4):
            inn,out=forms(pi,p,f,z); ef=expectation(pi,f,z)
            fperp=[f[i]-ef[i] for i in range(4)]
            res=sum(pi[i]*fperp[i]**2 for i in range(4))
            spill=sum(pi[i]*sum(p[i][k] for k in range(4) if z[k]!=z[i])*fperp[i]**2 for i in range(4))
            self.assertLessEqual(spill,C*inn)
            self.assertGreaterEqual(inn,d*d*min(q[s][s] for s in range(2))*res)
            agg=sum(mu[s]*q[s][t]*(ef[2*s]-ef[2*t])**2/2 for s,t in product(range(2),repeat=2))
            self.assertGreaterEqual(inn+out,d*d*(res+agg))
    def test_entropy_budget_arithmetic(self):
        # Scalar consequence of the conditional entropy identity: nonnegativity
        # bounds half the sum of spatial+temporal action by log-normalizer budget.
        for sp,te,beta in product(range(6),range(6),range(1,6)):
            B=F(beta)*(sp+F(te,2))
            self.assertLessEqual(F(beta,2)*(sp+te),B)
    def test_twist_probability_budget_constants(self):
        for m,b,k in product((3,9,27),(7,25,100),(F(1,6),F(1,2))):
            # McDiarmid lower-tail exponent, M_cut=2m; beta cancels.
            for beta in (1,4,50):
                t=beta*k*2*m*b/4
                self.assertEqual(2*t*t/(m*(8*beta*b)**2),k*k*m/128)
            self.assertEqual(k*(2*m)*b/4-k*m*b/4,k*m*b/4)

if __name__=='__main__':
    unittest.main()
