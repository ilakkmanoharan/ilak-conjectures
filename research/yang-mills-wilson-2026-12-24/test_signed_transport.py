"""Finite regression models for YM-53B.7d-H2; no actual 4D Wilson simulation."""
from fractions import Fraction as F
from itertools import product, permutations
import math
import unittest


def cmul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def conjugate(x):
    return x[0], -x[1]


def cube_kernel(n, x, y, eps):
    dist = (x ^ y).bit_count()
    local = F(1, 2) if dist == 0 else F(1, 2*n) if dist == 1 else F(0)
    return (1-eps)*local + eps/F(2**n)


def walsh(mask, x):
    return (-1)**((mask & x).bit_count())


class SignedTransportTests(unittest.TestCase):
    def test_affinity_overlap_exact(self):
        # Permuted densities with rational square roots up to a common norm.
        for v in ((1, 2), (1, 3, 4), (2, 3, 5, 7)):
            den = sum(x*x for x in v)
            p = [F(x*x, den) for x in v]
            for w in permutations(v):
                q = [F(x*x, den) for x in w]
                affinity = sum(F(x*y, den) for x, y in zip(v, w))
                overlap = sum(min(x, y) for x, y in zip(p, q))
                self.assertLessEqual(affinity**2, 2*overlap-overlap**2)
                self.assertGreaterEqual(overlap, affinity**2/2)

    def test_normalization_not_overlap(self):
        for n in (4, 16, 64, 256):
            e = F(1, n)
            p, q = (e, 1-e), (1-e, e)
            self.assertEqual(sum(x*(y/x) for x, y in zip(p, q)), 1)
            self.assertEqual(sum(min(x, y) for x, y in zip(p, q)), 2*e)

    def test_midpoint_green_identity_numerical(self):
        # Floating-point quadrature sanity test; not an exact rational certificate.
        for p in ((.2, .8), (.1, .2, .7), (.02, .98)):
            q = tuple(reversed(p))
            ds = [math.log(x/y) for x, y in zip(p, q)]
            def integrand(s):
                ws = [x*math.exp(-s*d) for x, d in zip(p, ds)]
                z = sum(ws)
                mean = sum(w*d for w, d in zip(ws, ds))/z
                variance = sum(w*(d-mean)**2 for w, d in zip(ws, ds))/z
                return .5*min(s, 1-s)*variance
            N = 2000
            integral = sum((integrand(i/N)+integrand((i+1)/N))/(2*N)
                           for i in range(N))
            expected = -math.log(sum(math.sqrt(x*y) for x, y in zip(p, q)))
            self.assertAlmostEqual(integral, expected, delta=2e-6)

    def test_direct_average_loss_exact(self):
        pi = (F(1, 5), F(3, 10), F(1, 2))
        B = F(1, 4)
        for d in ((F(0), F(0), F(1, 5)), (F(0), F(1), F(1, 2)),
                  (F(1, 8), F(1, 8), F(1, 8))):
            ell = sum(p*x for p, x in zip(pi, d))
            for h in product(range(4), repeat=3):
                m = sum(p*x for p, x in zip(pi, h))
                var = sum(p*(x-m)**2 for p, x in zip(pi, h))
                loss = sum(p*di*x*x for p, di, x in zip(pi, d, h))
                energy = max(B*var, loss)
                norm = sum(p*x*x for p, x in zip(pi, h))
                self.assertLessEqual(norm, (1/B+9/ell)*energy)

    def test_central_signed_temporal_exact(self):
        unit = [(F(1), F(0)), (F(-1), F(0)), (F(0), F(1)),
                (F(3,5), F(4,5)), (F(5,13), F(12,13))]
        for d, u in product(unit, repeat=2):
            vp = 1-cmul(d, u)[0]
            vm = 1-cmul(conjugate(d), u)[0]
            original = 1-u[0]
            self.assertEqual((vp+vm)/2-original, (1-d[0])*u[0])
            self.assertLessEqual((vp+vm)/2-original, 1-d[0])

    def test_flat_telescope_budget_exact(self):
        # Rational polygonal increments: algebraic Cauchy certificate.
        for b, L in ((2,2),(2,3),(3,3)):
            N=b*L
            increments=[F(i+1, sum(range(1, N+1))) for i in range(N)]
            self.assertEqual(sum(increments), 1)
            self.assertGreaterEqual(N*sum(x*x for x in increments), 1)
            self.assertEqual(N*sum(F(1,N)**2 for _ in range(N)), 1)

    def test_flat_su2_special_case_exact(self):
        # SU(2) diagonal subgroup, exp(A/(bL))=diag(i,-i), bL=2.
        d=(F(0),F(1))
        z=cmul(d,d)
        self.assertEqual(z,(F(-1),F(0)))
        # normalized trace is real part; cost two steps, lower bound agrees.
        cost=2*(1-d[0])
        chord_squared=2*(1-z[0])
        self.assertEqual(cost, chord_squared/2)  # twice the universal chord lower bound
        self.assertGreaterEqual(cost, chord_squared/(2*2))

    def test_cube_positive_and_walsh_spectrum_exact(self):
        for n in (3,4,5):
            eps=F(1,n**3); states=range(2**n)
            for x in states:
                self.assertEqual(sum(cube_kernel(n,x,y,eps) for y in states),1)
                for y in states:
                    self.assertGreater(cube_kernel(n,x,y,eps),0)
                    self.assertEqual(cube_kernel(n,x,y,eps),cube_kernel(n,y,x,eps))
                for mask in states:
                    eigen=F(1) if mask==0 else (1-eps)*(1-F(mask.bit_count(),n))
                    self.assertEqual(sum(cube_kernel(n,x,y,eps)*walsh(mask,y) for y in states),
                                     eigen*walsh(mask,x))
                    self.assertGreaterEqual(eigen,0)
                    self.assertEqual(walsh(mask,x^((1<<n)-1)),
                                     (-1)**mask.bit_count()*walsh(mask,x))

    def test_nonlocal_capacity_and_congestion_lower_exact(self):
        for n in (3,4,5):
            eps=F(1,n**3); states=range(2**n)
            cap=sum(cube_kernel(n,x,y,eps)/len(states) for x in states for y in states
                    if (x^y).bit_count()>=2)
            self.assertLessEqual(cap,eps)
            local_gap=eps+(1-eps)/n
            self.assertGreaterEqual(local_gap,F(1,n))
            # full anchor and frustration 4: (26) >= n^2/2.
            bound=1/(F(1,n*n)+eps)
            self.assertGreaterEqual(bound,F(n*n,2))
            for x in states:
                y=x^((1<<n)-1)
                self.assertEqual((x^y).bit_count(),n)

    def test_triangle_primal_dual_exact(self):
        # Lazy signed triangle: one negatively oriented undirected edge.
        edges=[(u,v) for u in range(3) for v in range(3) if u!=v]
        weights={e:F(1,12) for e in edges}
        costs={e:F(0) for e in edges}
        for u in range(3):
            for direction in (-1,1):
                path=[(u+i*direction)%3 for i in range(4)]
                for e in zip(path,path[1:]):
                    costs[e]+=F(1,3)*F(1,2)*3
                neg=sum(set(e)=={0,1} for e in zip(path,path[1:]))
                self.assertEqual(neg%2,1)
        primal=max(costs[e]/weights[e] for e in edges)
        self.assertEqual(primal,18)
        # Dual length 2 on all nonholding edges (zero on holds).
        self.assertEqual(sum(w*2 for w in weights.values()),1)
        # A frustrating loop must have at least three nonholding edges:
        # zero/one cannot close with negative phase; a two-edge return cancels phase.
        dual=3*(3*2)
        self.assertEqual(primal,dual)


if __name__=="__main__":
    unittest.main()
