"""Exact-rational finite Z2 spatial ladder transfer certificates.

The ladder has n contiguous square plaquettes sharing edges, not disconnected
loops. The results are finite gauge-invariant flux-space bounds, never continuum
or compact-simple-Lie-group evidence.
"""
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
import unittest


def pop(x):
    return x.bit_count()


def boundary_size(mask):
    return 4 * pop(mask) - 2 * pop(mask & (mask >> 1))


def flux_kernel(n, s):
    r = (1-s*s)/(1+s*s)
    N = 1 << n
    # Fourier inverse of independent edge noise pushed through plaquette map.
    probs = [sum((-1)**pop(mask & z) * r**boundary_size(mask)
                 for mask in range(N))/N for z in range(N)]
    return [[probs[i ^ j] for j in range(N)] for i in range(N)]


def direct_flux_noise(n, s):
    """Independent enumeration of each of 3n+1 edge flips."""
    edge_columns = [1 << i for i in range(n)] * 2
    edge_columns += [1] + [(1 << i) | (1 << (i+1)) for i in range(n-1)] + [1 << (n-1)]
    p = s*s/(1+s*s)
    out = [F(0)]*(1 << n)
    for mask in range(1 << len(edge_columns)):
        z = 0
        for e, col in enumerate(edge_columns):
            if (mask >> e) & 1:
                z ^= col
        out[z] += p**pop(mask)*(1-p)**(len(edge_columns)-pop(mask))
    return out


def transfer(n, s):
    K = flux_kernel(n, s)
    d = [s**pop(i) for i in range(1 << n)]
    return [[d[i]*K[i][j]*d[j] for j in range(len(d))] for i in range(len(d))]


def matmul(T, S):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*S)] for row in T]


def matpow(T, b):
    R = [[F(i == j) for j in range(len(T))] for i in range(len(T))]
    while b:
        if b & 1:
            R = matmul(R,T)
        T = matmul(T,T)
        b //= 2
    return R


def matvec(T, v):
    return [sum(a*b for a,b in zip(row,v)) for row in T]


def ratio_certificate(T, v):
    Tv = matvec(T,v)
    t = [x/y for x,y in zip(Tv,v)]
    lo, hi = min(t), max(t)
    R = [[a*y/z for a,y in zip(row,v)] for row,z in zip(T,Tv)]
    delta = sum(min(col) for col in zip(*R))
    eps = hi/lo-1
    c = 1-2*eps/delta
    return lo, hi, delta, c


def certified_vector(T, digits=30, max_steps=200):
    # Approximation method only; exact residual and Doeblin estimate certify.
    v = [F(1)]*len(T)
    D = 10**digits
    for step in range(max_steps):
        lo,hi,delta,c = ratio_certificate(T,v)
        if c >= F(999,1000):
            return v,(lo,hi,delta,c),step
        Tv = matvec(T,v)
        mx = max(Tv)
        v = [F(max(1,int(x/mx*D)),D) for x in Tv]
    raise ArithmeticError("Perron ratio not certified")


def groups(n, block):
    outside = ((1 << n)-1) ^ block
    I = {}
    for i in range(1 << n):
        I.setdefault(i & outside, []).append(i)
    return list(I.values())


def reference_factorization(pi, masks):
    a, b = masks
    ma, mb = {}, {}
    for i,p in enumerate(pi):
        ma[i&a] = ma.get(i&a,F(0))+p
        mb[i&b] = mb.get(i&b,F(0))+p
    l = [p/(ma[i&a]*mb[i&b]) for i,p in enumerate(pi)]
    density_bound = min(l)/(2*max(l))
    chi2 = sum((p-ma[i&a]*mb[i&b])**2/(ma[i&a]*mb[i&b])
               for i,p in enumerate(pi))
    # Centered two-color conditional operator norm <= sqrt(chi2).
    # A rational upper enclosure of sqrt avoids trusting floats.
    D = 10**12
    target = (chi2.numerator*D*D + chi2.denominator-1)//chi2.denominator
    root = isqrt(target)
    if root*root < target:
        root += 1
    correlation_bound = max(F(0),(1-F(root,D))/2)
    return max(density_bound,correlation_bound),density_bound,chi2


def reference_channel(J, classes):
    row = [sum(x) for x in J]
    vals = []
    for I in classes:
        mz = [sum(J[i][z] for i in I) for z in range(len(J))]
        M = sum(row[i] for i in I)
        for i in I:
            for j in I:
                if i < j:
                    vals.append(M*sum(J[i][z]*J[j][z]/mz[z] for z in range(len(J)))/(row[i]*row[j]))
    return min([F(1)] + vals)


def variance(m, f):
    return sum(p*x*x for p,x in zip(m,f))-sum(p*x for p,x in zip(m,f))**2


def block_energy(m, f, classes):
    e = F(0)
    for I in classes:
        M = sum(m[i] for i in I)
        e += M*variance([m[i]/M for i in I],[f[i] for i in I])
    return e


