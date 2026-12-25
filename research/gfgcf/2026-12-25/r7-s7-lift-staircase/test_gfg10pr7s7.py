import unittest
from math import gcd
from itertools import product
from fractions import Fraction
from gfg10pr7s7 import *
from gfgcf import itinerary_class

class TestS7(unittest.TestCase):
    def test_shortcut_all_words(self):
        for L in range(9):
            seen=set()
            for w in product(range(2),repeat=L):
                s=list(lift_staircase(SHORTCUT,w))
                self.assertEqual(s[-1],itinerary_class(SHORTCUT,w))
                self.assertTrue(all(a[0]<=b[0] and (b[0]-a[0])%a[1]==0 for a,b in zip(s,s[1:])))
                seen.add(s[-1][0])
            self.assertEqual(seen,set(range(2**L)))
    def test_all_small_units(self):
        for z in map(materialize,CATALOGUE):
            if unit_map(z) and z['m']<=5:
                for w in product(range(z['m']),repeat=3):
                    self.assertEqual(list(lift_staircase(z,w))[-1],itinerary_class(z,w))
    def test_fixed_seed(self):
        for n in (1,2,7,27,97,1000001):
            x=n;w=[]
            for _ in range(25):w.append(x%2);x=step(SHORTCUT,x)
            lifts=list(lift_staircase(SHORTCUT,w))
            self.assertTrue(all(r==n%M for r,M in lifts))
            self.assertEqual(lifts[-1][0],n)
    def test_positive_minimum(self):
        for w in product(range(2),repeat=5):
            vals=[least_positive(r,M) for r,M in lift_staircase(SHORTCUT,w)]
            self.assertEqual(vals,sorted(vals))
    def test_nonunit_control(self):
        z=materialize(CATALOGUE[0])
        self.assertFalse(unit_map(z))
        with self.assertRaises(ValueError):list(lift_staircase(z,[0]))
    def test_drift(self):
        for m in range(2,1000):
            self.assertEqual(drift_floor(m),Fraction(1,2*(m+1)))
    def test_explicit_high_complexity(self):
        for k in range(1,5):
            x=rich_prefix_certificate(k)
            self.assertEqual(x['factors_of_stage_length'],2**k)
    def test_catalogue_certificate(self):
        e=report()
        self.assertEqual(e['unit_catalogue_count'],46)
        self.assertEqual(e['checks'],47*6*13)
        self.assertTrue(e['unit_shortcut'])
