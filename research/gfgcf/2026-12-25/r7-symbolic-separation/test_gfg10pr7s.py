"""Independent replay, exhaustive small words, countercontrols."""
import unittest
from itertools import product
from math import gcd
from fractions import Fraction
from audit import CATALOGUE,materialize,step
from gfgcf import itinerary_class,prime_factors,valuation,compose_affine
from gfg10pr7s import (SHORTCUT,certificate,prime_block_certificate,
    separation_modulus,word,window_packing,report,sparse_zero_certificate,
    growth_certificate,rate_comparison)

class TestR7(unittest.TestCase):
    def test_independent_block_replay(self):
        for raw in [*CATALOGUE,SHORTCUT]:
            z=materialize(raw);m=z["m"]
            for c in certificate(z):
                p,b,d=c["prime"],c["block"],c["deficit"]
                weights=[valuation(m,p)-valuation(a,p) for a in z["a"]]
                self.assertGreaterEqual(min(weights),0)
                if min(weights)==max(weights):
                    self.assertEqual(b,1);self.assertEqual(d,weights[0]);continue
                # Reverse-direction dynamic programming using incoming edges,
                # not the production outgoing recurrence.
                costs=weights[:]
                for _ in range(b-1):
                    costs=[weights[s]+min((costs[r] for r in range(m)
                        if (s-z["b"][r])%gcd(z["a"][r],m)==0),default=10**10)
                        for s in range(m)]
                self.assertEqual(min(costs),d)

    def test_growth_reverse_replay_and_rate(self):
        for raw in [*CATALOGUE,SHORTCUT]:
            z=materialize(raw);m=z["m"];a=z["a"];g=growth_certificate(z)
            b=g["block"];U=int(g["numerator"])
            if b==1:self.assertEqual(U,max(a))
            else:
                costs=a[:]
                for _ in range(b-1):
                    costs=[a[s]*max((costs[r] for r in range(m)
                        if (s-z["b"][r])%gcd(a[r],m)==0),default=0)
                        for s in range(m)]
                self.assertEqual(U,max(costs))
            c=rate_comparison(certificate(z),g)
            Q=int(c["separation"]); num=int(c["growth_numerator"]);den=int(c["growth_denominator"])
            self.assertGreater(Q**5*den**6,num**6)

    def test_all_shortcut_words(self):
        for L in range(1,9):
            Q=separation_modulus(certificate(SHORTCUT),L)
            self.assertEqual(Q,2**L)
            for w in product(range(2),repeat=L):
                r,H=itinerary_class(SHORTCUT,w)
                self.assertEqual(H,Q)
                self.assertEqual(tuple(word(SHORTCUT,r,L)),w)
                self.assertEqual(tuple(word(SHORTCUT,r+H,L)),w)

    def test_prefix_packing_exhaustive_small(self):
        for raw in CATALOGUE[:5]:
            z=materialize(raw)
            for L in range(1,5):
                cs=certificate(z);Q=separation_modulus(cs,L)
                d={}
                for n in range(1,513):
                    w=tuple(word(z,n,L))
                    if w in d:self.assertEqual((n-d[w])%Q,0)
                    else:d[w]=n
                a=window_packing(z,list(range(1,513)),L,cs)
                self.assertLessEqual(512,a["packing_bound"])

    def test_repeated_block_divisibility(self):
        for w in ((1,), (1,1,0), (0,1,1), (1,0,1,1,0)):
            a,_,d=compose_affine(SHORTCUT,w);v=d//gcd(a,d)
            for repeats in range(2,6):
                ww=w*repeats;r,H=itinerary_class(SHORTCUT,ww)
                x=r if r>2 else r+H
                y=x
                for _ in w:y=step(SHORTCUT,y)
                self.assertEqual((y-x)%v**(repeats-1),0)

    def test_sparse_zero_witness(self):
        prev=Fraction(0)
        for b in range(1,6):
            r=sparse_zero_certificate(b)
            lower=Fraction(int(r["seed_plus_one_lower_numerator"]),
                           int(r["seed_plus_one_lower_denominator"]))
            self.assertGreater(lower,prev)
            self.assertGreaterEqual(int(r["positive_witness"])+1,lower)
            prev=lower

    def test_negative_control(self):
        z={"m":2,"a":[2,2],"b":[1,2]} # n -> n+1; no arithmetic separation
        self.assertIsNone(prime_block_certificate(z,2))
        with self.assertRaises(ValueError):certificate(z)
        with self.assertRaises(ValueError):window_packing(SHORTCUT,[1,1],3)

    def test_catalogue(self):
        a=report()
        self.assertEqual(len(a["rows"]),61)
        self.assertTrue(all(r["prime_blocks"] and r["finite_checks"]==36 for r in a["rows"]))
        self.assertEqual(a["rows"][-1]["prime_blocks"],[{"prime":2,"block":1,"deficit":1}])

if __name__=="__main__":unittest.main()
