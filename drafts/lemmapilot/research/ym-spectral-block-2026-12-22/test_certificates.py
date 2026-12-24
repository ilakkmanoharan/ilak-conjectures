"""Exact rational regression tests of abstract block bounds, NOT Wilson dynamics."""
from fractions import Fraction as F
from itertools import product
import unittest


def matvec(a, h):
    return [sum((w * x for w, x in zip(row, h)), F(0)) for row in a]


class SpectralBlockRegressions(unittest.TestCase):
    def test_weighted_path_with_expanding_edge(self):
        h = [F(2), F(1)]
        q = F(3, 4)
        weights = {(0, 1): F(3, 2), (1, 0): F(1, 4)}
        for (i, j), w in weights.items():
            self.assertLessEqual(w * h[j], q * h[i])
        for i in range(2):
            v, w = i, F(1)
            for n in range(1, 40):
                w *= weights[v, 1-v]
                v = 1-v
                self.assertLessEqual(w*h[v], q**n*h[i])

    def test_weighted_matrix_path_sum(self):
        a = [[F(1, 8), F(1)], [F(1, 4), F(1, 8)]]
        h = [F(2), F(1)]
        q = F(5, 8)
        self.assertEqual(matvec(a, h), [q*x for x in h])
        x = [F(1), F(1)]
        for n in range(1, 30):
            x = matvec(a, x)
            self.assertTrue(all(y <= q**n*hi/min(h) for y, hi in zip(x, h)))

    def test_path_contraction_does_not_bound_sum(self):
        a = [[F(3, 4)]*2 for _ in range(2)]
        self.assertGreater(matvec(a, [F(1), F(1)])[0], F(1))

    def test_moment_ratio_log_convex_and_late_slow_mode(self):
        # 99% fast mode with one-step factor 1/4 and 1% slow mode 9/10.
        def L(n):
            return F(99, 100)*F(1, 4)**n + F(1, 100)*F(9, 10)**n
        self.assertLess(L(1), L(0)/2)
        self.assertGreater(L(12), L(11)/2)
        for n in range(1, 30):
            self.assertLessEqual(L(n)**2, L(n-1)*L(n+1))

    def test_constant_error_floor(self):
        q, d, x0 = F(3, 4), F(1, 16), F(1)
        x = x0
        for n in range(1, 40):
            x = q*x+d
            self.assertEqual(x, q**n*x0+d*(1-q**n)/(1-q))
            self.assertGreaterEqual(x, d/(1-q))

    def test_variable_error_convolution(self):
        q, r, x0 = F(2, 3), F(3, 5), F(5)
        x = x0
        for n in range(1, 25):
            x = q*x+r**(n-1)
            expected = q**n*x0+sum((q**(n-1-j)*r**j for j in range(n)), F(0))
            self.assertEqual(x, expected)

    def test_ordered_limit_separating_paths(self):
        for n in (10, 100, 1000):
            self.assertEqual(F(n, n+n), F(1, 2))
            self.assertLess(F(1, 1+n), F(1, 10))
            self.assertGreater(F(n, n+1), F(9, 10))

    def test_nonuniform_sector_gap(self):
        # Construct a strictly positive gap smaller than each proposed rational m.
        for m in (F(2), F(1, 10), F(1, 1000), F(3, 7)):
            n = m.denominator//m.numerator + 1
            self.assertTrue(F(0) < F(1, n) < m)

    def test_submultiplicative_block_bound_by_words(self):
        # Scalar envelope with even block contractive despite an odd-step factor > 1.
        def Fenv(n):
            return F(1, 2)**(n//2) * (F(3, 2) if n%2 else F(1))
        for n, m in product(range(12), repeat=2):
            self.assertLessEqual(Fenv(n+m), Fenv(n)*Fenv(m))
        self.assertEqual(Fenv(2), F(1, 2))
        for n in range(30):
            self.assertLessEqual(Fenv(n), F(3, 2)*Fenv(2)**(n//2))


if __name__ == '__main__':
    unittest.main()