def posterior_energy(J, f, classes):
    e = F(0)
    for I in classes:
        for z in range(len(J)):
            masses = [J[i][z] for i in I]
            M = sum(masses)
            if M:
                e += M*variance([m/M for m in masses],[f[i] for i in I])
    return e


def certify(n, s, b):
    assert n >= 2 and 0 < s < 1 and b >= 1
    T = transfer(n,s)
    v,(lo,hi,delta,c),steps = certified_vector(T)
    Tp = matpow(T,b)
    pi0 = [x*x for x in v]
    Z = sum(pi0); pi0 = [x/Z for x in pi0]
    J = [[v[i]*Tp[i][j]*v[j] for j in range(len(v))] for i in range(len(v))]
    Z = sum(map(sum,J)); J = [[x/Z for x in row] for row in J]
    a = sum(1 << i for i in range(0,n,2))
    masks = [a, ((1 << n)-1)^a]
    g0,density_g0,chi2 = reference_factorization(pi0,masks)
    k0 = min(reference_channel(J,groups(n,m)) for m in masks)
    gamma, kappa = c**4*g0, c**4*k0
    qsq = 1-gamma*kappa
    assert 0 < gamma*kappa <= 1 and 0 <= qsq < 1
    return dict(n=n,s=s,b=b,steps=steps,lo=lo,hi=hi,delta=delta,c=c,
                g0=g0,density_g0=density_g0,chi2=chi2,k0=k0,gamma=gamma,kappa=kappa,q_squared_upper=qsq,
                masks=masks,pi0=pi0,J=J)


def bracket(x, digits=8):
    """Exact rational decimal outward enclosure; serialized as strings."""
    D=10**digits
    lo=(x.numerator*D)//x.denominator
    hi=-((-x.numerator*D)//x.denominator)
    def dec(i): return f"{i//D}.{i%D:0{digits}d}"
    return [dec(lo),dec(hi)]


def sweep():
    out=[]
    for n in (2,3,4):
        for s in (F(1,2),F(1,3),F(1,5)):
            for b in (1,4):
                C=certify(n,s,b)
                vals={k:bracket(C[k]) for k in ("c","density_g0","chi2","gamma","kappa","q_squared_upper")}
                out.append(dict(n=n,s=str(s),b=b,steps=C["steps"],**vals))
    return out


class Tests(unittest.TestCase):
    def test_kernel_against_independent_edge_enumeration(self):
        for n in (1,2,3):
            for s in (F(1,2), F(1,3)):
                K=flux_kernel(n,s)
                self.assertEqual(K[0],direct_flux_noise(n,s))
                self.assertTrue(all(sum(row)==1 for row in K))
                self.assertTrue(all(K[i][j]==K[j][i]>0 for i in range(len(K)) for j in range(len(K))))
    def test_shared_edge_couples_fluxes(self):
        s=F(1,2);r=(1-s*s)/(1+s*s)
        K=flux_kernel(2,s)[0]
        together=sum(p*(-1)**pop(x) for x,p in enumerate(K))
        self.assertEqual(together,r**6)
        self.assertNotEqual(together,r**8)
    def test_perron_certificate_on_known_ground_vector(self):
        T=[[F(2),F(1)],[F(1),F(2)]]
        v=[F(100),F(101)]
        lo,hi,delta,c=ratio_certificate(T,v)
        self.assertLessEqual(lo,3);self.assertGreaterEqual(hi,3)
        self.assertGreater(delta,0)
        self.assertLessEqual(c,F(100,101))
        v,Z,steps=certified_vector(T)
        self.assertEqual(Z[-1],1)
    def test_certificate_reference_forms(self):
        for s in (F(1,2),F(1,5)):
            C=certify(2,s,4)
            J=C["J"]; pi0=C["pi0"];m=[sum(x) for x in J]
            for f in product((0,1),repeat=4):
                Dsum=F(0)
                for mask in C["masks"]:
                    I=groups(2,mask)
                    Dsum+=block_energy(pi0,f,I)
                    self.assertGreaterEqual(posterior_energy(J,f,I),C["k0"]*block_energy(m,f,I))
                self.assertGreaterEqual(Dsum/2,C["g0"]*variance(pi0,f))
    def test_certificates_for_connected_sizes(self):
        for n in (2,3,4):
            for s in (F(1,2), F(1,5)):
                C=certify(n,s,1)
                self.assertGreater(C["c"],0)
                self.assertGreater(C["gamma"],0)
                self.assertGreater(C["kappa"],0)
                self.assertLess(C["q_squared_upper"],1)
    def test_centered_correlation_improves_density_bound(self):
        for n in (2,3,4):
            C=certify(n,F(1,5),4)
            self.assertLess(C["chi2"],F(1,100))
            self.assertGreater(C["g0"],C["density_g0"])
            self.assertGreater(C["gamma"],F(47,100))
    def test_rounding_is_outward(self):
        self.assertEqual(bracket(F(1,3),3),["0.333","0.334"])
        self.assertEqual(bracket(F(1,2),3),["0.500","0.500"])


if __name__ == "__main__":
    import sys
    if "--sweep" in sys.argv:
        print(json.dumps(sweep(),indent=2))
    else:
        unittest.main()
