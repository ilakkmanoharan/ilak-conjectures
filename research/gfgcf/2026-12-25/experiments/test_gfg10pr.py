import json, unittest
from fractions import Fraction
from pathlib import Path
from math import prod
from audit import CATALOGUE,materialize,step
from gfg10_density import build
from gfg10pr import (SHORTCUT,rare_count_upper,is_bad,window_identity,
    pressure_products,affine_upper,dp_bound)

EV=json.loads(Path(__file__).with_name("gfg10pr_evidence.json").read_text())

class CriticalPressure(unittest.TestCase):
    def test_certificate_replay_exact_fractions(self):
        """Independent non-rounded rational DP with exact root upper weights."""
        for z,r in [(materialize(x),r) for x,r in zip(CATALOGUE,EV["rows"])]+[(SHORTCUT,EV["shortcut"])]:
            _,rows=build(z,1500,r["ignored_primes"])
            W=r["weight_scale"];q=r["q"];m=z["m"]
            weights={}
            # Deliberately independent binary search for the integer root.
            for a in set(z["a"]):
                lo,hi=0,W
                while m*hi**q<a*W**q:hi*=2
                while hi-lo>1:
                    mid=(lo+hi)//2
                    if m*mid**q>=a*W**q:hi=mid
                    else:lo=mid
                self.assertGreaterEqual(m*hi**q,a*W**q)
                weights[a]=Fraction(hi,W)
            h=[Fraction(1)]*len(rows)
            for _ in range(r["block_steps"]):
                h=[max(sum((count*weights[a]*h[v] for (v,a),count in c.items()),Fraction(0))/sum(c.values())
                       for c in row) for row in rows]
            rho=Fraction(r["moment_upper_numerator"],r["moment_scale"])
            t=Fraction(*r["threshold_t"]);d=Fraction(*r["density_exponent"])
            self.assertLessEqual(max(h),rho,r["name"])
            self.assertTrue(0<rho<t<1)
            self.assertTrue(0<d<1)
            self.assertLessEqual((rho/t)**d.denominator*m**(r["block_steps"]*d.numerator),1)
            self.assertEqual(Fraction(*r["escape_exponent"]),1/(1-d))
            e=Fraction(*r["orbit_sparsity_exponent"])
            self.assertTrue(e>0)
            self.assertLessEqual(e*Fraction(q+1,q),d)
            self.assertLessEqual(e*(q+1),1)
        self.assertEqual(len(EV["rows"]),60)
        self.assertEqual(Fraction(*EV["uniform_orbit_sparsity_exponent"]),min(Fraction(*r["orbit_sparsity_exponent"]) for r in EV["rows"]))
        self.assertEqual(Fraction(*EV["uniform_escape_exponent"]),min(Fraction(*r["escape_exponent"]) for r in EV["rows"]))

    def test_rare_counts_brute_force(self):
        for i in (1,2,3,4,5,7,12,21,33,43,59):
            r=EV["rows"][i];z=materialize(CATALOGUE[i]); L=r["block_steps"]
            # A long optimized block isn't suitable for exhaustive periods.
            for h in (1,2,3):
                if z["m"]**(L*h)>20000:continue
                M=z["m"]**(L*h)
                for N in [M,M+7,2*M+17]:
                    cnt=sum(is_bad(z,n,h,r) for n in range(1,N+1))
                    self.assertLessEqual(cnt,rare_count_upper(N,h,r),(i,h,N))

    def test_pressure_periodicity_and_identity(self):
        for z in [materialize(x) for x in CATALOGUE[:34]]+[SHORTCUT]:
            for n in [7,27,71,617]:
                x=n;starts=[]
                for _ in range(25):
                    starts.append(x);x=step(z,x)
                p=pressure_products(z,starts)
                for K,L in [(1,1),(2,8),(12,3),(14,9),(20,5)]:
                    self.assertEqual(*window_identity(p,K,L))
                for L in (1,2,4):
                    vals=[]
                    for y in [n,n+z["m"]**L]:
                        hist=[]
                        for _ in range(L):
                            hist.append(y%z["m"]);y=step(z,y)
                        vals.append(hist)
                    self.assertEqual(vals[0],vals[1])

    def test_affine_suffix_envelope(self):
        for z in [materialize(x) for x in CATALOGUE]+[SHORTCUT]:
            for n in (1,27,101,100003):
                x=n;starts=[];values=[n]
                for _ in range(24):
                    starts.append(x);x=step(z,x);values.append(x)
                p=pressure_products(z,starts)
                for v,U in zip(values,affine_upper(z,n,p)):
                    self.assertLessEqual(v,U)

    def test_shortcut_clock_exact_mapping(self):
        z=materialize(CATALOGUE[0])
        for n in range(1,1001):
            y=step(z,n)
            if n%2:y=step(z,y)
            self.assertEqual(y,step(SHORTCUT,n))

    def test_negative_control_no_contraction_certificate(self):
        z={"m":2,"a":[2,2],"b":[1,2]} # T(n)=n+1, all pressure factors 1
        _,rows=build(z)
        self.assertGreaterEqual(dp_bound(z,rows,2,4),10**80)
        self.assertEqual(pressure_products(z,list(range(1,20))),[Fraction(1)]*20)

if __name__=="__main__": unittest.main()
