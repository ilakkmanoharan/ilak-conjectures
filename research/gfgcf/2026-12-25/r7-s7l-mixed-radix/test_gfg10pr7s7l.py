import unittest
from itertools import product
from math import gcd
from audit import CATALOGUE, materialize, step
from gfgcf import itinerary_class, prime_factors, valuation
from gfg10pr7s7l import *

def valid(z,n,w):
    if n in z["c"]: return False
    seen={n};x=n
    for s in w:
        if x%z["m"]!=s: return False
        x=step(z,x)
        if x<n or x in seen or x in z["c"]: return False
        seen.add(x)
    return True

class TestS7L(unittest.TestCase):
    def test_exhaustive_compatibility(self):
        num=0
        for z in map(materialize,[CATALOGUE[i] for i in (0,1,9,12,13,15)]+[SHORTCUT]):
            for L in range(5):
                for w in product(range(z["m"]), repeat=L):
                    old=itinerary_class(z,w)
                    try: c=list(trace(z,w))[-1]
                    except Incompatible:
                        self.assertIsNone(old); continue
                    self.assertEqual(old,(c.r,c.H))
                    self.assertEqual(c.H,peak_modulus(z,w))
                    for t in (0,1,2):
                        n=c.r+c.H*t
                        self.assertEqual(orbit_word(z,n,L),list(w))
                        self.assertEqual(iterate(z,n,L),c.y+c.delta*t)
                    num+=1
        self.assertGreater(num,100)
    def test_catalogue_short_radix_independent(self):
        # Verify all one/two residue graph paths independently from the DP.
        for z in map(materialize,[*CATALOGUE,SHORTCUT]):
            c=short_radix_certificate(z);p=c["prime"];e=valuation(z["m"],p)
            weights=[e-valuation(a,p) for a in z["a"]]
            self.assertGreaterEqual(min(weights),0)
            if c["block"]==1:
                self.assertGreaterEqual(min(weights),c["deficit"])
            else:
                self.assertEqual(c["block"],2)
                for r,a in enumerate(z["a"]):
                    g=gcd(a,z["m"])
                    for s in range(z["b"][r]%g,z["m"],g):
                        self.assertGreaterEqual(weights[r]+weights[s],c["deficit"])
    def test_catalogue_prefix_checks(self):
        r=report()
        self.assertEqual(r["nonunit_catalogue_count"],14)
        self.assertEqual(r["prefix_checks"],8113)
        self.assertEqual(r["max_certificate_block"],2)
        self.assertEqual(r["target_cycle_templates"],61)
    def test_exact_survivor_minimum(self):
        # Brute-force oracle is independent; compare all predictions up to 500.
        for z in map(materialize,[CATALOGUE[i] for i in (0,1,12,13)]+[SHORTCUT]):
            for L in range(5):
                for w in product(range(z["m"]),repeat=L):
                    actual=next((n for n in range(1,501) if valid(z,n,w)),None)
                    predicted=least_injective_survivor(z,w)
                    self.assertEqual(actual,predicted if predicted is not None and predicted<=500 else None)
                    if predicted is not None: self.assertTrue(valid(z,predicted,w))
    def test_injective_survivor_interval(self):
        # All-even shortcut descends, while odd branch admits large survivors.
        self.assertIsNone(least_injective_survivor(SHORTCUT,[0]))
        self.assertEqual(least_injective_survivor(SHORTCUT,[1]),3)
        # For a target-cycle word, the canonical seed is excluded.
        w=orbit_word(SHORTCUT,1,6)
        c=list(trace(SHORTCUT,w))[-1]
        self.assertEqual(c.r,1)
        v=least_injective_survivor(SHORTCUT,w)
        self.assertTrue(v is None or v>=c.r+c.H)
    def test_matching_floor(self):
        checks=0
        for z in map(materialize,[CATALOGUE[i] for i in (0,1,12,13)]+[SHORTCUT]):
            for n in range(1,101):
                w=orbit_word(z,n,16);xs=[iterate(z,n,j) for j in range(17)]
                for j in range(1,12):
                    for i in range(j):
                        for L in range(1,5):
                            if w[i:i+L]==w[j:j+L] and xs[i]!=xs[j]:
                                v=matching_seed_floor(z,w,i,j,L)
                                self.assertIsNotNone(v);self.assertLessEqual(v,n);checks+=1
        self.assertGreater(checks,1000)
    def test_cycle_templates(self):
        z=materialize(CATALOGUE[0])
        self.assertEqual(cycle_template(z,[1,0,0]),{"kind":"seed","n":1})
        self.assertEqual(cycle_template(SHORTCUT,[1,0]),{"kind":"seed","n":1})
        self.assertEqual(cycle_template(SHORTCUT,[1]),{"kind":"none"})
        identity={"m":2,"a":[2,2],"b":[0,1],"c":[1]}
        self.assertEqual(cycle_template(identity,[1]),{"kind":"identity","r":1,"H":2})
    def test_arbitrarily_long_zero_runs_for_canonical_seed(self):
        # Test an actual fixed seed, not an injective infinite survivor.
        z=SHORTCUT;n=27;w=orbit_word(z,n,100)
        cs=list(trace(z,w))
        self.assertTrue(all(c.r==n and c.digit==0 for c in cs[6:]))
    def test_nonunit_radix_one(self):
        z=materialize(CATALOGUE[0]);cs=list(trace(z,[1,0,0]))
        self.assertEqual([c.radix for c in cs[1:]],[2,1,2])
        self.assertEqual(cs[2].digit,0)

if __name__=="__main__":
    unittest.main()
