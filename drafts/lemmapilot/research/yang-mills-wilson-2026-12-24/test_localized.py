"""Exact rational calibrations, not connected four-dimensional gauge simulations."""
from fractions import Fraction as F
from itertools import product
from math import prod
import unittest


def variance(m, f):
    return sum(p*x*x for p,x in zip(m,f))-sum(p*x for p,x in zip(m,f))**2


def joint(m,K):
    return [[m[i]*K[i][z] for z in range(len(m))] for i in range(len(m))]


def posterior_energy(m,K,f,groups):
    """Conditional pair kernels evaluated separately by outside-coordinate class."""
    n=len(m)
    J=joint(m,K)
    base=post=via_pairs=F(0)
    for indices in groups:
        mass=sum(m[i] for i in indices)
        mu={i:m[i]/mass for i in indices}
        nu=[sum(J[i][z] for i in indices)/mass for z in range(n)]
        base+=mass*variance(list(mu.values()),[f[i] for i in indices])
        for z in range(n):
            if nu[z]:
                post+=mass*nu[z]*variance(
                    [J[i][z]/mass/nu[z] for i in indices],[f[i] for i in indices])
        for i,j in product(indices,repeat=2):
            overlap=sum(K[i][z]*K[j][z]/nu[z] for z in range(n) if nu[z])
            via_pairs+=mass*mu[i]*mu[j]*overlap*(f[i]-f[j])**2/2
    return base,post,via_pairs


def loop_kernel(s):
    """Z2 one-loop Wilson convolution; normalized Haar and constant ground state."""
    return [[1/(1+s*s),s*s/(1+s*s)],[s*s/(1+s*s),1/(1+s*s)]]


def tensor_loop(n,s):
    states=list(product((0,1),repeat=n))
    local=loop_kernel(s)
    K=[[prod(local[a][b] for a,b in zip(x,y)) for y in states] for x in states]
    m=[F(1,len(states))]*len(states)
    return states,m,K


class LocalizedTransferTests(unittest.TestCase):
    def test_actual_disconnected_wilson_loops_tensorize(self):
        s=F(1,2); r=(1-s*s)/(1+s*s)
        for n in range(1,5):
            states,m,K=tensor_loop(n,s)
            self.assertTrue(all(sum(row)==1 for row in K))
            self.assertTrue(all(K[i][j]==K[j][i] for i,j in product(range(len(m)),repeat=2)))
            # Fourier/Walsh characters form exact orthogonal eigenbasis.
            for mask in states:
                f=[(-1)**sum(a*b for a,b in zip(mask,x)) for x in states]
                self.assertEqual([sum(p*x for p,x in zip(row,f)) for row in K],
                                 [r**sum(mask)*x for x in f])
            # Worst posterior pair density decays while centered norm stays r.
            Jmin=min(sum(K[i][z]*K[j][z]/m[z] for z in range(len(m)))
                     for i,j in product(range(len(m)),repeat=2))
            self.assertEqual(Jmin,(1-r*r)**n)

    def test_total_variance_identity_and_posterior_pair_formula(self):
        m=[F(1,10),F(2,10),F(3,10),F(4,10)]
        alpha=F(2,3)
        K=[[alpha*(i==j)+(1-alpha)*m[j] for j in range(4)] for i in range(4)]
        groupings=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,1,2,3]]]
        # All 16 binary indicator vectors; polarization spans quadratic forms.
        for f in product((0,1),repeat=4):
            Kf=[sum(p*x for p,x in zip(row,f)) for row in K]
            centered=variance(m,f)-variance(m,Kf)
            _,total,_=posterior_energy(m,K,f,groupings[-1])
            self.assertEqual(centered,total)
            for groups in groupings:
                base,post,pair=posterior_energy(m,K,f,groups)
                self.assertEqual(post,pair)
                self.assertLessEqual(post,min(base,total))

    def test_product_color_bound_no_volume_minorization(self):
        s=F(1,2);r=(1-s*s)/(1+s*s)
        states,m,K=tensor_loop(3,s)
        colors=[[[i for i,x in enumerate(states) if x[2]==z] for z in (0,1)],
                [[i for i,x in enumerate(states) if x[:2]==z] for z in product((0,1),repeat=2)]]
        for f in product((0,1),repeat=8):
            D=[];DP=[]
            for groups in colors:
                base,post,pair=posterior_energy(m,K,f,groups)
                self.assertEqual(post,pair)
                self.assertGreaterEqual(post,(1-r*r)*base)
                D.append(base);DP.append(post)
            self.assertGreaterEqual(sum(D)/2,variance(m,f)/2)
            Kf=[sum(p*x for p,x in zip(row,f)) for row in K]
            self.assertGreaterEqual(variance(m,f)-variance(m,Kf),sum(DP)/2)
            self.assertLessEqual(variance(m,Kf),(1-(1-r*r)/2)*variance(m,f))

    def test_relative_rare_pair_loss(self):
        m=[F(1,10),F(1,10),F(8,10)]
        eps=F(1,10)
        bad={(0,1),(1,0)}
        for f in product((-2,0,3),repeat=3):
            Db=sum(m[i]*m[j]*(f[i]-f[j])**2/2 for i,j in bad)
            self.assertLessEqual(Db,2*eps*variance(m,f))
        self.assertEqual(max(sum(m[j] for j in range(3) if (i,j) in bad)
                             for i in range(3)),eps)

    def test_small_pair_probability_is_not_small_row(self):
        m=[F(1,1000),F(999,1000)]
        bad={(0,1),(1,0)}
        self.assertEqual(sum(m[i]*m[j] for i,j in bad),2*m[0]*m[1])
        self.assertEqual(max(m),F(999,1000))
        f=[1,0]
        self.assertEqual(sum(m[i]*m[j]*(f[i]-f[j])**2/2 for i,j in bad),
                         variance(m,f))

    def test_singleton_averaging_degenerates(self):
        for n in (2,10,1000):
            self.assertEqual(sum([F(1)]+[F(0)]*(n-1))/n,F(1,n))

    def test_fixed_cutoff_positivity_insufficient_for_physical_time(self):
        # beta=log(1/a), a=1/N, s=a. b=N, r=(N²-1)/(N²+1).
        # Bernoulli lower bound r^N >= 1-N(1-r) -> 1.
        for N in (8,32,128):
            r=F(N*N-1,N*N+1)
            self.assertGreaterEqual(r**N,1-N*(1-r))
            self.assertGreater(1-N*(1-r),1-F(2,N))

if __name__=="__main__":
    unittest.main()
