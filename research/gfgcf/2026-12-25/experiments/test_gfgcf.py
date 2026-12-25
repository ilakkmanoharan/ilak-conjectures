import itertools
import unittest
from fractions import Fraction
from math import gcd
from audit import CATALOGUE, materialize, step
from gfgcf import (
    bounded_cycles, compose_affine, condensation, deficit_certificate, itinerary_class,
    periodic_candidate, periodic_rigidity_certificate, predecessors,
    residue_graph, reverse_layers, sccs, successor_congruence,
    weighted_certificate,
)


class GraphTests(unittest.TestCase):
    def test_condensation(self):
        g = [[1], [0, 2], [3], [2], []]
        cs, es = condensation(g)
        self.assertEqual({frozenset(c) for c in cs},
                         {frozenset([0,1]), frozenset([2,3]), frozenset([4])})
        self.assertEqual(len(es), 1)
        self.assertEqual((set(cs[es[0][0]]), set(cs[es[0][1]])), ({0,1},{2,3}))

    def test_exact_quotient_edges(self):
        # Exhaust the quotient q modulo Q independently.
        for raw in CATALOGUE[:34]:
            z = materialize(raw)
            for Q in [z['m'], 2*z['m'], 3*z['m']]:
                for r in range(Q):
                    d, s = successor_congruence(z, r, Q)
                    expected = {step(z, r+Q*q)%Q for q in range(1, Q+1)}
                    self.assertEqual(expected, set(range(s,Q,d)))

    def test_weights(self):
        g = [[1], [0]]
        h = weighted_certificate(g, [Fraction(2),Fraction(1,4)], Fraction(3,4))
        self.assertIsNotNone(h)
        self.assertTrue(all(h[u]*[Fraction(2),Fraction(1,4)][u] <= Fraction(3,4)*h[v]
                            for u, ns in enumerate(g) for v in ns))
        self.assertIsNone(weighted_certificate([[0]],[Fraction(3,2)],Fraction(9,10)))
        self.assertIsNone(weighted_certificate([[0]],[Fraction(1)],Fraction(9,10)))

    def test_dense_guard(self):
        z=materialize(CATALOGUE[42])
        with self.assertRaises(ValueError):
            residue_graph(z,z['m'],100)

    def test_cylinders_and_affine_composition(self):
        for raw in CATALOGUE[:18]:
            z=materialize(raw)
            m=z['m']
            words=set()
            # independent forward trajectory generation
            realized={}
            for n in range(1,201):
                x=n; word=[]
                for _ in range(4):
                    word.append(x%m); x=step(z,x)
                word=tuple(word)
                realized[n]=(word,x)
                words.add(word)
            words.update(itertools.islice(itertools.product(range(m), repeat=4),20))
            for word in words:
                c=itinerary_class(z,word)
                A,B,D=compose_affine(z,word)
                for n,(actual,end) in realized.items():
                    matches=c is not None and (n-c[0])%c[1]==0
                    self.assertEqual(matches,actual==word)
                    if matches:
                        self.assertEqual(A*n+B,D*end)

    def test_predecessor_exactness(self):
        for raw in CATALOGUE[:18]:
            z=materialize(raw)
            for y in range(1,50):
                actual=set(predecessors(z,y))
                # any preimage has q <= y because a>=1, b>=0
                brute={x for x in range(1,z['m']*(y+1)) if step(z,x)==y}
                self.assertEqual(actual,brute)

    def test_reverse_distance(self):
        z=materialize(CATALOGUE[0])
        layers=list(reverse_layers(z,8))
        seen=set()
        for d, layer in enumerate(layers):
            self.assertFalse(seen.intersection(layer))
            for x in layer:
                y=x
                for j in range(d):
                    self.assertNotIn(y,z['c'])
                    y=step(z,y)
                self.assertIn(y,z['c'])
            seen.update(layer)

    def test_all_catalogue_certificate(self):
        for raw in CATALOGUE:
            z=materialize(raw)
            cert=periodic_rigidity_certificate(z)
            self.assertIsNotNone(cert, z['name'])
            # independently verify finite structural premises
            p, e = cert['prime'], cert['valuation']
            self.assertEqual(z['m']%(p**e),0)
            self.assertNotEqual(z['m']%(p**(e+1)),0)
            self.assertTrue(all(a%(p**(e+1))!=0 for a in z['a']))
            equal=[r for r,a in enumerate(z['a']) if a%(p**e)==0]
            self.assertEqual(equal,cert['equal_residues'])
            if cert['method']=='no-neutral-cycle':
                self.assertTrue(all(z['a'][r]<=z['m'] for r in equal))
                check=[r for r in equal if z['a'][r]==z['m']]
            else:
                check=equal
            # independent cycle check by topological deletion on direct modular enumeration
            self.assertEqual(check,cert['acyclic_residues'])
            adj={r: {step(z,r+z['m']*q)%z['m'] for q in range(1,z['m']+1)}
                    .intersection(check) for r in check}
            while adj:
                sinks={v for v,s in adj.items() if not s}
                self.assertTrue(sinks)
                adj={v:s-sinks for v,s in adj.items() if v not in sinks}

    def test_infinite_deficit_certificate(self):
        for raw in CATALOGUE:
            z=materialize(raw)
            rigidity=periodic_rigidity_certificate(z)
            cert=deficit_certificate(z,rigidity)
            self.assertIsNotNone(cert,z['name'])
            E=cert['equal_residues']; m=z['m']; p=cert['prime']; e=cert['valuation']
            self.assertEqual(m%(p**e),0)
            self.assertNotEqual(m%(p**(e+1)),0)
            self.assertTrue(all(a%(p**(e+1))!=0 for a in z['a']))
            self.assertEqual(E,[r for r,a in enumerate(z['a']) if a%(p**e)==0])
            if cert['method']=='acyclic-equality-graph':
                self.assertEqual(cert['block_length'],len(E)+1)
                adj={r:{step(z,r+m*q)%m for q in range(1,m+1)}.intersection(E)
                     for r in E}
                while adj:
                    sinks={r for r,ns in adj.items() if not ns}
                    self.assertTrue(sinks)
                    adj={r:ns-sinks for r,ns in adj.items() if r not in sinks}
            else:
                N=cert['trapping_bound']
                # independent direct proof-check: every equality-only seed in trap
                # either exits equality or repeats within N+1 steps.
                for n in range(1,N+1):
                    x=n
                    for _ in range(N+1):
                        if x%m not in E:
                            break
                        x=step(z,x)
                        self.assertLessEqual(x,N)
                    else:
                        self.fail('unexpected equality-only orbit')
    def test_uniform_cylinder_separation(self):
        for raw in CATALOGUE:
            z=materialize(raw)
            cert=deficit_certificate(z,periodic_rigidity_certificate(z))
            p,L=cert['prime'],cert['block_length']
            for n in [1,11,27,101,12345]:
                x=n; word=[]
                for _ in range(3*L+1):
                    word.append(x%z['m'])
                    x=step(z,x)
                r,Q=itinerary_class(z,word)
                self.assertEqual((n-r)%Q,0)
                self.assertEqual(Q%p**(len(word)//L),0)

    def test_first_level_obstruction(self):
        for raw in CATALOGUE:
            z=materialize(raw)
            m=z['m']
            if z['id']==0:
                self.assertEqual(step(z,1)%2,0)
                self.assertEqual(step(z,2)%2,1)
                self.assertGreaterEqual(z['a'][0]*z['a'][1],m*m)
            else:
                self.assertTrue(any(a>m and gcd(a,m)==1 for a in z['a']))
            if all(gcd(a,m)==1 for a in z['a']):
                continue
            # Independent per-source breadth-first reachability, not SCC code.
            adj=[{step(z,r+m*q)%m for q in range(1,m+1)} for r in range(m)]
            for r in range(m):
                seen={r}; stack=[r]
                while stack:
                    u=stack.pop()
                    for v in adj[u]-seen:
                        seen.add(v); stack.append(v)
                self.assertEqual(len(seen),m)

    def test_designated_periodic_candidates(self):
        for raw in CATALOGUE:
            z=materialize(raw)
            word=[n%z['m'] for n in z['c']]
            self.assertEqual(periodic_candidate(z,word),z['c'][0])

    def test_cycle_census_and_competing_cycle_control(self):
        z={'m':2,'a':[1,3],'b':[0,4],'c':[1,4,2]}
        # shortcut (3n+5)/2
        cycles=bounded_cycles(z,100)
        self.assertIn([1,4,2],cycles)
        self.assertIn([5,10],cycles)
        self.assertEqual(bounded_cycles(materialize(CATALOGUE[0]),1000),[[1,4,2]])

    def test_rigidity_rejects_expanding_integer_slope(self):
        z={'m':2,'a':[4,4],'b':[0,2],'c':[]}
        self.assertIsNone(periodic_rigidity_certificate(z))


if __name__=='__main__':
    unittest.main()
