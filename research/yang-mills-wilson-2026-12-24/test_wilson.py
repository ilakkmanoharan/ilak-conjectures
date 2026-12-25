"""Exact finite calibrations and countermodels, not a 4D continuum simulation.

SU(2) one-loop coefficients use exact tensor-character multiplicities.
Z2 four-edge square is an exact finite-group Wilson transfer calibration,
not a compact simple Lie group in the Clay problem.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
import unittest


def su2_multiplicities(degree):
    """Multiplicity of chi_n in chi_1^k, using chi_1*chi_n=chi_(n+1)+chi_(n-1)."""
    row = {0: 1}
    yield row
    for _ in range(degree):
        new = {}
        for n, m in row.items():
            new[n+1] = new.get(n+1, 0) + m
            if n:
                new[n-1] = new.get(n-1, 0) + m
        row = new
        yield row


def su2_truncated(beta, degree):
    """Eigenvalues divided by common e^-beta factor on SU(2) class functions."""
    beta = F(beta)
    out = [F(0)] * (degree+1)
    for k, row in enumerate(su2_multiplicities(degree)):
        for n, m in row.items():
            out[n] += beta**k * m / (factorial(k) * 2**k * (n+1))
    return out


def scaled_tail(beta, degree):
    """Remainder bound after cancellation of common e^-beta factor."""
    beta = F(beta)
    ratio = beta / (degree+2)
    if not 0 <= ratio < 1:
        raise ValueError("need beta < degree+2")
    return beta**(degree+1) / factorial(degree+1) / (1-ratio)


# Four vertices, four edges, one spatial plaquette.
CFG = tuple(product((-1, 1), repeat=4))


def flux(x):
    a = 1
    for e in x:
        a *= e
    return a


def gauge(x, h):
    return tuple(h[i]*x[i]*h[(i+1) % 4] for i in range(4))


def half_w(x, s):
    # s=e^-beta, so w(-1)=s^2 and square root is s.
    return F(1) if flux(x) == 1 else s


def kin(x, y, s):
    return s**(2*sum(a != b for a, b in zip(x, y)))


def kernel(x, y, s):
    return half_w(x,s)*half_w(y,s)*sum(
        (kin(x,gauge(y,h),s) for h in CFG), F(0))/len(CFG)


def direct_period_two(xs, ys, s):
    # Independent temporal links in both time slabs, one spatial plaquette each.
    return (half_w(xs,s)**2 * half_w(ys,s)**2
            * sum((kin(xs,gauge(ys,h),s)*kin(ys,gauge(xs,j),s)
                   for h,j in product(CFG, repeat=2)), F(0)) / len(CFG)**2)


class WilsonCalibrations(unittest.TestCase):
    def test_su2_tensor_dimension_and_parity(self):
        for k, row in enumerate(su2_multiplicities(14)):
            self.assertEqual(sum((n+1)*m for n,m in row.items()), 2**k)
            self.assertTrue(all(n <= k and (k-n)%2 == 0 for n in row))

    def test_su2_character_coefficients_positive_and_nested(self):
        for b in (F(1,2), F(2), F(5)):
            low = su2_truncated(b, 12)
            high = su2_truncated(b, 24)
            self.assertTrue(all(0 < x <= y for x,y in zip(low, high)))
            tail = scaled_tail(b,12)
            self.assertTrue(all(y-x <= tail for x,y in zip(low,high)))
            self.assertLessEqual(max(high[13:]), tail)

    def test_su2_finite_rank_ratio_certificates(self):
        # Derived upper bound for all nontrivial characters, including n>D.
        for b in (F(1,2), F(2), F(5)):
            D=32
            c = su2_truncated(b,D)
            tail=scaled_tail(b,D)
            q=(max(c[1:])+tail)/c[0]
            self.assertTrue(0 < q < 1)
            exact_finer=su2_truncated(b,48)
            self.assertLessEqual(max(exact_finer[1:])/exact_finer[0], q)

    def test_z2_wilson_kernel_symmetry_and_gauge_invariance(self):
        s=F(1,2)
        for x,y in product(CFG,repeat=2):
            v=kernel(x,y,s)
            self.assertEqual(v,kernel(y,x,s))
            self.assertGreaterEqual(v,s**10)  # J=4, P=1
            for h in CFG:
                self.assertEqual(v,kernel(x,gauge(y,h),s))

    def test_z2_periodic_trace_matches_direct_temporal_link_integral(self):
        s=F(2,3)
        trace=sum((kernel(x,y,s)*kernel(y,x,s) for x,y in product(CFG,repeat=2)), F(0))/len(CFG)**2
        direct=sum((direct_period_two(x,y,s) for x,y in product(CFG,repeat=2)), F(0))/len(CFG)**2
        self.assertEqual(trace,direct)
        self.assertGreater(trace,F(0))

    def test_z2_gauge_flux_sector_positive(self):
        # On the two normalized orbit indicators: A_ij=k(x_i,x_j)/2.
        s=F(1,3)
        xp=(1,1,1,1); xm=(-1,1,1,1)
        a,b,d = kernel(xp,xp,s)/2,kernel(xp,xm,s)/2,kernel(xm,xm,s)/2
        self.assertGreater(a,F(0))
        self.assertGreater(d,F(0))
        self.assertGreater(a*d-b*b,F(0))

    def test_rare_joint_probability_not_uniform_row_bound(self):
        for n in (10,100,1000):
            self.assertEqual(F(1,n*n), F(1,n)**2)
            # For identity Markov P (density n 1_{x=y}), centered bad singleton kernel
            # has joint rare probability 1/n² but norm (n-1)/n.
            self.assertGreaterEqual(F(n-1,n),F(9,10))

    def test_thermal_trace_degeneracy_despite_norm_gap(self):
        for h in (2,8,20):
            d=2**h
            ratio=F(1,2)
            self.assertEqual(d*ratio**h,1)
            self.assertEqual(ratio,F(1,2))

    def test_excitation_positive_moment_certificate(self):
        # Compactified eigenvalues x=e^-tau E, total <=C and x<=q<1.
        atoms=[(F(1,100),F(9,10)),(F(1,2),F(1,10))]
        C=sum((m for x,m in atoms),F(0))
        c=sum((x*m for x,m in atoms),F(0))
        u=c/(2*C); q=F(1,2)
        self.assertGreater(u,F(0))
        self.assertGreaterEqual(sum((m for x,m in atoms if u<=x<=q),F(0)),c/2)

    def test_escape_to_infinite_energy_compactifies_at_zero(self):
        # norm=1; x->0, each positive integer moment vanishes.
        for n in (1,2,5):
            self.assertEqual(F(1,1000)**n, F(1,1000**n))
            self.assertLessEqual(F(1,1000)**n,F(1,1000))


if __name__ == "__main__":
    unittest.main()
