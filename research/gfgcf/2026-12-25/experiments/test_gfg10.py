import json, unittest
from fractions import Fraction
from itertools import product
from audit import CATALOGUE, materialize, step
from gfg10_density import build, root_upper, find_certificate, report
from gfg10_descent import row, discharge


def brute_moment(z,k):
    m=z["m"]
    total=0
    for n in range(1,m**k+1):
        x=n
        a=1
        for _ in range(k):
            a*=z["a"][x%m]
            x=step(z,x)
        total+=a
    return Fraction(total,m**(2*k))


def dynamic_moment(z,rows,k):
    h=[Fraction(1)]*len(rows)
    for _ in range(k):
        h=[max(sum(Fraction(count*a,z["m"])*h[v] for (v,a),count in c.items())/
               sum(c.values()) for c in actions) for actions in rows]
    return h[0]


class TestGFG10(unittest.TestCase):
    def test_exact_short_word_distribution(self):
        for raw in CATALOGUE[:34]:
            z=materialize(raw)
            g=build(z,1500)
            if not g: continue
            for k in (1,2,3):
                self.assertEqual(dynamic_moment(z,g[1],k),brute_moment(z,k),z["name"])

    def test_adversarial_abstraction_bounds(self):
        for i in [11,15,17]:
            z=materialize(CATALOGUE[i]);g=build(z,1500,[2])
            for k in (1,2,3):
                self.assertGreaterEqual(dynamic_moment(z,g[1],k),brute_moment(z,k),z["name"])

    def test_roots_exact_outward(self):
        for a,m,q in product(range(1,20),range(2,12),[2,4,8]):
            s=1000;w=root_upper(a,m,q,s)
            self.assertGreaterEqual(m*w**q,a*s**q)
            self.assertLess(m*(w-1)**q,a*s**q)

    def test_all_catalogue_density_certificates(self):
        evidence=report()
        self.assertEqual(evidence["certified_density_decay"],60)
        self.assertEqual(evidence["finite_exact_states"],57)
        for r in evidence["rows"]:
            z=materialize(CATALOGUE[r["id"]])
            _,rows=build(z,1500,r["ignored_primes"])
            c=r["certificate"];q=c["root_denominator"];s=c["scale"]
            w={a:Fraction(root_upper(a,z["m"],q,s),s) for a in set(z["a"])}
            h=[Fraction(1)]*len(rows)
            # Independently replay certificate with exact fractions, no rounding.
            for _ in range(c["block_steps"]):
                h=[max(sum(count*w[a]*h[v] for (v,a),count in ac.items())/sum(ac.values()) for ac in acts) for acts in rows]
            self.assertLessEqual(max(h),Fraction(c["upper_numerator"],s))
            self.assertLess(max(h),1)

    def test_density_zero_does_not_prove_descent(self):
        # Shortcut 3n+5 control: target 1,4,2; competing 5,10.
        z={"m":2,"a":[1,3],"b":[0,4],"c":[1,4,2]}
        self.assertIsNotNone(find_certificate(z,build(z)[1]))
        for limit in [1,10,100]:
            self.assertIsNone(discharge(z,5,limit))

    def test_bounded_descent_independent(self):
        for raw in CATALOGUE[:34]:
            z=materialize(raw);r=row(z,100,200,[1,2,4,8,16])
            direct=[discharge(z,n,200) for n in range(1,101)]
            self.assertEqual(r["unresolved"],sum(k is None for k in direct))
            self.assertEqual(r["max_observed_first_discharge"],max(k for k in direct if k is not None))
            for d,minimum in r["minimum_survivors"].items():
                self.assertEqual(minimum,next((n for n,k in enumerate(direct,1) if k is None or k>d),None))


if __name__=="__main__": unittest.main()
