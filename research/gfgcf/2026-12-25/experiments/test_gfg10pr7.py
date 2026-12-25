import unittest,json,math
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from audit import materialize,CATALOGUE,step
from gfgcf import itinerary_class, compose_affine
from gfg10pr import SHORTCUT
from gfg10pr7 import block,cert_sparsity,rate_ok,word_at,report

class R7Tests(unittest.TestCase):
    def test_small_exhaustive_square_and_modulus(self):
        # independent finite residue scan, not just using CRT implementation
        for z in [SHORTCUT,materialize(CATALOGUE[0]),materialize(CATALOGUE[1])]:
            m=z["m"]
            for l in (1,2,3):
                for w in product(range(m),repeat=l):
                    M=m**l
                    pop=[x for x in range(1,M+1) if word_at(z,x,l)==w]
                    info=block(z,w)
                    assert bool(pop)==(info is not None)
                    if not pop: continue
                    r,D,G,d,sq=info
                    self.assertEqual(len(pop)*D,M)
                    full=m**(2*l)
                    pop2=sum(word_at(z,x,2*l)==w*2 for x in range(1,full+1))
                    self.assertEqual(bool(pop2),sq)
                    if sq: self.assertEqual(pop2*D*d,full)

    def test_arbitrary_affine_rules(self):
        # Includes signed offsets, negative control with expanding integer slope,
        # and rules having prime cancellations. No moment premise assumed here.
        for a in product((1,2,3,4),repeat=2):
            for b in ((0,1),(1,1),(0,2),(3,1)):
                z={"m":2,"a":a,"b":b}
                for l in (1,2,3):
                    for w in product(range(2),repeat=l):
                        info=block(z,w)
                        if info is None: continue
                        r,D,G,d,sq=info
                        for h in (2,3,5,10):
                            c=itinerary_class(z,w*h)
                            self.assertEqual(c is not None,sq)
                            if sq: self.assertEqual(c[1],D*d**(h-1))
    def test_repeated_displacement(self):
        for z in [SHORTCUT,materialize(CATALOGUE[1]),materialize(CATALOGUE[15])]:
            for n in range(1,301):
                for l in (1,2,3):
                    w=word_at(z,n,l)
                    d=block(z,w)[3]
                    x=n
                    first=None
                    h=0
                    while h<10 and word_at(z,x,l)==w:
                        for _ in range(l):x=step(z,x)
                        h+=1
                        if first is None:first=abs(x-n)
                        self.assertEqual(first%d**(h-1),0)
    def test_conditional_moment_negative_control(self):
        z={"m":2,"a":[4,4],"b":[0,2]}
        self.assertEqual(block(z,(0,))[2:],(F(2),1,True))
        fake={"q":2,"block_steps":1,"moment_upper_numerator":9,"moment_scale":10}
        self.assertFalse(rate_ok(F(2),1,1,fake))
    def test_all_exact_exponent_receipts(self):
        old=json.loads(Path(__file__).with_name("gfg10pr_evidence.json").read_text())
        new=json.loads(Path(__file__).with_name("gfg10pr7_evidence.json").read_text())
        for r,s in zip([*old["rows"],old["shortcut"]],[*new["rows"],new["shortcut"]]):
            delta,kappa=cert_sparsity(r)
            self.assertEqual(kappa,F(*s["kappa"]))
            self.assertGreater(kappa,F(*r["orbit_sparsity_exponent"]))
            rho=F(r["moment_upper_numerator"],r["moment_scale"])
            self.assertLessEqual(rho**delta.denominator*r["modulus"]**(r["block_steps"]*delta.numerator),1)
    def test_halving_count_finite_injective_path(self):
        # finite test of count bridge with future endpoint inclusion, not an orbit-sparsity proof
        for z in [SHORTCUT,materialize(CATALOGUE[1])]:
            for n in [27,97,871,6171]:
                seq=[];x=n
                while x not in seq and len(seq)<150:
                    seq.append(x);x=step(z,x)
                O=set(seq)
                for N in [8,32,127,1024]:
                    # use starts with an available future within distinct prefix
                    starts=seq[:-3]
                    def it(y):
                        for _ in range(3):y=step(z,y)
                        return y
                    low=[y for y in starts if y<=N and it(y)<=N//2]
                    bad=[y for y in range(1,N+1) if it(y)>N//2]
                    assert len({it(y) for y in low})==len(low)
                    assert len([y for y in starts if y<=N])<=sum(y<=N//2 for y in O)+len(bad)
if __name__=="__main__":unittest.main()
