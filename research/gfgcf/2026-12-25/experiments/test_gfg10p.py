import json,unittest
from pathlib import Path
from collections import Counter
from fractions import Fraction
from math import prod
from audit import CATALOGUE,materialize,step
from gfgcf import valuation
from gfg10_descent import discharge
from gfg10p_seed_audit import sweep
from gfg10p import (bounds,mix_certificate,histogram,dyadic_blocks,
                    residue_packed_envelope,correction_eta,scan_two_groups)

N=1000001

def compositions(k,s):
    if s==1:
        yield (k,)
    else:
        for j in range(k+1):
            for rest in compositions(k-j,s-1):
                yield (j,)+rest

class TestPointwise(unittest.TestCase):
    def test_scaled_extrema(self):
        for raw in CATALOGUE:
            z=materialize(raw);m=z["m"]
            D,lo,hi,groups=bounds(z,N)
            for r in range(m):
                y=N+(r-N)%m
                for x in [y,y+m*31]:
                    tx=step(z,x)
                    self.assertLessEqual(lo[r]*x,D*tx)
                    self.assertLessEqual(D*tx,hi[r]*x)

    def test_histogram_vs_direct_compositions(self):
        for i in [0,1,3,6,12,13,16,31,53]:
            z=materialize(CATALOGUE[i]);m=z["m"]
            cert,groups=mix_certificate(z,N)
            D=m*N;p=cert["prime"];e=cert["valuation"];L=cert["block_length"]
            for k in range(2,8):
                expected=False
                for cnt in compositions(k,len(groups)):
                    if not any(c and a<m for c,(a,l,u) in zip(cnt,groups)):continue
                    if not any(c and a>m for c,(a,l,u) in zip(cnt,groups)):continue
                    if sum(c*(e-valuation(a,p)) for c,(a,l,u) in zip(cnt,groups))*L<k:continue
                    if prod(a**c for c,(a,l,u) in zip(cnt,groups))==m**k:continue
                    if prod(l**c for c,(a,l,u) in zip(cnt,groups))<=D**k<=prod(u**c for c,(a,l,u) in zip(cnt,groups)):
                        expected=True;break
                got=histogram(z,N,groups,k,[0],1000000,cert)
                self.assertEqual(got is not None,expected,(i,k))

    def test_incremental_two_group_search_matches_histogram(self):
        for i in [0,1,2,4,31,32,33,43,45,54,56]:
            z=materialize(CATALOGUE[i]);cert,groups=mix_certificate(z,100001)
            for first in [2,7,19]:
                k,w,reason,_=scan_two_groups(z,100001,groups,first,100,1000000,cert)
                brute=next((q for q in range(first,101) if histogram(z,100001,groups,q,[0],1000000,cert) is not None),101)
                self.assertEqual(k,brute,(i,first))
                self.assertEqual(w is not None,k<=100)

    def test_distinct_path_product(self):
        for raw in CATALOGUE[:34]:
            z=materialize(raw);m=z["m"]
            for n in range(20,200):
                x=n;seen=set();cnt=Counter()
                for j in range(12):
                    if x<n or x in seen:break
                    seen.add(x);cnt[x%m]+=1;x=step(z,x)
                    lo,hi,d=residue_packed_envelope(z,n,cnt)
                    self.assertLessEqual(n*lo,x*d)
                    self.assertLessEqual(x*d,n*hi)

    def test_dyadic_packing_upper(self):
        for k in range(1,100):
            exact=prod(Fraction(7*(N+j)+23,6*(N+j)) for j in range(k))
            grouped=prod(Fraction(7*(N+j)+23,6*(N+j))**s for j,s in dyadic_blocks(k))
            self.assertGreaterEqual(grouped,exact)
            self.assertEqual(sum(s for j,s in dyadic_blocks(k)),k)

    def test_seed_sweep_against_direct_and_witnesses(self):
        ev=json.loads(Path("gfg10p_seed_evidence.json").read_text())
        self.assertEqual(ev["unresolved"],0)
        self.assertEqual(ev["bound"],N-1)
        self.assertEqual(len(ev["rows"]),60)
        for raw,row in zip(CATALOGUE,ev["rows"]):
            z=materialize(raw);counts=[discharge(z,n,100000) for n in range(1,201)]
            s=sweep((raw,200,100000))
            self.assertEqual(s["unresolved"],counts.count(None))
            self.assertEqual(s["max_first_discharge"],max(x for x in counts if x is not None))
            self.assertEqual(discharge(z,row["witness"],ev["limit"]),row["max_first_discharge"])

    def test_ordinary_collatz_bound_independently(self):
        # Every mixed cycle with o odd steps, e even steps satisfies
        # 3**o < 2**e <= ((3*N+1)/N)**o.
        # The smallest possible e is bit_length(3**o).
        ev=json.loads(Path("gfg10p_evidence.json").read_text())
        row=ev["rows"][0];n=row["N"];k=row["competing_period_lower_bound"]
        q=1;u=1;d=1
        for o in range(1,k):
            q*=3;u*=3*n+1;d*=n
            e=q.bit_length()
            if o+e>=k:break
            self.assertLess(u,d<<e,(o,e,k))
        self.assertEqual(correction_eta(materialize(CATALOGUE[0])),Fraction(1,3))

    def test_exact_mixing_certificates(self):
        ev=json.loads(Path("gfg10p_evidence.json").read_text())
        self.assertEqual(ev["N"],N)
        self.assertEqual(len(ev["rows"]),60)
        for raw,row in zip(CATALOGUE,ev["rows"]):
            z=materialize(raw);cert,groups=mix_certificate(z,N)
            self.assertEqual(cert,row["mix"])
            self.assertLess(int(cert["no_expansion_block_upper"]),int(cert["block_denominator"]))
            self.assertGreater(int(cert["no_contraction_block_lower"]),int(cert["block_denominator"]))

if __name__=="__main__":unittest.main()
